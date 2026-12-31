"""Separate metadata of synthetic pair-declaration artifact."""
from pathlib import Path
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_artifact import check_metadata_declaration_artifact
def declaration_file_metadata(path):
    if not isinstance(path,Path) or path.name!="pair-metadata-declaration.fixture" or path.is_symlink():return None
    try:
        if not path.is_file():return None
        s=path.stat()
        return (s.st_size,s.st_dev,s.st_ino,s.st_mtime_ns)
    except OSError:return None
def check_declaration_file_metadata(path,meta,file_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or n<0 for n in meta):return hold
    if declaration_file_metadata(path)!=meta:return hold
    result=check_metadata_declaration_artifact(path,file_digest,*args)
    if not result["declared_observed_set_match"] or declaration_file_metadata(path)!=meta:return hold
    return dict(result,synthetic_pair_metadata_declaration_file_metadata_match=True)
