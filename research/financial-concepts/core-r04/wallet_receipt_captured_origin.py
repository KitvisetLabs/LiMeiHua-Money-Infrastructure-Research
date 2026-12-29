"""Single captured row per synthetic file; no repeated read for downstream review."""
from pathlib import Path
import hmac
from wallet_receipt_origin_content import content_digest,_PINS
from wallet_receipt_origin_panel import _EXPECTED
from wallet_receipt_current_file_fixture import read_original_fixture
from wallet_receipt_current_evidence import current_panel
from wallet_receipt_versioned_panel import render_versioned_status
def captured_origin_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,fixture_path,anchor_path,origin_evidence,claimed_pins,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(origin_evidence) is not tuple or len(origin_evidence)!=len(_EXPECTED) or any(type(a) is not type(b) or a!=b for a,b in zip(origin_evidence,_EXPECTED)):return hold()
    if type(claimed_pins) is not tuple or claimed_pins!=_PINS:return hold()
    try:
        p,a=Path(fixture_path),Path(anchor_path)
        if p.samefile(a):return hold()
        before=tuple((st.st_dev,st.st_ino) for st in (p.stat(),a.stat()))
        states=tuple(read_original_fixture(x) for x in (p,a))
        after=tuple((st.st_dev,st.st_ino) for st in (p.stat(),a.stat()))
    except (OSError,ValueError,TypeError):return hold()
    if before[0]==before[1] or before!=after or states[0] is None or states[0]!=states[1]:return hold()
    for row,o,role,pin in zip(states,("fixture-mutable-a","fixture-anchor-b"),("mutable","anchor"),_PINS):
        if not hmac.compare_digest(content_digest(row,o,role),pin):return hold()
    return current_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,current_evidence=states[1],locale=locale)
