"""Synthetic trace consistency is separate from marker validity."""
from hashlib import sha256
from wallet_gte_public_serialization import encode,render_bytes
from wallet_gte_trace_receiver_context import render_scoped
from wallet_gte_localized_neutral_stage import render
VALIDITY_SCOPE="canonical-neutral-marker-each-sample"
def validity_pin(receiver_pin,validity_scope):
    return sha256(encode({"receiver_scope":receiver_pin,"validity_scope":validity_scope})).hexdigest()
def render_validated(raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,expected_validity,locale):
    hold=render(None,locale)
    if type(validity_scope) is not str or validity_scope!=VALIDITY_SCOPE or type(receiver_pin) is not str or type(expected_validity) is not str or validity_pin(receiver_pin,validity_scope)!=expected_validity:
        return hold
    trace=render_scoped(rows,coverage,count,digest,purpose,version,receiver_pin,locale)
    if trace["status"]!="sequential-local-observations-match" or type(raws) is not list or len(raws)!=count:
        return hold
    for raw,row in zip(raws,rows):
        if type(raw) is not bytes or len(raw)>256 or sha256(raw).hexdigest()!=row[1] or render_bytes(raw,locale)["status"]!="sequential-local-observations-match":
            return hold
    return trace
