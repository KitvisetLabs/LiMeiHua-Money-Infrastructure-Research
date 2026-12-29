"""Independent synthetic anchor file must be distinct from mutable file."""
from pathlib import Path
from wallet_receipt_current_file_fixture import read_original_fixture
from wallet_receipt_file_current_panel import file_current_panel
from wallet_receipt_versioned_panel import render_versioned_status
def dual_file_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,fixture_path,anchor_path,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    try:
        p,a=Path(fixture_path),Path(anchor_path)
        if p.samefile(a):return hold()
        expected=read_original_fixture(a)
    except (OSError,TypeError,ValueError):return hold()
    return file_current_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,fixture_path=p,independent_current=expected,locale=locale)
