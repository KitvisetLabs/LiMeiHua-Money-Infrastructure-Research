"""Canonical synthetic inventory metadata declaration."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata import check_inventory_metadata
def inventory_declaration(meta,file_pin,fixture):
    return encode({"scope":"synthetic-seven-role-inventory-metadata","fixture":fixture,"file_digest":file_pin,"metadata":list(meta)})
def check_inventory_declaration(path,meta,file_pin,raw_decl,decl_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not all(hexpin(v) for v in (file_pin,decl_pin)) or type(raw_decl) is not bytes or len(raw_decl)>1024:return hold
    if sha256(raw_decl).hexdigest()!=decl_pin or raw_decl!=inventory_declaration(meta,file_pin,"fixture-seven-role-inventory"):return hold
    result=check_inventory_metadata(path,meta,file_pin,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_inventory_declaration_match=True)
