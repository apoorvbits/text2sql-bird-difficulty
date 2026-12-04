"""All tables and figures.

Usage:
  python analysis.py                         (uses every results/res_*.csv)
  python analysis.py --models qwen3b,qwen7b  (only these main models, in this order)
  python analysis.py kappa                   (after two annotators fill out/annotation_sheet.csv)

Needs: results/res_<tag>.csv, features.csv, subset.json; optional features_full.csv (all dev
questions, for RQ2a), results/clean/res_<tag>.csv (re-scored on the cleaned 2025 gold) and
results/res_<tag>_noev.csv (evidence ablation, RQ4).

Changes from the guide version (FIX):
  * only numpy/scipy/scikit-learn (no statsmodels): Wilson CI, exact McNemar, Holm and the
    database-clustered logistic regression are implemented here and unit-tested in test_stats.py;
  * every model is compared on the SAME question ids (intersection), and questions whose gold SQL
    fails are excluded for all models;
  * ablation runs (tags ending in _noev) are kept out of the model comparison and get their own table;
  * new Table 1c/2b/2c test H2 (how the gap changes with model size), Table 3b/3c test H3
    (features after controlling for the label, and the label after controlling for features);
  * new Table 6 answers RQ2a without any model: do the labels track gold-SQL structure (full dev);
  * new Table 9 re-scores against the cleaned Nov 2025 BIRD gold;
  * an existing, partly filled annotation sheet is never overwritten.
"""
import argparse
import glob
import json
import os
import sys
import zlib
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402
from sklearn.linear_model import LogisticRegression  # noqa: E402
from sklearn.metrics import accuracy_score, cohen_kappa_score, roc_auc_score  # noqa: E402
from sklearn.model_selection import GroupKFold, cross_val_predict  # noqa: E402

from common import BIRD_DIR, load_json  # noqa: E402

ORDER = ["simple", "moderate", "challenging"]
FEATS = ["n_joins", "nesting", "n_agg", "has_group", "n_comparisons", "sql_len_tok"]
ABL = "_noev"
REPS, SEED = 2000, 13
OUT, FIGS = Path(os.environ.get("T2S_OUT", "out")), Path(os.environ.get("T2S_FIGS", "figs"))
HATCH = ["", "//", "..", "xx", "\\\\", "oo"]
NICE = {"qwen3b": "Qwen2.5-Coder-3B", "qwen7b": "Qwen2.5-Coder-7B", "qwen14b": "Qwen2.5-Coder-14B",
        "llama8b": "Llama-3.1-8B"}


# ----------------------------------------------------------------------------- statistics helpers
def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return np.nan, np.nan
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return c - h, c + h


def mcnemar_exact(b, c):
    """Exact (binomial) McNemar test on the discordant counts b, c; two-sided."""
    n = b + c
    if n == 0:
        return 1.0
    return float(min(1.0, 2 * stats.binom.cdf(min(b, c), n, 0.5)))


def holm(p):
    p = np.asarray(p, dtype=float)
    m = len(p)
    order = np.argsort(p)
    adj = np.empty(m)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * p[i])
        adj[i] = min(1.0, run)
    return adj


def _loglik(X, y, b):
    eta = X @ b
    return float(np.sum(y * eta - np.logaddexp(0, eta)))


def logit_cluster(X, y, groups, max_iter=200, tol=1e-10):
    """Logistic regression by Newton-Raphson with CR1 cluster-robust covariance
    (same small-sample factor as statsmodels' cov_type='cluster': G/(G-1) * (N-1)/(N-K)).
    X must already contain an intercept column. Returns dict(beta, V, llf, converged, separation)."""
    n, k = X.shape
    b = np.zeros(k)
    converged = False
    for _ in range(max_iter):
        p = 1 / (1 + np.exp(-(X @ b)))
        H = X.T @ (X * (p * (1 - p))[:, None])
        g = X.T @ (y - p)
        step = np.linalg.solve(H, g)
        ll0, t = _loglik(X, y, b), 1.0
        while t > 1e-6 and _loglik(X, y, b + t * step) < ll0 - 1e-12:
            t /= 2
        b = b + t * step
        if np.max(np.abs(t * step)) < tol:
            converged = True
            break
    p = 1 / (1 + np.exp(-(X @ b)))
    Hinv = np.linalg.inv(X.T @ (X * (p * (1 - p))[:, None]))
    u = X * (y - p)[:, None]
    meat = np.zeros((k, k))
    gids = np.unique(groups)
    for gid in gids:
        s = u[groups == gid].sum(0)
        meat += np.outer(s, s)
    G = len(gids)
    V = (G / (G - 1)) * ((n - 1) / (n - k)) * Hinv @ meat @ Hinv
    return dict(beta=b, V=V, llf=_loglik(X, y, b), converged=converged,
                separation=bool(np.max(np.abs(b)) > 15), n_clusters=G)


def wald_block(fit, idx):
    b = fit["beta"][idx]
    V = fit["V"][np.ix_(idx, idx)]
    w = float(b @ np.linalg.pinv(V) @ b)
    return w, len(idx), float(stats.chi2.sf(w, len(idx)))


def zscore(df, cols):
    Z = df[cols].astype(float).copy()
    for c in cols:
        sd = Z[c].std()
        Z[c] = (Z[c] - Z[c].mean()) / (sd if sd and sd > 0 else 1.0)
    return Z


# ----------------------------------------------------------------------------- loading
def load_res(pattern):
    frames = []
    for p in sorted(glob.glob(pattern)):
        d = pd.read_csv(p)
        d["model"] = Path(p).stem[4:]
        frames.append(d)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def dev_counts():
    if (BIRD_DIR / "dev.json").exists():
        return Counter(r["difficulty"] for r in load_json(BIRD_DIR / "dev.json"))
    if Path("features_full.csv").exists():
        return Counter(pd.read_csv("features_full.csv").difficulty)
    sys.exit("need data/bird_dev/dev.json or features_full.csv for the full-dev difficulty mix")


def prepare(models_arg):
    res = load_res("results/res_*.csv")
    if res.empty:
        sys.exit("no results/res_*.csv files")
    gold_bad = res.gold_status.astype(str) != "ok"
    excl_ids = set(res.loc[gold_bad, "question_id"])
    gs = Path("results/gold_status_orig.json")
    if gs.exists():
        excl_ids |= set(json.load(open(gs))["failed_ids"])
    res = res[~res.question_id.isin(excl_ids)]
    all_models = sorted(res.model.unique())
    main_models = [m for m in all_models if not m.endswith(ABL)]
    if models_arg:
        main_models = [m for m in models_arg.split(",") if m in all_models]
    main = res[res.model.isin(main_models)]
    counts = main.groupby("model").question_id.nunique()
    common = set.intersection(*[set(main[main.model == m].question_id) for m in main_models])
    print("questions per model (after gold exclusion):", counts.to_dict())
    print(f"gold failures excluded for all models: {len(excl_ids)} {sorted(excl_ids)[:20]}")
    print(f"common question set used for every comparison: {len(common)}")
    main = main[main.question_id.isin(common)].copy()
    abl = res[res.model.str.endswith(ABL)].copy()
    return main, abl, main_models, common, sorted(excl_ids)


# ----------------------------------------------------------------------------- tables
def acc_table(res, models):
    rows = []
    for m in models:
        for d in ORDER:
            g = res[(res.model == m) & (res.difficulty == d)]
            k, n = int(g.correct.sum()), len(g)
            lo, hi = wilson(k, n)
            rows.append(dict(model=m, difficulty=d, k=k, n=n, acc=k / n if n else np.nan, lo=lo, hi=hi))
    return pd.DataFrame(rows)


def strata(res, m):
    g = res[res.model == m]
    return {d: g[g.difficulty == d].sort_values("question_id").correct.to_numpy(float) for d in ORDER}


def mrng(*names):
    """FIX: one fixed random stream per model (or model pair), so a model's bootstrap interval does not
    change when other models are added to the analysis."""
    return np.random.default_rng([SEED] + [zlib.crc32(n.encode()) for n in names])


def boot_means(arr, rng):
    idx = rng.integers(0, len(arr), (REPS, len(arr)))
    return arr[idx].mean(1)


def weighted_overall(res, models, dc):
    tot = sum(dc[d] for d in ORDER)
    w = {d: dc[d] / tot for d in ORDER}
    out = []
    for m in models:
        rng = mrng(m, "overall")
        arr = strata(res, m)
        est = sum(w[d] * arr[d].mean() for d in ORDER)
        boots = sum(w[d] * boot_means(arr[d], rng) for d in ORDER)
        k, n = sum(int(a.sum()) for a in arr.values()), sum(len(a) for a in arr.values())
        out.append(dict(model=m, weighted_acc=est, lo=np.percentile(boots, 2.5), hi=np.percentile(boots, 97.5),
                        unweighted_subset_acc=k / n, n_subset=n,
                        weights=" ".join(f"{d}={w[d]:.4f}" for d in ORDER)))
    return pd.DataFrame(out)


def gaps(res, models):
    """H1/H2: size of the drop between difficulty levels for each model (percentage points)."""
    out = []
    for m in models:
        rng = mrng(m, "gaps")
        arr = strata(res, m)
        bt = {d: boot_means(arr[d], rng) for d in ORDER}
        for a, b in [("simple", "moderate"), ("moderate", "challenging"), ("simple", "challenging")]:
            diff = bt[a] - bt[b]
            out.append(dict(model=m, gap=f"{a} - {b}", pp=100 * (arr[a].mean() - arr[b].mean()),
                            lo=100 * np.percentile(diff, 2.5), hi=100 * np.percentile(diff, 97.5),
                            p_le_0=float((diff <= 0).mean())))
    return pd.DataFrame(out)


def pairwise(res, models):
    wide = res.pivot(index="question_id", columns="model", values="correct")[models].dropna()
    diff = res.drop_duplicates("question_id").set_index("question_id").difficulty
    rows = []
    for scope in ["all"] + ORDER:
        w = wide if scope == "all" else wide[diff.reindex(wide.index) == scope]
        for i in range(len(models)):
            for j in range(i + 1, len(models)):
                a, b = w[models[i]], w[models[j]]
                oa, ob = int(((a == 1) & (b == 0)).sum()), int(((a == 0) & (b == 1)).sum())
                rows.append(dict(scope=scope, model_a=models[i], model_b=models[j], n=len(w),
                                 acc_a=a.mean(), acc_b=b.mean(), only_a=oa, only_b=ob,
                                 p=mcnemar_exact(oa, ob)))
    df = pd.DataFrame(rows)
    allp = df[df.scope == "all"].index
    df.loc[allp, "p_holm"] = holm(df.loc[allp, "p"])
    st = df[df.scope != "all"].index
    if len(st):
        df.loc[st, "p_holm"] = holm(df.loc[st, "p"])
    return df


def gain_by_difficulty(res, models):
    """H2: for each pair (a -> b), accuracy gain per level with paired bootstrap CI, and the
    difference of gains between levels (a difference-in-differences on the same questions)."""
    out = []
    for i in range(len(models)):
        for j in range(i + 1, len(models)):
            rng = mrng(models[i], models[j])
            A, B = strata(res, models[i]), strata(res, models[j])
            bt = {}
            for d in ORDER:
                idx = rng.integers(0, len(A[d]), (REPS, len(A[d])))
                bt[d] = B[d][idx].mean(1) - A[d][idx].mean(1)
                est = B[d].mean() - A[d].mean()
                out.append(dict(model_a=models[i], model_b=models[j], contrast=f"gain on {d}",
                                pp=100 * est, lo=100 * np.percentile(bt[d], 2.5),
                                hi=100 * np.percentile(bt[d], 97.5)))
            for x, y in [("moderate", "challenging"), ("simple", "challenging"), ("simple", "moderate")]:
                est = (B[x].mean() - A[x].mean()) - (B[y].mean() - A[y].mean())
                dd = bt[x] - bt[y]
                out.append(dict(model_a=models[i], model_b=models[j], contrast=f"gain {x} minus gain {y}",
                                pp=100 * est, lo=100 * np.percentile(dd, 2.5), hi=100 * np.percentile(dd, 97.5)))
    return pd.DataFrame(out)


DROP_ORDER = ["has_group", "n_agg", "n_comparisons", "sql_len_tok", "nesting", "n_joins"]


def usable_features(g, lab):
    """Drop features (in DROP_ORDER) until [1, features, label dummies] has full column rank."""
    use, dropped = list(FEATS), []
    def rank_ok(cols):
        X = np.hstack([np.ones((len(g), 1)), zscore(g, cols).to_numpy(), lab])
        return np.linalg.matrix_rank(X) == X.shape[1] and all(g[c].std() > 0 for c in cols)
    for c in DROP_ORDER:
        if rank_ok(use):
            break
        use.remove(c)
        dropped.append(c)
    return use, dropped


def regress(df, models):
    """Table 3 (features only, as in the guide), 3b (features + label), 3c (block Wald tests)."""
    r3, r3b, r3c = [], [], []
    for m in models:
        g = df[df.model == m].reset_index(drop=True)
        y = g.correct.to_numpy(float)
        groups = pd.factorize(g.db_id)[0]
        lab = np.column_stack([(g.difficulty == d).to_numpy(float) for d in ORDER[1:]])
        one = np.ones((len(g), 1))
        use, dropped = usable_features(g, lab)
        if dropped:
            print(f"[regress] {m}: dropped collinear feature(s) {dropped}; report this in the paper")
        Z = zscore(g, use).to_numpy()
        full_ll = None
        for spec, X, names in [("features", np.hstack([one, Z]), ["const"] + use),
                               ("features+label", np.hstack([one, Z, lab]),
                                ["const"] + use + ["label_moderate", "label_challenging"]),
                               ("label", np.hstack([one, lab]), ["const", "label_moderate", "label_challenging"])]:
            try:
                fit = logit_cluster(X, y, groups)
            except np.linalg.LinAlgError as e:
                print(f"[regress] {m} {spec}: skipped ({e}); drop a duplicated feature and say so")
                continue
            se = np.sqrt(np.diag(fit["V"]))
            for i, nm in enumerate(names):
                if nm == "const" or spec == "label":
                    continue
                zval = fit["beta"][i] / se[i]
                row = dict(model=m, feature=nm, odds_ratio=np.exp(fit["beta"][i]),
                           lo=np.exp(fit["beta"][i] - 1.96 * se[i]), hi=np.exp(fit["beta"][i] + 1.96 * se[i]),
                           p=2 * stats.norm.sf(abs(zval)), n=len(g), clusters=fit["n_clusters"],
                           converged=fit["converged"], separation=fit["separation"],
                           dropped=" ".join(dropped))
                (r3 if spec == "features" else r3b).append(row)
            if spec == "features+label":
                fi = list(range(1, 1 + len(use)))
                li = [1 + len(use), 2 + len(use)]
                for block, idx in [("structural features | label", fi), ("label | structural features", li)]:
                    w, k, p = wald_block(fit, idx)
                    r3c.append(dict(model=m, test=block, wald_chi2=w, df=k, p_cluster_wald=p))
                full_ll = fit["llf"]
            if spec == "label" and full_ll is not None:
                lr = 2 * (full_ll - fit["llf"])
                r3c.append(dict(model=m, test="structural features | label (naive LR, ignores clustering)",
                                wald_chi2=lr, df=len(use), p_cluster_wald=float(stats.chi2.sf(lr, len(use)))))
    return pd.DataFrame(r3), pd.DataFrame(r3b), pd.DataFrame(r3c)


def regress_single(df, models):
    """EXPLORATORY Table 3d: each feature on its own plus label dummies (db-clustered).
    The planned multivariable model (3/3b) mixes correlated features; this shows each feature's own
    association with correctness after controlling for the label, which is how H3 was worded."""
    rows = []
    for m in models:
        g = df[df.model == m].reset_index(drop=True)
        y = g.correct.to_numpy(float)
        groups = pd.factorize(g.db_id)[0]
        lab = np.column_stack([(g.difficulty == d).to_numpy(float) for d in ORDER[1:]])
        for c in FEATS:
            X = np.hstack([np.ones((len(g), 1)), zscore(g, [c]).to_numpy(), lab])
            fit = logit_cluster(X, y, groups)
            se = np.sqrt(fit["V"][1, 1])
            b = fit["beta"][1]
            rows.append(dict(model=m, feature=c, odds_ratio=np.exp(b), lo=np.exp(b - 1.96 * se),
                             hi=np.exp(b + 1.96 * se), p=2 * stats.norm.sf(abs(b / se)), n=len(g)))
    return pd.DataFrame(rows)


def auc_compare(df, models):
    rows = []
    for m in models:
        g = df[df.model == m].reset_index(drop=True)
        y, groups = g.correct.to_numpy(), pd.factorize(g.db_id)[0]
        if len(set(y)) < 2:
            continue
        dummies = np.column_stack([(g.difficulty == d).to_numpy(float) for d in ORDER[1:]])
        X = zscore(g, FEATS).to_numpy()
        k = min(5, len(set(groups)))
        T = zscore(g, ["q_len", "evidence_len"]).to_numpy()  # EXPLORATORY (not pre-registered)
        for name, Zm in [("label only", dummies), ("features only", X), ("label + features", np.hstack([X, dummies])),
                         ("exploratory: features + text length", np.hstack([X, T])),
                         ("exploratory: label + features + text length", np.hstack([X, dummies, T]))]:
            p = cross_val_predict(LogisticRegression(max_iter=2000), Zm, y, groups=groups,
                                  cv=GroupKFold(n_splits=k), method="predict_proba")[:, 1]
            rows.append(dict(model=m, predictors=name, cv_auc=roc_auc_score(y, p), folds=k, n=len(g)))
    return pd.DataFrame(rows)


def label_vs_structure(ff):
    """RQ2a without any model: do BIRD's labels track structural complexity of the gold SQL?"""
    ff = ff[ff.parse_ok == 1].copy()
    ff["lab"] = ff.difficulty.map({d: i for i, d in enumerate(ORDER)})
    cols = FEATS + ["n_tables", "n_select", "has_case", "has_order", "has_limit", "q_len", "evidence_len"]
    rows = []
    for c in cols:
        r = dict(feature=c)
        for d in ORDER:
            v = ff[ff.difficulty == d][c]
            r[f"mean_{d}"] = v.mean()
            r[f"median_{d}"] = v.median()
        rho, p = stats.spearmanr(ff.lab, ff[c])
        r["spearman_rho"], r["spearman_p"] = rho, p
        groups = [ff[ff.difficulty == d][c] for d in ORDER]
        try:
            r["kruskal_p"] = stats.kruskal(*groups).pvalue
        except ValueError:
            r["kruskal_p"] = np.nan
        rows.append(r)
    t6 = pd.DataFrame(rows)
    # can the label be predicted from structure? database-grouped CV
    X = zscore(ff, FEATS).to_numpy()
    y = ff.lab.to_numpy()
    groups = pd.factorize(ff.db_id)[0]
    k = min(5, len(set(groups)))
    prob = cross_val_predict(LogisticRegression(max_iter=3000), X, y, groups=groups,
                             cv=GroupKFold(n_splits=k), method="predict_proba")
    pred = prob.argmax(1)
    t6b = pd.DataFrame([
        dict(metric="macro one-vs-rest AUC (label from 6 features)", value=roc_auc_score(y, prob, multi_class="ovr")),
        dict(metric="accuracy (label from 6 features)", value=accuracy_score(y, pred)),
        dict(metric="majority-class accuracy", value=pd.Series(y).value_counts(normalize=True).max()),
        dict(metric="AUC challenging vs rest", value=roc_auc_score(y == 2, prob[:, 2])),
        dict(metric="AUC simple vs rest", value=roc_auc_score(y == 0, prob[:, 0])),
        dict(metric="n questions (parsed)", value=len(ff)),
        dict(metric="CV folds (grouped by database)", value=k)])
    ff["joins_b"] = ff.n_joins.clip(upper=3).astype(int).astype(str).replace({"3": "3+"})
    t6c = pd.crosstab(ff.difficulty, ff.joins_b, normalize="index").reindex(ORDER)
    t6c["n"] = ff.difficulty.value_counts().reindex(ORDER)
    t6d = pd.DataFrame(confusion_rows(y, pred))
    return t6, t6b, t6c, t6d


def confusion_rows(y, pred):
    rows = []
    for i, d in enumerate(ORDER):
        r = {"true_label": d}
        for j, e in enumerate(ORDER):
            r[f"pred_{e}"] = int(((y == i) & (pred == j)).sum())
        rows.append(r)
    return rows


def categorize(r):
    if r.correct == 1:
        return "correct"
    s = str(r.status)
    if s == "ok":
        return "executed, wrong result"
    if s == "no_sql":
        return "no SQL extracted"
    if s == "timeout":
        return "timeout"
    s = s.lower()
    for key, name in [("no such column", "no such column"), ("no such table", "no such table"),
                      ("syntax", "syntax error")]:
        if key in s:
            return name
    return "other error"


def ablation(res_main, abl):
    rows = []
    for t in sorted(abl.model.unique()):
        rng = mrng(t, "ablation")
        base = t[: -len(ABL)]
        if base not in set(res_main.model):
            continue
        A = res_main[res_main.model == base].set_index("question_id")
        B = abl[abl.model == t].set_index("question_id")
        ids = sorted(set(A.index) & set(B.index))
        A, B = A.loc[ids], B.loc[ids]
        bt, est_pp = {}, {}
        for d in ORDER:
            a = A[A.difficulty == d].correct.to_numpy(float)
            b = B.loc[A[A.difficulty == d].index].correct.to_numpy(float)
            oa, ob = int(((a == 1) & (b == 0)).sum()), int(((a == 0) & (b == 1)).sum())
            idx = rng.integers(0, len(a), (REPS, len(a)))
            bt[d] = a[idx].mean(1) - b[idx].mean(1)
            est_pp[d] = 100 * (a.mean() - b.mean())
            rows.append(dict(model=base, contrast=f"{d}: with hint - without hint", n=len(a),
                             acc_with=a.mean(), acc_without=b.mean(), pp=100 * (a.mean() - b.mean()),
                             lo=100 * np.percentile(bt[d], 2.5), hi=100 * np.percentile(bt[d], 97.5),
                             only_with=oa, only_without=ob, p_mcnemar=mcnemar_exact(oa, ob)))
        for x, y in [("challenging", "simple"), ("moderate", "simple")]:
            dd = bt[x] - bt[y]
            est = est_pp[x] - est_pp[y]  # FIX: do not index into rows (it grows inside this loop)
            rows.append(dict(model=base, contrast=f"hint gain on {x} minus hint gain on {y}", pp=est,
                             lo=100 * np.percentile(dd, 2.5), hi=100 * np.percentile(dd, 97.5)))
    return pd.DataFrame(rows)


def clean_rescoring(res_main, models, common):
    cl = load_res("results/clean/res_*.csv")
    if cl.empty:
        return None, None
    cl = cl[cl.model.isin(models) & cl.question_id.isin(common)]
    rows, flips = [], []
    for m in models:
        o = res_main[res_main.model == m].set_index("question_id")
        c = cl[cl.model == m].set_index("question_id")
        ids = sorted(set(o.index) & set(c.index))
        c = c.loc[ids]
        same_prompt = c[(c.question_changed == 0) & (c.evidence_changed == 0) & (c.gold_status == "ok")]
        for d in ORDER + ["all"]:
            cc = same_prompt if d == "all" else same_prompt[same_prompt.difficulty == d]
            oo = o.loc[cc.index]
            f2p = int(((oo.correct == 0) & (cc.correct == 1)).sum())
            p2f = int(((oo.correct == 1) & (cc.correct == 0)).sum())
            rows.append(dict(model=m, difficulty=d, n_same_prompt=len(cc),
                             n_sql_changed=int(cc.sql_changed.sum()),
                             acc_original_gold=oo.correct.mean(), acc_cleaned_gold=cc.correct.mean(),
                             fail_to_pass=f2p, pass_to_fail=p2f,
                             share_of_original_failures_flipped=f2p / max(1, int((oo.correct == 0).sum())),
                             p_mcnemar=mcnemar_exact(f2p, p2f)))
        flips.append(dict(model=m, n_in_clean=len(c), n_text_changed=int(((c.question_changed == 1) |
                                                                           (c.evidence_changed == 1)).sum()),
                          n_label_changed=int((c.difficulty_alt.astype(str) != c.difficulty.astype(str)).sum())))
    return pd.DataFrame(rows), pd.DataFrame(flips)


# ----------------------------------------------------------------------------- figures
def figures(tab, df, models, fails, best, ff):
    plt.rcParams.update({"font.size": 10})
    fig, ax = plt.subplots(figsize=(7, 4))
    width = 0.8 / len(models)
    cmap = plt.get_cmap("Greys")
    for i, m in enumerate(models):
        t = tab[tab.model == m].set_index("difficulty").loc[ORDER]
        x = np.arange(len(ORDER)) + i * width
        ax.bar(x, 100 * t.acc, width, label=NICE.get(m, m), color=cmap(0.35 + 0.5 * i / max(1, len(models) - 1)),
               edgecolor="black", hatch=HATCH[i % len(HATCH)],
               yerr=[100 * (t.acc - t.lo), 100 * (t.hi - t.acc)], capsize=2)
    ax.set_xticks(np.arange(len(ORDER)) + width * (len(models) - 1) / 2)
    n_lab = tab[tab.model == models[0]].set_index("difficulty").n
    ax.set_xticklabels([f"{d}\n(n={int(n_lab[d])})" for d in ORDER])
    ax.set_ylabel("Execution accuracy (%)")
    ax.set_title("Accuracy by BIRD difficulty label (95% Wilson CI)")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIGS / "fig1_accuracy_by_difficulty.png", dpi=200)
    plt.close(fig)

    d = df.copy()
    d["joins"] = d.n_joins.clip(upper=3).astype(int).astype(str).replace({"3": "3+"})
    cats = ["0", "1", "2", "3+"]
    fig, ax = plt.subplots(figsize=(7, 4))
    markers = ["o", "s", "^", "D", "v", "P"]
    for i, m in enumerate(models):
        agg = d[d.model == m].groupby("joins").correct.agg(["sum", "count"]).reindex(cats)
        acc = agg["sum"] / agg["count"]
        ci = np.array([wilson(int(k), int(n)) for k, n in zip(agg["sum"], agg["count"])])
        xs = np.arange(4) + (i - (len(models) - 1) / 2) * 0.07
        ax.errorbar(xs, 100 * acc.values, yerr=[100 * (acc.values - ci[:, 0]), 100 * (ci[:, 1] - acc.values)],
                    marker=markers[i % 6], color="black", linestyle=["-", "--", ":", "-."][i % 4],
                    capsize=2, linewidth=1, label=NICE.get(m, m))
    ns = d[d.model == models[0]].joins.value_counts().reindex(cats).fillna(0).astype(int)
    ax.set_xticks(range(4))
    ax.set_xticklabels([f"{c}\n(n={ns[c]})" for c in cats])
    ax.set_xlabel("Number of JOINs in the gold SQL")
    ax.set_ylabel("Execution accuracy (%)")
    ax.set_title("Accuracy by number of joins in the gold SQL (95% Wilson CI)")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIGS / "fig2_accuracy_by_joins.png", dpi=200)
    plt.close(fig)

    f = fails[fails.model == best]
    ct = pd.crosstab(f.difficulty, f.category, normalize="index").reindex(ORDER).fillna(0)
    fig, ax = plt.subplots(figsize=(7, 4))
    left = np.zeros(len(ORDER))
    for i, c in enumerate(ct.columns):
        ax.barh(ORDER, 100 * ct[c], left=left, color=cmap(0.15 + 0.7 * i / max(1, len(ct.columns) - 1)),
                edgecolor="black", hatch=HATCH[i % len(HATCH)], label=c)
        left += 100 * ct[c].to_numpy()
    nf = f.difficulty.value_counts().reindex(ORDER).fillna(0).astype(int)
    ax.set_yticks(range(3))
    ax.set_yticklabels([f"{o}\n(failures={nf[o]})" for o in ORDER])
    ax.set_xlabel("Share of failures (%)")
    ax.set_title(f"Automatic failure categories, {NICE.get(best, best)}")
    ax.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=3)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIGS / "fig3_failure_categories.png", dpi=200)
    plt.close(fig)

    if ff is not None:
        ff = ff[ff.parse_ok == 1].copy()
        lab = ff.difficulty.map({d: i for i, d in enumerate(ORDER)})
        feats = [("evidence_len", "hint length (words)", "text"), ("sql_len_tok", "gold SQL length", "sql"),
                 ("n_comparisons", "comparisons", "sql"), ("q_len", "question length (words)", "text"),
                 ("n_tables", "tables", "sql"), ("n_joins", "joins", "sql"), ("has_case", "CASE", "sql"),
                 ("n_agg", "aggregates", "sql"), ("n_select", "SELECTs", "sql"), ("has_group", "GROUP BY", "sql"),
                 ("nesting", "nesting depth", "sql")]
        rho = [stats.spearmanr(lab, ff[c])[0] for c, _, _ in feats]
        fig, ax = plt.subplots(figsize=(7, 4))
        y = np.arange(len(feats))[::-1]
        ax.barh(y, rho, color=["white" if k == "text" else "0.45" for _, _, k in feats], edgecolor="black",
                hatch=None)
        for yy, (c, nm, k), r in zip(y, feats, rho):
            ax.text(r + 0.01, yy, f"{r:.2f}", va="center", fontsize=8)
        ax.set_yticks(y)
        ax.set_yticklabels([nm for _, nm, _ in feats])
        ax.set_xlabel("Spearman correlation with BIRD label (simple < moderate < challenging)")
        ax.set_title(f"What the difficulty label tracks, full dev (n={len(ff)})")
        from matplotlib.patches import Patch
        ax.legend(handles=[Patch(facecolor="0.45", edgecolor="black", label="gold SQL structure"),
                           Patch(facecolor="white", edgecolor="black", label="question / hint text")],
                  frameon=False, loc="lower right")
        ax.set_xlim(0, max(rho) + 0.1)
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        fig.savefig(FIGS / "fig4_structure_by_label.png", dpi=200)
        plt.close(fig)


# ----------------------------------------------------------------------------- main
def save(df, name, title):
    df.to_csv(OUT / name, index=name.startswith("table6c"))
    print(f"\n== {title} ==  [{OUT / name}]\n", df.round(4).to_string(index=False))


def main(models_arg=None, annotate_model=None):
    OUT.mkdir(exist_ok=True)
    FIGS.mkdir(exist_ok=True)
    res, abl, models, common, excl = prepare(models_arg)
    feats = pd.read_csv("features.csv")
    fcols = [c for c in feats.columns if c not in ("db_id", "difficulty")]
    df = res.merge(feats[fcols], on="question_id", how="left")
    dc = dev_counts()
    print("full dev difficulty mix:", dict(dc))
    pd.Series(dict(models=",".join(models), n_common=len(common), n_gold_excluded=len(excl),
                   gold_excluded_ids=" ".join(map(str, excl)),
                   parse_failures_in_subset=int((feats.parse_ok == 0).sum()))).to_csv(OUT / "run_summary.csv")

    tab = acc_table(res, models)
    save(tab, "table1_accuracy_by_difficulty.csv", "Table 1: accuracy by difficulty (Wilson 95% CI)")
    wt = weighted_overall(res, models, dc)
    save(wt, "table1b_weighted_overall.csv", "Table 1b: overall accuracy re-weighted to the full dev mix")
    save(gaps(res, models), "table1c_difficulty_gaps.csv", "Table 1c: accuracy drop between levels (pp, bootstrap CI)")
    pw = pairwise(res, models)
    save(pw, "table2_pairwise_mcnemar.csv", "Table 2: paired exact McNemar, overall and per level (Holm)")
    save(gain_by_difficulty(res, models), "table2c_gain_by_difficulty.csv",
         "Table 2c: gain from model a to b per level, and difference of gains (paired bootstrap)")
    corr = df[df.model == models[0]][FEATS].corr()
    corr.to_csv(OUT / "feature_correlations.csv")
    r3, r3b, r3c = regress(df, models)
    save(r3, "table3_logit_features.csv", "Table 3: odds of being correct per +1 SD (features only, db-clustered)")
    save(r3b, "table3b_logit_features_plus_label.csv", "Table 3b: features + label dummies (db-clustered)")
    save(r3c, "table3c_block_tests.csv", "Table 3c: do features add beyond the label, and the label beyond features?")
    save(regress_single(df, models), "table3d_single_feature_plus_label.csv",
         "Table 3d (exploratory): one feature at a time + label dummies (db-clustered)")
    save(auc_compare(df, models), "table4_label_vs_features_auc.csv",
         "Table 4: predicting correctness, database-grouped CV AUC")

    df["category"] = df.apply(categorize, axis=1)
    fails = df[df.category != "correct"]
    err = pd.crosstab([fails.model, fails.difficulty], fails.category).reset_index()
    save(err, "table5_error_categories.csv", "Table 5: automatic failure categories (counts)")

    ff = pd.read_csv("features_full.csv") if Path("features_full.csv").exists() else None
    if ff is not None:
        t6, t6b, t6c, t6d = label_vs_structure(ff)
        save(t6, "table6_label_vs_structure_fulldev.csv", "Table 6: gold-SQL structure by label, full dev")
        save(t6b, "table6b_label_predictability.csv", "Table 6b: can structure predict the label? (grouped CV)")
        t6c.to_csv(OUT / "table6c_joins_by_label.csv")
        print("\n== Table 6c: share of questions by number of joins, per label ==\n", t6c.round(3).to_string())
        save(t6d, "table6d_label_confusion.csv", "Table 6d: confusion matrix, label predicted from structure")

    per_db = res.groupby(["model", "db_id"]).correct.agg(["sum", "count", "mean"]).reset_index()
    save(per_db, "table7_per_database.csv", "Table 7: accuracy per database (appendix)")
    if not abl.empty:
        ab = ablation(res, abl)
        if len(ab):
            save(ab, "table8_evidence_ablation.csv", "Table 8: evidence hint ablation (RQ4)")
    t9, t9b = clean_rescoring(res, models, common)
    if t9 is not None:
        save(t9, "table9_clean_gold_rescoring.csv", "Table 9: same predictions scored on the cleaned 2025 gold")
        save(t9b, "table9b_clean_changes.csv", "Table 9b: what changed in the cleaned gold (subset)")

    best = annotate_model or wt.sort_values("weighted_acc", ascending=False).iloc[0].model
    sheet_path = OUT / "annotation_sheet.csv"
    if sheet_path.exists():
        old = pd.read_csv(sheet_path, dtype=str).fillna("")
        if (old.get("annotator_A_category", pd.Series(dtype=str)) != "").any() or \
                (old.get("annotator_B_category", pd.Series(dtype=str)) != "").any():
            sheet_path = OUT / "annotation_sheet_NEW.csv"
            print("annotation_sheet.csv already has labels: not overwritten; new sheet ->", sheet_path)
    info = {r["question_id"]: r for r in load_json("subset.json")}
    f = fails[fails.model == best]
    parts = [f[f.difficulty == d].sample(min(20, int((f.difficulty == d).sum())), random_state=13) for d in ORDER]
    sheet = pd.concat(parts)
    sheet = pd.DataFrame({
        "question_id": sheet.question_id.values, "difficulty": sheet.difficulty.values,
        "db_id": sheet.db_id.values,
        "question": [info[q]["question"] for q in sheet.question_id],
        "evidence": [info[q].get("evidence", "") for q in sheet.question_id],
        "gold_sql": [info[q]["SQL"] for q in sheet.question_id],
        "pred_sql": sheet.pred_sql.values,
        "annotator_A_category": "", "annotator_B_category": "", "gold_suspect_A": "", "gold_suspect_B": "",
        "notes": ""})
    sheet.to_csv(sheet_path, index=False)
    # the automatic category is kept OUT of the sheet so annotators label blind; it is stored separately
    pd.DataFrame({"question_id": pd.concat(parts).question_id.values,
                  "auto_category": pd.concat(parts).category.values}).to_csv(OUT / "annotation_key.csv", index=False)
    print(f"\nwrote {sheet_path} ({len(sheet)} failures of the strongest model: {best})")
    av = audit_vs_official()
    if av is not None:
        save(av[0], "table10_auditB_vs_official.csv", "Table 10: annotator B gold-suspect flags vs BIRD 2025 changes")
        save(av[1], "table10b_auditB_categories.csv", "Table 10b: annotator B categories (60 failures)")
    figures(tab, df, models, fails, best, ff)
    print("figures saved in figs/")


def audit_vs_official():
    """Annotator B's gold-suspect flags (all 60) against whether BIRD's 2025 release changed the item."""
    b, sh = OUT / "annotation_B.csv", OUT / "annotation_sheet.csv"
    cl = load_res("results/clean/res_*.csv")
    if not (b.exists() and sh.exists()) or cl.empty:
        return None
    bb = pd.read_csv(b).merge(pd.read_csv(sh)[["question_id", "difficulty"]], on="question_id")
    cc = cl.drop_duplicates("question_id")[["question_id", "sql_changed", "question_changed", "evidence_changed"]]
    m = bb.merge(cc, on="question_id", how="left")
    m["official_change"] = ((m.sql_changed == 1) | (m.question_changed == 1) | (m.evidence_changed == 1)).astype(int)
    rows = []
    for lvl in ORDER + ["all"]:
        x = m if lvl == "all" else m[m.difficulty == lvl]
        y = x.gold_suspect_B.astype(str).str.lower() == "y"
        rows.append(dict(level=lvl, n=len(x), B_suspect=int(y.sum()),
                         B_suspect_and_changed=int((y & (x.official_change == 1)).sum()),
                         B_not_suspect_and_changed=int((~y & (x.official_change == 1)).sum()),
                         agreement=float((y == (x.official_change == 1)).mean()),
                         kappa_vs_official=cohen_kappa_score(y, x.official_change == 1)))
    cats = m.annotator_B_category.value_counts().rename_axis("category").reset_index(name="count")
    return pd.DataFrame(rows), cats


CATS = ["wrong table or column", "wrong join", "wrong filter or value", "wrong aggregation or grouping",
        "ignored the hint", "ambiguous question", "suspect gold SQL", "other"]


def kappa():
    d = pd.read_csv(OUT / "annotation_sheet.csv", dtype=str).fillna("")
    b = OUT / "annotation_B.csv"  # annotator B may label in a separate file (question_id, category, gold_suspect)
    if b.exists() and (d.annotator_B_category == "").all():
        bb = pd.read_csv(b, dtype=str).fillna("").set_index("question_id")
        d["annotator_B_category"] = d.question_id.map(bb["annotator_B_category"]).fillna("")
        d["gold_suspect_B"] = d.question_id.map(bb["gold_suspect_B"]).fillna("")
    bad = sorted(set(d.annotator_A_category) | set(d.annotator_B_category) - {""} - set(CATS))
    bad = [x for x in bad if x and x not in CATS]
    if bad:
        print("WARNING: labels not in the category list:", bad)
    d = d[(d.annotator_A_category != "") & (d.annotator_B_category != "")]
    k = cohen_kappa_score(d.annotator_A_category, d.annotator_B_category)
    agree = (d.annotator_A_category == d.annotator_B_category).mean()
    print(f"Cohen's kappa (category) = {k:.3f}   raw agreement = {agree:.1%}   n = {len(d)}")
    pd.crosstab(d.annotator_A_category, d.annotator_B_category).to_csv(OUT / "annotation_confusion.csv")
    rows = [dict(metric="kappa_category", value=k), dict(metric="raw_agreement_category", value=agree),
            dict(metric="n", value=len(d))]
    for c in ["gold_suspect_A", "gold_suspect_B"]:
        if c in d:
            n_y = int((d[c].str.lower() == "y").sum())
            print(f"{c}: {n_y} of {len(d)} marked y")
            rows.append(dict(metric=f"{c}_yes", value=n_y))
    if {"gold_suspect_A", "gold_suspect_B"} <= set(d.columns):
        a, b = d.gold_suspect_A.str.lower(), d.gold_suspect_B.str.lower()
        kg = cohen_kappa_score(a, b)
        both = int(((a == "y") & (b == "y")).sum())
        print(f"Cohen's kappa (gold suspect y/n) = {kg:.3f}; both annotators say suspect: {both} of {len(d)}")
        rows += [dict(metric="kappa_gold_suspect", value=kg), dict(metric="gold_suspect_both_yes", value=both)]
        for lvl in ORDER:
            s = d[d.difficulty == lvl]
            rows.append(dict(metric=f"gold_suspect_both_yes_{lvl}",
                             value=f"{int(((s.gold_suspect_A.str.lower() == 'y') & (s.gold_suspect_B.str.lower() == 'y')).sum())}/{len(s)}"))
        cl = Path("results/clean")
        if cl.exists():
            best = load_res("results/clean/res_*.csv")
            best = best[best.question_id.isin(d.question_id.astype(int))].drop_duplicates("question_id")
            m = d.assign(question_id=d.question_id.astype(int)).merge(
                best[["question_id", "sql_changed"]], on="question_id", how="left")
            m["both"] = (m.gold_suspect_A.str.lower() == "y") & (m.gold_suspect_B.str.lower() == "y")
            ct = pd.crosstab(m.both, m.sql_changed)
            ct.to_csv(OUT / "annotation_vs_official_cleaning.csv")
            print("human 'suspect gold' (both) vs official 2025 SQL change:\n", ct)
    final = d.annotator_A_category.where(d.annotator_A_category == d.annotator_B_category, "disagree")
    cnt = pd.crosstab(d.difficulty, final).reindex(ORDER)
    cnt.to_csv(OUT / "annotation_category_counts.csv")
    print(cnt)
    pd.DataFrame(rows).to_csv(OUT / "annotation_kappa.csv", index=False)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "kappa":
        kappa()
    else:
        ap = argparse.ArgumentParser()
        ap.add_argument("--models", default=None, help="comma-separated main model tags, in display order")
        ap.add_argument("--annotate-model", default=None,
                        help="model whose failures are sampled for annotation (default: strongest)")
        a = ap.parse_args()
        main(a.models, a.annotate_model)
