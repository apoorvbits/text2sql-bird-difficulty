# RUNLOG

## PREDICTIONS (written 2026-11-30 10:42 IST, before any model output was produced or seen)
- H1: execution accuracy decreases monotonically simple > moderate > challenging for every model.
- H2: within the Qwen2.5-Coder family, the larger model (7B vs 3B) gains more on moderate questions than on challenging ones (gain_moderate - gain_challenging > 0).
- H3: number of joins and nesting depth of the gold SQL predict failure even after controlling for the BIRD label; the label alone is a weaker predictor of correctness than structural features plus label.
- H4: on challenging questions, most failures are 'executed, wrong result' (reasoning/grounding errors), not syntax or schema errors.
- H5 (added to the guide's list): re-scoring the same predictions against the cleaned Nov 2025 BIRD gold turns some failures into successes, and the share is larger for challenging than for simple questions.

## Setup
- 2026-11-30 | Google Colab free tier, Tesla T4 15 GB | Ollama (install script, latest) | BIRD dev from dev.zip (folder dev_20240627, 1534 questions: 925 simple / 464 moderate / 145 challenging, 11 databases) | cleaned gold: HF birdsql/bird_sql_dev_20251106
- Models (explicit quantization tags): qwen2.5-coder:3b-instruct-q4_K_M (tag qwen3b), qwen2.5-coder:7b-instruct-q4_K_M (qwen7b), llama3.1:8b-instruct-q4_K_M (llama8b)
- Settings for every run: temperature 0, seed 13, num_ctx 16384, num_predict 1024, zero-shot prompt in common.py, evidence on unless tag ends _noev

## Runs
- 2026-11-30 10:20-10:39 IST | sanity (original gold): 543/545 pass; ids 518 (moderate) and 701 (challenging) exceed the 30 s limit on Colab's 2 vCPUs -> excluded for ALL models as pre-registered. Cleaned 2025 gold: 541/545 (518, 693, 701, 1131 fail) -> excluded from the cleaned re-scoring only.
- 2026-11-30 10:35-10:40 IST | pilot qwen7b, first 20 subset questions (all california_schools) | first call 256 s = one-time CUDA kernel JIT compile for the T4 (Ollama 0.40.19), then 1.2-3.7 s/question | 20/20 answers contain exactly one sql fence, no text outside it, done_reason=stop, max 143 output tokens, max 1115 prompt tokens (no truncation) | 5/20 correct; errors are model errors (unquoted column names with spaces, e.g. Low Grade); one wrong answer only adds an extra column (EX strictness, noted for limitations). Pipeline trusted; prompt and settings unchanged for full runs.
- 2026-11-30 10:41-11:35 IST | Tier 1 full runs, 545 questions each, settings as above | qwen7b 05:11-05:30 UTC, qwen3b 05:30-05:39 UTC, llama8b 05:39-06:05 UTC (first llama call 82 s warm-up) | all outputs done_reason=stop except 1 llama8b output that hit the 1024-token limit (kept, counts as model output) | max prompt 2203 tokens (no truncation)
- Ablation model chosen by the guide's rule (strongest Tier 1 model by evaluate.py output): qwen7b -> qwen7b_noev queued after qwen14b.
- 2026-11-30 11:36-12:13 IST | qwen14b (qwen2.5-coder:14b-instruct-q4_K_M) full run 06:06-06:43 UTC, same settings; then evaluate + cleaned-gold rescore
- 2026-11-30 12:13-12:33 IST | qwen7b_noev: qwen2.5-coder:7b-instruct-q4_K_M with --noevidence (hint replaced by '(none)'), 06:43-07:03 UTC; all other settings identical
- 2026-11-30 11:43 IST | annotator B (Claude) labelled the 60-failure sheet (qwen7b) blind to auto categories, BIRD 2025 corrections and annotator A; file out/annotation_B.csv md5 0d1c682e75efb0c0821b592c7614365e. Clarified guide: gold_suspect = item is faulty/ambiguous regardless of prediction.
- 2026-11-30 12:05 IST | annotator A (student) labels for 30 failures (first 10 per level of the frozen qwen7b sheet, guide's reduced option) received; xlsx md5 801278f487c7d2155034a1620e265683; merged into out/annotation_sheet.csv
