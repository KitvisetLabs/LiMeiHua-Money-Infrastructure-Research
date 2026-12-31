"""Canonical synthetic read receipt for declaration and artifact digests."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_occurrence_metadata_declaration import check_metadata_declaration
def read_receipt(decl_digest,artifact_digest,result_digest):
    return encode({"scope":"synthetic-current-metadata-read","fixture":"fixture-occurrence-set","declaration_digest":decl_digest,"artifact_digest":artifact_digest,"result_digest":result_digest,"continuity_verified":False})
def check_read_receipt(path,meta,artifact_digest,raw_decl,expected_decl_digest,raw_receipt,expected_receipt_digest,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not all(hexpin(v) for v in (artifact_digest,expected_decl_digest,expected_receipt_digest)) or type(raw_receipt) is not bytes or len(raw_receipt)>1024:return hold
    if sha256(raw_receipt).hexdigest()!=expected_receipt_digest:return hold
    result=check_metadata_declaration(path,meta,artifact_digest,raw_decl,expected_decl_digest,*args)
    if not result["declared_observed_set_match"]:return hold
    expected=read_receipt(expected_decl_digest,artifact_digest,sha256(encode(result)).hexdigest())
    if raw_receipt!=expected:return hold
    return dict(result,synthetic_read_receipt_match=True)
