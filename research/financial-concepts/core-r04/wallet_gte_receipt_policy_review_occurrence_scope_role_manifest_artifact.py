"""Separate bounded synthetic five-role manifest artifact."""
from hashlib import sha256
from pathlib import Path
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest import check_role_manifest
def check_role_manifest_artifact(path,file_pin,metas,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not isinstance(path,Path) or path.name!="five-role-manifest.fixture" or not hexpin(file_pin):return hold
    try:
        if not path.is_file() or path.is_symlink():return hold
        with path.open("rb") as f: observed=f.read(2049)
    except OSError:return hold
    if len(observed)>2048 or sha256(observed).hexdigest()!=file_pin:return hold
    if type(raw) is not bytes or raw!=observed or file_pin!=pin:return hold
    result=check_role_manifest(metas,raw,pin,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_role_manifest_artifact_match=True)
