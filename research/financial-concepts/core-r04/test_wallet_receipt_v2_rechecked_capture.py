import tempfile,sqlite3,shutil,unittest
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from test_wallet_receipt_v2_paired_content import PIN,ROWS,SCHEMA
from test_wallet_receipt_v2_public_observation_pair import FIRST,SECOND
from test_wallet_receipt_v2_distinct_capture import SCOPE
from wallet_receipt_v2_rechecked_capture import rechecked_capture_public
class V2RecheckTests(unittest.TestCase):
    def call(self,p,a):
        return rechecked_capture_public(p,a,scope_bytes=SCOPE,previous=FIRST,current=SECOND,content_bytes=PIN)
    def make(self,p,a):
        with closing(sqlite3.connect(p)) as db:
            db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",ROWS);db.commit()
        shutil.copyfile(p,a)
    def test_actual_exact_rounds(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";self.make(p,a)
            out=self.call(p,a);self.assertEqual(out["category"],"local-only")
            self.assertFalse(out["fresh_generation_verified"])
    def test_actual_same_inode_mutation_recheck_holds(self):
        from wallet_receipt_v2_distinct_capture import distinct_capture_public
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";self.make(p,a);seen=[];old=a.stat().st_ino
            def staged(*args,**kwargs):
                out=distinct_capture_public(*args,**kwargs);seen.append(out["category"])
                if len(seen)==1:
                    with closing(sqlite3.connect(a)) as db:db.execute("UPDATE fixture_pair_content SET digest='changed'");db.commit()
                return out
            with patch("wallet_receipt_v2_rechecked_capture.distinct_capture_public",side_effect=staged):
                out=self.call(p,a)
            self.assertEqual(old,a.stat().st_ino);self.assertEqual(seen,["local-only","hold"])
            self.assertEqual(out["category"],"hold");self.assertFalse(out["origin_independence_verified"])
    def test_no_recheck_when_unavailable(self):
        with patch("wallet_receipt_v2_rechecked_capture.distinct_capture_public",return_value={"category":"unavailable"}) as m:
            self.assertEqual(self.call(None,None)["category"],"unavailable");m.assert_called_once()
    def test_actual_mutation_after_final_capture_remains_historical_match(self):
        from wallet_receipt_v2_distinct_capture import distinct_capture_public
        from wallet_receipt_v2_paired_public import paired_public
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";self.make(p,a);seen=[]
            def staged(*args,**kwargs):
                out=distinct_capture_public(*args,**kwargs);seen.append(out["category"])
                if len(seen)==2:
                    with closing(sqlite3.connect(a)) as db:db.execute("UPDATE fixture_pair_content SET digest='changed-after-final'");db.commit()
                return out
            with patch("wallet_receipt_v2_rechecked_capture.distinct_capture_public",side_effect=staged):
                out=self.call(p,a)
            self.assertEqual(seen,["local-only","local-only"])
            self.assertEqual(out["category"],"local-only")
            self.assertEqual(paired_public(a,content_bytes=PIN)["category"],"hold")
            self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["full_stack_verified"])
            self.assertFalse(out["origin_independence_verified"])
if __name__=="__main__":unittest.main()
