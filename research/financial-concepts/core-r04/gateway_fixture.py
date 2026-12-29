"""Offline merchant-invoice gate. No payment/provider/network/transaction APIs."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Invoice:
    invoice_id:str
    merchant_id:str
    amount_minor:int
    asset:str
    network:str
@dataclass(frozen=True)
class FixtureEvidence:
    event_id:str
    invoice_id:str
    merchant_id:str
    amount_minor:int
    asset:str
    network:str
    assertion:str

class GatewayFixture:
    """Only explicit preloaded synthetic evidence; all effects are local test state."""
    def __init__(self,invoices,evidence):
        self.invoices=dict(invoices);self.evidence=dict(evidence);self.accepted={};self.events=set()
    def evaluate(self,invoice_id,event_id,*,provider_available):
        if provider_available is not True:return "evidence-unavailable"
        if not isinstance(invoice_id,str) or not isinstance(event_id,str):return "unknown-invoice"
        invoice=self.invoices.get(invoice_id);proof=self.evidence.get(event_id)
        if not isinstance(invoice,Invoice) or not isinstance(invoice.invoice_id,str) or invoice.invoice_id!=invoice_id or not invoice.invoice_id.startswith("invoice-fixture-") or invoice.network!="fixture-network":
            return "unknown-invoice"
        if not isinstance(proof,FixtureEvidence) or proof.assertion!="synthetic-asserted" or proof.event_id!=event_id or not proof.event_id.startswith("event-fixture-"):
            return "unverified"
        if type(invoice.amount_minor) is not int or invoice.amount_minor<=0 or type(proof.amount_minor) is not int or proof.amount_minor<=0:
            return "invalid-amount"
        if (proof.invoice_id,proof.merchant_id,proof.asset,proof.network)!=(invoice.invoice_id,invoice.merchant_id,invoice.asset,invoice.network):
            return "context-mismatch"
        if proof.amount_minor!=invoice.amount_minor:return "amount-mismatch"
        if event_id in self.events or invoice_id in self.accepted:return "duplicate"
        self.events.add(event_id);self.accepted[invoice_id]=event_id
        return "fixture-reconciled"
    def view(self,invoice_id):
        return {"fixture_reconciled":isinstance(invoice_id,str) and invoice_id in self.accepted,"actual_payment_verified":False,"actual_webhook_sent":False}
