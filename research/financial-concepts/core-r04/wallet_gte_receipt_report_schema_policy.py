"""Pinned synthetic report schema policy; no authority or trusted provenance."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_report_schema import check_schema,KEYS
from wallet_gte_receipt_report_bytes import LOCALES
from wallet_gte_localized_availability import FLAGS
from wallet_gte_sequential_localized_scope import METHOD
def policy():
    return {"version":1,"scope":"synthetic-current-report-schema","keys":sorted(KEYS),"false_flags":sorted(FLAGS),"locale_order":list(LOCALES),"method":METHOD}
def check_policy(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(raw_policy) is not bytes or len(raw_policy)>2048 or type(expected_policy_digest) is not str or sha256(raw_policy).hexdigest()!=expected_policy_digest or raw_policy!=encode(policy()):return hold
    result=check_schema(observed,raw_expected,expected_digest,manifest_digest,raw_reports)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_schema_policy_match=True)
