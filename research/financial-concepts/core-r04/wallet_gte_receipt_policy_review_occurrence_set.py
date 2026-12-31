"""Ordered synthetic occurrence-set scope, not independent source history."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_output_occurrence import check_occurrences
def occurrence_set(pins,pair_digest,output_digest):
    return encode({"scope":"synthetic-occurrence-set","pair_digest":pair_digest,"output_digest":output_digest,"occurrences":[{"index":i,"digest":p} for i,p in enumerate(pins,1)]})
def check_occurrence_set(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest,raw_output,expected_output_digest,detached_reports,raw_occurrences,occurrence_pins,raw_set,expected_set_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(occurrence_pins) is not list or len(occurrence_pins)!=2 or not all(hexpin(v) for v in occurrence_pins) or occurrence_pins[0]==occurrence_pins[1] or not all(hexpin(v) for v in (expected_pair_digest,expected_output_digest,expected_set_digest)):return hold
    if type(raw_set) is not bytes or len(raw_set)>1024 or sha256(raw_set).hexdigest()!=expected_set_digest or raw_set!=occurrence_set(occurrence_pins,expected_pair_digest,expected_output_digest):return hold
    result=check_occurrences(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest,raw_output,expected_output_digest,detached_reports,raw_occurrences,occurrence_pins)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_occurrence_set_match=True)
