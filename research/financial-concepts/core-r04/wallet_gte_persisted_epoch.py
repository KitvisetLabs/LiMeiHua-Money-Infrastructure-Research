"""Local synthetic independently pinned epoch artifact."""
from pathlib import Path
from hashlib import sha256
from wallet_gte_declaration_epoch import observe_epoch
def read_epoch(path,artifact,pin,raw,phase,epoch_artifact,expected,epoch):
    neutral={"observation":"hold","simultaneous_state":None,"authority":False}
    if type(expected) is not str:return neutral
    try:declaration=Path(epoch_artifact).read_bytes()
    except (TypeError,ValueError,OSError):return neutral
    return observe_epoch(path,artifact,pin,raw,phase,declaration,expected,epoch)
