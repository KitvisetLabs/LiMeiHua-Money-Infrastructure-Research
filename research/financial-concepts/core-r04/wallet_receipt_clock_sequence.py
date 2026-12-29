"""Bounded offline monotone observation sequence, independent fixture baseline."""
from wallet_receipt_bound_revocation import bound_revocation_panel
from wallet_receipt_versioned_panel import render_versioned_status
_FLOOR=14
def clock_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_evidence,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(clock_evidence) is not tuple or not 1<=len(clock_evidence)<=16:return hold()
    previous=_FLOOR
    for observation in clock_evidence:
        if type(observation) is not tuple or len(observation)!=2:return hold()
        status,tick=observation
        if type(status) is not str or status!="fixture-observed" or type(tick) is not int or not previous<=tick<=18:return hold()
        previous=tick
    return bound_revocation_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,observed_tick=previous,witness_bytes=witness_bytes,locale=locale)
