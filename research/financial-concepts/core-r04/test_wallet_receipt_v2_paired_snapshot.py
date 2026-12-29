import sqlite3,tempfile,unittest
from pathlib import Path
from contextlib import closing
from wallet_receipt_v2_paired_snapshot import paired_snapshot
PIN=b'["lmh-v2-local-pair",2,"fixture-review-v2",4,19]'
SCHEMA="CREATE TABLE fixture_pair (role TEXT, generation INTEGER, tick INTEGER)"
class V2PairedSnapshotTests(unittest.TestCase):
    def write(self,p,rows):
        with closing(sqlite3.connect(p)) as db:
            db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair VALUES (?,?,?)",rows);db.commit()
    def check(self,out,category,local=False):
        self.assertEqual(out["category"],category)
        self.assertIs(out["local_paired_snapshot_matched"],local)
        self.assertTrue(all(v is False for k,v in out.items() if k not in ("category","local_paired_snapshot_matched")))
    def test_actual_paired_same_database(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";self.write(p,[("candidate",4,19),("reference",4,19)])
            self.check(paired_snapshot(p,pair_bytes=PIN),"local-paired-fixture-match",True)
    def test_actual_mixed_or_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            for i,rows in enumerate([[("candidate",4,19),("reference",3,18)],[("candidate",4,19),("candidate",4,19)]]):
                p=Path(d)/f"{i}.sqlite";self.write(p,rows)
                self.check(paired_snapshot(p,pair_bytes=PIN),"hold")
    def test_missing_wrong_scope(self):
        self.check(paired_snapshot(None),"unavailable")
        self.check(paired_snapshot(None,pair_bytes=b"wrong"),"hold")
        self.check(paired_snapshot(None,pair_bytes=PIN),"unavailable")
    def test_actual_uncommitted_and_committed_recovery(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";self.write(p,[("candidate",4,19),("reference",4,19)])
            with closing(sqlite3.connect(p)) as writer:
                writer.execute("BEGIN")
                writer.execute("UPDATE fixture_pair SET generation=3,tick=18 WHERE role='candidate'")
                self.check(paired_snapshot(p,pair_bytes=PIN),"local-paired-fixture-match",True)
                writer.commit()
                self.check(paired_snapshot(p,pair_bytes=PIN),"hold")
                writer.execute("BEGIN")
                writer.execute("UPDATE fixture_pair SET generation=4,tick=19 WHERE role='candidate'")
                self.check(paired_snapshot(p,pair_bytes=PIN),"hold")
                writer.rollback()
                self.check(paired_snapshot(p,pair_bytes=PIN),"hold")
                writer.execute("BEGIN")
                writer.execute("UPDATE fixture_pair SET generation=4,tick=19 WHERE role='candidate'")
                writer.commit()
                self.check(paired_snapshot(p,pair_bytes=PIN),"local-paired-fixture-match",True)
    def test_both_restored_old_rows_not_new_version(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";self.write(p,[("candidate",4,19),("reference",4,19)])
            with closing(sqlite3.connect(p)) as writer:
                writer.execute("UPDATE fixture_pair SET generation=3,tick=18");writer.commit()
            self.check(paired_snapshot(p,pair_bytes=PIN),"hold")
if __name__=="__main__":unittest.main()
