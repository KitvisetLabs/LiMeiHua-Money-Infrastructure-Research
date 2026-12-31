"""Exact detached synthetic output bytes; equal bytes cannot distinguish provenance."""
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_policy_review_sample_output import check_outputs
def check_output_bytes(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest,raw_output,expected_output_digest,detached_reports):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(detached_reports) is not list or len(detached_reports)!=2 or any(type(v) is not bytes or len(v)>2048 for v in detached_reports):return hold
    result=check_outputs(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest,raw_output,expected_output_digest)
    if not result["declared_observed_set_match"]:return hold
    expected=encode({k:v for k,v in result.items() if k not in ("synthetic_declaration_pair_match","synthetic_pair_output_match")})
    if any(raw!=expected for raw in detached_reports):return hold
    return dict(result,synthetic_detached_output_bytes_match=True)
