"""Separate canonical metadata declaration for synthetic read receipt fixture."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata import check_receipt_metadata
def receipt_metadata_declaration(meta,receipt_digest,occurrence_decl_digest,fixture):
    return encode({"scope":"synthetic-read-receipt-metadata","fixture":fixture,"receipt_digest":receipt_digest,"occurrence_decl_digest":occurrence_decl_digest,"metadata":list(meta)})
def check_receipt_metadata_declaration(path,meta,receipt_digest,occurrence_decl_digest,raw,expected_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not all(hexpin(v) for v in (receipt_digest,occurrence_decl_digest,expected_digest)) or type(raw) is not bytes or len(raw)>1024:return hold
    if len(args)<7 or args[4]!=occurrence_decl_digest:return hold
    if sha256(raw).hexdigest()!=expected_digest or raw!=receipt_metadata_declaration(meta,receipt_digest,occurrence_decl_digest,"fixture-read-receipt"):return hold
    result=check_receipt_metadata(path,meta,receipt_digest,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_read_receipt_metadata_declaration_match=True)
