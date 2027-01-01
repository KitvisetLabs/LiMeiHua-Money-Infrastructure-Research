"""Synthetic metadata observation for named declaration artifact, no authority."""
from pathlib import Path
from wallet_gte_r395_obs_meta_decl_file import check_file395
def meta396(path):
    s=path.stat()
    return (s.st_size,s.st_mtime_ns,s.st_ino,s.st_dev)
def check_meta396(where,expected,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(where,Path) or type(expected) is not tuple or len(expected)!=4 or any(type(x) is not int for x in expected) or where.is_symlink():return hold
    try:
        if meta396(where)!=expected:return hold
        r=check_file395(where,*args)
        if meta396(where)!=expected:return hold
    except OSError:return hold
    return dict(r,synthetic_meta396_match=True) if r["declared_observed_set_match"] else hold
