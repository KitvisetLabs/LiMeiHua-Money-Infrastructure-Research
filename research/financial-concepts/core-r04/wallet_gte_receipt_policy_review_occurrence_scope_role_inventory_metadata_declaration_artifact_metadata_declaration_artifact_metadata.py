"""Synthetic declaration file metadata observed before and after local read."""
from pathlib import Path
from wallet_gte_receipt_policy_review_metadata import snapshot
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact import check_metadata_declaration_file
def metadata_snapshot(path):return snapshot(path.stat())
def check_metadata_file_snapshot(file_path,metadata,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    try:
        if not isinstance(file_path,Path) or file_path.is_symlink() or type(metadata) is not tuple or len(metadata)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in metadata):return hold
        if metadata_snapshot(file_path)!=metadata:return hold
        r=check_metadata_declaration_file(file_path,*args)
        if not r["declared_observed_set_match"] or metadata_snapshot(file_path)!=metadata:return hold
    except (OSError,ValueError):return hold
    return dict(r,synthetic_metadata_declaration_file_snapshot_match=True)
