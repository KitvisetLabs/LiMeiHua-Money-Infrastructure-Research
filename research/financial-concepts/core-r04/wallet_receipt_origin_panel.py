"""Independent synthetic origin scope gate; distinct files alone not provenance."""
from wallet_receipt_dual_file_panel import dual_file_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=("fixture-origin-review","fixture-mutable-a","fixture-anchor-b","fixture-review-a",3)
def origin_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,fixture_path,anchor_path,origin_evidence,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(origin_evidence) is not tuple or len(origin_evidence)!=len(_EXPECTED):return hold()
    if any(type(a) is not type(b) or a!=b for a,b in zip(origin_evidence,_EXPECTED)):return hold()
    return dual_file_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,fixture_path=fixture_path,anchor_path=anchor_path,locale=locale)
