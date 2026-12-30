"""Observed exact file text vs unavailable actual use and dependency evidence."""
import json
from pathlib import Path
def observed():
    return json.loads(Path(__file__).with_name("publisher_gpt_oss20b_rights_2026-12-30.json").read_text())
def compare(x):
    out=dict(category="hold",exact_rights_text_observed=False,actual_model_run_eligible=False,model_executed=False)
    e=observed()
    if type(x) is not dict or set(x)!=set(e):return out
    if any(type(x[k]) is not type(e[k]) or x[k]!=e[k] for k in e):return out
    out.update(category="rights-text-observed-only",exact_rights_text_observed=True)
    return out
