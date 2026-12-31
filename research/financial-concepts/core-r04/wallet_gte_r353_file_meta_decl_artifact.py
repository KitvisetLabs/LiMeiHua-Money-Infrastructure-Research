"""Synthetic bounded metadata declaration artifact."""
from pathlib import Path
from hashlib import sha256
from wallet_gte_r352_snapshot_file_meta_decl import check_file_meta_declaration
def check_meta_decl_artifact(file,path,meta,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    try:
        if not isinstance(file,Path) or file.name!="snapshot-file-meta-declaration.fixture" or file.is_symlink():return hold
        with file.open("rb") as fd: observed=fd.read(1025)
    except (OSError,ValueError):return hold
    if len(observed)>1024 or observed!=raw or sha256(observed).hexdigest()!=pin:return hold
    r=check_file_meta_declaration(path,meta,file_pin,raw,pin,*args)
    return dict(r,synthetic_meta_decl_artifact_match=True) if r["declared_observed_set_match"] else hold
