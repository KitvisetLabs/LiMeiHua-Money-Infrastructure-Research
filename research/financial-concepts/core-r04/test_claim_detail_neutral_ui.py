import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from nine_lane_status_view import reconcile_claim_view,render_claim_evidence
from fixture_reconciliation import reconcile,MESSAGES
P=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a",device_language="th")
class ClaimDetailTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def insert(self):
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",tuple(P[k] for k in ("campaign","period","subject","proof"))+("v2",))
    def view(self,**kw):return reconcile_claim_view(self.db,lane="08",**(P|kw))
    def test_pending_vs_absent(self):
        self.insert();p=self.view();self.db.rollback();a=self.view();self.assertEqual(p["claim_state"],"provisional-fixture");self.assertEqual(a["claim_state"],"not-observed");self.assertNotEqual(p["detail_message"],a["detail_message"])
    def test_conflict(self):
        self.insert();self.db.commit();v=self.view(subject="subject-fixture-b");self.assertEqual(v["claim_state"],"proof-conflict");self.assertFalse(v["can_retry"])
    def test_legacy(self):
        self.insert();self.db.execute("UPDATE fixture_claims SET context_version='v1'");self.db.commit();self.assertEqual(self.view()["claim_state"],"legacy-context")
    def test_manual_locale(self):
        self.insert();v=self.view(manual_language="en");self.assertEqual(v["detail_message"],MESSAGES["en"]["provisional-fixture"])
    def test_untrusted_message(self):
        self.insert();e=reconcile(self.db,**{k:v for k,v in P.items() if k!="device_language"},language="th");e["message"]="forged payment"
        v=render_claim_evidence("08",e,"th");self.assertNotIn("forged",v["detail_message"])
    def test_wrong_scope_not_observed_detail(self):
        self.insert();e=reconcile(self.db,**{k:v for k,v in P.items() if k!="device_language"},language="th");e["state"]="observed-fixture"
        self.assertEqual(render_claim_evidence("08",e,"en")["claim_state"],"provisional-fixture")
if __name__=="__main__":unittest.main(verbosity=2)
