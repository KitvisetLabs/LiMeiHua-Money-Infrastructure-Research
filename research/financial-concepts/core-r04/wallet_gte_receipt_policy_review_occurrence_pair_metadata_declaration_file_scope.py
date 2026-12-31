"""Canonical scope for synthetic declaration-file metadata."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_pair_metadata_declaration_file_metadata import check_declaration_file_metadata
def file_scope(meta,file_digest,fixture):
    return encode({"scope":"synthetic-pair-metadata-declaration-file","fixture":fixture,"file_digest":file_digest,"metadata":list(meta)})
def check_file_scope(path,meta,file_digest,raw_scope,scope_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not all(hexpin(v) for v in (file_digest,scope_pin)) or type(raw_scope) is not bytes or len(raw_scope)>1024:return hold
    if sha256(raw_scope).hexdigest()!=scope_pin or raw_scope!=file_scope(meta,file_digest,"fixture-pair-metadata-declaration"):return hold
    result=check_declaration_file_metadata(path,meta,file_digest,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_declaration_file_scope_match=True)
