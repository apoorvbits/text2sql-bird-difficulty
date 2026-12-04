"""Build the stratified evaluation subset. Usage: python make_subset.py [n_simple n_moderate]

Keeps every challenging question, plus n_simple simple and n_moderate moderate questions drawn
with a fixed seed (13). Unchanged from the guide apart from printing the drawn ids' checksum."""
import collections
import hashlib
import json
import random
import sys

from common import BIRD_DIR, load_json

n_simple = int(sys.argv[1]) if len(sys.argv) > 1 else 200
n_moderate = int(sys.argv[2]) if len(sys.argv) > 2 else 200
random.seed(13)

dev = load_json(BIRD_DIR / "dev.json")
by = collections.defaultdict(list)
for r in dev:
    by[r["difficulty"]].append(r)
print("full dev counts:", {k: len(v) for k, v in by.items()}, "total", len(dev))

take = {"simple": n_simple, "moderate": n_moderate, "challenging": 10**9}  # keep every challenging question
sub = []
for level, n in take.items():
    rows = by[level][:]
    random.shuffle(rows)
    sub += rows[:n]
sub.sort(key=lambda r: r["question_id"])

with open("subset.json", "w", encoding="utf-8") as f:
    json.dump(sub, f, indent=1)
ids = ",".join(str(r["question_id"]) for r in sub)
print("subset size:", len(sub), dict(collections.Counter(r["difficulty"] for r in sub)))
print("subset id checksum (md5):", hashlib.md5(ids.encode()).hexdigest())
