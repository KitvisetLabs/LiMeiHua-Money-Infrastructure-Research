import unittest,sqlite3,tempfile
from datetime import date
from pathlib import Path
from airdrop_claim_fixture import Entitlement,ClaimEvidence
from airdrop_reservation_store import ReservationStore
class StoreTests(unittest.TestCase):
    def setUp(self):
        self.day=date(2026,12,29);self.e=Entitlement("campaign-fixture-a","recipient-fixture-a",100,self.day)
        self.p=ClaimEvidence("proof-fixture-a",self.e.campaign,self.e.recipient,100,"synthetic-asserted")
    def make(self,db=None):
        if db is None:db=sqlite3.connect(":memory:");self.addCleanup(db.close)
        return ReservationStore(db,{(self.e.campaign,self.e.recipient):self.e},{self.p.proof_id:self.p})
    def call(self,s,**kw):
        return s.reserve(self.e.campaign,self.e.recipient,self.p.proof_id,self.day,**({"consent":True,"provider_available":True}|kw))
    def test_atomic(self):
        g=self.make();self.assertEqual(self.call(g),"reserved-fixture");r=g.state()
        self.assertEqual((r["reserved"],r["pending"],r["missing"],r["orphan"]),(1,1,0,0))
    def test_rollback(self):
        g=self.make()
        with self.assertRaises(RuntimeError):self.call(g,fault_after_reservation=True)
        self.assertEqual((g.state()["reserved"],g.state()["pending"]),(0,0))
        self.assertEqual(self.call(g),"reserved-fixture")
    def test_duplicate(self):
        g=self.make();self.call(g);self.assertEqual(self.call(g),"duplicate");self.assertEqual(g.state()["pending"],1)
    def test_missing_consent(self):
        g=self.make();self.assertEqual(self.call(g,consent=False),"no-consent");self.assertEqual(g.state()["reserved"],0)
    def test_unavailable(self):
        g=self.make();self.assertEqual(self.call(g,provider_available=False),"evidence-unavailable");self.assertEqual(g.state()["pending"],0)
    def test_marker_gap_visible(self):
        g=self.make();g.db.execute("INSERT INTO fixture_reservations VALUES(?,?,?)",(self.e.campaign,self.e.recipient,self.p.proof_id));g.db.commit()
        self.assertEqual(g.state()["missing"],1)
    def test_no_real_effect(self):
        g=self.make();self.call(g);r=g.state()
        self.assertFalse(r["actual_signature_verified"]);self.assertFalse(r["actual_delivery_verified"]);self.assertFalse(r["actual_distribution_authorized"])
    def test_disk_reopen(self):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/"fixture.sqlite");a=sqlite3.connect(p)
            try:self.call(self.make(a))
            finally:a.close()
            b=sqlite3.connect(p)
            try:g=self.make(b);self.assertEqual(self.call(g),"duplicate");self.assertEqual(g.state()["pending"],1)
            finally:b.close()
if __name__=="__main__":unittest.main()
