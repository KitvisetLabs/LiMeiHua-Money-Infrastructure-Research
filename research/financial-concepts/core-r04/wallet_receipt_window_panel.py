"""Synthetic same-window evidence availability is independent of sequential capture."""
from wallet_receipt_captured_origin import captured_origin_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=("fixture-window-evidence","fixture-review-a",3,"fixture-observed")
def window_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,fixture_path,anchor_path,origin_evidence,claimed_pins,window_evidence,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(window_evidence) is not tuple or len(window_evidence)!=len(_EXPECTED) or any(type(a) is not type(b) or a!=b for a,b in zip(window_evidence,_EXPECTED)):return hold()
    return captured_origin_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,fixture_path=fixture_path,anchor_path=anchor_path,origin_evidence=origin_evidence,claimed_pins=claimed_pins,locale=locale)
