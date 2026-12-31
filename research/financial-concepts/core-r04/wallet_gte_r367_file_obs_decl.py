"""Canonical synthetic named file observation declaration."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_r366_stat_meta_file_obs import check_file_obs366
def obs_decl367(meta,file_pin,role):
    return encode({"scope":"synthetic-stat-meta-file-observation","metadata":list(meta),"file_digest":file_pin,"role":role})
def check_obs_decl367(where,meta,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not all(hexpin(x) for x in (file_pin,pin)) or type(raw) is not bytes or len(raw)>1024:return hold
    if sha256(raw).hexdigest()!=pin or raw!=obs_decl367(meta,file_pin,"fixture-stat-metadata-declaration-file"):return hold
    if len(args)<5 or args[4]!=file_pin:return hold
    r=check_file_obs366(where,meta,*args)
    return dict(r,synthetic_obs_decl367_match=True) if r["declared_observed_set_match"] else hold
