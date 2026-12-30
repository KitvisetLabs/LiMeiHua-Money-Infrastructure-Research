"""Local response bytes vs independently supplied expected digest, not authority."""
import hashlib,re
from wallet_model_baseline_digest import evaluate_pinned
def evaluate_receiver(raw,expected_scope,manifest_bytes,manifest_digest,response_digest):
    if type(raw) is not bytes or len(raw)>32768:return False
    if type(response_digest) is not str or re.fullmatch(r"[0-9a-f]{64}",response_digest) is None:return False
    if hashlib.sha256(raw).hexdigest()!=response_digest:return False
    return evaluate_pinned(raw,expected_scope,manifest_bytes,manifest_digest)
