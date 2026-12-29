"""Independent declared clock sequence ordinal coverage, not durable completeness."""
from wallet_receipt_clock_sequence import clock_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED_ORDINALS=(1,2,3)
def coverage_clock_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_records,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(clock_records) is not tuple or len(clock_records)!=len(_EXPECTED_ORDINALS):return hold()
    items=[]
    for ordinal,row in zip(_EXPECTED_ORDINALS,clock_records):
        if type(row) is not tuple or len(row)!=3 or type(row[0]) is not int or row[0]!=ordinal:return hold()
        items.append(row[1:])
    return clock_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_evidence=tuple(items),locale=locale)
