"""Extract structural features from the GOLD SQL with sqlglot.

python features.py                                   -> features.csv (the evaluation subset)
python features.py data/bird_dev/dev.json features_full.csv   -> all 1534 dev questions (for RQ2)

Same features as the guide. FIX: input/output can be chosen, and difficulty/db_id are kept so the
full-dev file can be used directly for the label-vs-structure analysis."""
import sys

import pandas as pd
import sqlglot
from sqlglot import exp

from common import load_json

SETOPS = tuple(getattr(exp, n) for n in ("Union", "Except", "Intersect") if hasattr(exp, n))
CMP = (exp.EQ, exp.NEQ, exp.GT, exp.GTE, exp.LT, exp.LTE, exp.Like, exp.In, exp.Between)


def max_depth(node, d=0):
    d2 = d + (1 if isinstance(node, exp.Select) else 0)
    best = d2
    for child in node.iter_expressions():
        best = max(best, max_depth(child, d2))
    return best


def feats(sql):
    t = sqlglot.parse_one(sql, read="sqlite")
    has = lambda *types: int(t.find(*types) is not None)
    return {
        "n_tables": len({x.name.lower() for x in t.find_all(exp.Table)}),
        "n_joins": len(list(t.find_all(exp.Join))),
        "n_select": len(list(t.find_all(exp.Select))),
        "nesting": max(0, max_depth(t) - 1),
        "n_agg": len(list(t.find_all(exp.AggFunc))),
        "has_group": has(exp.Group), "has_having": has(exp.Having), "has_order": has(exp.Order),
        "has_limit": has(exp.Limit), "has_case": has(exp.Case), "has_distinct": has(exp.Distinct),
        "has_setop": has(*SETOPS), "has_window": has(exp.Window),
        "n_comparisons": sum(len(list(t.find_all(c))) for c in CMP),
        "sql_len_tok": len(sql.split()),
    }


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "subset.json"
    dst = sys.argv[2] if len(sys.argv) > 2 else "features.csv"
    recs = load_json(src)
    rows, failed = [], []
    for r in recs:
        row = {"question_id": r["question_id"], "db_id": r["db_id"], "difficulty": r["difficulty"],
               "q_len": len(r["question"].split()),
               "has_evidence": int(bool((r.get("evidence") or "").strip())),
               "evidence_len": len((r.get("evidence") or "").split())}
        try:
            row.update(feats(r["SQL"]))
            row["parse_ok"] = 1
        except Exception:
            failed.append(r["question_id"])
            row["parse_ok"] = 0
        rows.append(row)
    df = pd.DataFrame(rows)
    num = df.select_dtypes("number").columns
    df[num] = df[num].fillna(0)
    df.to_csv(dst, index=False)
    print(f"{dst} written: {len(df)} rows, {len(failed)} gold queries failed to parse (set to 0): {failed[:20]}")
    print("sqlglot version:", sqlglot.__version__)
    print(df.describe().T[["mean", "min", "max"]].round(2).to_string())


if __name__ == "__main__":
    main()
