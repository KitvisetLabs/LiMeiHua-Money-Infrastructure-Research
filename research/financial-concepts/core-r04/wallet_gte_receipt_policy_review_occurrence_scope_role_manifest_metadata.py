"""Local synthetic five-role manifest metadata; no provenance or continuity."""
from pathlib import Path
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_artifact import check_role_manifest_artifact
def manifest_metadata(path):
    if not isinstance(path,Path) or path.name!="five-role-manifest.fixture" or path.is_symlink():return None
    try:
        if not path.is_file():return None
        s=path.stat()
        return (s.st_size,s.st_dev,s.st_ino,s.st_mtime_ns)
    except OSError:return None
def check_manifest_metadata(path,meta,file_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or n<0 for n in meta):return hold
    if manifest_metadata(path)!=meta:return hold
    result=check_role_manifest_artifact(path,file_pin,*args)
    if not result["declared_observed_set_match"] or manifest_metadata(path)!=meta:return hold
    return dict(result,synthetic_role_manifest_metadata_match=True)
