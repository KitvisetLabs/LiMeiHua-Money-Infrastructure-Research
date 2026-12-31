"""Synthetic declared sample index and metadata digest, not trusted time."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_policy_review_metadata import check_metadata
from wallet_gte_receipt_observed_set import hexpin
def declaration(index,metadata,review_digest):
    return encode({"scope":"synthetic-local-sample","index":index,"metadata":metadata,"review_set_digest":review_digest})
def check_declaration(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,expected_metadata,index,expected_index,raw_declaration,expected_declaration_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(index) is not int or not 1<=index<=2 or type(expected_index) is not int or expected_index!=index:return hold
    if type(expected_metadata) is not list or len(expected_metadata)!=2 or any(type(i) is not tuple or len(i)!=4 or any(type(n) is not int or n<0 for n in i) for i in expected_metadata):return hold
    if not hexpin(expected_reviews_digest) or not hexpin(expected_declaration_digest) or type(raw_declaration) is not bytes or len(raw_declaration)>1024:return hold
    if sha256(raw_declaration).hexdigest()!=expected_declaration_digest or raw_declaration!=declaration(index,expected_metadata,expected_reviews_digest):return hold
    result=check_metadata(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,expected_metadata)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_sample_declaration_match=True)
