import json
from hashlib import sha256
from wallet_gte_r485_capsule_decl_file_meta import check_meta485
def decl486(stat,prior,role):
    return json.dumps({"scope":"fictional-capsule-stat-declaration-v486","stat":stat,"prior":prior,"role":role},sort_keys=True,separators=(",",":")).encode()
def check_decl486(where,expected,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(raw) is not bytes or len(raw)>1024 or sha256(raw).hexdigest()!=pin:return hold
    if type(file_pin) is not str or len(file_pin)!=64 or file_pin!=args[4]:return hold
    if raw!=decl486(expected,file_pin,"fictional-independent-capsule-stat-declaration"):return hold
    r=check_meta485(where,expected,*args)
    return dict(r,synthetic_decl486_match=True) if r["declared_observed_set_match"] else hold
