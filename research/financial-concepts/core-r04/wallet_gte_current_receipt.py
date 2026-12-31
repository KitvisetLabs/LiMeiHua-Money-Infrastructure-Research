"""Synthetic current evidence receipt, not an authenticated or historical receipt."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_current_evidence_class import render_evidence
from wallet_gte_localized_neutral_stage import render
def receipt_bytes(result,generation,declared_digest,trace_digest,locale):
    return encode({"scope":"current-synthetic-evidence","generation":generation,"declaration_digest":declared_digest,"trace_digest":trace_digest,"locale":locale,"mode":result["sample_review_scope"],"label":result["label"],"marker_validity_verified":result["marker_validity_verified"],"continuity_verified":False})
def render_receipt(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest):
    hold=dict(render(None,locale),continuity_verified=False)
    if type(expected_receipt_digest) is not str or len(expected_receipt_digest)!=64:return hold
    current=render_evidence(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale)
    if current["status"]!="sequential-local-observations-match":return hold
    receipt=receipt_bytes(current,expected_generation,expected_digest,digest,locale)
    if sha256(receipt).hexdigest()!=expected_receipt_digest:return hold
    return dict(current,synthetic_receipt_match=True)
