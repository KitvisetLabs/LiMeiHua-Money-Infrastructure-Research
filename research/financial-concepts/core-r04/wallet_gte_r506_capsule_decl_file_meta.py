from pathlib import Path
from wallet_gte_r505_capsule_decl_file import check_file505
def meta506(path):
    s=path.stat()
    return (s.st_size,s.st_mtime_ns,s.st_ino,s.st_dev)
def check_meta506(where,expected,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(where,Path) or type(expected) is not tuple or len(expected)!=4 or any(type(x) is not int for x in expected) or where.is_symlink():return hold
    try:
        if meta506(where)!=expected:return hold
        r=check_file505(where,*args)
        if meta506(where)!=expected:return hold
    except OSError:return hold
    return dict(r,synthetic_meta506_match=True) if r["declared_observed_set_match"] else hold
