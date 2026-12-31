"""Synthetic declaration artifact current metadata."""
from pathlib import Path
from wallet_gte_receipt_policy_review_metadata import snapshot
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact_metadata_declaration_artifact import check_snapshot_declaration_artifact_bytes
def current_metadata(path):return snapshot(path.stat())
def check_current_metadata(path,meta,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    try:
        if not isinstance(path,Path) or path.is_symlink() or type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
        if current_metadata(path)!=meta:return hold
        r=check_snapshot_declaration_artifact_bytes(path,*args)
        if not r["declared_observed_set_match"] or current_metadata(path)!=meta:return hold
    except (OSError,ValueError):return hold
    return dict(r,synthetic_current_metadata_match=True)
