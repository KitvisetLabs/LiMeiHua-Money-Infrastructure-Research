"""Bind detached synthetic sample-output records to actual current pair result."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_sample_pair import check_pair
def output_set(declaration_pins,pair_digest,report_digest):
    return encode({"scope":"synthetic-pair-output","pair_digest":pair_digest,"outputs":[{"index":i,"declaration_digest":p,"report_digest":report_digest} for i,p in enumerate(declaration_pins,1)]})
def check_outputs(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest,raw_output,expected_output_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(raw_output) is not bytes or len(raw_output)>1024 or not hexpin(expected_output_digest) or sha256(raw_output).hexdigest()!=expected_output_digest:return hold
    result=check_pair(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest)
    if not result["declared_observed_set_match"]:return hold
    common={k:v for k,v in result.items() if k!="synthetic_declaration_pair_match"}
    report_digest=sha256(encode(common)).hexdigest()
    if raw_output!=output_set(declaration_pins,expected_pair_digest,report_digest):return hold
    return dict(result,synthetic_pair_output_match=True)
