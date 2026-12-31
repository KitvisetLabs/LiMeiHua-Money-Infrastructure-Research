"""Ordered synthetic declaration pair, no independent history or authority."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_read_receipt_metadata_declaration import check_receipt_metadata_declaration
def declaration_pair(occurrence_pin,receipt_metadata_pin):
    return encode({"scope":"synthetic-occurrence-read-receipt-declaration-pair","slots":[{"role":"occurrence","digest":occurrence_pin},{"role":"receipt","digest":receipt_metadata_pin}]})
def check_declaration_pair(path,meta,receipt_digest,occurrence_decl_digest,raw,expected_digest,raw_pair,pair_pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not all(hexpin(v) for v in (occurrence_decl_digest,expected_digest,pair_pin)) or occurrence_decl_digest==expected_digest:return hold
    if type(raw_pair) is not bytes or len(raw_pair)>1024 or sha256(raw_pair).hexdigest()!=pair_pin:return hold
    if raw_pair!=declaration_pair(occurrence_decl_digest,expected_digest):return hold
    result=check_receipt_metadata_declaration(path,meta,receipt_digest,occurrence_decl_digest,raw,expected_digest,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_declaration_pair_match=True)
