from pathlib import Path
from hashlib import sha256
from wallet_gte_r417_capsule_stat_decl import check_decl417
def check_file418(where,location,meta,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(where,Path) or where.name!="capsule-stat-declaration-v418.fixture" or where.is_symlink() or not where.is_file():return hold
    try:
        with where.open("rb") as f:local=f.read(1025)
    except OSError:return hold
    if type(raw) is not bytes or len(local)>1024 or local!=raw or sha256(local).hexdigest()!=pin:return hold
    r=check_decl417(location,meta,file_pin,raw,pin,*args)
    return dict(r,synthetic_file418_match=True) if r["declared_observed_set_match"] else hold
