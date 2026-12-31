"""Synthetic declaration artifact metadata before/after local read."""
from pathlib import Path
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact import check_declaration_artifact
from wallet_gte_receipt_policy_review_metadata import snapshot
def declaration_artifact_metadata(path):
    return snapshot(path.stat())
def check_declaration_artifact_metadata(decl_path,decl_meta,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    try:
        if not isinstance(decl_path,Path) or decl_path.is_symlink() or type(decl_meta) is not tuple or len(decl_meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in decl_meta):return hold
        if declaration_artifact_metadata(decl_path)!=decl_meta:return hold
        result=check_declaration_artifact(decl_path,*args)
        if not result["declared_observed_set_match"] or declaration_artifact_metadata(decl_path)!=decl_meta:return hold
    except (OSError,ValueError):return hold
    return dict(result,synthetic_declaration_artifact_metadata_match=True)
