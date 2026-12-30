"""Bounded strict canonical synthetic public marker bytes."""
import json
from wallet_gte_localized_neutral_stage import render
def encode(marker):
    return json.dumps(marker,sort_keys=True,separators=(",",":"),allow_nan=False).encode("ascii")
def unique(pairs):
    obj={}
    for k,v in pairs:
        if k in obj:raise ValueError("duplicate")
        obj[k]=v
    return obj
def render_bytes(raw,locale):
    if type(raw) is not bytes or len(raw)>256:return render(None,locale)
    try:
        obj=json.loads(raw.decode("ascii"),object_pairs_hook=unique)
        if encode(obj)!=raw:return render(None,locale)
    except (ValueError,TypeError,UnicodeError,RecursionError):return render(None,locale)
    return render(obj,locale)
