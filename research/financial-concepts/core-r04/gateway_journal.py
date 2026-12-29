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
        accepted,pending,missing,orphan,invalid=self.db.execute("""SELECT
            (SELECT count(*) FROM fixture_gateway),
            (SELECT count(*) FROM fixture_outbox),
            (SELECT count(*) FROM fixture_gateway g LEFT JOIN fixture_outbox o ON g.event=o.event WHERE o.event IS NULL),
            (SELECT count(*) FROM fixture_outbox o LEFT JOIN fixture_gateway g ON o.event=g.event WHERE g.event IS NULL),
            (SELECT count(*) FROM fixture_outbox WHERE marker!='synthetic-pending')""").fetchone()
        return {"accepted":accepted,"pending":pending,"missing":missing,"orphan":orphan,"invalid_marker":invalid,
                "actual_payment_verified":False,"actual_webhook_sent":False}
