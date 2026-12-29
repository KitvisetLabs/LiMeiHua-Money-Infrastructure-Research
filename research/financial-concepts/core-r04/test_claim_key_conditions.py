import sqlite3,unittest
from datetime import date
from migration_period import create_v1,migrate_v1_to_v2,reserve_v2
from fixture_reconciliation import reconcile
from fixture_claim_keys import fixture_claim_keys
P=dict(campaign="campaign-fixture-a",subject="subject-fixture-b",proof="proof-fixture-c")
class ClaimKeyTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def reserve(self,**kw):
        p=P|kw;return reserve_v2(self.db,**p,cadence="once",start=date(2026,12,1),end=date(2026,12,31),day=date(2026,12,1),asserted_period="once",context_version="v2")
    def read(self,**kw):return reconcile(self.db,**(P|kw),period="once",language="th")
    def test_prefix_only(self):self.assertEqual(self.reserve(campaign="campaign-fixture-"),"unverified-context");self.assertEqual(self.read(campaign="campaign-fixture-")["state"],"invalid-context")
    def test_control_whitespace(self):
        for s in ("subject-fixture-a\n","subject-fixture-a b","subject-fixture-a\x00"):
            self.assertEqual(self.reserve(subject=s),"unverified-context");self.assertEqual(self.read(subject=s)["state"],"invalid-context")
    def test_overlong(self):self.assertEqual(self.reserve(proof="proof-fixture-"+"a"*65),"unverified-context")
    def test_nonascii(self):self.assertFalse(fixture_claim_keys("campaign-fixture-ไทย",P["subject"],P["proof"]))
    def test_valid(self):
        self.assertEqual(self.reserve(),"reserved-fixture");self.assertEqual(self.read()["state"],"observed-fixture")
    def test_no_mutation_invalid(self):
        n=self.db.total_changes;self.reserve(proof="proof-fixture-");self.read(proof="proof-fixture-");self.assertEqual(self.db.total_changes,n)
if __name__=="__main__":unittest.main(verbosity=2)
