"""Synthetic metadata declaration file current snapshot."""
from pathlib import Path
from wallet_gte_receipt_policy_review_metadata import snapshot
from wallet_gte_r350_snapshot_metadata_file import check_metadata_decl_file
def file_meta(path):return snapshot(path.stat())
def check_file_meta(path,meta,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    try:
        if not isinstance(path,Path) or path.is_symlink() or type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
        if file_meta(path)!=meta:return hold
        r=check_metadata_decl_file(path,*args)
        if not r["declared_observed_set_match"] or file_meta(path)!=meta:return hold
    except (OSError,ValueError):return hold
    return dict(r,synthetic_metadata_decl_file_meta_match=True)
