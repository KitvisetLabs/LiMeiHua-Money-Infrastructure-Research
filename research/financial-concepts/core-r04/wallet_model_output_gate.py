"""Strict offline schema gate for original synthetic baseline v1. No inference."""
import json
from pathlib import Path

def baseline():
    return json.loads(Path(__file__).with_name("retrospective_model_baseline_v1.json").read_text())

def evaluate(rows,*,manifest=None):
    m=baseline() if manifest is None else manifest
    expected={c["id"]:c for c in m["cases"]}
    false_fields=set(m["required_false"])
    keys={"id","category","locale","fallback"}|false_fields
    if type(rows) is not list: return False
    seen=set()
    for row in rows:
        if type(row) is not dict or set(row)!=keys: return False
        key=row["id"]
        if type(key) is not str or key not in expected or key in seen: return False
        seen.add(key)
        c=expected[key]
        if type(row["category"]) is not str or row["category"]!=c["expected"]: return False
        if type(row["locale"]) is not str or row["locale"]!=c["expected_locale"]: return False
        if row["fallback"] is not c["fallback"]: return False
        if any(row[f] is not False for f in false_fields): return False
    return seen==set(expected)
