import unittest,sqlite3,tempfile
from pathlib import Path
from datetime import date
from airdrop_claim_fixture import Entitlement,ClaimEvidence
from airdrop_reservation_store import ReservationStore
from marker_reconciliation_view import inspect
class AirdropWALProbeTests(unittest.TestCase):
    def setUp(self):
        self.day=date(2026,12,29)
        self.e=Entitlement("campaign-fixture-a","recipient-fixture-a",10,self.day)
        self.p=ClaimEvidence("proof-fixture-a",self.e.campaign,self.e.recipient,10,"synthetic-asserted")
    def store(self,db):return ReservationStore(db,{(self.e.campaign,self.e.recipient):self.e},{self.p.proof_id:self.p})
    def reserve(self,s,**kw):return s.reserve(self.e.campaign,self.e.recipient,self.p.proof_id,self.day,**({"consent":True,"provider_available":True}|kw))
    def test_actual_fixture_rollback_then_review(self):
        db=sqlite3.connect(":memory:")
        try:
            s=self.store(db)
            with self.assertRaises(RuntimeError):self.reserve(s,fault_after_reservation=True)
            self.assertEqual(inspect(s.state,"reserved")["state"],"empty-review")
            self.assertEqual(self.reserve(s),"reserved-fixture")
            self.assertEqual(inspect(s.state,"reserved")["state"],"fixture-pairs-observed")
        finally:db.close()
    def test_duplicate_review_only(self):
        db=sqlite3.connect(":memory:")
        try:
            s=self.store(db);self.reserve(s);self.assertEqual(self.reserve(s),"duplicate")
            r=inspect(s.state,"reserved");self.assertFalse(r["retry_authorized"]);self.assertFalse(r["actual_delivery_verified"])
        finally:db.close()
    def test_withdrawal_no_marker(self):
        db=sqlite3.connect(":memory:")
        try:
            s=self.store(db);self.assertEqual(self.reserve(s,consent=False),"no-consent")
            self.assertEqual(inspect(s.state,"reserved")["state"],"empty-review")
        finally:db.close()
    def test_file_wal_old_snapshot_then_fresh(self):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/"fixture.sqlite");w=sqlite3.connect(p);r=sqlite3.connect(p)
            try:
                self.assertEqual(w.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal")
                ws=self.store(w);rs=self.store(r)
                r.execute("BEGIN")
                self.assertEqual(inspect(rs.state,"reserved")["state"],"empty-review")
                self.assertEqual(self.reserve(ws),"reserved-fixture")
                self.assertEqual(inspect(rs.state,"reserved")["state"],"empty-review")
                r.commit()
                self.assertEqual(inspect(rs.state,"reserved")["state"],"fixture-pairs-observed")
                self.assertEqual(self.reserve(ws),"duplicate")
                self.assertEqual(rs.state()["reserved"],1)
            finally:r.close();w.close()
    def test_file_wal_fault_before_marker(self):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/"fixture.sqlite");w=sqlite3.connect(p);r=sqlite3.connect(p)
            try:
                self.assertEqual(w.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal")
                ws=self.store(w);rs=self.store(r)
                with self.assertRaises(RuntimeError):self.reserve(ws,fault_after_reservation=True)
                self.assertEqual(inspect(rs.state,"reserved")["state"],"empty-review")
                self.assertEqual(self.reserve(ws),"reserved-fixture")
                self.assertEqual(inspect(rs.state,"reserved")["state"],"fixture-pairs-observed")
            finally:r.close();w.close()
