"""Public challenge evidence scope: byte match does not establish a fresh read."""
from wallet_gte_challenge_capsule import evaluate_challenge
def project_challenge_evidence(capsule,pin,g,challenge):
    out=evaluate_challenge(capsule,pin,g,challenge)
    matched=out["status"]=="sequential-local-observations-match"
    if matched:out["status"]="challenge-bytes-match-only"
    return dict(out,challenge_bytes_match=matched,fresh_capture_verified=False,challenge_response_authenticated=False)
