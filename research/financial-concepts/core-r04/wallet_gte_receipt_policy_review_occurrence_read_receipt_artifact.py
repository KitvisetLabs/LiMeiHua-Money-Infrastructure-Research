"""Synthetic read receipt as a separate bounded fixture; not trusted history."""
from hashlib import sha256
from pathlib import Path
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_metadata_read_receipt import check_read_receipt
def check_read_receipt_artifact(receipt_path,expected_file_digest,path,meta,artifact_digest,raw_decl,decl_digest,raw_receipt,receipt_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(receipt_path,Path) or receipt_path.name!="read-receipt.fixture" or not hexpin(expected_file_digest):return hold
    try:
        if not receipt_path.is_file() or receipt_path.is_symlink():return hold
        with receipt_path.open("rb") as f: observed=f.read(1025)
    except OSError:return hold
    if len(observed)>1024 or sha256(observed).hexdigest()!=expected_file_digest:return hold
    if type(raw_receipt) is not bytes or raw_receipt!=observed or receipt_digest!=expected_file_digest:return hold
    result=check_read_receipt(path,meta,artifact_digest,raw_decl,decl_digest,raw_receipt,receipt_digest,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_read_receipt_artifact_match=True)
