import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from nine_lane_status_view import reconcile_claim_view
P=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a",device_language="th")
class IntegratedClaimViewTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def insert(self):
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",tuple(P[k] for k in ("campaign","period","subject","proof"))+("v2",))
    def view(self,lane="08",**kw):return reconcile_claim_view(self.db,lane=lane,**(P|kw))
    def test_pending_then_rollback(self):
        self.insert();self.assertEqual(self.view()["category"],"review");self.db.rollback();self.assertEqual(self.view()["category"],"review")
    def test_commit_then_delete(self):
        self.insert();self.db.commit();self.assertEqual(self.view()["category"],"fixture")
        self.db.execute("DELETE FROM fixture_claims");self.db.commit();self.assertEqual(self.view()["category"],"review")
    def test_fresh_legacy(self):
        self.insert();self.db.execute("UPDATE fixture_claims SET context_version='v1'");self.db.commit();self.assertEqual(self.view()["category"],"review")
    def test_locale_and_safety(self):
        self.insert();self.db.commit();v=self.view("05",manual_language="en");self.assertEqual(v["locale"],"en");self.assertFalse(v["actual_authorized"]);self.assertFalse(v["can_retry"])
    def test_wrong_lane_no_db_access(self):
        self.db.close();self.assertEqual(self.view("04")["category"],"unknown")
    def test_invalid_key(self):self.assertEqual(self.view(campaign="production")["category"],"review")
if __name__=="__main__":unittest.main(verbosity=2)
