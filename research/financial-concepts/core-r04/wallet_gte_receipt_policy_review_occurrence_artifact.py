"""Synthetic occurrence-set file control. Does not attest history or authority."""
from hashlib import sha256
from pathlib import Path
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_set import check_occurrence_set

def check_artifact(path,expected_artifact_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(path,Path) or not hexpin(expected_artifact_digest) or len(args)!=23:return hold
    # Fixed synthetic fixture path only; caller must use a temporary test directory.
    if path.name!="occurrence-set.fixture":return hold
    try:
        if not path.is_file() or path.is_symlink():return hold
        with path.open("rb") as f: observed=f.read(1025)
    except OSError:return hold
    if len(observed)>1024 or sha256(observed).hexdigest()!=expected_artifact_digest:return hold
    if type(args[-2]) is not bytes or args[-2]!=observed or args[-1]!=expected_artifact_digest:return hold
    result=check_occurrence_set(*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_occurrence_artifact_match=True)
