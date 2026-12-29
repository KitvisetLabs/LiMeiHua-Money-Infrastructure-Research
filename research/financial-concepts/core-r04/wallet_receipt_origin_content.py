"""Role-separated synthetic origin content commitments; not provenance authentication."""
import hashlib,hmac,json
from wallet_receipt_current_file_fixture import read_original_fixture
from wallet_receipt_origin_panel import origin_panel
from wallet_receipt_versioned_panel import render_versioned_status
_PINS=("360576ede0bf11015e684fc2be3972866b6b10cff2f2d6afff6c3c3caf921f87","d77a15c357dc91d9b8b0823def2f2e207b3db9cdbcce030fc13eaf293f416e19")
def content_digest(state,origin,role):
    return hashlib.sha256(json.dumps(["lmh-origin-fixture",1,origin,role,state],separators=(",",":"),ensure_ascii=True).encode("ascii")).hexdigest()
def origin_content_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,fixture_path,anchor_path,origin_evidence,claimed_pins,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(claimed_pins) is not tuple or claimed_pins!=_PINS or any(type(p) is not str for p in claimed_pins):return hold()
    try:states=(read_original_fixture(fixture_path),read_original_fixture(anchor_path))
    except (OSError,ValueError,TypeError):return hold()
    for row,o,role,pin in zip(states,("fixture-mutable-a","fixture-anchor-b"),("mutable","anchor"),_PINS):
        if row is None or not hmac.compare_digest(content_digest(row,o,role),pin):return hold()
    return origin_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,fixture_path=fixture_path,anchor_path=anchor_path,origin_evidence=origin_evidence,locale=locale)
