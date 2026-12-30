"""Ordered local callback observations; integer ordinals are not a clock."""
from wallet_gte_full_scope_manifest import ROLES
from wallet_gte_manifest_digest_scope import project_digest_scope
def ordinal_trace(readers):
    if type(readers) is not dict or set(readers)!=set(ROLES):return None
    trace=[]
    for i,role in enumerate(ROLES):
        trace.append(dict(role=role,start=2*i+1,end=2*i+2,value=readers[role]()))
    return trace
def project_ordinal_trace(trace,raw,digest,g):
    obs=None
    if type(trace) is list and len(trace)==len(ROLES):
        if all(type(r) is dict and set(r)=={"role","start","end","value"} and r["role"]==role and type(r["start"]) is int and type(r["end"]) is int and r["start"]==2*i+1 and r["end"]==2*i+2 for i,(role,r) in enumerate(zip(ROLES,trace))):
            obs={r["role"]:r["value"] for r in trace}
    out=project_digest_scope(obs,raw,digest,g)
    out.update(ordinal_trace_complete=obs is not None,trusted_time_verified=False)
    return out
