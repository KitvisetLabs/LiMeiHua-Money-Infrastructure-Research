"""Independent current-state fixture gate; no external trust or real authority."""
from wallet_receipt_clock_content import clock_content_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED_CURRENT=("fixture-current", "fixture-review-a",3,18,"not-revoked","53141df24792d2ecf1c6a578d182948cbcb6888f25267fe1623506721f345857")
def current_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,current_evidence,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(current_evidence) is not tuple or len(current_evidence)!=len(_EXPECTED_CURRENT):return hold()
    if any(type(a) is not type(b) or a!=b for a,b in zip(current_evidence,_EXPECTED_CURRENT)):return hold()
    return clock_content_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,locale=locale)
