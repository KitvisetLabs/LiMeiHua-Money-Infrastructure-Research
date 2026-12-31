"""Snapshot local metadata of bounded named synthetic file."""
from pathlib import Path
from wallet_gte_r359_obs_meta_decl_file import check_obs_meta_decl_file
def obs_meta_decl_stat(where):
    s=where.stat()
    return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)
def check_obs_meta_decl_stat(where,meta,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(where,Path) or where.is_symlink() or type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    try:
        if obs_meta_decl_stat(where)!=meta:return hold
        r=check_obs_meta_decl_file(where,*args)
        if obs_meta_decl_stat(where)!=meta:return hold
    except OSError:return hold
    return dict(r,synthetic_obs_meta_decl_stat_match=True) if r["declared_observed_set_match"] else hold
