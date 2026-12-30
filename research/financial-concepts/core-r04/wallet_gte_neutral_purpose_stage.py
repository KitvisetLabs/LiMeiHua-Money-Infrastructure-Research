"""Synthetic stage diagnostic isolated from public projection."""
from hashlib import sha256
from wallet_gte_complete_purpose_version import envelope,observe_envelope
def local_diagnostic(path,artifact,pin,raw,phase,epoch_artifact,epoch_pin,epoch,purpose,version,expected):
    e=envelope(pin,epoch_pin,raw,phase,epoch,purpose,version)
    if e is None:return "scope-unavailable"
    if type(expected) is not str or sha256(e).hexdigest()!=expected:return "expectation-mismatch"
    result=observe_envelope(path,artifact,pin,raw,phase,epoch_artifact,epoch_pin,epoch,purpose,version,expected)
    return "sequential-observed" if result["observation"]=="sequential-local-match" else "lower-hold"
def public_status(*args):
    stage=local_diagnostic(*args)
    return {"observation":"sequential-local-match" if stage=="sequential-observed" else "hold","simultaneous_state":None,"authority":False}
