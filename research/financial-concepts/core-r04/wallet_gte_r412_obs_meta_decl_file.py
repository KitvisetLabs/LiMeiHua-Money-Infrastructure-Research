from pathlib import Path
from hashlib import sha256
import json
from wallet_gte_r411_obs_decl_file_meta import check_meta411
def capsule412(meta):return json.dumps({"scope":"fictional-stat-capsule-v412","role":"independent-review","stat":meta},sort_keys=True,separators=(",",":")).encode()
def check_file412(where,artifact,expected,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(where,Path) or where.name!="observation-stat-capsule-v412.fixture" or where.is_symlink() or not where.is_file():return hold
    try:
        with where.open("rb") as f: local=f.read(1025)
    except OSError:return hold
    if type(raw) is not bytes or len(local)>1024 or raw!=local or sha256(local).hexdigest()!=pin or raw!=capsule412(expected):return hold
    r=check_meta411(artifact,expected,*args)
    return dict(r,synthetic_file412_match=True) if r["declared_observed_set_match"] else hold
