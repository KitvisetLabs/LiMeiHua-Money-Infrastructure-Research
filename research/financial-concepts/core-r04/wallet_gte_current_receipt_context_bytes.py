"""Bounded canonical synthetic expected context bytes, not trusted authority."""
import json
from hashlib import sha256
from wallet_gte_public_serialization import encode,unique
from wallet_gte_current_receipt_lifecycle import render_context
from wallet_gte_localized_neutral_stage import render

def render_context_bytes(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest,raw_context,expected_context_digest):
    hold=dict(render(None,locale),continuity_verified=False)
    if type(raw_context) is not bytes or len(raw_context)>256 or type(expected_context_digest) is not str or sha256(raw_context).hexdigest()!=expected_context_digest:return hold
    try:
        context=json.loads(raw_context.decode("ascii"),object_pairs_hook=unique)
        if encode(context)!=raw_context:return hold
    except (ValueError,TypeError,UnicodeError,RecursionError):return hold
    return render_context(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest,context)
