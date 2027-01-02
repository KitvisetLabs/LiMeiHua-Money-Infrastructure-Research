import json
from hashlib import sha256
from wallet_gte_r455_capsule_decl_file_meta import check_meta455
def decl456(stat,prior,role):
    return json.dumps({"scope":"fictional-capsule-stat-declaration-v456","stat":stat,"prior":prior,"role":role},sort_keys=True,separators=(",",":")).encode()
def check_decl456(where,expected,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(raw) is not bytes or len(raw)>1024 or sha256(raw).hexdigest()!=pin:return hold
    if type(file_pin) is not str or len(file_pin)!=64 or file_pin!=args[4]:return hold
    if raw!=decl456(expected,file_pin,"fictional-independent-capsule-stat-declaration"):return hold
    r=check_meta455(where,expected,*args)
    return dict(r,synthetic_decl456_match=True) if r["declared_observed_set_match"] else hold
