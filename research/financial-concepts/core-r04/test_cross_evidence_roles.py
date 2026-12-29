import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_store_audit import audit_fixture_store
from cross_evidence_roles import classify_claim,referenced_compare,AISU_PIN,LM_STAGE_PIN
class RoleTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-a","once","subject-fixture-a","proof-fixture-a","v2"));self.db.commit()
        self.ledger={"context":"fixture-review-a","audit":audit_fixture_store(self.db)}
        self.peer={"context":"fixture-review-a","state":"review_only","synthetic_only":True,"authenticated":False}
    def run_case(self,role,pin):return referenced_compare(self.ledger,self.peer,expected_context="fixture-review-a",peer_role=role,peer_pin=pin)
    def test_peer_shape_only(self):
        r=self.run_case("peer-review-shape",AISU_PIN);self.assertEqual(r["state"],"comparative-review-only");self.assertFalse(r["peer_authenticated"])
    def test_wrong_pin(self):self.assertEqual(self.run_case("peer-review-shape",LM_STAGE_PIN)["state"],"hold")
    def test_roles_not_substitutable(self):
        for role in ("historical-request","receipt-assertion","local-ledger-shape","unknown"):
            self.assertEqual(self.run_case(role,AISU_PIN)["state"],"hold")
    def test_document_class(self):
        for role in ("historical-request","receipt-assertion"):
            self.assertEqual(classify_claim(role,LM_STAGE_PIN),"document-role-only")
            self.assertEqual(self.run_case(role,LM_STAGE_PIN)["state"],"hold")
    def test_correct_role_does_not_override_held_peer(self):
        self.peer["state"]="hold";self.assertEqual(self.run_case("peer-review-shape",AISU_PIN)["state"],"hold")
if __name__=="__main__":unittest.main()
