"""Synthetic declared source token and independent content pin; no provenance proof."""
from hashlib import sha256
from wallet_gte_public_serialization import render_bytes
SOURCE="synthetic-local-public-marker-v1"
def render_pinned(raw,locale,source,expected_source,expected_digest):
    if type(raw) is not bytes or len(raw)>256 or type(source) is not str or type(expected_source) is not str or source!=SOURCE or expected_source!=SOURCE or type(expected_digest) is not str or sha256(raw).hexdigest()!=expected_digest:
        return render_bytes(None,locale)
    return render_bytes(raw,locale)
