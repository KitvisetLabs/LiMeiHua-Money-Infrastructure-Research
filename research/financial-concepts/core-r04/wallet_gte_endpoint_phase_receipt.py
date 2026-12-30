"""Synthetic local pure receipt, no authority or trusted time."""
from hashlib import sha256
import json
from wallet_gte_independent_endpoint_phase import inspect_endpoint_phase,PURPOSE,PHASE
RECEIPT_PURPOSE="synthetic-endpoint-phase-receipt"
def receipt(phase):
    return json.dumps({"domain":RECEIPT_PURPOSE,"generation":2,"phase":phase},sort_keys=True,separators=(",",":")).encode()
def inspect_receipt(path,raw,expected_digest,phase):
    if type(raw) is not bytes or type(expected_digest) is not str or type(phase) is not str or phase not in PHASE:return "hold"
    if sha256(raw).hexdigest()!=expected_digest or raw!=receipt(phase):return "hold"
    return inspect_endpoint_phase(path,2,PURPOSE,phase)
