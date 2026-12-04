"""Shared helpers: paths, schema text, prompt, SQL extraction, safe query execution.

Based on Appendix A of the project guide. Changes from the guide version are marked "FIX:".
"""
import json
import os
import re
import sqlite3
import time
from pathlib import Path

# FIX: the data folder can be set with an environment variable (Colab / laptop paths differ).
BIRD_DIR = Path(os.environ.get("T2S_BIRD_DIR", "data/bird_dev"))  # must contain dev.json and dev_databases/
DB_DIR = BIRD_DIR / "dev_databases"
TIMEOUT_S = 30
FENCE = chr(96) * 3  # three backticks, built in code so this file contains no markdown fence

PROMPT = (
    "You are an expert SQLite analyst. Write one SQLite query that answers the question.\n\n"
    "Database schema:\n{schema}\n\n"
    "Hint: {evidence}\n\n"
    "Question: {question}\n\n"
    "Return only the SQL query inside a " + FENCE + "sql code block."
)


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def db_path(db_id):
    return DB_DIR / db_id / f"{db_id}.sqlite"


def connect(db_id):
    """Read only connection, so a model can never alter the database."""
    con = sqlite3.connect(f"{db_path(db_id).resolve().as_uri()}?mode=ro", uri=True)
    con.text_factory = lambda b: b.decode("utf-8", errors="replace")
    return con


_schema_cache = {}


def schema_text(db_id):
    if db_id not in _schema_cache:
        con = connect(db_id)
        rows = con.execute(
            "SELECT sql FROM sqlite_master WHERE type='table' "
            "AND name NOT LIKE 'sqlite_%' AND sql IS NOT NULL ORDER BY name"
        ).fetchall()
        con.close()
        _schema_cache[db_id] = "\n\n".join(r[0].strip() + ";" for r in rows)
    return _schema_cache[db_id]


def build_prompt(rec, use_evidence=True):
    ev = (rec.get("evidence") or "").strip() if use_evidence else ""
    return PROMPT.format(schema=schema_text(rec["db_id"]),
                         evidence=ev or "(none)",
                         question=rec["question"])


_BT = chr(96)  # backtick


def extract_sql(text):
    """Take the last fenced block; fall back to <answer> tags, then first SELECT or WITH."""
    if not text:
        return ""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S | re.I)
    blocks = re.findall(_BT + r"{3}(?:sql|sqlite)?[ \t]*\n?(.*?)" + _BT + r"{3}", text, flags=re.S | re.I)
    if blocks:
        return blocks[-1].strip()
    m = re.search(_BT + r"{3}(?:sql|sqlite)?[ \t]*\n?(.*)$", text, flags=re.S | re.I)  # unterminated fence
    if m and m.group(1).strip():
        return m.group(1).strip()
    m = re.findall(r"<answer>(.*?)</answer>", text, flags=re.S | re.I)
    if m:
        return m[-1].strip()
    m = re.search(r"\b(SELECT|WITH)\b.*", text, flags=re.S | re.I)
    return m.group(0).strip() if m else ""


def run_query(db_id, sql, timeout=TIMEOUT_S):
    """Return (status, rows). status is 'ok', 'timeout', 'no_sql' or 'error:<message>'."""
    if not sql or not sql.strip():
        return "no_sql", None
    con = connect(db_id)
    start = time.time()
    con.set_progress_handler(lambda: 1 if time.time() - start > timeout else 0, 100000)
    try:
        rows = con.execute(sql).fetchall()
        return "ok", rows
    except sqlite3.OperationalError as e:
        msg = str(e)
        return ("timeout", None) if "interrupted" in msg.lower() else ("error:" + msg, None)
    except Exception as e:  # for example several statements in one string
        return "error:" + str(e), None
    finally:
        con.close()


def same_result(pred_rows, gold_rows):
    """Official BIRD execution accuracy: compare the two result sets as sets of rows."""
    return set(map(tuple, pred_rows)) == set(map(tuple, gold_rows))
