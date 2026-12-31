"""Seven-role local synthetic metadata inventory, no independent provenance."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_metadata_scope_file_metadata import check_manifest_scope_metadata
ROLES=("occurrence","receipt","pair","declaration","scope","manifest","manifest-scope")
def inventory_bytes(metas):
    return encode({"scope":"synthetic-seven-role-inventory","roles":[{"role":r,"metadata":list(m)} for r,m in zip(ROLES,metas)]})
def check_inventory(metas,raw,pin,scope_path,scope_file_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(metas) is not list or len(metas)!=7 or any(type(m) is not tuple or len(m)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in m) for m in metas):return hold
    if len(set(metas))!=7 or not hexpin(pin) or type(raw) is not bytes or len(raw)>2048:return hold
    if sha256(raw).hexdigest()!=pin or raw!=inventory_bytes(metas):return hold
    if len(args)<8 or type(args[5]) is not list or args[5]!=metas[:5] or args[1]!=metas[5]:return hold
    result=check_manifest_scope_metadata(scope_path,metas[6],scope_file_pin,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_seven_role_inventory_match=True)
