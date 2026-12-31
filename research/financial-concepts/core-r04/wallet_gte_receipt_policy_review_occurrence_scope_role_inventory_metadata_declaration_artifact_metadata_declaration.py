"""Canonical synthetic declaration-artifact metadata declaration."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_scope_role_inventory_metadata_declaration_artifact_metadata import check_declaration_artifact_metadata
def artifact_metadata_declaration(meta,artifact_pin,role):
    return encode({"scope":"synthetic-inventory-declaration-artifact-metadata","artifact_digest":artifact_pin,"role":role,"metadata":list(meta)})
def check_artifact_metadata_declaration(decl_path,meta,artifact_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not all(hexpin(x) for x in (artifact_pin,pin)) or type(raw) is not bytes or len(raw)>1024:return hold
    if sha256(raw).hexdigest()!=pin or raw!=artifact_metadata_declaration(meta,artifact_pin,"fixture-inventory-metadata-declaration"):return hold
    if len(args)<5 or args[4]!=artifact_pin:return hold
    r=check_declaration_artifact_metadata(decl_path,meta,*args)
    return dict(r,synthetic_artifact_metadata_declaration_match=True) if r["declared_observed_set_match"] else hold
