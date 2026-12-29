"""Offline campaign-period fixture classification, not actual eligibility."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Request:
    mode:str
    subject:str
    campaign:str
    period:str
    context_state:str
    consent:bool
    recipient_scope:tuple
def classify(r, requested, seen):
    if not isinstance(r,Request) or not isinstance(requested,tuple) or len(requested)!=3 or not isinstance(seen,(set,frozenset)):
        return "unsupported"
    if r.mode!="fixture" or not all(isinstance(x,str) and x.startswith("fixture-") for x in (r.subject,r.campaign,r.period)):
        return "unsupported"
    key=(r.subject,r.campaign,r.period)
    if key!=requested or r.recipient_scope!=(r.campaign,r.period):
        return "scope-mismatch"
    if r.consent is not True:
        return "consent-required"
    if r.context_state!="fixture-context-observed":
        return "unverified"
    if key in seen:
        return "fixture-period-already-observed"
    return "fixture-period-candidate"
