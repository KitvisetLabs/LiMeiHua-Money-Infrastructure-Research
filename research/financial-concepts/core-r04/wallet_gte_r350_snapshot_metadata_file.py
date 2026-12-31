"""Synthetic bounded current metadata declaration file."""
from pathlib import Path
from hashlib import sha256
from wallet_gte_r349_snapshot_metadata_decl import check_current_metadata_declaration
def check_metadata_decl_file(file,path,meta,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    try:
        if not isinstance(file,Path) or file.name!="current-snapshot-metadata-declaration.fixture" or file.is_symlink():return hold
        with file.open("rb") as fd: observed=fd.read(1025)
    except (OSError,ValueError):return hold
    if len(observed)>1024 or observed!=raw or sha256(observed).hexdigest()!=pin:return hold
    r=check_current_metadata_declaration(path,meta,file_pin,raw,pin,*args)
    return dict(r,synthetic_metadata_decl_file_match=True) if r["declared_observed_set_match"] else hold
