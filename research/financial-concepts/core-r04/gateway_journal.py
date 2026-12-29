"""Synthetic gateway acceptance/outbox atomicity; not money movement or webhook delivery."""
import sqlite3
from gateway_fixture import GatewayFixture
class GatewayJournal:
    def __init__(self,db,invoices,evidence):
        self.db=db;self.invoices=dict(invoices);self.evidence=dict(evidence)
        db.execute("""CREATE TABLE IF NOT EXISTS fixture_gateway(
            invoice TEXT PRIMARY KEY,event TEXT NOT NULL UNIQUE)""")
        db.execute("""CREATE TABLE IF NOT EXISTS fixture_outbox(
            event TEXT PRIMARY KEY,marker TEXT NOT NULL)""")
        db.commit()
    def record(self,invoice_id,event_id,*,provider_available,fault_after_accept=False):
        gate=GatewayFixture(self.invoices,self.evidence)
        outcome=gate.evaluate(invoice_id,event_id,provider_available=provider_available)
        if outcome!="fixture-reconciled":return outcome
        self.db.execute("BEGIN IMMEDIATE")
        try:
            cur=self.db.execute("INSERT OR IGNORE INTO fixture_gateway VALUES(?,?)",(invoice_id,event_id))
            if cur.rowcount!=1:
                self.db.rollback();return "duplicate"
            if fault_after_accept:raise RuntimeError("injected pre-outbox interruption")
            self.db.execute("INSERT INTO fixture_outbox VALUES(?,?)",(event_id,"synthetic-pending"))
            self.db.commit()
            return "fixture-reconciled"
        except BaseException:
            self.db.rollback()
            raise
    def summary(self):
        accepted=self.db.execute("SELECT count(*) FROM fixture_gateway").fetchone()[0]
        pending=self.db.execute("SELECT count(*) FROM fixture_outbox").fetchone()[0]
        missing=self.db.execute("""SELECT count(*) FROM fixture_gateway g LEFT JOIN fixture_outbox o
                           ON g.event=o.event WHERE o.event IS NULL""").fetchone()[0]
        orphan=self.db.execute("""SELECT count(*) FROM fixture_outbox o LEFT JOIN fixture_gateway g
                           ON g.event=o.event WHERE g.event IS NULL""").fetchone()[0]
        return {"accepted":accepted,"pending":pending,"missing":missing,"orphan":orphan,
                "actual_payment_verified":False,"actual_webhook_sent":False}
