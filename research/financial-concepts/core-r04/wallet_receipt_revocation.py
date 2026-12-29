"""Separate synthetic revocation witness; unknown or stale evidence never review."""
from wallet_receipt_checkpoint_digest import digest_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=("fixture-review-a",3,"not-revoked",12,18)
def revocation_panel(r,history,n,*,coverage,manifest_bytes,observed_tick,revocation_witness,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(revocation_witness) is not tuple or len(revocation_witness)!=len(_EXPECTED):return hold()
    if any(type(a) is not type(b) or a!=b for a,b in zip(revocation_witness,_EXPECTED)):return hold()
    if type(observed_tick) is not int or not _EXPECTED[3]<=observed_tick<=_EXPECTED[4]:return hold()
    return digest_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,observed_tick=observed_tick,locale=locale)
