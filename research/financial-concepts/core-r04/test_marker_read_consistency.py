import unittest,sqlite3
from gateway_journal import GatewayJournal
from airdrop_reservation_store import ReservationStore
class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close)
        self.g=GatewayJournal(self.db,{},{});self.a=ReservationStore(self.db,{}, {})
    def test_gateway_one_statement(self):
        rows=[];self.db.set_trace_callback(rows.append);r=self.g.summary();self.assertEqual(len(rows),1);self.assertEqual(r["invalid_marker"],0)
    def test_airdrop_one_statement(self):
        rows=[];self.db.set_trace_callback(rows.append);r=self.a.state();self.assertEqual(len(rows),1);self.assertEqual(r["invalid_marker"],0)
    def test_gateway_wrong_marker(self):
        self.db.execute("INSERT INTO fixture_gateway VALUES('fixture-invoice','fixture-event')")
        self.db.execute("INSERT INTO fixture_outbox VALUES('fixture-event','wrong')")
        r=self.g.summary();self.assertEqual((r["missing"],r["orphan"],r["invalid_marker"]),(0,0,1))
    def test_airdrop_wrong_marker(self):
        self.db.execute("INSERT INTO fixture_reservations VALUES('fixture-c','fixture-r','fixture-p')")
        self.db.execute("INSERT INTO fixture_pending_delivery VALUES('fixture-p','wrong')")
        r=self.a.state();self.assertEqual((r["missing"],r["orphan"],r["invalid_marker"]),(0,0,1))
    def test_orphan(self):
        self.db.execute("INSERT INTO fixture_outbox VALUES('fixture-orphan','synthetic-pending')")
        self.db.execute("INSERT INTO fixture_pending_delivery VALUES('fixture-orphan','synthetic-pending')")
        self.assertEqual(self.g.summary()["orphan"],1);self.assertEqual(self.a.state()["orphan"],1)
    def test_no_actual_flags(self):
        self.assertFalse(self.g.summary()["actual_payment_verified"]);self.assertFalse(self.a.state()["actual_distribution_authorized"])
