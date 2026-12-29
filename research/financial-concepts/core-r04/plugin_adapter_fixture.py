"""Offline WordPress-adapter policy fixture; no WordPress installation or API."""
from dataclasses import dataclass
@dataclass(frozen=True)
class PluginPolicy:
    mode:str
    capability_fixture:bool
    request_integrity_fixture:bool
@dataclass(frozen=True)
class AdapterEvidence:
    source:str
    request_id:str
    state:str
    asserted:bool

def classify(policy,evidence,*,expected_request,adapter_available):
    def result(state):return {"state":state,"actual_asset_confirmed":False,"actual_api_called":False}
    if not isinstance(policy,PluginPolicy) or policy.capability_fixture is not True or policy.request_integrity_fixture is not True:
        return result("fixture-access-denied")
    if policy.mode=="demo":
        # A demo is explicit and cannot proxy an unknown adapter result.
        return result("explicit-demo-only")
    if policy.mode!="offline-adapter-fixture":return result("unsupported-mode")
    if adapter_available is not True:return result("adapter-unavailable")
    if not isinstance(expected_request,str) or not expected_request.startswith("request-fixture-"):
        return result("invalid-fixture-request")
    if not isinstance(evidence,AdapterEvidence) or evidence.asserted is not True or evidence.source!="independent-fixture" or evidence.request_id!=expected_request:
        return result("unverified-fixture")
    if evidence.state not in ("pending","broadcast","inclusion-asserted"):return result("unverified-state")
    return result("fixture-"+evidence.state)
