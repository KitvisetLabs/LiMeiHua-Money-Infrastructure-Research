"""Offline token evidence classification, no issuance, chain, key or wallet access."""
from dataclasses import dataclass
@dataclass(frozen=True)
class TokenIntent:
    request_id:str
    issuer:str
    asset:str
    amount_units:int
    precision:int
    network:str
@dataclass(frozen=True)
class TokenFixtureEvidence:
    request_id:str
    issuer:str
    asset:str
    amount_units:int
    precision:int
    network:str
    stage:str
    assertion:str
    confirmations:int

def classify(intent,evidence,*,provider_available):
    def result(s):return {"state":s,"actual_asset_issued":False,"actual_chain_verified":False}
    if provider_available is not True:return result("evidence-unavailable")
    if not isinstance(intent,TokenIntent) or intent.network!="fixture-network" or not all(isinstance(x,str) and x.startswith(p) for x,p in ((intent.request_id,"request-fixture-"),(intent.issuer,"issuer-fixture-"),(intent.asset,"asset-fixture-"))):
        return result("invalid-intent")
    if type(intent.amount_units) is not int or intent.amount_units<=0 or type(intent.precision) is not int or not 0<=intent.precision<=18:
        return result("invalid-intent")
    if not isinstance(evidence,TokenFixtureEvidence) or evidence.assertion!="synthetic-asserted":
        return result("unverified")
    if type(evidence.amount_units) is not int or type(evidence.precision) is not int or type(evidence.confirmations) is not int or evidence.confirmations<0:
        return result("invalid-evidence")
    if (intent.request_id,intent.issuer,intent.asset,intent.amount_units,intent.precision,intent.network)!=(evidence.request_id,evidence.issuer,evidence.asset,evidence.amount_units,evidence.precision,evidence.network):
        return result("context-mismatch")
    if evidence.stage=="reorged":return result("fixture-reorged")
    if evidence.stage=="pending":return result("fixture-pending")
    if evidence.stage=="broadcast":return result("fixture-broadcast")
    if evidence.stage=="included" and evidence.confirmations>=1:return result("fixture-inclusion-asserted")
    return result("unverified-stage")
