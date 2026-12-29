"""Independent static window bytes bind origin roles and pins, not concurrency."""
import hashlib,hmac,json
from wallet_receipt_window_panel import window_panel
from wallet_receipt_versioned_panel import render_versioned_status
_PIN="db4b6a013c7195b7c4d802e3328261df6cc3d9eee211712d5088787feca37873"
def window_content_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,fixture_path,anchor_path,origin_evidence,claimed_pins,window_bytes,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(window_bytes) is not bytes or len(window_bytes)>1024 or not hmac.compare_digest(hashlib.sha256(window_bytes).hexdigest(),_PIN):return hold()
    try:w=json.loads(window_bytes.decode("ascii"))
    except (UnicodeError,ValueError):return hold()
    if type(w) is not list or len(w)!=9 or w[:2]!=["lmh-window-fixture",1]:return hold()
    if type(origin_evidence) is not tuple or origin_evidence!=("fixture-origin-review",w[5],w[6],w[2],w[3]):return hold()
    if type(claimed_pins) is not tuple or claimed_pins!=tuple(w[7:9]):return hold()
    return window_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,fixture_path=fixture_path,anchor_path=anchor_path,origin_evidence=origin_evidence,claimed_pins=claimed_pins,window_evidence=("fixture-window-evidence",w[2],w[3],w[4]),locale=locale)
