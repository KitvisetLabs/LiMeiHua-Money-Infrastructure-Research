"""Offline synthetic file-backed review declaration checked against independent bytes pin."""
from hashlib import sha256
from wallet_gte_review_mode_pin import render_mode_pinned
from wallet_gte_localized_neutral_stage import render
def render_durable(path,expected_file_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,locale):
    hold=render(None,locale)
    if type(expected_file_digest) is not str:return hold
    try:
        with open(path,"rb") as handle:raw=handle.read(65)
        if len(raw)!=64 or sha256(raw).hexdigest()!=expected_file_digest:return hold
        pin=raw.decode("ascii")
        if any(c not in "0123456789abcdef" for c in pin):return hold
    except (OSError,TypeError,ValueError,UnicodeError):return hold
    return render_mode_pinned(raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,pin,locale)
