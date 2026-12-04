"""Score predictions with official-style execution accuracy.

python evaluate.py --sanity                  (gold SQL as the prediction: MUST give 100%)
python evaluate.py --tag qwen7b              (scores results/preds_qwen7b.jsonl)
python evaluate.py --tag qwen7b --gold data/bird_dev_clean/dev_20251106.json
      (re-scores the SAME predictions against the cleaned Nov 2025 BIRD gold SQL;
       writes results/clean/res_qwen7b.csv)

Changes from the guide version (marked FIX):
  * gold results are cached on disk, so each gold query runs once, not once per model;
  * --sanity writes results/gold_status_<name>.json listing gold queries that fail, so they can be
    excluded for every model, as the guide requires;
  * --gold re-scores against an alternative gold file and records whether the question text,
    evidence or SQL changed;
  * token counts / done_reason from run_inference.py are carried into the CSV.
"""
import argparse
import csv
import hashlib
import json
import pickle
from collections import defaultdict
from pathlib import Path

from common import extract_sql, load_json, run_query, same_result


def norm(s):
    return " ".join((s or "").split())


def gold_cache_load(name):
    p = Path(f"results/gold_cache_{name}.pkl")
    if p.exists():
        with open(p, "rb") as f:
            return pickle.load(f)
    return {}


def gold_cache_save(name, cache):
    Path("results").mkdir(exist_ok=True)
    with open(f"results/gold_cache_{name}.pkl", "wb") as f:
        pickle.dump(cache, f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag")
    ap.add_argument("--sanity", action="store_true")
    ap.add_argument("--subset", default="subset.json")
    ap.add_argument("--gold", default=None, help="alternative gold JSON (e.g. cleaned 2025 dev)")
    a = ap.parse_args()

    recs = load_json(a.subset)
    gold_name = "orig"
    alt = None
    if a.gold:
        alt = {r["question_id"]: r for r in load_json(a.gold)}
        gold_name = "clean"

    def gold_of(rec):
        if alt is None:
            return rec["SQL"], {}
        g = alt.get(rec["question_id"])
        if g is None:
            return None, {"in_alt": 0}
        return g["SQL"], {"in_alt": 1,
                          "db_same": int(g["db_id"] == rec["db_id"]),
                          "question_changed": int(norm(g["question"]) != norm(rec["question"])),
                          "evidence_changed": int(norm(g.get("evidence")) != norm(rec.get("evidence"))),
                          "sql_changed": int(norm(g["SQL"]) != norm(rec["SQL"])),
                          "difficulty_alt": g.get("difficulty")}

    preds, info = {}, {}
    if a.sanity:
        for r in recs:
            preds[r["question_id"]] = gold_of(r)[0]
    else:
        with open(f"results/preds_{a.tag}.jsonl", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    j = json.loads(line)
                    preds[j["question_id"]] = extract_sql(j["raw"])  # last row for a question wins
                    info[j["question_id"]] = j

    cache = gold_cache_load(gold_name)
    n_new = 0
    rows = []
    for rec in recs:
        qid = rec["question_id"]
        if qid not in preds:
            continue
        gsql, extra = gold_of(rec)
        if gsql is None:
            continue
        key = hashlib.md5((str(qid) + "|" + gsql).encode()).hexdigest()
        if key not in cache:
            cache[key] = run_query(rec["db_id"], gsql)
            n_new += 1
        gstat, grows = cache[key]
        pstat, prows = run_query(rec["db_id"], preds[qid]) if not a.sanity else (gstat, grows)
        ok = gstat == "ok" and pstat == "ok" and same_result(prows, grows)
        j = info.get(qid, {})
        row = {"question_id": qid, "db_id": rec["db_id"], "difficulty": rec["difficulty"],
               "correct": int(ok), "status": pstat[:120], "gold_status": gstat[:60],
               "prompt_tokens": j.get("prompt_tokens"), "out_tokens": j.get("out_tokens"),
               "done_reason": j.get("done_reason"), "pred_sql": preds[qid]}
        row.update(extra)
        rows.append(row)
    if n_new:
        gold_cache_save(gold_name, cache)

    by = defaultdict(list)
    for r in rows:
        by[r["difficulty"]].append(r["correct"])
    tot = sum(r["correct"] for r in rows)
    print("overall (unweighted on subset): %d/%d = %.1f%%" % (tot, len(rows), 100 * tot / max(1, len(rows))))
    for d in ("simple", "moderate", "challenging"):
        if by[d]:
            print(f"  {d:12s} {sum(by[d])}/{len(by[d])} = {100 * sum(by[d]) / len(by[d]):.1f}%")

    if a.sanity:
        bad = [r["question_id"] for r in rows if not r["correct"]]
        Path("results").mkdir(exist_ok=True)
        with open(f"results/gold_status_{gold_name}.json", "w", encoding="utf-8") as f:
            json.dump({"n": len(rows), "failed_ids": bad,
                       "failed_status": {r["question_id"]: r["gold_status"] for r in rows if not r["correct"]}},
                      f, indent=1)
        print("SANITY PASSED" if not bad else f"SANITY FAILED on question_ids {bad[:20]} ({len(bad)} total)")
        return

    outdir = Path("results/clean") if alt is not None else Path("results")
    outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / f"res_{a.tag}.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    trunc = sum(1 for r in rows if r.get("done_reason") == "length")
    if trunc:
        print(f"WARNING: {trunc} outputs hit the token limit (done_reason=length)")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
