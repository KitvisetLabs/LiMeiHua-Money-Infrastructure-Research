"""Read-only synthetic file state must match independent expectation; neutral output."""
from wallet_receipt_current_file_fixture import read_original_fixture
from wallet_receipt_current_evidence import current_panel
from wallet_receipt_versioned_panel import render_versioned_status
def file_current_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,fixture_path,independent_current,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    try: observed=read_original_fixture(fixture_path)
    except (OSError,ValueError,TypeError):return hold()
    if observed is None or type(independent_current) is not tuple or len(observed)!=len(independent_current):return hold()
    if any(type(a) is not type(b) or a!=b for a,b in zip(observed,independent_current)):return hold()
    return current_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,current_evidence=independent_current,locale=locale)
