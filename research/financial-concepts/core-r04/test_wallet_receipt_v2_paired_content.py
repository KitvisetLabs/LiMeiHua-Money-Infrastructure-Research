import sqlite3,tempfile,unittest
from contextlib import closing
from pathlib import Path
from wallet_receipt_v2_paired_content import paired_content
PIN=b'["lmh-v2-local-pair-content",2,"fixture-review-v2",4,19,"fixture-content-v2"]'
SCHEMA="CREATE TABLE fixture_pair_content (role TEXT, version INTEGER, scope TEXT, generation INTEGER, tick INTEGER, digest TEXT)"
ROWS=[(r,2,"fixture-review-v2",4,19,"fixture-content-v2") for r in ("candidate","reference")]
class V2PairedContentTests(unittest.TestCase):
    def run_case(self,rows,cat):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite"
            with closing(sqlite3.connect(p)) as db:
                db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",rows);db.commit()
            out=paired_content(p,content_bytes=PIN);self.assertEqual(out["category"],cat)
            local=cat=="local-paired-content-match"
            self.assertEqual(out["local_paired_content_matched"],local)
            self.assertEqual(out["local_paired_snapshot_matched"],local)
            self.assertTrue(all(v is False for k,v in out.items() if k not in ("category","local_paired_content_matched","local_paired_snapshot_matched")))
    def test_exact_actual_pair(self):self.run_case(ROWS,"local-paired-content-match")
    def test_equal_generation_wrong_content_or_version(self):
        for row in [("reference",1,"fixture-review-v2",4,19,"fixture-content-v2"),("reference",2,"fixture-review-v2",4,19,"stale"),("reference",2,"other-scope",4,19,"fixture-content-v2")]:
            self.run_case([ROWS[0],row],"hold")
    def test_wrong_content_contract(self):
        self.assertEqual(paired_content(None,content_bytes=b"wrong")["category"],"hold")
        self.assertEqual(paired_content(None)["category"],"unavailable")
    def test_actual_committed_both_version_rollback_and_restore(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite"
            with closing(sqlite3.connect(p)) as db:
                db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",ROWS);db.commit()
                self.assertEqual(paired_content(p,content_bytes=PIN)["category"],"local-paired-content-match")
                db.execute("UPDATE fixture_pair_content SET version=1,digest='fixture-content-v1'");db.commit()
                self.assertEqual(paired_content(p,content_bytes=PIN)["category"],"hold")
                db.execute("UPDATE fixture_pair_content SET version=2,digest='fixture-content-v2'")
                self.assertEqual(paired_content(p,content_bytes=PIN)["category"],"hold")
                db.rollback()
                self.assertEqual(paired_content(p,content_bytes=PIN)["category"],"hold")
                db.execute("UPDATE fixture_pair_content SET version=2,digest='fixture-content-v2'");db.commit()
                out=paired_content(p,content_bytes=PIN)
                self.assertEqual(out["category"],"local-paired-content-match")
                self.assertTrue(all(v is False for k,v in out.items() if k not in ("category","local_paired_content_matched","local_paired_snapshot_matched")))
if __name__=="__main__":unittest.main()
