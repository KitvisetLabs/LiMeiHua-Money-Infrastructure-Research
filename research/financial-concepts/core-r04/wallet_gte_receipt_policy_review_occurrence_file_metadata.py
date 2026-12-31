"""Local synthetic fixture metadata comparison; no event history attestation."""
from pathlib import Path
from wallet_gte_receipt_policy_review_occurrence_artifact import check_artifact
def sample_metadata(path):
    if not isinstance(path,Path) or path.name!="occurrence-set.fixture" or path.is_symlink():return None
    try:
        if not path.is_file():return None
        s=path.stat()
        return (s.st_size,s.st_dev,s.st_ino,s.st_mtime_ns)
    except OSError:return None

def check_metadata(path,expected_metadata,expected_artifact_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(expected_metadata) is not tuple or len(expected_metadata)!=4 or any(type(n) is not int or n<0 for n in expected_metadata):return hold
    if sample_metadata(path)!=expected_metadata:return hold
    result=check_artifact(path,expected_artifact_digest,*args)
    if not result["declared_observed_set_match"] or sample_metadata(path)!=expected_metadata:return hold
    return dict(result,synthetic_metadata_match=True)
