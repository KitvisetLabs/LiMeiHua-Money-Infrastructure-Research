"""Offline bridge policy fixture. No blockchain, proof verifier, assets or transfers."""
from dataclasses import dataclass
@dataclass(frozen=True)
class BridgeIntent:
    transfer_id:str
    source_network:str
    destination_network:str
    asset:str
    amount_units:int
    recipient:str
@dataclass(frozen=True)
class DepositFixture:
    proof_id:str
    transfer_id:str
    source_network:str
    destination_network:str
    asset:str
    amount_units:int
    recipient:str
    stage:str
    assertion:str
class BridgeGate:
    def __init__(self,intents,proofs):
        self.intents=dict(intents);self.proofs=dict(proofs);self.markers={};self.used=set()
    def evaluate(self,transfer_id,proof_id,*,provider_available):
        if provider_available is not True:return "evidence-unavailable"
        if not isinstance(transfer_id,str) or not isinstance(proof_id,str):return "invalid-intent"
        i=self.intents.get(transfer_id);p=self.proofs.get(proof_id)
        if not isinstance(i,BridgeIntent) or not all(isinstance(x,str) and x.startswith(prefix) for x,prefix in (
            (i.transfer_id,"transfer-fixture-"),(i.source_network,"chain-fixture-"),(i.destination_network,"chain-fixture-"),
            (i.asset,"asset-fixture-"),(i.recipient,"recipient-fixture-"))) or i.transfer_id!=transfer_id or i.source_network==i.destination_network or type(i.amount_units) is not int or i.amount_units<=0:return "invalid-intent"
        if not isinstance(p,DepositFixture) or p.assertion!="synthetic-asserted" or p.proof_id!=proof_id or not p.proof_id.startswith("proof-fixture-"):
            return "unverified"
        if type(p.amount_units) is not int or p.amount_units<=0:return "invalid-amount"
        if (p.transfer_id,p.source_network,p.destination_network,p.asset,p.amount_units,p.recipient)!=(i.transfer_id,i.source_network,i.destination_network,i.asset,i.amount_units,i.recipient):
            return "context-mismatch"
        if p.stage=="reorged":return "fixture-reorg-rejected"
        if p.stage!="included-asserted":return "not-included"
        if proof_id in self.used or transfer_id in self.markers:return "duplicate"
        self.used.add(proof_id);self.markers[transfer_id]=proof_id
        return "fixture-marker-only"
    def view(self,transfer_id):
        return {"fixture_marker":isinstance(transfer_id,str) and transfer_id in self.markers,"actual_deposit_verified":False,"actual_release_authorized":False}
