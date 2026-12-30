"""Frozen actual metadata integrity, not eligibility, origin or inference."""
import hashlib,json
from wallet_model_observed_preflight import assess
EXPECTED="c955ed63c11a52725ad0a69d6912eb42ee3e364be3ded10935ff623d6e87c386"
def inspect(raw,expected_digest):
    out=dict(category="hold",metadata_integrity_verified=False,actual_model_run_eligible=False,model_executed=False,real_transfer=False)
    if raw is None or expected_digest is None:
        out["category"]="unavailable";return out
    if type(raw) is not bytes or type(expected_digest) is not str or expected_digest!=EXPECTED:return out
    if hashlib.sha256(raw).hexdigest()!=EXPECTED:return out
    try:
        snapshot=json.loads(raw.decode("utf-8"))
        result=assess(snapshot,expected_snapshot=snapshot)
        if result["category"]!="unavailable":return out
        out["category"]="unavailable";out["metadata_integrity_verified"]=True
        return out
    except (ValueError,UnicodeError,TypeError,RecursionError):
        return out
