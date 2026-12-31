"""Separate metadata of synthetic receipt fixture, no continuity attestation."""
from pathlib import Path
from wallet_gte_receipt_policy_review_occurrence_read_receipt_artifact import check_read_receipt_artifact
def receipt_metadata(path):
    if not isinstance(path,Path) or path.name!="read-receipt.fixture" or path.is_symlink():return None
    try:
        if not path.is_file():return None
        s=path.stat()
        return (s.st_size,s.st_dev,s.st_ino,s.st_mtime_ns)
    except OSError:return None
def check_receipt_metadata(receipt_path,expected_receipt_meta,expected_file_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(expected_receipt_meta) is not tuple or len(expected_receipt_meta)!=4 or any(type(n) is not int or n<0 for n in expected_receipt_meta):return hold
    if receipt_metadata(receipt_path)!=expected_receipt_meta:return hold
    result=check_read_receipt_artifact(receipt_path,expected_file_digest,*args)
    if not result["declared_observed_set_match"] or receipt_metadata(receipt_path)!=expected_receipt_meta:return hold
    return dict(result,synthetic_read_receipt_metadata_match=True)
