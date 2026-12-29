"""Offline recipient entitlement reservation; no wallet, signature verification or distribution."""
from dataclasses import dataclass
from datetime import date
@dataclass(frozen=True)
class Entitlement:
    campaign:str
    recipient:str
    amount_units:int
    deadline:date
@dataclass(frozen=True)
class ClaimEvidence:
    proof_id:str
    campaign:str
    recipient:str
    amount_units:int
    assertion:str
class AirdropFixture:
    def __init__(self,entitlements,proofs):
        self.entitlements=dict(entitlements);self.proofs=dict(proofs);self.reservations={};self.used=set()
    def reserve(self,campaign,recipient,proof_id,day,*,consent,provider_available):
        if consent is not True:return "no-consent"
        if provider_available is not True:return "evidence-unavailable"
        if type(day) is not date or not all(isinstance(v,str) and v.startswith(p) for v,p in (
          (campaign,"campaign-fixture-"),(recipient,"recipient-fixture-"),(proof_id,"proof-fixture-"))):return "invalid-request"
        key=(campaign,recipient);e=self.entitlements.get(key);p=self.proofs.get(proof_id)
        if not isinstance(e,Entitlement) or (e.campaign,e.recipient)!=key or type(e.deadline) is not date or type(e.amount_units) is not int or e.amount_units<=0:
            return "unknown-entitlement"
        if day>e.deadline:return "expired"
        if not isinstance(p,ClaimEvidence) or p.assertion!="synthetic-asserted" or p.proof_id!=proof_id:return "unverified"
        if type(p.amount_units) is not int or (p.campaign,p.recipient,p.amount_units)!=(campaign,recipient,e.amount_units):
            return "scope-mismatch"
        if key in self.reservations or proof_id in self.used:return "duplicate"
        self.reservations[key]=proof_id;self.used.add(proof_id)
        return "reserved-fixture"
    def view(self,campaign,recipient):
        return {"fixture_reserved":all(isinstance(v,str) for v in (campaign,recipient)) and (campaign,recipient) in self.reservations,
                "actual_signature_verified":False,"actual_distribution_authorized":False}
