"""Offline strict serialized synthetic response gate. No inference."""
import json
from wallet_model_output_gate import evaluate
def unique(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise ValueError("duplicate key")
        result[k]=v
    return result
def reject_constant(value):
    raise ValueError("non-finite constant")
def evaluate_bytes(raw):
    if type(raw) is not bytes or len(raw)>32768: return False
    try:
        x=json.loads(raw.decode("utf-8"),object_pairs_hook=unique,parse_constant=reject_constant)
        return evaluate(x)
    except (ValueError,UnicodeError,TypeError,RecursionError):
        return False
