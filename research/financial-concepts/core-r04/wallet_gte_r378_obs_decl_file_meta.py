"""Synthetic named metadata declaration file observation."""
from pathlib import Path
from wallet_gte_r377_obs_meta_decl_file import check_file377
def meta378(where):
    s=where.stat();return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)
def check_meta378(where,meta,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(where,Path) or where.is_symlink() or type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    try:
        if meta378(where)!=meta:return hold
        r=check_file377(where,*args)
        if meta378(where)!=meta:return hold
    except OSError:return hold
    return dict(r,synthetic_meta378_match=True) if r["declared_observed_set_match"] else hold
