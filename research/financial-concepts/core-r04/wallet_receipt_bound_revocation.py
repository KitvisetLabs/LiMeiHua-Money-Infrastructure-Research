"""Synthetic revocation witness commitment independently bound to checkpoint bytes."""
import hashlib,hmac,json
from wallet_receipt_revocation import revocation_panel
from wallet_receipt_versioned_panel import render_versioned_status
_PIN="6166229e5e94286f85e53adbb2cac8c4d32565db14441f7d7ec64b4607b764f9"
def bound_revocation_panel(r,history,n,*,coverage,manifest_bytes,observed_tick,witness_bytes,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(witness_bytes) is not bytes or len(witness_bytes)>1024 or type(manifest_bytes) is not bytes or len(manifest_bytes)>1024:return hold()
    if not hmac.compare_digest(hashlib.sha256(witness_bytes).hexdigest(),_PIN):return hold()
    try: w=json.loads(witness_bytes.decode("ascii"))
    except (UnicodeError,ValueError):return hold()
    if type(w) is not list or len(w)!=8 or w[:2]!=["lmh-revocation-fixture",1]:return hold()
    if not hmac.compare_digest(hashlib.sha256(manifest_bytes).hexdigest(),w[7]):return hold()
    return revocation_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,observed_tick=observed_tick,revocation_witness=tuple(w[2:7]),locale=locale)
