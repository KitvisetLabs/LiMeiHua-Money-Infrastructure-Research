"""Synthetic canonical generation/mode declaration, not trusted time."""
import json
from hashlib import sha256
from wallet_gte_public_serialization import encode,unique
from wallet_gte_review_mode_pin import render_mode_pinned
from wallet_gte_localized_neutral_stage import render
def declaration(generation,pin):
    return encode({"generation":generation,"mode_pin":pin})
def render_generated(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,locale):
    hold=render(None,locale)
    if type(expected_generation) is not int or not 1<=expected_generation<=1000000 or type(expected_digest) is not str:return hold
    try:
        with open(path,"rb") as f:raw=f.read(257)
        if len(raw)>256 or sha256(raw).hexdigest()!=expected_digest:return hold
        obj=json.loads(raw.decode("ascii"),object_pairs_hook=unique)
        if type(obj) is not dict or set(obj)!={"generation","mode_pin"} or encode(obj)!=raw or type(obj["generation"]) is not int or obj["generation"]!=expected_generation or type(obj["mode_pin"]) is not str or len(obj["mode_pin"])!=64:return hold
    except (OSError,TypeError,ValueError,UnicodeError,RecursionError):return hold
    return render_mode_pinned(raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,obj["mode_pin"],locale)
