"""Purpose declaration identity; only a synthetic fixture."""
from hashlib import sha256
import json
from wallet_gte_declared_observation_purpose import observe,PURPOSE
DOMAIN="synthetic-purpose-receipt-v1"
def purpose_bytes():
    return json.dumps({"domain":DOMAIN,"purpose":PURPOSE},sort_keys=True,separators=(",",":")).encode()
def observe_receipt(path,artifact,pin,raw,phase,declaration,expected):
    if type(declaration) is not bytes or type(expected) is not str or sha256(declaration).hexdigest()!=expected or declaration!=purpose_bytes():
        return {"observation":"hold","simultaneous_state":None,"authority":False}
    return observe(path,artifact,pin,raw,phase,PURPOSE)
