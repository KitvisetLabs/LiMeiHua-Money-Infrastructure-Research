"""Independent synthetic clock sequence content digest, scope and witness binding."""
import hashlib,hmac,json
from wallet_receipt_clock_coverage import coverage_clock_panel
from wallet_receipt_versioned_panel import render_versioned_status
_PIN="53141df24792d2ecf1c6a578d182948cbcb6888f25267fe1623506721f345857"
def clock_content_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if any(type(x) is not bytes or len(x)>1024 for x in (manifest_bytes,witness_bytes,clock_bytes)):return hold()
    if not hmac.compare_digest(hashlib.sha256(clock_bytes).hexdigest(),_PIN):return hold()
    try: a=json.loads(clock_bytes.decode("ascii"))
    except (UnicodeError,ValueError):return hold()
    if type(a) is not list or len(a)!=7 or a[:4]!=["lmh-clock-fixture",1,"fixture-review-a",3]:return hold()
    if not hmac.compare_digest(hashlib.sha256(manifest_bytes).hexdigest(),a[4]) or not hmac.compare_digest(hashlib.sha256(witness_bytes).hexdigest(),a[5]):return hold()
    if type(a[6]) is not list or any(type(x) is not list for x in a[6]):return hold()
    return coverage_clock_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_records=tuple(tuple(x) for x in a[6]),locale=locale)
