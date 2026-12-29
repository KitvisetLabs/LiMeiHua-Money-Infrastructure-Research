import os,sqlite3,tempfile,unittest
from unittest.mock import patch
import migration_period
from migration_period import create_v1,migrate_v1_to_v2,schema_valid
class MigrationContentionTests(unittest.TestCase):
    def run_case(self,owner,other,fail):
        create_v1(owner);owner.execute("INSERT INTO fixture_claims VALUES('campaign-fixture-a','once','subject-fixture-a','proof-fixture-a')");owner.commit()
        blocked=[]
        def guarded_schema(db,version):
            try:other.execute("CREATE TABLE unrelated_fixture(id TEXT)")
            except sqlite3.OperationalError as exc:blocked.append(str(exc))
            return schema_valid(db,version)
        with patch.object(migration_period,"schema_valid",side_effect=guarded_schema):
            if fail:
                with self.assertRaises(RuntimeError):migrate_v1_to_v2(owner,fault=True)
            else:migrate_v1_to_v2(owner)
        self.assertEqual(len(blocked),1);self.assertRegex(blocked[0],"locked|busy")
        self.assertTrue(schema_valid(other,1 if fail else 2))
        self.assertEqual(other.execute("SELECT count(*) FROM fixture_claims").fetchone()[0],1)
        other.execute("CREATE TABLE unrelated_fixture(id TEXT)")
        self.assertEqual(other.execute("SELECT name FROM sqlite_master WHERE name='unrelated_fixture'").fetchone()[0],"unrelated_fixture")
    def test_shared_memory_commit(self):
        uri="file:commit-lock-fixture?mode=memory&cache=shared"
        with sqlite3.connect(uri,uri=True,timeout=0) as a,sqlite3.connect(uri,uri=True,timeout=0) as b:
            self.addCleanup(a.close);self.addCleanup(b.close);self.run_case(a,b,False)
    def test_shared_memory_rollback(self):
        uri="file:rollback-lock-fixture?mode=memory&cache=shared"
        with sqlite3.connect(uri,uri=True,timeout=0) as a,sqlite3.connect(uri,uri=True,timeout=0) as b:
            self.addCleanup(a.close);self.addCleanup(b.close);self.run_case(a,b,True)
    def test_file_wal_commit(self):
        with tempfile.TemporaryDirectory() as d:
            a=sqlite3.connect(os.path.join(d,"fixture.db"),timeout=0);b=sqlite3.connect(os.path.join(d,"fixture.db"),timeout=0)
            try:
                self.assertEqual(a.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal");self.run_case(a,b,False)
            finally:a.close();b.close()
    def test_file_wal_rollback(self):
        with tempfile.TemporaryDirectory() as d:
            a=sqlite3.connect(os.path.join(d,"fixture.db"),timeout=0);b=sqlite3.connect(os.path.join(d,"fixture.db"),timeout=0)
            try:
                self.assertEqual(a.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal");self.run_case(a,b,True)
            finally:a.close();b.close()
if __name__=="__main__":unittest.main(verbosity=2)
