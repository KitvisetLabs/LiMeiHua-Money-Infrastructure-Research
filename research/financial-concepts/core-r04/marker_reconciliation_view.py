"""Synthetic marker reconciliation view; read only, no actual action."""
import sqlite3
def inspect(reader,primary):
    result={"state":"unavailable-review","retry_authorized":False,"actual_delivery_verified":False,"actual_payment_verified":False}
    if primary not in ("accepted","reserved"):return result
    try:
        r=reader()
    except (sqlite3.Error,TypeError,AttributeError):
        return result
    keys=(primary,"pending","missing","orphan","invalid_marker")
    if not isinstance(r,dict) or any(type(r.get(k)) is not int or r[k]<0 for k in keys):
        result["state"]="malformed-review";return result
    p,n,missing,orphan,invalid=(r[k] for k in keys)
    if missing>p or orphan>n or invalid>n or p-missing!=n-orphan:
        result["state"]="malformed-review";return result
    if missing or orphan or invalid:
        result["state"]="inconsistent-review";return result
    result["state"]="fixture-pairs-observed" if p else "empty-review"
    return result
