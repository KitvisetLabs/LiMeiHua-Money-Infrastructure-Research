import json
from hashlib import sha256
from wallet_gte_r446_capsule_decl_file_meta import check_meta446
def decl447(stat,prior,role):
    return json.dumps({"scope":"fictional-capsule-stat-declaration-v447","stat":stat,"prior":prior,"role":role},sort_keys=True,separators=(",",":")).encode()
def check_decl447(where,expected,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(raw) is not bytes or len(raw)>1024 or sha256(raw).hexdigest()!=pin:return hold
    if type(file_pin) is not str or len(file_pin)!=64 or file_pin!=args[4]:return hold
    if raw!=decl447(expected,file_pin,"fictional-independent-capsule-stat-declaration"):return hold
    r=check_meta446(where,expected,*args)
    return dict(r,synthetic_decl447_match=True) if r["declared_observed_set_match"] else hold
