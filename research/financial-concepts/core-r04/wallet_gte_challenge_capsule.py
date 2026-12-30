"""Exact synthetic challenge label binds trace bytes, not a secure nonce or time."""
import json
from wallet_retrieval_persisted_receipt import canonical
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_trace_capsule_digest import expected_trace,capsule_bytes,evaluate_capsule
CHALLENGES=("fixture-challenge-A","fixture-challenge-B")
def challenge_bytes(trace,md,challenge):
    if type(challenge) is not str or challenge not in CHALLENGES:return None
    return canonical(dict(version=1,scope="synthetic-challenge-trace",challenge=challenge,manifest_digest=md,trace=trace)).encode("utf-8")
def evaluate_challenge(capsule,pin,g,independent_challenge):
    raw=manifest_bytes(g)
    if raw is None or type(independent_challenge) is not str or independent_challenge not in CHALLENGES:return evaluate_capsule(None,None,g)
    md=digest_bytes(raw);expected=challenge_bytes(expected_trace(g),md,independent_challenge)
    if type(capsule) is not bytes or type(pin) is not str or capsule!=expected or pin!=digest_bytes(expected) or digest_bytes(capsule)!=pin:return evaluate_capsule(None,None,g)
    t=json.loads(capsule)["trace"];inner=capsule_bytes(t,md)
    return evaluate_capsule(inner,digest_bytes(inner),g)
