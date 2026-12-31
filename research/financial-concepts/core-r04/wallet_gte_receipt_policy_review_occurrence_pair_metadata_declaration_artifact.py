"""Separate bounded local synthetic metadata-declaration artifact."""
from hashlib import sha256
from pathlib import Path
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_declaration_pair_metadata_declaration import check_pair_metadata_declaration
def check_metadata_declaration_artifact(decl_path,file_digest,path,meta,pair_digest,raw_decl,expected_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(decl_path,Path) or decl_path.name!="pair-metadata-declaration.fixture" or not hexpin(file_digest):return hold
    try:
        if not decl_path.is_file() or decl_path.is_symlink():return hold
        with decl_path.open("rb") as f: observed=f.read(1025)
    except OSError:return hold
    if len(observed)>1024 or sha256(observed).hexdigest()!=file_digest:return hold
    if type(raw_decl) is not bytes or raw_decl!=observed or expected_digest!=file_digest:return hold
    result=check_pair_metadata_declaration(path,meta,pair_digest,raw_decl,expected_digest,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_pair_metadata_declaration_artifact_match=True)
