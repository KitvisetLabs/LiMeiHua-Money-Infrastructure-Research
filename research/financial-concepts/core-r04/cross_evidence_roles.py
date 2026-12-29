"""Offline referenced evidence class matrix; labels not remote verification."""
from cross_evidence_review import compare_review
AISU_PIN="8d5da4019a753fc6cf8fc4c934e5f5bfac121347"
LM_STAGE_PIN="0cbc069734da5b135722e2ee7a9e49fccf116a85"
_ROLE={"local-ledger-shape","peer-review-shape","historical-request","receipt-assertion","unknown"}
def classify_claim(role,pin):
    if type(role) is not str or role not in _ROLE or type(pin) is not str:return "hold"
    if role in ("historical-request","receipt-assertion") and pin==LM_STAGE_PIN:return "document-role-only"
    if role=="peer-review-shape" and pin==AISU_PIN:return "peer-review-shape-only"
    if role=="local-ledger-shape":return "local-fixture-only"
    return "hold"
def referenced_compare(ledger,peer,*,expected_context,peer_role,peer_pin):
    candidate=compare_review(ledger,peer,expected_context=expected_context)
    # A pin is an allowlisted source label, not evidence of actual retrieval or identity.
    if classify_claim(peer_role,peer_pin)!="peer-review-shape-only":candidate["state"]="hold"
    return candidate
