# Failure annotation guide (RQ3)

You label 60 failures of the strongest model (20 per difficulty level) in `out/annotation_sheet.csv`.
Two annotators label **independently**. Do not look at the other person's column, and do not look at
the automatic category or at BIRD's 2025 corrections before you finish. Afterwards, run
`python analysis.py kappa`.

For each row, read the question, the hint (evidence), the gold SQL and the predicted SQL. If useful,
run both queries on the database. Then fill in:

* `annotator_X_category`: exactly one label from the list below (copy it exactly).
* `gold_suspect_X`: `y` if the **gold SQL, the question or the hint** contains an error or is genuinely
  ambiguous (for example the gold omits something the question asks for, the hint gives a wrong literal,
  or the question admits two readings), **whether or not the prediction is right**; otherwise `n`.
  This column audits the benchmark item; the category column describes the prediction.
* `notes`: one short phrase explaining your decision. This is optional but helps the discussion.

## Categories (choose the FIRST that applies, in this order)

| Label | Use when |
|---|---|
| `suspect gold SQL` | The prediction answers the question as written, and the gold query is wrong, or answers a different reading. |
| `ambiguous question` | Both the gold and the prediction are defensible readings of an unclear question. |
| `ignored the hint` | The hint gives a formula, value or mapping that the prediction does not use, and that causes the error. |
| `wrong table or column` | The prediction uses the wrong table or column, or a column that does not exist (schema-linking error). |
| `wrong join` | The tables are right but the join is wrong: missing, wrong key, wrong direction, or it duplicates rows. |
| `wrong filter or value` | WHERE/HAVING conditions are wrong: wrong literal ('CA' vs 'California'), wrong operator, missing or extra condition, date handling. |
| `wrong aggregation or grouping` | COUNT vs COUNT DISTINCT, SUM vs AVG, wrong GROUP BY, ORDER BY/LIMIT used instead of MAX, wrong division/percentage. |
| `other` | Anything else, e.g. returns extra columns, wrong output format, invalid SQL with no clear single cause. Explain in `notes`. |

The first three categories question the benchmark item; the last five describe model errors.
If a row has several model errors, choose the one that would have to be fixed first for the answer to
become correct.

## Calibration (do this before the 60)

Both annotators label the same 5 practice rows (drawn from the model's other failures, not from the 60),
compare, and agree on how to apply the definitions. Write down any rule you agree on below this line,
so the paper can report it.

Agreed rules:
-
