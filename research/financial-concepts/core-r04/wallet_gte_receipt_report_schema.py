"""Strict report field allowlist for the fixed synthetic fixture, not provenance."""
import json
from wallet_gte_receipt_report_bytes import check_reports,LOCALES
from wallet_gte_localized_availability import FLAGS
from wallet_gte_sequential_localized_scope import METHOD
KEYS={"locale","status","label","observation_method","simultaneous_state_verified","sample_review_scope","continuity_verified","marker_validity_verified","synthetic_receipt_match","synthetic_observation_scope_match",*FLAGS}
def check_schema(observed,raw_expected,expected_digest,manifest_digest,raw_reports):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    result=check_reports(observed,raw_expected,expected_digest,manifest_digest,raw_reports)
    if not result["declared_observed_set_match"]:return hold
    for raw,locale in zip(raw_reports,LOCALES):
        report=json.loads(raw.decode("ascii"))
        if set(report)!=KEYS or report["locale"]!=locale or report["observation_method"]!=METHOD or any(report[k] is not False for k in FLAGS):return hold
    return dict(result,synthetic_report_schema_match=True)
