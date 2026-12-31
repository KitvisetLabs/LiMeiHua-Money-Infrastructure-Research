"""Local metadata of synthetic manifest scope artifact, no trusted history."""
from pathlib import Path
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_metadata_scope_artifact import check_manifest_scope_artifact
def manifest_scope_metadata(path):
    if not isinstance(path,Path) or path.name!="manifest-metadata-scope.fixture" or path.is_symlink():return None
    try:
        if not path.is_file():return None
        s=path.stat()
        return (s.st_size,s.st_dev,s.st_ino,s.st_mtime_ns)
    except OSError:return None
def check_manifest_scope_metadata(path,meta,file_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or n<0 for n in meta):return hold
    if manifest_scope_metadata(path)!=meta:return hold
    result=check_manifest_scope_artifact(path,file_pin,*args)
    if not result["declared_observed_set_match"] or manifest_scope_metadata(path)!=meta:return hold
    return dict(result,synthetic_manifest_scope_metadata_match=True)
