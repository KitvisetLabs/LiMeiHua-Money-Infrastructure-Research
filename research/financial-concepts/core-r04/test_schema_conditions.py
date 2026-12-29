import unittest,sqlite3
from datetime import date
from migration_period import create_v1,migrate_v1_to_v2,reserve_v2,schema_valid
class SchemaShapeTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close)
    def bogus(self,v,definition):
        self.db.execute("CREATE TABLE fixture_claims("+definition+")")
        self.db.execute("PRAGMA user_version="+str(v));self.db.commit()
    def claim(self):
        return reserve_v2(self.db,campaign="campaign-fixture-a",cadence="once",start=date(2026,12,1),end=date(2026,12,31),day=date(2026,12,29),asserted_period="once",subject="subject-fixture-a",proof="proof-fixture-a",context_version="v2")
    def test_correct(self):
        create_v1(self.db);self.assertTrue(schema_valid(self.db,1));migrate_v1_to_v2(self.db);self.assertTrue(schema_valid(self.db,2));self.assertEqual(self.claim(),"reserved-fixture");self.assertEqual(self.claim(),"duplicate")
    def test_v1_names_only(self):
        self.bogus(1,"campaign TEXT,period TEXT,subject TEXT,proof TEXT")
        with self.assertRaises(ValueError):migrate_v1_to_v2(self.db)
        self.assertEqual(self.db.execute("PRAGMA user_version").fetchone()[0],1)
    def test_v2_missing_unique(self):
        self.bogus(2,"campaign TEXT NOT NULL,period TEXT NOT NULL,subject TEXT NOT NULL,proof TEXT NOT NULL,context_version TEXT NOT NULL,PRIMARY KEY(campaign,period,subject)")
        self.assertEqual(self.claim(),"schema-unavailable");self.assertEqual(self.db.execute("SELECT count(*) FROM fixture_claims").fetchone()[0],0)
    def test_v2_missing_pk(self):
        self.bogus(2,"campaign TEXT NOT NULL,period TEXT NOT NULL,subject TEXT NOT NULL,proof TEXT NOT NULL UNIQUE,context_version TEXT NOT NULL")
        self.assertEqual(self.claim(),"schema-unavailable")
    def test_v2_wrong_nullability(self):
        self.bogus(2,"campaign TEXT,period TEXT NOT NULL,subject TEXT NOT NULL,proof TEXT NOT NULL UNIQUE,context_version TEXT NOT NULL,PRIMARY KEY(campaign,period,subject)")
        self.assertEqual(self.claim(),"schema-unavailable")
    def test_partial_uniqueness(self):
        self.bogus(2,"campaign TEXT NOT NULL,period TEXT NOT NULL,subject TEXT NOT NULL,proof TEXT NOT NULL,context_version TEXT NOT NULL,PRIMARY KEY(campaign,period,subject)")
        self.db.execute("CREATE UNIQUE INDEX partial_proof ON fixture_claims(proof) WHERE context_version='v1'")
        self.assertEqual(self.claim(),"schema-unavailable")
