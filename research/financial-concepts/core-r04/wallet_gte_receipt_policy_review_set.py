"""Ordered synthetic review-set fixture; no trusted audit log or authority."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_policy_report_envelope import check_envelope,SCOPES
from wallet_gte_receipt_observed_set import hexpin
def review_set(pins):
    return encode([{"scope":scope,"envelope_digest":pin} for scope,pin in zip(SCOPES,pins)])
def check_review_set(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,raw_envelopes,pins,raw_reviews,expected_reviews_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(raw_envelopes) is not list or len(raw_envelopes)!=2 or type(pins) is not list or len(pins)!=2 or not all(hexpin(v) for v in pins) or pins[0]==pins[1]:return hold
    if type(raw_reviews) is not bytes or len(raw_reviews)>512 or not hexpin(expected_reviews_digest) or sha256(raw_reviews).hexdigest()!=expected_reviews_digest or raw_reviews!=review_set(pins):return hold
    results=[]
    for scope,raw,pin in zip(SCOPES,raw_envelopes,pins):
        result=check_envelope(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,scope,scope,raw,pin)
        if not result["declared_observed_set_match"]:return hold
        results.append(result)
    if results[0]!=results[1]:return hold
    return dict(results[0],synthetic_review_set_match=True)
