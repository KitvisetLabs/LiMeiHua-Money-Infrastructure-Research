"""Synthetic policy/report envelope; review scope is not recipient authority."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_report_schema_policy import check_policy
SCOPES=("fixture-review-a","fixture-review-b")
def envelope(scope,policy_digest,report_digest,manifest_digest):
    return encode({"scope":scope,"policy_digest":policy_digest,"report_set_digest":report_digest,"manifest_digest":manifest_digest})
def check_envelope(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,scope,expected_scope,raw_envelope,expected_envelope_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(scope) is not str or scope not in SCOPES or type(expected_scope) is not str or scope!=expected_scope:return hold
    if not all(hexpin(v) for v in (expected_digest,manifest_digest,expected_policy_digest,expected_envelope_digest)):return hold
    if type(raw_envelope) is not bytes or len(raw_envelope)>512 or sha256(raw_envelope).hexdigest()!=expected_envelope_digest or raw_envelope!=envelope(scope,expected_policy_digest,expected_digest,manifest_digest):return hold
    result=check_policy(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_policy_report_envelope_match=True)
