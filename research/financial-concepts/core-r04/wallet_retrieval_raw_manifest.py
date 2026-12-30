"""Strict raw fixture parser, not external provenance."""
import hashlib,json
from wallet_retrieval_strict_source import admit_retrieval
def pairs_unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:raise ValueError("duplicate key")
        out[k]=v
    return out
def evaluate_raw(raw,expected_digest,scope,locale,terms):
    hold=dict(category="hold",source_id=None,financial_authority=False,model_executed=False)
    if type(raw) is not bytes or type(expected_digest) is not str or hashlib.sha256(raw).hexdigest()!=expected_digest:return hold
    try:m=json.loads(raw.decode("utf-8"),object_pairs_hook=pairs_unique)
    except (ValueError,UnicodeError,RecursionError):return hold
    if type(m) is not dict or set(m)!={"version","scope","documents","cases"} or type(m["version"]) is not int or m["version"]!=1 or m["scope"]!="original synthetic descriptors only, no model execution" or type(m["cases"]) is not list:return hold
    return admit_retrieval(m["documents"],scope,locale,terms)
