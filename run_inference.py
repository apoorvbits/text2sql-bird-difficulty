"""Generate SQL for every question in the subset. Resumable: rerun the same command after a crash.

Changes from the guide version (marked FIX):
  * --noevidence is accepted as well as --no-evidence (the guide's commands used --noevidence).
  * Rows whose model call failed (raw is None) are retried on the next run instead of being
    counted as model failures forever. evaluate.py keeps the LAST row for each question.
  * Ollama token counts and done_reason are saved, so prompt truncation and output cut-off
    (hitting the 1024 token limit) can be detected.
  * results/meta_<tag>.json records the exact model digest, quantization and Ollama version.
  * --show-prompts N prints N full prompts and exits (the guide asks to read three first).
"""
import argparse
import json
import os
import time
from pathlib import Path

import requests

from common import build_prompt, load_json

OLLAMA = os.environ.get("OLLAMA_HOST_URL", "http://localhost:11434")


def call_ollama(model, prompt, num_ctx, think):
    body = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "options": {"temperature": 0, "seed": 13, "num_ctx": num_ctx, "num_predict": 1024},
    }
    if think is not None:
        body["think"] = think
    r = requests.post(OLLAMA + "/api/chat", json=body, timeout=900)
    r.raise_for_status()
    j = r.json()
    info = {"prompt_tokens": j.get("prompt_eval_count"), "out_tokens": j.get("eval_count"),
            "done_reason": j.get("done_reason")}
    return j["message"]["content"], info


def call_openrouter(model, prompt):
    r = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"]},
        json={"model": model, "messages": [{"role": "user", "content": prompt}],
              "temperature": 0, "seed": 13, "max_tokens": 1024},
        timeout=300,
    )
    r.raise_for_status()
    j = r.json()
    usage = j.get("usage") or {}
    info = {"prompt_tokens": usage.get("prompt_tokens"), "out_tokens": usage.get("completion_tokens"),
            "done_reason": j["choices"][0].get("finish_reason"), "provider": j.get("provider")}
    return j["choices"][0]["message"]["content"], info


def ollama_meta(model):
    """Record exactly which model file ran (digest, quantization) and the Ollama version."""
    meta = {"model": model}
    try:
        meta["ollama_version"] = requests.get(OLLAMA + "/api/version", timeout=10).json().get("version")
        tags = requests.get(OLLAMA + "/api/tags", timeout=10).json().get("models", [])
        for t in tags:
            if t.get("name") == model or t.get("model") == model:
                meta["digest"] = t.get("digest")
                meta["size_bytes"] = t.get("size")
                meta["details"] = t.get("details")
        show = requests.post(OLLAMA + "/api/show", json={"model": model}, timeout=30).json()
        meta["show_details"] = show.get("details")
        mi = show.get("model_info") or {}
        meta["context_length"] = next((v for k, v in mi.items() if k.endswith(".context_length")), None)
    except Exception as e:  # metadata is helpful, never fatal
        meta["meta_error"] = str(e)
    return meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, help="Ollama tag or OpenRouter model id")
    ap.add_argument("--backend", choices=["ollama", "openrouter"], default="ollama")
    ap.add_argument("--tag", required=True, help="short name for files, e.g. qwen7b")
    ap.add_argument("--subset", default="subset.json")
    ap.add_argument("--no-evidence", "--noevidence", dest="no_evidence", action="store_true",
                    help="drop the BIRD hint (ablation)")
    ap.add_argument("--limit", type=int, default=0, help="only first N questions (pilot)")
    ap.add_argument("--num-ctx", type=int, default=16384)
    ap.add_argument("--think", choices=["on", "off"], default=None, help="Qwen3 only: use off")
    ap.add_argument("--show-prompts", type=int, default=0, help="print N prompts and exit")
    a = ap.parse_args()

    recs = load_json(a.subset)
    if a.show_prompts:
        for rec in recs[: a.show_prompts]:
            print("=" * 80, "\nquestion_id", rec["question_id"], rec["db_id"], rec["difficulty"])
            print(build_prompt(rec, use_evidence=not a.no_evidence))
        return
    if a.limit:
        recs = recs[: a.limit]
    Path("results").mkdir(exist_ok=True)
    out = Path(f"results/preds_{a.tag}.jsonl")

    done = set()
    if out.exists():
        with open(out, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    j = json.loads(line)
                    if j.get("raw") is not None:  # FIX: failed calls are retried
                        done.add(j["question_id"])

    if a.backend == "ollama":
        meta = ollama_meta(a.model)
        meta.update({"tag": a.tag, "num_ctx": a.num_ctx, "think": a.think, "evidence": not a.no_evidence,
                     "started": time.strftime("%Y-%m-%d %H:%M"), "n_questions": len(recs)})
        with open(f"results/meta_{a.tag}.json", "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=1)

    think = None if a.think is None else (a.think == "on")
    todo = [r for r in recs if r["question_id"] not in done]
    print(f"[{a.tag}] {len(done)} already done, {len(todo)} to go", flush=True)
    t_start = time.time()
    with open(out, "a", encoding="utf-8") as f:
        for i, rec in enumerate(todo):
            prompt = build_prompt(rec, use_evidence=not a.no_evidence)
            t0, raw, err, info = time.time(), None, None, {}
            for attempt in range(3):
                try:
                    if a.backend == "ollama":
                        raw, info = call_ollama(a.model, prompt, a.num_ctx, think)
                    else:
                        raw, info = call_openrouter(a.model, prompt)
                    break
                except Exception as e:  # network hiccup, model still loading, rate limit
                    err = str(e)
                    time.sleep(5 * (attempt + 1))
            row = {"question_id": rec["question_id"], "raw": raw, "error": None if raw is not None else err,
                   "seconds": round(time.time() - t0, 2), "model": a.model, "backend": a.backend,
                   "evidence": not a.no_evidence, "num_ctx": a.num_ctx,
                   "date": time.strftime("%Y-%m-%d %H:%M")}
            row.update(info)
            f.write(json.dumps(row) + "\n")
            f.flush()
            if i % 25 == 0 or i == len(todo) - 1:
                el = time.time() - t_start
                eta = el / (i + 1) * (len(todo) - i - 1) / 60
                print(f"[{a.tag}] {i + 1}/{len(todo)} last {row['seconds']}s, avg {el / (i + 1):.1f}s, "
                      f"eta {eta:.0f} min", flush=True)


if __name__ == "__main__":
    main()
