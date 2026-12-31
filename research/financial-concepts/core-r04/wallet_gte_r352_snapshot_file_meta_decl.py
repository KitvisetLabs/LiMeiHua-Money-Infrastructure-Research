"""Canonical scoped declaration for synthetic file metadata."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_r351_snapshot_file_meta import check_file_meta
def file_meta_declaration(meta,file_pin,role):
    return encode({"scope":"synthetic-snapshot-file-meta","file_digest":file_pin,"role":role,"metadata":list(meta)})
def check_file_meta_declaration(path,meta,file_pin,raw,pin,*args):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(meta) is not tuple or len(meta)!=4 or any(type(n) is not int or not 0<=n<2**64 for n in meta):return hold
    if not all(hexpin(x) for x in (file_pin,pin)) or type(raw) is not bytes or len(raw)>1024:return hold
    if sha256(raw).hexdigest()!=pin or raw!=file_meta_declaration(meta,file_pin,"fixture-current-snapshot-metadata-declaration"):return hold
    if len(args)<5 or args[4]!=file_pin:return hold
    r=check_file_meta(path,meta,*args)
    return dict(r,synthetic_file_meta_declaration_match=True) if r["declared_observed_set_match"] else hold
