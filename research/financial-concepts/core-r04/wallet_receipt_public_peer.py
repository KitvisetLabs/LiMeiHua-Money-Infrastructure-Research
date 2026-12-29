"""Public neutral status; private synthetic peer diagnostic never exported."""
from wallet_receipt_peer_comparison import peer_comparison
from wallet_receipt_versioned_panel import render_versioned_status
_KEYS={"naive_peer_agreement_marker","strict_local_review_marker","actual_action","real_transfer","identity_verified"}
def public_peer_status(diagnostic,locale=None):
    state="unavailable"
    if type(diagnostic) is dict and set(diagnostic)==_KEYS and all(type(v) is bool for v in diagnostic.values()) and not any(diagnostic[k] for k in ("actual_action","real_transfer","identity_verified")):
        if diagnostic["strict_local_review_marker"] and diagnostic["naive_peer_agreement_marker"]:state="fixture-versioned-commitment-review-only"
        elif not diagnostic["strict_local_review_marker"]:state="freshness-hold"
    return render_versioned_status({"state":state,"real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
def public_peer_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,left_snapshot,right_snapshot,independent_snapshot,locale=None):
    diagnostic=peer_comparison(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,left_snapshot=left_snapshot,right_snapshot=right_snapshot,independent_snapshot=independent_snapshot,locale=locale)
    return public_peer_status(diagnostic,locale)
