"""Synthetic complete expected descriptor, not trusted provenance."""
from hashlib import sha256
import json
from wallet_gte_epoch_endpoint_linkage import observe_linkage,PHASE_BY_EPOCH
def scope_bytes(pin,epoch_pin,raw,phase,epoch):
    if type(pin) is not str or type(epoch_pin) is not str or type(raw) is not bytes or type(epoch) is not int or epoch not in PHASE_BY_EPOCH or type(phase) is not str or PHASE_BY_EPOCH[epoch]!=phase:return None
    return json.dumps({"domain":"synthetic-complete-expectation-v1","artifact":pin,"epoch_artifact":epoch_pin,"receipt":sha256(raw).hexdigest(),"phase":phase,"epoch":epoch},sort_keys=True,separators=(",",":")).encode()
def observe_complete(path,artifact,pin,raw,phase,epoch_artifact,epoch_pin,epoch,expected):
    scope=scope_bytes(pin,epoch_pin,raw,phase,epoch)
    if scope is None or type(expected) is not str or sha256(scope).hexdigest()!=expected:
        return {"observation":"hold","simultaneous_state":None,"authority":False}
    return observe_linkage(path,artifact,pin,raw,phase,epoch_artifact,epoch_pin,epoch)
