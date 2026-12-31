"""Check canonical synthetic report bytes against declared set; not trusted history."""
import json
from hashlib import sha256
from wallet_gte_public_serialization import encode,unique
from wallet_gte_receipt_observed_set import check_set
from wallet_gte_current_evidence_class import LABELS
from wallet_gte_neutral_sample_labels import VALID
LOCALES=("en","th","en")
def check_reports(observed,raw_expected,expected_digest,manifest_digest,raw_reports):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if not check_set(observed,raw_expected,expected_digest,manifest_digest)["declared_observed_set_match"] or type(raw_reports) is not list or len(raw_reports)!=3:return hold
    for entry,raw,locale in zip(observed,raw_reports,LOCALES):
        if type(raw) is not bytes or len(raw)>2048 or sha256(raw).hexdigest()!=entry["report_digest"]:return hold
        try:
            report=json.loads(raw.decode("ascii"),object_pairs_hook=unique)
            if type(report) is not dict or encode(report)!=raw:return hold
            if report.get("status")!="sequential-local-observations-match" or report.get("label")!=LABELS[locale][VALID] or report.get("sample_review_scope")!=VALID:return hold
            if any(report.get(k) is not True for k in ("marker_validity_verified","synthetic_receipt_match","synthetic_observation_scope_match")) or any(report.get(k) is not False for k in ("continuity_verified","simultaneous_state_verified")):return hold
        except (ValueError,TypeError,UnicodeError,RecursionError):return hold
    return {"declared_observed_set_match":True,"current_report_bytes_match":True,"continuity_verified":False}
