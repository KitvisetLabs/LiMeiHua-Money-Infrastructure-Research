"""Local bounded canonical metadata declaration file."""
from hashlib import sha256
from pathlib import Path
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata_declaration import check_artifact_metadata_declaration
def check_metadata_declaration_file(file_path,decl_path,meta,artifact_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    try:
        if not isinstance(file_path,Path) or file_path.name!="inventory-artifact-metadata-declaration.fixture" or file_path.is_symlink():return hold
        with file_path.open("rb") as fd: observed=fd.read(1025)
    except (OSError,ValueError):return hold
    if len(observed)>1024 or observed!=raw or sha256(observed).hexdigest()!=pin:return hold
    r=check_artifact_metadata_declaration(decl_path,meta,artifact_pin,raw,pin,*args)
    return dict(r,synthetic_artifact_metadata_declaration_file_match=True) if r["declared_observed_set_match"] else hold
