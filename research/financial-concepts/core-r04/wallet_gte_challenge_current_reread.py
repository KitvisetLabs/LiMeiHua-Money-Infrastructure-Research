"""Current local sequential reread comparison, no trusted freshness or authority."""
from wallet_gte_challenge_evidence_scope import project_challenge_evidence
from wallet_gte_verified_ordinal_trace import capture_verified_trace
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_challenge_capsule import challenge_bytes
def compare_with_local_reread(capsule,pin,g,challenge,pair,anchor,selector,declaration):
    out=project_challenge_evidence(capsule,pin,g,challenge)
    out["local_sequential_reread_match"]=False
    if not out["challenge_bytes_match"]:return out
    raw=manifest_bytes(g)
    trace=capture_verified_trace(pair,anchor,selector,declaration,g)
    fresh=challenge_bytes(trace,digest_bytes(raw),challenge)
    if fresh==capsule:
        out["status"]="challenge-and-local-sequential-reread-match"
        out["local_sequential_reread_match"]=True
    else:out["status"]="local-evidence-unavailable"
    return out
