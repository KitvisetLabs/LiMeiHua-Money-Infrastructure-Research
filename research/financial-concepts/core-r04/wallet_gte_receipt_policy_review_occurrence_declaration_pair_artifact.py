"""Separate bounded synthetic declaration-pair artifact."""
from pathlib import Path
from hashlib import sha256
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_read_receipt_declaration_pair import check_declaration_pair
def check_declaration_pair_artifact(pair_path,expected_file_digest,path,meta,receipt_digest,occurrence_decl_digest,raw,expected_digest,raw_pair,pair_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(pair_path,Path) or pair_path.name!="declaration-pair.fixture" or not hexpin(expected_file_digest):return hold
    try:
        if not pair_path.is_file() or pair_path.is_symlink():return hold
        with pair_path.open("rb") as f: observed=f.read(1025)
    except OSError:return hold
    if len(observed)>1024 or sha256(observed).hexdigest()!=expected_file_digest:return hold
    if type(raw_pair) is not bytes or raw_pair!=observed or pair_pin!=expected_file_digest:return hold
    result=check_declaration_pair(path,meta,receipt_digest,occurrence_decl_digest,raw,expected_digest,raw_pair,pair_pin,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_declaration_pair_artifact_match=True)
