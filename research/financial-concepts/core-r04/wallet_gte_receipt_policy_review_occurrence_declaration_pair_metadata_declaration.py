"""Canonical synthetic declaration-pair metadata scope; no history."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_declaration_pair_metadata import check_pair_metadata
def pair_metadata_declaration(meta,pair_digest,fixture):
    return encode({"scope":"synthetic-declaration-pair-metadata","fixture":fixture,"pair_digest":pair_digest,"metadata":list(meta)})
def check_pair_metadata_declaration(path,meta,pair_digest,raw_decl,expected_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not all(hexpin(v) for v in (pair_digest,expected_digest)) or type(raw_decl) is not bytes or len(raw_decl)>1024:return hold
    if sha256(raw_decl).hexdigest()!=expected_digest or raw_decl!=pair_metadata_declaration(meta,pair_digest,"fixture-declaration-pair"):return hold
    result=check_pair_metadata(path,meta,pair_digest,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_pair_metadata_declaration_match=True)
