# Where Do LLMs Break on Text-to-SQL? A Difficulty-Stratified Evaluation on BIRD

This repository provides the code, raw model results and analysis for a course project in Introduction to LLMs. Four open-weight models (Qwen2.5-Coder 3B, 7B and 14B, and Llama-3.1-8B) are tested on 543 questions from the BIRD text-to-SQL development set, grouped by BIRD's own difficulty label. The project investigates how accuracy changes with question difficulty. It also considers what the difficulty label represents and how often incorrect model answers come from flawed benchmark data.

- Author: Apoorv Singh
- Blog post: link will be added once the post is published
- Reports: [midsem report](paper/midsem_report.pdf), [endsem report](paper/endsem_report.pdf)

## Main results

Execution accuracy (%) on 543 BIRD dev questions, one zero-shot prompt, models run in 4-bit with Ollama on a Colab T4.

| Model | Simple (n=200) | Moderate (n=199) | Challenging (n=144) | Overall (re-weighted) |
|---|---|---|---|---|
| Qwen2.5-Coder-3B | 49.0 | 28.1 | 24.3 | 40.4 |
| Qwen2.5-Coder-7B | 58.0 | 35.7 | 31.9 | 48.8 |
| Qwen2.5-Coder-14B | 66.0 | 46.7 | 43.8 | 58.1 |
| Llama-3.1-8B | 48.5 | 24.1 | 19.4 | 38.4 |
| Qwen2.5-Coder-7B, hint removed | 35.0 | 13.6 | 17.4 | |

While accuracy drops sharply from simple to moderate questions (by 19 to 24 points), the drop from moderate to challenging is much smaller, just 3 to 5 points. Each larger model improves accuracy at all three levels by a broadly similar amount. BIRD's difficulty label is related to both the length of the hint (Spearman correlation 0.63) and the length of the reference SQL (0.62), yet on its own it is only a slightly better than chance predictor of which questions a model can answer. Removing the hint lowers the 7B model's accuracy by 15 to 23 points.

Every number in the reports and the blog post is listed in [NUMBERS.md](NUMBERS.md) with the file it comes from.

## Reproducing the results

These experiments were run on a free Google Colab GPU, but any computer with an NVIDIA GPU and Ollama can be used. Note that the BIRD databases are not included. Download the BIRD development set, then set `T2S_BIRD_DIR` to the folder containing both `dev.json` and the `dev_databases` sub-folder. The commands below reproduce all of the tables and figures.

```bash
pip install -r requirements.txt
# BIRD dev data: https://bird-bench.github.io/  (unzip dev.zip, then dev_20240627/dev_databases.zip)
export T2S_BIRD_DIR=data/dev_20240627          # folder with dev.json and dev_databases/
# corrected 2025 answers: Hugging Face dataset birdsql/bird_sql_dev_20251106 -> data/dev_20251106.json

python make_subset.py 200 200                    # 545 questions (all challenging + 200 simple + 200 moderate, seed 13)
python features.py                               # features of the reference SQL for the subset
python features.py $T2S_BIRD_DIR/dev.json features_full.csv   # same for all 1,534 dev questions
python evaluate.py --sanity                      # runs each reference query; ones that time out are excluded

ollama pull qwen2.5-coder:7b-instruct-q4_K_M     # also :3b, :14b and llama3.1:8b-instruct-q4_K_M
python run_inference.py --model qwen2.5-coder:7b-instruct-q4_K_M --tag qwen7b
python evaluate.py --tag qwen7b
python evaluate.py --tag qwen7b --gold data/dev_20251106.json  # re-score with the corrected answers
python run_inference.py --model qwen2.5-coder:7b-instruct-q4_K_M --tag qwen7b_noev --noevidence   # hint removed
python evaluate.py --tag qwen7b_noev

python test_stats.py                             # checks the statistics code
python analysis.py --models qwen3b,qwen7b,qwen14b,llama8b   # tables in out/, figures in figs/
python make_numbers.py qwen3b,qwen7b,qwen14b,llama8b        # NUMBERS.md
python blog/make_bw.py                           # figures used in the blog post
```

The shell scripts `run_tier1.sh`, `run_tier2a.sh` and `run_tier2b.sh` are the exact commands used on Colab.

## What is in this repository

| Path | Contents |
|---|---|
| `common.py` | prompt template, SQL extraction, read-only query execution with a 30 s limit, row comparison |
| `make_subset.py` | the difficulty-stratified sample |
| `run_inference.py` | calls the model through Ollama and saves every raw answer |
| `evaluate.py` | execution accuracy, the sanity check and re-scoring with the corrected answers |
| `features.py` | features of the reference SQL (joins, nesting, aggregates, length ...) with sqlglot |
| `analysis.py` | all tables and statistics (Wilson intervals, McNemar tests, bootstrap, logistic regression, AUC) |
| `make_numbers.py` | writes NUMBERS.md and the tables used in the reports |
| `test_stats.py` | unit checks for the statistics code |
| `subset.json` | the 545 sampled questions, copied from the BIRD dev set |
| `results/` | raw model answers (`preds_*.jsonl`) and scored results (`res_*.csv`); `results/clean/` holds the re-scoring |
| `out/` | every analysis table as CSV, plus the annotation sheets from the manual audit |
| `figs/`, `blog/` | figures for the reports and for the blog post, with the script that draws the blog figures |
| `paper/` | the midsem and endsem reports (PDF) |
| `RUNLOG.md` | dated log of every run, including the predictions written before the full runs |
| `ANNOTATION_GUIDE.md` | the error categories used in the manual audit |

## Data and credit

The questions, databases and reference queries are drawn from the BIRD benchmark ([Li et al., 2023](https://arxiv.org/abs/2305.03111)), and the revised 2025 answers are provided by the BIRD team. Please cite their work where appropriate. The remaining code, results and analysis were developed for this project.
