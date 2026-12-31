"""Synthetic bounded declaration-file bytes, no financial actions."""
from hashlib import sha256
from pathlib import Path
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration import check_inventory_declaration
def check_declaration_artifact(decl_path,path,meta,file_pin,raw_decl,decl_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    try:
        if not isinstance(decl_path,Path) or decl_path.name!="inventory-metadata-declaration.fixture" or decl_path.is_symlink():return hold
        with decl_path.open("rb") as fd: raw=fd.read(1025)
    except (OSError,ValueError):return hold
    if len(raw)>1024 or raw!=raw_decl or sha256(raw).hexdigest()!=decl_pin:return hold
    result=check_inventory_declaration(path,meta,file_pin,raw_decl,decl_pin,*args)
    return dict(result,synthetic_inventory_declaration_artifact_match=True) if result["declared_observed_set_match"] else hold
