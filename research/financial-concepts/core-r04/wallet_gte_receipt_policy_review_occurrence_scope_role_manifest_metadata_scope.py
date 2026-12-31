"""Canonical metadata declaration of five-role synthetic manifest artifact."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_scope_role_manifest_metadata import check_manifest_metadata
def manifest_scope(meta,file_pin,fixture):
    return encode({"scope":"synthetic-five-role-manifest-metadata","fixture":fixture,"file_digest":file_pin,"metadata":list(meta)})
def check_manifest_scope(path,meta,file_pin,raw_scope,scope_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not all(hexpin(v) for v in (file_pin,scope_pin)) or type(raw_scope) is not bytes or len(raw_scope)>1024:return hold
    if sha256(raw_scope).hexdigest()!=scope_pin or raw_scope!=manifest_scope(meta,file_pin,"fixture-five-role-manifest"):return hold
    result=check_manifest_metadata(path,meta,file_pin,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_manifest_scope_match=True)
