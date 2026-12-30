"""Versioned original local fixture evaluator response only."""
import json
from wallet_model_raw_json_gate import unique,reject_constant
from wallet_model_output_gate import evaluate
SCOPE=b'["lmh-retrospective-model-evaluation",1,"synthetic-offline-only"]'
def evaluate_envelope(raw,expected_scope,*,manifest=None):
    if type(expected_scope) is not bytes or expected_scope!=SCOPE:return False
    if type(raw) is not bytes or len(raw)>32768:return False
    try:
        x=json.loads(raw.decode("utf-8"),object_pairs_hook=unique,parse_constant=reject_constant)
        if type(x) is not dict or set(x)!={"version","purpose","rows"}:return False
        if type(x["version"]) is not int or x["version"]!=1:return False
        if x["purpose"]!="synthetic-offline-only":return False
        return evaluate(x["rows"],manifest=manifest)
    except (ValueError,UnicodeError,TypeError,RecursionError):
        return False
