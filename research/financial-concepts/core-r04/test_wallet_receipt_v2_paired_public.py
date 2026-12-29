import sqlite3,tempfile,unittest
from contextlib import closing
from pathlib import Path
from test_wallet_receipt_v2_paired_content import PIN,ROWS,SCHEMA
from wallet_receipt_v2_paired_public import paired_public
class V2PairedPublicTests(unittest.TestCase):
    def write(self,p,rows):
        with closing(sqlite3.connect(p)) as db:
            db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",rows);db.commit()
    def test_local_match_not_review(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"private-path.sqlite";self.write(p,ROWS)
            x=paired_public(p,content_bytes=PIN,locale="th-TH")
            self.assertEqual(x["category"],"local-only");self.assertEqual(x["locale"],"th");self.assertFalse(x["fallback"])
            for k in x:
                if k not in ("category","locale","message","fallback"):self.assertIs(x[k],False)
            self.assertNotIn("private-path",str(x));self.assertNotIn("fixture-content",str(x))
    def test_distinct_holds_same_public(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"a.sqlite",Path(d)/"b.sqlite"
            self.write(p,[ROWS[0],("reference",1,*ROWS[1][2:])])
            self.write(a,[ROWS[0],(*ROWS[1][:-1],"private-marker")])
            x=paired_public(p,content_bytes=PIN,locale="en");y=paired_public(a,content_bytes=PIN,locale="en")
            self.assertEqual(x,y);self.assertEqual(x["category"],"hold")
            self.assertNotIn("private-marker",str(y))
    def test_unavailable_and_fallback(self):
        x=paired_public(None,locale="xx")
        self.assertEqual(x["category"],"unavailable");self.assertEqual(x["locale"],"en");self.assertTrue(x["fallback"])
    def test_actual_public_rollback_and_restore_no_new_authority(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";self.write(p,ROWS)
            initial=paired_public(p,content_bytes=PIN,locale="th")
            self.assertEqual(initial["category"],"local-only")
            with closing(sqlite3.connect(p)) as db:
                db.execute("UPDATE fixture_pair_content SET version=1,digest='fixture-content-v1'");db.commit()
                held=paired_public(p,content_bytes=PIN,locale="th")
                self.assertEqual(held["category"],"hold")
                db.execute("UPDATE fixture_pair_content SET version=2,digest='fixture-content-v2'")
                self.assertEqual(paired_public(p,content_bytes=PIN,locale="th"),held)
                db.rollback()
                self.assertEqual(paired_public(p,content_bytes=PIN,locale="th"),held)
                db.execute("UPDATE fixture_pair_content SET version=2,digest='fixture-content-v2'");db.commit()
            restored=paired_public(p,content_bytes=PIN,locale="th")
            self.assertEqual(restored,initial)
            self.assertIs(restored["fresh_generation_verified"],False)
            self.assertIs(restored["full_stack_verified"],False)
if __name__=="__main__":unittest.main()
