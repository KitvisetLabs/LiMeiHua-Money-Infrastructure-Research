import sqlite3,unittest,tempfile
from pathlib import Path
from gateway_journal import GatewayJournal
from airdrop_reservation_store import ReservationStore
from marker_reconciliation_view import inspect
class IntegratedMarkerReviewTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close)
        self.g=GatewayJournal(self.db,{},{});self.a=ReservationStore(self.db,{}, {})
    def test_empty_readers(self):
        self.assertEqual(inspect(self.g.summary,"accepted")["state"],"empty-review")
        self.assertEqual(inspect(self.a.state,"reserved")["state"],"empty-review")
    def test_gateways_wrong_marker(self):
        self.db.execute("INSERT INTO fixture_gateway VALUES('fixture-i','fixture-e')")
        self.db.execute("INSERT INTO fixture_outbox VALUES('fixture-e','wrong')")
        self.assertEqual(inspect(self.g.summary,"accepted")["state"],"inconsistent-review")
    def test_airdrop_orphan(self):
        self.db.execute("INSERT INTO fixture_pending_delivery VALUES('fixture-orphan','synthetic-pending')")
        self.assertEqual(inspect(self.a.state,"reserved")["state"],"inconsistent-review")
    def test_closed(self):
        self.db.close()
        self.assertEqual(inspect(self.g.summary,"accepted")["state"],"unavailable-review")
        self.assertFalse(inspect(self.a.state,"reserved")["retry_authorized"])
    def test_real_flags(self):
        self.db.execute("INSERT INTO fixture_gateway VALUES('fixture-i','fixture-e')")
        self.db.execute("INSERT INTO fixture_outbox VALUES('fixture-e','synthetic-pending')")
        r=inspect(self.g.summary,"accepted");self.assertEqual(r["state"],"fixture-pairs-observed");self.assertFalse(r["actual_payment_verified"])
    def test_a_file_wal_read_isolation(self):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/"fixture.sqlite")
            w=sqlite3.connect(p);r=sqlite3.connect(p)
            try:
                self.assertEqual(w.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal")
                GatewayJournal(w,{},{});g=GatewayJournal(r,{}, {})
                w.execute("BEGIN IMMEDIATE")
                w.execute("INSERT INTO fixture_gateway VALUES('fixture-i','fixture-e')")
                self.assertEqual(inspect(g.summary,"accepted")["state"],"empty-review")
                w.execute("INSERT INTO fixture_outbox VALUES('fixture-e','synthetic-pending')")
                w.commit()
                self.assertEqual(inspect(g.summary,"accepted")["state"],"fixture-pairs-observed")
                w.execute("BEGIN IMMEDIATE")
                w.execute("INSERT INTO fixture_gateway VALUES('fixture-i2','fixture-e2')")
                w.rollback()
                self.assertEqual(g.summary()["accepted"],1)
            finally:r.close();w.close()
