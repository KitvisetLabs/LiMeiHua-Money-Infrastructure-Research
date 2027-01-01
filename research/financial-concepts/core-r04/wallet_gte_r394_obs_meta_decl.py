"""Synthetic independent current metadata declaration, no authority."""
import json
from hashlib import sha256
from wallet_gte_r393_obs_decl_file_meta import check_meta393
def decl394(stat,prior,role):
    return json.dumps({"scope":"fixture-observation-metadata-artifact-declaration-stat","stat":stat,"prior":prior,"role":role},sort_keys=True,separators=(",",":")).encode()
def check_decl394(where,expected,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(raw) is not bytes or len(raw)>1024 or type(pin) is not str or sha256(raw).hexdigest()!=pin:return hold
    if type(file_pin) is not str or len(file_pin)!=64 or file_pin!=args[4]:return hold
    if raw!=decl394(expected,file_pin,"fictional-independent-observation-metadata-artifact-declaration-stat"):return hold
    r=check_meta393(where,expected,*args)
    return dict(r,synthetic_decl394_match=True) if r["declared_observed_set_match"] else hold
