import unittest,sqlite3,tempfile
from datetime import date
from pathlib import Path
from migration_period import create_v1,migrate_v1_to_v2,reserve_v2,derive_period

class TestMigrationPeriod(unittest.TestCase):
    def make(self,path=":memory:"):
        db=sqlite3.connect(path);self.addCleanup(db.close);create_v1(db)
        db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?)",("campaign-fixture-1","2026-12","subject-fixture-1","proof-fixture-1"));db.commit()
        return db
    def claim(self,db,**kwargs):
        p=dict(campaign="campaign-fixture-1",cadence="monthly",start=date(2026,12,1),end=date(2027,1,31),
         day=date(2026,12,29),asserted_period="2026-12",subject="subject-fixture-1",proof="proof-fixture-2",context_version="v2")
        return reserve_v2(db,**(p|kwargs))
    def test_rollback(self):
        db=self.make()
        with self.assertRaises(RuntimeError):migrate_v1_to_v2(db,fault=True)
        self.assertEqual(db.execute("PRAGMA user_version").fetchone()[0],1)
        self.assertEqual(len(db.execute("PRAGMA table_info(fixture_claims)").fetchall()),4)
        self.assertEqual(db.execute("SELECT count(*) FROM fixture_claims").fetchone()[0],1)
    def test_version_preserves_duplicate(self):
        db=self.make();migrate_v1_to_v2(db)
        self.assertEqual(db.execute("SELECT context_version FROM fixture_claims").fetchone()[0],"v1")
        self.assertEqual(self.claim(db),"duplicate")
    def test_double_migration_rejected(self):
        db=self.make();migrate_v1_to_v2(db)
        with self.assertRaises(ValueError):migrate_v1_to_v2(db)
    def test_wrong_period(self):
        db=self.make();migrate_v1_to_v2(db)
        self.assertEqual(self.claim(db,asserted_period="2027-01"),"wrong-period")
    def test_new_period_new_proof_only(self):
        db=self.make();migrate_v1_to_v2(db)
        self.assertEqual(self.claim(db,day=date(2027,1,1),asserted_period="2027-01",proof="proof-fixture-1"),"duplicate")
        self.assertEqual(self.claim(db,day=date(2027,1,1),asserted_period="2027-01"),"reserved-fixture")
    def test_wrong_version_or_schema(self):
        db=self.make();self.assertEqual(self.claim(db),"schema-unavailable")
        migrate_v1_to_v2(db);self.assertEqual(self.claim(db,context_version="v1"),"unverified-context")
    def test_cadences(self):
        a=date(2026,12,1);b=date(2027,1,1);d=date(2026,12,15)
        for cadence,expected in (("once","once"),("daily","2026-12-15"),("weekly","weekly:2026-12-15"),("biweekly","biweekly:2026-12-15"),("monthly","2026-12")):
            self.assertEqual(derive_period(cadence,a,b,d),expected)
        with self.assertRaises(ValueError):derive_period("daily",a,b,date(2027,1,2))
    def test_no_production_namespace(self):
        db=self.make();migrate_v1_to_v2(db)
        self.assertEqual(self.claim(db,campaign="production"),"unverified-context")
    def test_disk_reopen(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"synthetic.sqlite");db=sqlite3.connect(path);create_v1(db);migrate_v1_to_v2(db)
            self.assertEqual(self.claim(db),"reserved-fixture");db.close()
            reopened=sqlite3.connect(path)
            try:self.assertEqual(self.claim(reopened),"duplicate")
            finally:reopened.close()
if __name__=="__main__":unittest.main()
