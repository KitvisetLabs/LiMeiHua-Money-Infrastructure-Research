"""Synthetic role manifest for independently sampled metadata across five fixtures."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_file_scope_metadata import check_scope_metadata
ROLES=("occurrence","receipt","pair","declaration","scope")
def role_manifest(metas):
    return encode({"scope":"synthetic-five-role-manifest","roles":[{"role":r,"metadata":list(m)} for r,m in zip(ROLES,metas)]})
def check_role_manifest(metas,raw,pin,scope_path,scope_file_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(metas) is not list or len(metas)!=5 or any(type(m) is not tuple or len(m)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in m) for m in metas):return hold
    if len(set(metas))!=5 or not hexpin(pin) or type(raw) is not bytes or len(raw)>2048:return hold
    if sha256(raw).hexdigest()!=pin or raw!=role_manifest(metas):return hold
    # Compare manifest roles against declared downstream metadata at known positions.
    if len(args)<25 or [args[19],args[11],args[6],args[1],metas[4]]!=metas:return hold
    result=check_scope_metadata(scope_path,metas[4],scope_file_pin,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_five_role_manifest_match=True)
