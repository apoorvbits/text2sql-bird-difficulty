"""Turn the analysis outputs into (1) NUMBERS.md, the ledger of every number used in a deliverable,
(2) paper/sections/numbers.tex, LaTeX macros the paper uses instead of typed numbers, and
(3) paper/sections/tab_*.tex, LaTeX tables generated from the CSVs.

Usage: python analysis.py && python make_numbers.py
Every macro is listed in NUMBERS.md with the file it came from, so a reader can trace any number."""
import os
import re
from pathlib import Path

import pandas as pd

OUT = Path(os.environ.get("T2S_OUT", "out"))
SEC = Path(os.environ.get("T2S_SEC", "paper/sections"))
ORDER = ["simple", "moderate", "challenging"]
NICE = {"qwen3b": "Qwen2.5-Coder-3B", "qwen7b": "Qwen2.5-Coder-7B", "qwen14b": "Qwen2.5-Coder-14B",
        "llama8b": "Llama-3.1-8B"}
CMD = "python analysis.py"
ledger, macros = [], []


def mname(*parts):
    """LaTeX macro names may only contain letters."""
    words = {"0": "Zero", "1": "One", "2": "Two", "3": "Three", "4": "Four", "5": "Five", "6": "Six",
             "7": "Seven", "8": "Eight", "9": "Nine"}
    s = "".join(p[:1].upper() + p[1:] for p in parts)
    s = "".join(words.get(c, c) for c in s)
    return re.sub(r"[^A-Za-z]", "", s)


def add(parts, value, src, desc):
    name = mname(*parts)
    macros.append(f"\\newcommand{{\\{name}}}{{{value}}}")
    ledger.append(f"| `\\{name}` | {value} | {desc} | {src} | `{CMD}` |")


def pct(x, d=1):
    return f"{100 * x:.{d}f}"


def pv(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def main(models):
    t1 = pd.read_csv(OUT / "table1_accuracy_by_difficulty.csv")
    for _, r in t1.iterrows():
        k = ["acc", r.model, r.difficulty]
        add(k, pct(r.acc), "out/table1_accuracy_by_difficulty.csv",
            f"{r.model} {r.difficulty}: {r.k}/{r.n}")
        add(k + ["lo"], pct(r.lo), "out/table1_accuracy_by_difficulty.csv", "Wilson 95% lower")
        add(k + ["hi"], pct(r.hi), "out/table1_accuracy_by_difficulty.csv", "Wilson 95% upper")
        add(["k", r.model, r.difficulty], f"{r.k}/{r.n}", "out/table1_accuracy_by_difficulty.csv", "correct/total")
    t1b = pd.read_csv(OUT / "table1b_weighted_overall.csv")
    for _, r in t1b.iterrows():
        add(["wacc", r.model], pct(r.weighted_acc), "out/table1b_weighted_overall.csv", "re-weighted overall")
        add(["wacc", r.model, "lo"], pct(r.lo), "out/table1b_weighted_overall.csv", "bootstrap 2.5%")
        add(["wacc", r.model, "hi"], pct(r.hi), "out/table1b_weighted_overall.csv", "bootstrap 97.5%")
    t1c = pd.read_csv(OUT / "table1c_difficulty_gaps.csv")
    for _, r in t1c.iterrows():
        a, b = [x.strip() for x in r.gap.split("-")]
        add(["gap", r.model, a, b], f"{r.pp:.1f}", "out/table1c_difficulty_gaps.csv", f"pp drop {r.gap}")
        add(["gap", r.model, a, b, "lo"], f"{r.lo:.1f}", "out/table1c_difficulty_gaps.csv", "bootstrap lo")
        add(["gap", r.model, a, b, "hi"], f"{r.hi:.1f}", "out/table1c_difficulty_gaps.csv", "bootstrap hi")
    t2 = pd.read_csv(OUT / "table2_pairwise_mcnemar.csv")
    for _, r in t2.iterrows():
        k = ["mcn", r.model_a, r.model_b, r.scope]
        add(k + ["pholm"], pv(r.p_holm), "out/table2_pairwise_mcnemar.csv", "Holm-corrected exact McNemar p")
        add(k + ["onlya"], str(int(r.only_a)), "out/table2_pairwise_mcnemar.csv", "only model a correct")
        add(k + ["onlyb"], str(int(r.only_b)), "out/table2_pairwise_mcnemar.csv", "only model b correct")
    t2c = pd.read_csv(OUT / "table2c_gain_by_difficulty.csv")
    for _, r in t2c.iterrows():
        tag = r.contrast.replace("gain on ", "gain ").replace(" minus gain ", " vs ")
        k = ["gn", r.model_a, r.model_b] + tag.split()
        add(k, f"{r.pp:.1f}", "out/table2c_gain_by_difficulty.csv", f"{r.model_a}->{r.model_b} {r.contrast}")
        add(k + ["lo"], f"{r.lo:.1f}", "out/table2c_gain_by_difficulty.csv", "paired bootstrap lo")
        add(k + ["hi"], f"{r.hi:.1f}", "out/table2c_gain_by_difficulty.csv", "paired bootstrap hi")
    for f, col in [("table3c_block_tests.csv", "p_cluster_wald")]:
        if (OUT / f).exists():
            t = pd.read_csv(OUT / f)
            for _, r in t.iterrows():
                key = "featGivenLabel" if r.test.startswith("structural features | label") and "naive" not in r.test \
                    else "labelGivenFeat" if r.test.startswith("label |") else "featGivenLabelLR"
                add(["wald", r.model, key], pv(r[col]), f"out/{f}", r.test)
    for f, tag in [("table3d_single_feature_plus_label.csv", "orOne"), ("table3b_logit_features_plus_label.csv", "orMulti")]:
        if (OUT / f).exists():
            t = pd.read_csv(OUT / f)
            for _, r in t.iterrows():
                k = [tag, r.model, r.feature]
                add(k, f"{r.odds_ratio:.2f}", f"out/{f}", f"odds ratio per SD, {r.feature}")
                add(k + ["lo"], f"{r.lo:.2f}", f"out/{f}", "95% lo")
                add(k + ["hi"], f"{r.hi:.2f}", f"out/{f}", "95% hi")
                add(k + ["p"], pv(r.p), f"out/{f}", "p (db-clustered)")
    if (OUT / "table4_label_vs_features_auc.csv").exists():
        t4 = pd.read_csv(OUT / "table4_label_vs_features_auc.csv")
        for _, r in t4.iterrows():
            add(["auc", r.model, r.predictors.replace("+", "plus")], f"{r.cv_auc:.3f}",
                "out/table4_label_vs_features_auc.csv", f"grouped CV AUC, {r.predictors}")
    if (OUT / "table6b_label_predictability.csv").exists():
        t6b = pd.read_csv(OUT / "table6b_label_predictability.csv")
        for i, r in t6b.iterrows():
            v = f"{r.value:.3f}" if r.value < 2 else str(int(r.value))
            add(["lp", str(i)], v, "out/table6b_label_predictability.csv", r.metric)
    if (OUT / "table6_label_vs_structure_fulldev.csv").exists():
        t6 = pd.read_csv(OUT / "table6_label_vs_structure_fulldev.csv")
        for _, r in t6.iterrows():
            add(["rho", r.feature], f"{r.spearman_rho:.2f}", "out/table6_label_vs_structure_fulldev.csv",
                f"Spearman rho label vs {r.feature} (full dev)")
            for d in ORDER:
                add(["mean", r.feature, d], f"{r[f'mean_{d}']:.2f}", "out/table6_label_vs_structure_fulldev.csv",
                    f"mean {r.feature} for {d} (full dev)")
    if (OUT / "table6c_joins_by_label.csv").exists():
        t6c = pd.read_csv(OUT / "table6c_joins_by_label.csv", index_col=0)
        for d in ORDER:
            for c in [c for c in t6c.columns if c != "n"]:
                add(["jshare", d, c.replace("+", "plus")], pct(t6c.loc[d, c]), "out/table6c_joins_by_label.csv",
                    f"% of {d} questions with {c} joins (full dev)")
    if (OUT / "table5_error_categories.csv").exists():
        t5 = pd.read_csv(OUT / "table5_error_categories.csv")
        cats = [c for c in t5.columns if c not in ("model", "difficulty")]
        for _, r in t5.iterrows():
            tot = sum(r[c] for c in cats)
            add(["fails", r.model, r.difficulty], str(int(tot)), "out/table5_error_categories.csv", "failures")
            ew = r.get("executed, wrong result", 0)
            add(["ewshare", r.model, r.difficulty], pct(ew / tot if tot else 0), "out/table5_error_categories.csv",
                "% of failures that executed but returned wrong rows")
    if (OUT / "table8_evidence_ablation.csv").exists():
        t8 = pd.read_csv(OUT / "table8_evidence_ablation.csv")
        for _, r in t8.iterrows():
            key = r.contrast.split(":")[0] if ":" in r.contrast else r.contrast.replace("hint gain on ", "").replace(
                " minus hint gain on ", " vs ")
            add(["hint", r.model] + key.split(), f"{r.pp:.1f}", "out/table8_evidence_ablation.csv", r.contrast)
            add(["hint", r.model] + key.split() + ["lo"], f"{r.lo:.1f}", "out/table8_evidence_ablation.csv", "lo")
            add(["hint", r.model] + key.split() + ["hi"], f"{r.hi:.1f}", "out/table8_evidence_ablation.csv", "hi")
            if ":" in r.contrast:
                add(["hint", r.model] + key.split() + ["with"], pct(r.acc_with), "out/table8_evidence_ablation.csv",
                    "accuracy with hint")
                add(["hint", r.model] + key.split() + ["without"], pct(r.acc_without),
                    "out/table8_evidence_ablation.csv", "accuracy without hint")
                add(["hint", r.model] + key.split() + ["p"], pv(r.p_mcnemar), "out/table8_evidence_ablation.csv",
                    "exact McNemar p (uncorrected)")
    if (OUT / "table9_clean_gold_rescoring.csv").exists():
        t9 = pd.read_csv(OUT / "table9_clean_gold_rescoring.csv")
        for _, r in t9.iterrows():
            k = ["cl", r.model, r.difficulty]
            add(k + ["orig"], pct(r.acc_original_gold), "out/table9_clean_gold_rescoring.csv", "acc original gold")
            add(k + ["clean"], pct(r.acc_cleaned_gold), "out/table9_clean_gold_rescoring.csv", "acc cleaned gold")
            add(k + ["ftp"], str(int(r.fail_to_pass)), "out/table9_clean_gold_rescoring.csv", "fail->pass")
            add(k + ["ptf"], str(int(r.pass_to_fail)), "out/table9_clean_gold_rescoring.csv", "pass->fail")
            add(k + ["n"], str(int(r.n_same_prompt)), "out/table9_clean_gold_rescoring.csv", "n same prompt")
            add(k + ["nchg"], str(int(r.n_sql_changed)), "out/table9_clean_gold_rescoring.csv", "gold SQL changed")
            add(k + ["flipshare"], pct(r.share_of_original_failures_flipped), "out/table9_clean_gold_rescoring.csv",
                "% of original failures that pass on cleaned gold")
    if (OUT / "table9b_clean_changes.csv").exists():
        t9b = pd.read_csv(OUT / "table9b_clean_changes.csv").iloc[0]
        add(["clLabelChanged"], str(int(t9b.n_label_changed)), "out/table9b_clean_changes.csv",
            "subset questions whose difficulty label differs in the cleaned release")
        add(["clTextChanged"], str(int(t9b.n_text_changed)), "out/table9b_clean_changes.csv",
            "subset questions whose question or evidence text differs")
    if (OUT / "table10_auditB_vs_official.csv").exists():
        t10 = pd.read_csv(OUT / "table10_auditB_vs_official.csv")
        for _, r in t10.iterrows():
            for col in ["n", "B_suspect", "B_suspect_and_changed", "B_not_suspect_and_changed"]:
                add(["audB", r.level, col.replace("_", " ")], str(int(r[col])), "out/table10_auditB_vs_official.csv", col)
            add(["audB", r.level, "kappa"], f"{r.kappa_vs_official:.2f}", "out/table10_auditB_vs_official.csv",
                "kappa B suspect vs official change")
        t10b = pd.read_csv(OUT / "table10b_auditB_categories.csv")
        for _, r in t10b.iterrows():
            add(["audBcat", r.category], str(int(r["count"])), "out/table10b_auditB_categories.csv", "B category count")
    if (OUT / "annotation_vs_official_cleaning.csv").exists():
        av = pd.read_csv(OUT / "annotation_vs_official_cleaning.csv", index_col=0)
        av.index = av.index.astype(str); av.columns = [str(c) for c in av.columns]
        both = av.loc["True"] if "True" in av.index else None
        if both is not None:
            add(["annBothChanged"], str(int(both.get("1", 0))), "out/annotation_vs_official_cleaning.csv",
                "items both annotators flag as suspect that BIRD 2025 changed (SQL)")
    if (OUT / "annotation_kappa.csv").exists():
        tk = pd.read_csv(OUT / "annotation_kappa.csv")
        def fmt(v):
            try:
                f = float(v)
                return str(int(f)) if f.is_integer() and "kappa" not in "" else f"{f:.2f}"
            except (TypeError, ValueError):
                return str(v)
        for _, r in tk.iterrows():
            v = fmt(r.value)
            if r.metric.startswith("raw_agreement"):
                v = f"{100 * float(r.value):.1f}"
            add(["ann", r.metric], v, "out/annotation_kappa.csv", r.metric)

    setup_facts(models)
    SEC.mkdir(parents=True, exist_ok=True)
    tables(models)
    (SEC / "numbers.tex").write_text("% generated by make_numbers.py from out/*.csv -- do not edit by hand\n"
                                     + "\n".join(macros) + "\n")
    Path(os.environ.get("T2S_LEDGER", "NUMBERS.md")).write_text(
        "# NUMBERS ledger\n\nEvery number in the paper is a LaTeX macro generated from a result file. "
        "Regenerate with `python analysis.py && python make_numbers.py`.\n\n"
        "| macro | value | what | file | command |\n|---|---|---|---|---|\n" + "\n".join(ledger) + "\n")
    print(f"{len(macros)} numbers written to NUMBERS.md and {SEC / 'numbers.tex'}")


def setup_facts(models):
    """Counts and settings quoted in the text, each recomputed from its source file."""
    import collections
    import glob
    import json
    bird = Path(os.environ.get("T2S_BIRD_DIR", "data/bird_dev"))
    dev = json.load(open(bird / "dev.json"))
    cnt = collections.Counter(r["difficulty"] for r in dev)
    add(["devN"], str(len(dev)), f"{bird}/dev.json", "dev questions")
    for d in ORDER:
        add(["devN", d], str(cnt[d]), f"{bird}/dev.json", f"dev {d}")
    add(["devDbs"], str(len({r['db_id'] for r in dev})), f"{bird}/dev.json", "databases")
    sub = json.load(open("subset.json"))
    add(["subsetN"], str(len(sub)), "subset.json", "subset size before exclusions")
    gs = json.load(open("results/gold_status_orig.json"))
    add(["excludedIds"], ", ".join(map(str, gs["failed_ids"])), "results/gold_status_orig.json", "gold timeouts")
    ff = pd.read_csv("features_full.csv")
    add(["parseFail"], str(int((ff.parse_ok == 0).sum())), "features_full.csv", "sqlglot parse failures (full dev)")
    pt, lengthcut = 0, {}
    for p in glob.glob("results/res_*.csv"):
        r = pd.read_csv(p)
        pt = max(pt, int(r.prompt_tokens.max()))
        lengthcut[Path(p).stem[4:]] = int((r.done_reason == "length").sum())
    add(["maxPromptTokens"], f"{pt:,}".replace(",", "{,}"), "results/res_*.csv", "largest prompt (tokens)")
    for m, k in lengthcut.items():
        add(["lengthCut", m], str(k), f"results/res_{m}.csv", "outputs that hit the 1024-token limit")
    first = json.loads(open("results/preds_qwen7b.jsonl").readline())
    add(["firstCallSeconds"], f"{first['seconds']:.0f}", "results/preds_qwen7b.jsonl (first row)", "pilot warm-up")
    meta = json.load(open("results/meta_qwen7b.json"))
    add(["ollamaVersion"], str(meta.get("ollama_version")), "results/meta_qwen7b.json", "Ollama version")


def tables(models):
    """LaTeX tables; macros added here are also written to numbers.tex because main() writes it afterwards."""
    t1 = pd.read_csv(OUT / "table1_accuracy_by_difficulty.csv")
    wt = pd.read_csv(OUT / "table1b_weighted_overall.csv").set_index("model")
    lines = [r"\begin{table*}[t]\centering\small", r"\setlength{\tabcolsep}{6pt}",
             r"\begin{tabular}{lcccc}", r"\toprule",
             r"Model & Simple & Moderate & Challenging & Overall$^\dagger$\\",
             " & " + " & ".join(f"(n={int(t1[(t1.model == models[0]) & (t1.difficulty == d)].n.iloc[0])})"
                                 for d in ORDER) + r" & \\", r"\midrule"]
    for m in models:
        cells = []
        for d in ORDER:
            r = t1[(t1.model == m) & (t1.difficulty == d)].iloc[0]
            cells.append(f"{pct(r.acc)} {{\\scriptsize[{pct(r.lo, 0)}--{pct(r.hi, 0)}]}}")
        w = wt.loc[m]
        cells.append(f"{pct(w.weighted_acc)} {{\\scriptsize[{pct(w.lo, 0)}--{pct(w.hi, 0)}]}}")
        lines.append(NICE.get(m, m) + " & " + " & ".join(cells) + r"\\")
    lines += [r"\bottomrule", r"\end{tabular}",
              r"\caption{Execution accuracy (\%) by BIRD difficulty label with 95\% Wilson intervals, on the same "
              r"questions for every model. $^\dagger$Overall is re-weighted to the full dev mix "
              r"(925/464/145) with a stratified-bootstrap 95\% interval.}",
              r"\label{tab:acc}", r"\end{table*}"]
    (SEC / "tab_acc.tex").write_text("\n".join(lines) + "\n")

    t2 = pd.read_csv(OUT / "table2_pairwise_mcnemar.csv")
    lines = [r"\begin{table}[t]\centering\small", r"\setlength{\tabcolsep}{3pt}",
             r"\resizebox{\columnwidth}{!}{%", r"\begin{tabular}{llrrrr}", r"\toprule",
             r"A vs B & Scope & A only & B only & $\Delta$ (pp) & $p_{\mathrm{Holm}}$\\", r"\midrule"]
    t2 = t2[t2.model_a.isin(models) & t2.model_b.isin(models)]
    for _, r in t2.iterrows():
        short = lambda m: NICE.get(m, m).replace('Qwen2.5-Coder-', 'QC-').replace('Llama-3.1-', 'L-')
        lines.append(f"{short(r.model_a)} vs {short(r.model_b)} & {r.scope} & "
                     f"{int(r.only_a)} & {int(r.only_b)} & {100 * (r.acc_a - r.acc_b):+.1f} & {pv(r.p_holm)}\\\\")
    lines += [r"\bottomrule", r"\end{tabular}}",
              r"\caption{Paired exact McNemar tests on identical questions. ``A only'' counts questions only model A "
              r"answered correctly. Holm correction is applied separately to the overall family and to the "
              r"per-level family. QC = Qwen2.5-Coder, L = Llama-3.1.}", r"\label{tab:mcnemar}", r"\end{table}"]
    (SEC / "tab_mcnemar.tex").write_text("\n".join(lines) + "\n")
    ov = t2[t2.scope == "all"]
    short = lambda m: NICE.get(m, m).replace('Qwen2.5-Coder-', 'QC-').replace('Llama-3.1-', 'L-')
    lines = [r"\begin{table}[!tb]\centering\small", r"\setlength{\tabcolsep}{4pt}",
             r"\begin{tabular}{lrrrr}", r"\toprule",
             r"A vs B & A only & B only & $\Delta$ (pp) & $p_{\mathrm{Holm}}$\\", r"\midrule"]
    for _, r in ov.iterrows():
        lines.append(f"{short(r.model_a)} vs {short(r.model_b)} & {int(r.only_a)} & {int(r.only_b)} & "
                     f"{100 * (r.acc_a - r.acc_b):+.1f} & {pv(r.p_holm)}\\\\")
    lines += [r"\bottomrule", r"\end{tabular}",
              r"\caption{Paired exact McNemar tests over all 543 questions. ``A only'' counts questions only model A "
              r"got right. QC = Qwen2.5-Coder, L = Llama-3.1. Per-level tests are in the appendix.}",
              r"\label{tab:mcn_overall}", r"\end{table}"]
    (SEC / "tab_mcnemar_overall.tex").write_text("\n".join(lines) + "\n")

    runs = []
    import json
    abl = [p.stem[5:] for p in Path("results").glob("meta_*_noev.json")] if os.environ.get("T2S_ABL", "1") == "1" else []
    for m in models + abl:
        p = Path(f"results/meta_{m}.json")
        if p.exists():
            j = json.loads(p.read_text())
            runs.append(f"\\texttt{{{m.replace('_', chr(92) + '_')}}} & \\texttt{{{j['model'].replace('_', chr(92) + '_')}}} & "
                        f"\\texttt{{{(j.get('digest') or '')[:12]}}} & {j.get('started', '')}\\\\")
    # Table: single-feature odds ratios (3d) next to the planned multivariable model (3b)
    t3d = pd.read_csv(OUT / "table3d_single_feature_plus_label.csv")
    t3b = pd.read_csv(OUT / "table3b_logit_features_plus_label.csv")
    feats = ["n_joins", "nesting", "n_agg", "has_group", "n_comparisons", "sql_len_tok"]
    fn = {"n_joins": "joins", "nesting": "nesting depth", "n_agg": "aggregates", "has_group": "GROUP BY",
          "n_comparisons": "comparisons", "sql_len_tok": "query length"}
    star = lambda p: "$^{*}$" if p < 0.05 else ""
    lines = [r"\begin{table*}[t]\centering\small", r"\setlength{\tabcolsep}{4pt}",
             r"\begin{tabular}{l" + "cc" * len(models) + "}", r"\toprule",
             " & " + " & ".join(f"\\multicolumn{{2}}{{c}}{{{NICE.get(m, m)}}}" for m in models) + r"\\",
             " & " + " & ".join(["one at a time", "all together"] * len(models)) + r"\\", r"\midrule"]
    for f in feats:
        cells = []
        for m in models:
            a = t3d[(t3d.model == m) & (t3d.feature == f)].iloc[0]
            b = t3b[(t3b.model == m) & (t3b.feature == f)]
            cells.append(f"{a.odds_ratio:.2f}{star(a.p)}")
            cells.append(f"{b.iloc[0].odds_ratio:.2f}{star(b.iloc[0].p)}" if len(b) else "--")
        lines.append(fn[f] + " & " + " & ".join(cells) + r"\\")
    lines += [r"\bottomrule", r"\end{tabular}",
              r"\caption{Odds ratio of a correct answer per +1 standard deviation of each gold-SQL feature, from "
              r"logistic regressions with BIRD label dummies and standard errors clustered by database (11 clusters). "
              r"``One at a time'': each feature alone with the label (exploratory); ``all together'': the planned "
              r"model with all six features and the label. $^{*}$\,$p<0.05$. Below 1 = associated with failure.}",
              r"\label{tab:or}", r"\end{table*}"]
    (SEC / "tab_or.tex").write_text("\n".join(lines) + "\n")
    sm = lambda m: NICE.get(m, m).replace("Qwen2.5-Coder-", "QC-").replace("Llama-3.1-", "L-")
    lines = [r"\begin{table}[!tb]\centering\small", r"\setlength{\tabcolsep}{4pt}",
             r"\begin{tabular}{l" + "r" * len(models) + "}", r"\toprule",
             "Gold-SQL feature & " + " & ".join(sm(m) for m in models) + r"\\", r"\midrule"]
    for f in feats:
        cells = []
        for m in models:
            a = t3d[(t3d.model == m) & (t3d.feature == f)].iloc[0]
            cells.append(f"{a.odds_ratio:.2f}{star(a.p)}")
        lines.append(fn[f] + " & " + " & ".join(cells) + r"\\")
    lines += [r"\bottomrule", r"\end{tabular}",
              r"\caption{Odds ratio of a correct answer per +1 SD of each gold-SQL feature. Each feature is entered on its own "
              r"next to the label dummies (logistic regression, errors clustered by database). Below 1 means the "
              r"feature goes with failure. $^{*}$\,$p<0.05$. The model with all six features is in the appendix.}",
              r"\label{tab:or1}", r"\end{table}"]
    (SEC / "tab_or1.tex").write_text("\n".join(lines) + "\n")

    if (OUT / "table9_clean_gold_rescoring.csv").exists():
        t9 = pd.read_csv(OUT / "table9_clean_gold_rescoring.csv")
        lines = [r"\begin{table}[t]\centering\small", r"\setlength{\tabcolsep}{3pt}",
                 r"\resizebox{\columnwidth}{!}{%", r"\begin{tabular}{llrrrrr}", r"\toprule",
                 r"Model & Level & n & Original & Cleaned & F$\to$P & P$\to$F\\", r"\midrule"]
        for m in models:
            for _, r in t9[t9.model == m].iterrows():
                lines.append(f"{NICE.get(m, m) if r.difficulty == 'simple' else ''} & {r.difficulty} & "
                             f"{int(r.n_same_prompt)} & {pct(r.acc_original_gold)} & {pct(r.acc_cleaned_gold)} & "
                             f"{int(r.fail_to_pass)} & {int(r.pass_to_fail)}\\\\")
            lines.append(r"\midrule" if m != models[-1] else "")
        lines += [r"\bottomrule", r"\end{tabular}}",
                  r"\caption{The same predictions scored against the original and the cleaned (2025) BIRD gold SQL, on "
                  r"questions whose question and hint text are unchanged. F$\to$P: failures that become correct; "
                  r"P$\to$F: the reverse.}", r"\label{tab:clean}", r"\end{table}"]
        (SEC / "tab_clean.tex").write_text("\n".join(l for l in lines if l is not None) + "\n")

    if (OUT / "table6d_label_confusion.csv").exists():
        t6d = pd.read_csv(OUT / "table6d_label_confusion.csv")
        lines = [r"\begin{table}[h]\centering\small", r"\resizebox{\columnwidth}{!}{\begin{tabular}{lrrr}", r"\toprule",
                 r"True label & pred.\ simple & pred.\ moderate & pred.\ challenging\\", r"\midrule"]
        for _, r in t6d.iterrows():
            lines.append(f"{r.true_label} & {r.pred_simple} & {r.pred_moderate} & {r.pred_challenging}\\\\")
        lines += [r"\bottomrule", r"\end{tabular}}",
                  r"\caption{Recovering BIRD's label from the six structural features of the gold SQL "
                  r"(multinomial logistic regression, database-grouped 5-fold CV, all 1534 dev questions).}",
                  r"\label{tab:confusion}", r"\end{table}"]
        (SEC / "tab_confusion.tex").write_text("\n".join(lines) + "\n")

    t7 = pd.read_csv(OUT / "table7_per_database.csv")
    short = {"qwen3b": "QC-3B", "qwen7b": "QC-7B", "qwen14b": "QC-14B", "llama8b": "L-8B"}
    w = t7.pivot(index="db_id", columns="model", values="mean")
    nn = t7[t7.model == models[0]].set_index("db_id")["count"]
    lines = [r"\begin{table}[h]\centering\small", r"\setlength{\tabcolsep}{3pt}",
             r"\resizebox{\columnwidth}{!}{\begin{tabular}{lr" + "r" * len(models) + "}", r"\toprule",
             "Database & n & " + " & ".join(short.get(m, m) for m in models) + r"\\", r"\midrule"]
    for db in w.index:
        lines.append(db.replace("_", r"\_") + f" & {int(nn[db])} & " +
                     " & ".join(f"{100 * w.loc[db, m]:.1f}" for m in models) + r"\\")
    lines += [r"\bottomrule", r"\end{tabular}}",
              r"\caption{Execution accuracy (\%) per database on the evaluation subset (unweighted; the subset "
              r"over-samples challenging questions).}", r"\label{tab:perdb}", r"\end{table}"]
    (SEC / "tab_perdb.tex").write_text("\n".join(lines) + "\n")

    t5 = pd.read_csv(OUT / "table5_error_categories.csv")
    cats = [c for c in t5.columns if c not in ("model", "difficulty")]
    lines = [r"\begin{table}[!tb]\centering\small", r"\setlength{\tabcolsep}{3pt}",
             r"\begin{tabular}{llrrrr}", r"\toprule",
             r"Model & Level & Fails & Ran, wrong & Schema err. & Other\\", r"\midrule"]
    for m in models:
        for d in ORDER:
            r = t5[(t5.model == m) & (t5.difficulty == d)]
            if not len(r):
                continue
            r = r.iloc[0]
            tot = sum(r[c] for c in cats)
            ew = r.get("executed, wrong result", 0)
            sch = r.get("no such column", 0) + r.get("no such table", 0)
            sm = NICE.get(m, m).replace("Qwen2.5-Coder-", "QC-").replace("Llama-3.1-", "L-")
            lines.append(f"{sm if d == 'simple' else ''} & {d} & {int(tot)} & {pct(ew / tot, 0)}\\% & "
                         f"{pct(sch / tot, 0)}\\% & {pct((tot - ew - sch) / tot, 0)}\\%\\\\")
        if m != models[-1]:
            lines.append(r"\midrule")
    lines += [r"\bottomrule", r"\end{tabular}",
              r"\caption{What the failures look like, from the execution status: share of each model's failures at "
              r"each level that ran but returned the wrong rows, that failed on a schema error (a column or table that "
              r"does not exist), or that failed in another way (syntax errors, timeouts, no SQL).}",
              r"\label{tab:errors}", r"\end{table}"]
    (SEC / "tab_errors.tex").write_text("\n".join(lines) + "\n")

    if (OUT / "table8_evidence_ablation.csv").exists():
        t8 = pd.read_csv(OUT / "table8_evidence_ablation.csv")
        t8 = t8[t8.contrast.str.contains(":")]
        lines = [r"\begin{table}[t]\centering\small", r"\setlength{\tabcolsep}{3pt}",
                 r"\resizebox{\columnwidth}{!}{\begin{tabular}{lrrrr}", r"\toprule",
                 r"Level & With hint & Without & Gain (pp) [95\% CI] & $p$\\", r"\midrule"]
        for _, r in t8.iterrows():
            lv = r.contrast.split(":")[0]
            lines.append(f"{lv} (n={int(r.n)}) & {pct(r.acc_with)} & {pct(r.acc_without)} & "
                         f"{r.pp:.1f} [{r.lo:.1f}, {r.hi:.1f}] & {pv(r.p_mcnemar)}\\\\")
        lines += [r"\bottomrule", r"\end{tabular}}",
                  r"\caption{Evidence ablation for Qwen2.5-Coder-7B: accuracy (\%) with and without BIRD's hint on the "
                  r"same questions; paired bootstrap interval for the gain and exact McNemar $p$.}",
                  r"\label{tab:hint}", r"\end{table}"]
        (SEC / "tab_hint.tex").write_text("\n".join(lines) + "\n")

    if (OUT / "annotation_confusion.csv").exists():
        c = pd.read_csv(OUT / "annotation_confusion.csv", index_col=0)
        sh = {"wrong table or column": "table/col", "wrong join": "join", "wrong filter or value": "filter",
              "wrong aggregation or grouping": "agg", "ignored the hint": "hint", "ambiguous question": "ambig.",
              "suspect gold SQL": "gold", "other": "other"}
        lines = [r"\begin{table}[h]\centering\scriptsize\setlength{\tabcolsep}{2pt}",
                 r"\begin{tabular}{l" + "r" * len(c.columns) + "}", r"\toprule",
                 r"A $\downarrow$ / B $\rightarrow$ & " + " & ".join(sh.get(x, x) for x in c.columns) + r"\\",
                 r"\midrule"]
        for i, row in c.iterrows():
            lines.append(sh.get(i, i) + " & " + " & ".join(str(int(v)) for v in row.values) + r"\\")
        lines += [r"\bottomrule", r"\end{tabular}", r"\caption{Annotator agreement on the 30 doubly labelled "
                  r"failures (rows: student, columns: AI assistant).}", r"\label{tab:annconf}", r"\end{table}"]
        (SEC / "tab_annconf.tex").write_text("\n".join(lines) + "\n")

    corr = pd.read_csv(OUT / "feature_correlations.csv", index_col=0)
    for a, b in [("n_joins", "sql_len_tok"), ("n_comparisons", "sql_len_tok"), ("nesting", "sql_len_tok")]:
        add(["corr", a, b], f"{corr.loc[a, b]:.2f}", "out/feature_correlations.csv", f"Pearson r {a} vs {b} (subset)")

    (SEC / "runs_table.tex").write_text(
        "\\begin{center}\\scriptsize\\setlength{\\tabcolsep}{2pt}\\resizebox{\\columnwidth}{!}{\\begin{tabular}{llll}\\toprule\n"
        "Tag & Ollama model & Digest & Started (UTC)\\\\\\midrule\n" + "\n".join(runs) +
        "\n\\bottomrule\\end{tabular}}\\end{center}\n")


if __name__ == "__main__":
    import sys
    main(sys.argv[1].split(",") if len(sys.argv) > 1 else ["qwen3b", "qwen7b", "llama8b"])
