"""Synthetic two-request manifest; no source authentication or authority."""
import json
from hashlib import sha256
from wallet_gte_public_serialization import encode,unique
from wallet_gte_current_receipt_context_bytes import render_context_bytes
from wallet_gte_localized_neutral_stage import render
REQUESTS=("fixture-a","fixture-b")
def render_manifest(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest,raw_context,request,expected_request,raw_manifest,manifest_digest):
    hold=dict(render(None,locale),continuity_verified=False)
    if type(request) is not str or request not in REQUESTS or type(expected_request) is not str or request!=expected_request:return hold
    if type(raw_manifest) is not bytes or len(raw_manifest)>512 or type(manifest_digest) is not str or sha256(raw_manifest).hexdigest()!=manifest_digest:return hold
    try:
        manifest=json.loads(raw_manifest.decode("ascii"),object_pairs_hook=unique)
        if type(manifest) is not dict or set(manifest)!=set(REQUESTS) or encode(manifest)!=raw_manifest:return hold
        if any(type(v) is not str or len(v)!=64 or any(c not in "0123456789abcdef" for c in v) for v in manifest.values()):return hold
        if len(set(manifest.values()))!=len(REQUESTS):return hold
    except (ValueError,TypeError,UnicodeError,RecursionError):return hold
    return render_context_bytes(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest,raw_context,manifest[request])
