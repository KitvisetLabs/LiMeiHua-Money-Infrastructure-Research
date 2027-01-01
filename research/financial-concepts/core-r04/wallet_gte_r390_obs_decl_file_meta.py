"""Synthetic named declaration artifact stat, no authority."""
from pathlib import Path
from wallet_gte_r389_obs_meta_decl_file import check_file389
def meta390(path):
    s=path.stat()
    return (s.st_size,s.st_mtime_ns,s.st_ino,s.st_dev)
def check_meta390(where,expected,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(where,Path) or type(expected) is not tuple or len(expected)!=4 or any(type(x) is not int for x in expected) or where.is_symlink():return hold
    try:
        if meta390(where)!=expected:return hold
        r=check_file389(where,*args)
        if meta390(where)!=expected:return hold
    except OSError:return hold
    return dict(r,synthetic_meta390_match=True) if r["declared_observed_set_match"] else hold
