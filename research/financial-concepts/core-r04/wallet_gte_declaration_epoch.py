"""Independent synthetic scope epoch, not trusted time."""
from hashlib import sha256
import json
from wallet_gte_purpose_receipt import purpose_bytes,observe_receipt
DOMAIN="synthetic-declaration-epoch-v1"
def epoch_bytes(epoch):
    if type(epoch) is not int or epoch not in (1,2):return None
    return json.dumps({"domain":DOMAIN,"epoch":epoch,"purpose_sha256":sha256(purpose_bytes()).hexdigest()},sort_keys=True,separators=(",",":")).encode()
def observe_epoch(path,artifact,pin,raw,phase,declaration,expected,epoch):
    if type(declaration) is not bytes or type(expected) is not str or epoch_bytes(epoch) is None or declaration!=epoch_bytes(epoch) or sha256(declaration).hexdigest()!=expected:
        return {"observation":"hold","simultaneous_state":None,"authority":False}
    p=purpose_bytes()
    return observe_receipt(path,artifact,pin,raw,phase,p,sha256(p).hexdigest())
