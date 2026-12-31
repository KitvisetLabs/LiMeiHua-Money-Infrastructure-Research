"""Bounded named synthetic stat declaration artifact."""
from pathlib import Path
from hashlib import sha256
from wallet_gte_r361_obs_stat_decl import check_stat_decl
def check_stat_decl_file(where,location,meta,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(where,Path) or where.name!="observation-stat-declaration.fixture" or where.is_symlink() or not where.is_file():return hold
    try:
        with where.open("rb") as f:local=f.read(1025)
    except OSError:return hold
    if type(raw) is not bytes or len(local)>1024 or local!=raw or sha256(local).hexdigest()!=pin:return hold
    r=check_stat_decl(location,meta,file_pin,raw,pin,*args)
    return dict(r,synthetic_stat_decl_file_match=True) if r["declared_observed_set_match"] else hold
