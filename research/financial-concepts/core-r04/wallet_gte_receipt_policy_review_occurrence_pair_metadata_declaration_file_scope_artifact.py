"""Independent bounded synthetic scope fixture, not a history claim."""
from pathlib import Path
from hashlib import sha256
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_file_scope import check_file_scope
def check_scope_artifact(scope_path,file_pin,path,meta,file_digest,raw_scope,scope_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(scope_path,Path) or scope_path.name!="pair-declaration-file-scope.fixture" or not hexpin(file_pin):return hold
    try:
        if not scope_path.is_file() or scope_path.is_symlink():return hold
        with scope_path.open("rb") as f: observed=f.read(1025)
    except OSError:return hold
    if len(observed)>1024 or sha256(observed).hexdigest()!=file_pin:return hold
    if type(raw_scope) is not bytes or raw_scope!=observed or file_pin!=scope_pin:return hold
    result=check_file_scope(path,meta,file_digest,raw_scope,scope_pin,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_scope_artifact_match=True)
