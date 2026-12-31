"""Canonical local synthetic metadata declaration; not history or authority."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_file_metadata import check_metadata
def metadata_declaration(meta,artifact_digest,fixture):
    return encode({"scope":"synthetic-occurrence-metadata","fixture":fixture,"artifact_digest":artifact_digest,"metadata":list(meta)})
def check_metadata_declaration(path,meta,artifact_digest,raw_decl,expected_decl_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not hexpin(artifact_digest) or not hexpin(expected_decl_digest) or type(raw_decl) is not bytes or len(raw_decl)>1024:return hold
    if sha256(raw_decl).hexdigest()!=expected_decl_digest or raw_decl!=metadata_declaration(meta,artifact_digest,"fixture-occurrence-set"):return hold
    result=check_metadata(path,meta,artifact_digest,*args)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_metadata_declaration_match=True)
