import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_reconciliation import reconcile
from nine_lane_status_view import render_claim_evidence
P=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a",language="th")
class ClaimStatusAdapterTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",tuple(P[k] for k in ("campaign","period","subject","proof"))+("v2",))
    def evidence(self):return reconcile(self.db,**P)
    def test_provisional(self):
        for lane in ("05","08"):self.assertEqual(render_claim_evidence(lane,self.evidence(),"th")["category"],"review")
    def test_committed(self):
        self.db.commit()
        for lane in ("05","08"):
            v=render_claim_evidence(lane,self.evidence(),"en");self.assertEqual(v["category"],"fixture");self.assertFalse(v["actual_authorized"]);self.assertFalse(v["can_retry"])
    def test_wrong_scope(self):
        self.db.commit();e=self.evidence();e["evidence_scope"]="caller-transaction"
        self.assertEqual(render_claim_evidence("08",e,"en")["category"],"review")
    def test_missing_safety(self):
        e=self.evidence();del e["identity_verified"]
        self.assertEqual(render_claim_evidence("08",e,"en")["category"],"unknown")
    def test_bad_field(self):
        e=self.evidence();e["real_transfer"]=True
        self.assertEqual(render_claim_evidence("05",e,"en")["category"],"unknown")
    def test_wrong_lane_and_malformed(self):
        self.assertEqual(render_claim_evidence("04",self.evidence(),"en")["category"],"unknown")
        self.assertEqual(render_claim_evidence("08",[],"ja")["category"],"unknown")
if __name__=="__main__":unittest.main(verbosity=2)
