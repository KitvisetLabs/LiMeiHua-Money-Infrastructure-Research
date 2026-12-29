"""Offline versioned token fixture observation sequence; no actual chain action."""
from token_fixture import classify
TRANSITIONS={None:{"fixture-pending"},"fixture-pending":{"fixture-broadcast"},
 "fixture-broadcast":{"fixture-inclusion-asserted","fixture-reorged"},
 "fixture-inclusion-asserted":{"fixture-reorged"},"fixture-reorged":{"fixture-broadcast"}}
class ObservationHistory:
    def __init__(self,intent):
        self.intent=intent;self.last_sequence=0;self.state=None;self.observations={}
    def observe(self,sequence,evidence,*,provider_available):
        if type(sequence) is not int or sequence<=0:return "invalid-sequence"
        if sequence in self.observations:
            return "duplicate" if self.observations[sequence]==evidence else "sequence-conflict"
        if sequence!=self.last_sequence+1:return "sequence-gap-or-stale"
        r=classify(self.intent,evidence,provider_available=provider_available)
        stage=r["state"]
        if stage not in TRANSITIONS.get(self.state,set()):return "transition-or-evidence-rejected"
        self.observations[sequence]=evidence;self.last_sequence=sequence;self.state=stage
        return stage
    def view(self):
        return {"state":self.state,"last_sequence":self.last_sequence,
          "fixture_inclusion_current":self.state=="fixture-inclusion-asserted",
          "actual_asset_issued":False,"actual_chain_verified":False,"resubmission_authorized":False}
