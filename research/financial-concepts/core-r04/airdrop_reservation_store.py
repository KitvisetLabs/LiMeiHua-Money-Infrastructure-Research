"""Offline synthetic airdrop reservation and marker atomicity; no distribution."""
from airdrop_claim_fixture import AirdropFixture
class ReservationStore:
    def __init__(self,db,entitlements,proofs):
        self.db=db;self.entitlements=dict(entitlements);self.proofs=dict(proofs)
        db.execute("""CREATE TABLE IF NOT EXISTS fixture_reservations(
            campaign TEXT NOT NULL, recipient TEXT NOT NULL, proof TEXT UNIQUE NOT NULL,
            PRIMARY KEY(campaign,recipient))""")
        db.execute("""CREATE TABLE IF NOT EXISTS fixture_pending_delivery(
            proof TEXT PRIMARY KEY, marker TEXT NOT NULL)""");db.commit()
    def reserve(self,campaign,recipient,proof_id,day,*,consent,provider_available,fault_after_reservation=False):
        gate=AirdropFixture(self.entitlements,self.proofs)
        state=gate.reserve(campaign,recipient,proof_id,day,consent=consent,provider_available=provider_available)
        if state!="reserved-fixture":return state
        self.db.execute("BEGIN IMMEDIATE")
        try:
            c=self.db.execute("INSERT OR IGNORE INTO fixture_reservations VALUES(?,?,?)",(campaign,recipient,proof_id))
            if c.rowcount!=1:self.db.rollback();return "duplicate"
            if fault_after_reservation:raise RuntimeError("injected marker gap")
            self.db.execute("INSERT INTO fixture_pending_delivery VALUES(?,?)",(proof_id,"synthetic-pending"))
            self.db.commit();return "reserved-fixture"
        except BaseException:
            self.db.rollback();raise
    def state(self):
        reserved=self.db.execute("SELECT count(*) FROM fixture_reservations").fetchone()[0]
        pending=self.db.execute("SELECT count(*) FROM fixture_pending_delivery").fetchone()[0]
        missing=self.db.execute("""SELECT count(*) FROM fixture_reservations r LEFT JOIN fixture_pending_delivery p
                                 ON r.proof=p.proof WHERE p.proof IS NULL""").fetchone()[0]
        orphan=self.db.execute("""SELECT count(*) FROM fixture_pending_delivery p LEFT JOIN fixture_reservations r
                                 ON p.proof=r.proof WHERE r.proof IS NULL""").fetchone()[0]
        return {"reserved":reserved,"pending":pending,"missing":missing,"orphan":orphan,
                "actual_signature_verified":False,"actual_delivery_verified":False,"actual_distribution_authorized":False}
