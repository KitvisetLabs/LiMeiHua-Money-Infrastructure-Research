"""Synthetic wallet access evidence only; no token, identity, network or wallet."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Context:
    mode:str
    subject:str
    scope:str
    provider:str
    proof_state:str
    observed:int
    expires:int
    consent:bool
def classify(c, subject, scope, now):
    if not isinstance(c,Context) or not all(isinstance(x,str) for x in (subject,scope,c.mode,c.subject,c.scope,c.provider,c.proof_state)):
        return "unsupported"
    if c.mode!="fixture" or not subject.startswith("fixture-"):
        return "unsupported"
    if c.subject!=subject or c.scope!=scope:
        return "scope-mismatch"
    if c.consent is not True:
        return "consent-required"
    if c.provider!="independent-fixture":
        return "unverified"
    if c.proof_state=="unavailable":
        return "provider-unavailable"
    if c.proof_state!="observed":
        return "unverified"
    if any(type(v) is not int for v in [c.observed,c.expires,now]) or not c.observed<=now<c.expires:
        return "time-invalid"
    return "fixture-context-observed"
