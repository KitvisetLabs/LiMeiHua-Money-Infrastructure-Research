"""Synthetic occurrence label binds output bytes to declared slot, not origin."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_sample_output_bytes import check_output_bytes
def occurrence(index,declaration_digest,pair_digest,output_digest,report):
    return encode({"scope":"synthetic-output-occurrence","index":index,"declaration_digest":declaration_digest,"pair_digest":pair_digest,"output_set_digest":output_digest,"report_digest":sha256(report).hexdigest()})
def check_occurrences(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest,raw_output,expected_output_digest,detached_reports,raw_occurrences,occurrence_pins):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(raw_occurrences) is not list or len(raw_occurrences)!=2 or type(occurrence_pins) is not list or len(occurrence_pins)!=2 or not all(hexpin(v) for v in occurrence_pins) or occurrence_pins[0]==occurrence_pins[1]:return hold
    result=check_output_bytes(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest,raw_output,expected_output_digest,detached_reports)
    if not result["declared_observed_set_match"]:return hold
    for i,(raw,pin,decl,report) in enumerate(zip(raw_occurrences,occurrence_pins,declaration_pins,detached_reports),1):
        if type(raw) is not bytes or len(raw)>1024 or sha256(raw).hexdigest()!=pin or raw!=occurrence(i,decl,expected_pair_digest,expected_output_digest,report):return hold
    return dict(result,synthetic_output_occurrences_match=True)
