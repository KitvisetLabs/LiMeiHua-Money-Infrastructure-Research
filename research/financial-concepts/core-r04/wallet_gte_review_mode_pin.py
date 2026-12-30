"""Synthetic mode binding; caller co-change does not prove authority."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_neutral_sample_labels import TRACE,VALID,public_sample
from wallet_gte_localized_neutral_stage import render
def mode_pin(mode,receiver_pin,validity_pin):
    return sha256(encode({"review_mode":mode,"receiver_scope":receiver_pin,"validity_scope_pin":validity_pin})).hexdigest()
def render_mode_pinned(raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode_pin,locale):
    if type(mode) is not str or mode not in (TRACE,VALID) or type(receiver_pin) is not str or len(receiver_pin)!=64 or type(validity_pin) is not str or len(validity_pin)!=64 or type(expected_mode_pin) is not str or mode_pin(mode,receiver_pin,validity_pin)!=expected_mode_pin:
        return render(None,locale)
    return public_sample(raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,mode,locale)
