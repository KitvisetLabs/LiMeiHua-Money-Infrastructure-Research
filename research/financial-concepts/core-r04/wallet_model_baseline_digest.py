"""Bind fixture baseline bytes independently; no model run or authority."""
import hashlib,json
from wallet_model_response_envelope import evaluate_envelope
EXPECTED="f12aa79fbed835fbc850549b00700ebd44e77a696185ac2ba29876e8bf58c8d2"
def evaluate_pinned(raw,expected_scope,manifest_bytes,expected_digest):
    if type(expected_digest) is not str or expected_digest!=EXPECTED:return False
    if type(manifest_bytes) is not bytes or len(manifest_bytes)>32768:return False
    if hashlib.sha256(manifest_bytes).hexdigest()!=EXPECTED:return False
    try:
        manifest=json.loads(manifest_bytes.decode("utf-8"))
        return evaluate_envelope(raw,expected_scope,manifest=manifest)
    except (ValueError,UnicodeError,TypeError,RecursionError):
        return False
