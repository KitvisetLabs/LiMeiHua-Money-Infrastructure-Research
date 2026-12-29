"""Canonical independent checkpoint digest with exact typed schema, no trust claim."""
import hashlib,hmac,json
from wallet_receipt_checkpoint_manifest import manifest_panel,_EXPECTED
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED_DIGEST="276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"
def digest_panel(r,history,n,*,coverage,manifest_bytes,observed_tick,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(manifest_bytes) is not bytes or len(manifest_bytes)>1024:return hold()
    if not hmac.compare_digest(hashlib.sha256(manifest_bytes).hexdigest(),_EXPECTED_DIGEST):return hold()
    try: m=json.loads(manifest_bytes.decode("ascii"))
    except (ValueError,UnicodeError):return hold()
    if type(m) is not list:return hold()
    return manifest_panel(r,history,n,coverage=coverage,manifest=tuple(m),observed_tick=observed_tick,locale=locale)
