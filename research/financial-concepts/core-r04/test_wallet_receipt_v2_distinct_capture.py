import os,sqlite3,shutil,tempfile,unittest
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from test_wallet_receipt_v2_paired_content import PIN,ROWS,SCHEMA
from test_wallet_receipt_v2_public_observation_pair import FIRST,SECOND
from wallet_receipt_v2_distinct_capture import distinct_capture_public
SCOPE=b'["lmh-v2-capture-scope",2,"distinct-local-files"]'
class V2DistinctCaptureTests(unittest.TestCase):
    def call(self,p,a,scope=SCOPE):
        return distinct_capture_public(p,a,scope_bytes=scope,previous=FIRST,current=SECOND,content_bytes=PIN)
    def test_actual_copy_not_independence(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite"
            with closing(sqlite3.connect(p)) as db:
                db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",ROWS);db.commit()
            shutil.copyfile(p,a);self.assertFalse(p.samefile(a))
            out=self.call(p,a)
            self.assertEqual(out["category"],"local-only");self.assertFalse(out["origin_independence_verified"])
    def test_actual_samefile_alias_pre_read_hold(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";p.write_bytes(b"fixture");os.link(p,a)
            with patch("wallet_receipt_v2_distinct_capture.two_capture_public") as read:
                self.assertEqual(self.call(p,a)["category"],"hold");read.assert_not_called()
    def test_missing_or_wrong_scope(self):
        with patch("wallet_receipt_v2_distinct_capture.two_capture_public") as read:
            for scope,cat in [(None,"unavailable"),(b"wrong","hold"),(SCOPE,"unavailable")]:
                self.assertEqual(self.call(None,None,scope)["category"],cat)
            read.assert_not_called()
    def test_actual_replacement_after_content_capture(self):
        from wallet_receipt_v2_two_capture import two_capture_public
        with tempfile.TemporaryDirectory() as d:
            p,a,new=Path(d)/"p.sqlite",Path(d)/"a.sqlite",Path(d)/"new.sqlite"
            with closing(sqlite3.connect(p)) as db:
                db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",ROWS);db.commit()
            shutil.copyfile(p,a);shutil.copyfile(p,new)
            old=a.stat().st_ino
            def staged(*args,**kwargs):
                result=two_capture_public(*args,**kwargs)
                self.assertEqual(result["category"],"local-only")
                os.replace(new,a);return result
            with patch("wallet_receipt_v2_distinct_capture.two_capture_public",side_effect=staged):
                result=self.call(p,a)
            self.assertNotEqual(old,a.stat().st_ino)
            self.assertEqual(result["category"],"hold");self.assertFalse(result["origin_independence_verified"])
    def test_actual_same_inode_content_change_after_capture_not_detected(self):
        from wallet_receipt_v2_two_capture import two_capture_public
        from wallet_receipt_v2_paired_public import paired_public
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite"
            with closing(sqlite3.connect(p)) as db:
                db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",ROWS);db.commit()
            shutil.copyfile(p,a);old=a.stat().st_ino
            def staged(*args,**kwargs):
                result=two_capture_public(*args,**kwargs)
                with closing(sqlite3.connect(a)) as db:
                    db.execute("UPDATE fixture_pair_content SET digest='changed'");db.commit()
                return result
            with patch("wallet_receipt_v2_distinct_capture.two_capture_public",side_effect=staged):
                result=self.call(p,a)
            self.assertEqual(old,a.stat().st_ino)
            self.assertEqual(result["category"],"local-only")
            self.assertEqual(paired_public(a,content_bytes=PIN)["category"],"hold")
            self.assertFalse(result["fresh_generation_verified"]);self.assertFalse(result["origin_independence_verified"])
if __name__=="__main__":unittest.main()
