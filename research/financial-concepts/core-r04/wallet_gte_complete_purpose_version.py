"""Independent synthetic purpose/version envelope, no trusted authorization."""
import json
from hashlib import sha256
from wallet_gte_complete_expectation import scope_bytes,observe_complete
PURPOSE="synthetic-sequential-scope-review"
VERSION=1
def envelope(pin,epoch_pin,raw,phase,epoch,purpose,version):
    if type(purpose) is not str or purpose!=PURPOSE or type(version) is not int or version!=VERSION:return None
    scope=scope_bytes(pin,epoch_pin,raw,phase,epoch)
    if scope is None:return None
    return json.dumps({"domain":"synthetic-complete-purpose","purpose":purpose,"version":version,"scope_sha256":sha256(scope).hexdigest()},sort_keys=True,separators=(",",":")).encode()
def observe_envelope(path,artifact,pin,raw,phase,epoch_artifact,epoch_pin,epoch,purpose,version,expected):
    e=envelope(pin,epoch_pin,raw,phase,epoch,purpose,version)
    if e is None or type(expected) is not str or sha256(e).hexdigest()!=expected:
        return {"observation":"hold","simultaneous_state":None,"authority":False}
    return observe_complete(path,artifact,pin,raw,phase,epoch_artifact,epoch_pin,epoch,sha256(scope_bytes(pin,epoch_pin,raw,phase,epoch)).hexdigest())
