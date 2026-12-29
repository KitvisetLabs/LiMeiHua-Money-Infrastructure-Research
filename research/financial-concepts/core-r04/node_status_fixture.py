"""Pure synthetic node status classification; no routing/network/keys."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Observation:
    event: str
    scope: str
    mode: str
    source: str
    state: str
    seq: int

def classify(observations, expected_scope):
    if not isinstance(expected_scope,str) or not isinstance(observations,(list,tuple)) or not expected_scope.startswith("fixture-"):
        return "unsupported"
    last=None
    events=set()
    for o in observations:
        if not isinstance(o,Observation) or not all(isinstance(x,str) for x in (o.event,o.mode,o.scope,o.source,o.state)):
            return "invalid-status"
        if o.mode!="fixture" or not o.event.startswith("fixture-"):
            return "unsupported"
        if o.scope!=expected_scope:
            return "scope-mismatch"
        if o.source!="independent-fixture":
            return "unverified"
        if type(o.seq) is not int or o.seq!=(1 if last is None else last.seq+1) or o.event in events:
            return "conflicting-history"
        if o.state not in {"pending","observed","unknown"}:
            return "invalid-status"
        if last and last.state=="observed" and o.state=="pending":
            return "conflicting-history"
        events.add(o.event)
        last=o
    if last is None or last.state=="unknown":
        return "unknown-review"
    return "fixture-observed" if last.state=="observed" else "fixture-pending"
