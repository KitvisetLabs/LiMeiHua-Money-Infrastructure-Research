import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2,schema_valid
from fixture_store_audit import audit_fixture_store
class CollationTests(unittest.TestCase):
    def db(self):
        d=sqlite3.connect(":memory:");self.addCleanup(d.close);return d
    def schema(self,d,coll="BINARY",proof="BINARY"):
        d.execute(f"CREATE TABLE fixture_claims(campaign TEXT NOT NULL COLLATE {coll},period TEXT NOT NULL,subject TEXT NOT NULL,proof TEXT NOT NULL COLLATE {proof} UNIQUE,context_version TEXT NOT NULL,PRIMARY KEY(campaign,period,subject))")
        d.execute("PRAGMA user_version=2");d.commit()
    def test_reference(self):
        d=self.db();create_v1(d);migrate_v1_to_v2(d);self.assertTrue(schema_valid(d,2))
    def test_key_nocase(self):
        d=self.db();self.schema(d,"NOCASE");self.assertFalse(schema_valid(d,2));self.assertEqual(audit_fixture_store(d)["state"],"schema-unavailable")
    def test_proof_nocase(self):
        d=self.db();self.schema(d,proof="NOCASE");self.assertFalse(schema_valid(d,2))
    def test_binary_order_counterexample(self):
        d=self.db();self.schema(d)
        for suffix,ctx in (("a","v2"),("B","v1")):
            d.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-a","once","subject-fixture-"+suffix,"proof-fixture-"+suffix,ctx))
        d.commit();self.assertEqual(audit_fixture_store(d,max_rows=1)["legacy_rows"],1)
    def test_migration_nocase_reject(self):
        d=self.db();d.execute("CREATE TABLE fixture_claims(campaign TEXT NOT NULL COLLATE NOCASE,period TEXT NOT NULL,subject TEXT NOT NULL,proof TEXT NOT NULL UNIQUE,PRIMARY KEY(campaign,period,subject))");d.execute("PRAGMA user_version=1");d.commit()
        with self.assertRaises(ValueError):migrate_v1_to_v2(d)
        self.assertEqual(d.execute("PRAGMA user_version").fetchone()[0],1)
if __name__=="__main__":unittest.main()
