import sqlite3,tempfile,unittest
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from wallet_receipt_v2_two_capture import two_capture_public
from test_wallet_receipt_v2_paired_content import PIN,ROWS,SCHEMA
from test_wallet_receipt_v2_public_observation_pair import FIRST,SECOND
class V2TwoCaptureTests(unittest.TestCase):
    def write(self,p,rows):
        with closing(sqlite3.connect(p)) as db:
            db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",rows);db.commit()
    def call(self,p,a):
        return two_capture_public(p,a,previous=FIRST,current=SECOND,content_bytes=PIN)
    def test_two_actual_exact_captures(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"a.sqlite",Path(d)/"b.sqlite"
            for x in (p,a):self.write(x,ROWS)
            result=self.call(p,a)
            self.assertEqual(result["category"],"local-only")
            self.assertFalse(result["fresh_generation_verified"]);self.assertFalse(result["origin_independence_verified"])
    def test_actual_changed_second_and_missing(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"a.sqlite",Path(d)/"b.sqlite"
            self.write(p,ROWS);self.write(a,[ROWS[0],(*ROWS[1][:-1],"wrong")])
            self.assertEqual(self.call(p,a)["category"],"hold")
            self.assertEqual(self.call(p,Path(d)/"missing")["category"],"unavailable")
    def test_wrong_order_no_reads(self):
        with patch("wallet_receipt_v2_two_capture.paired_public") as read:
            x=two_capture_public(None,None,previous=SECOND,current=FIRST,content_bytes=PIN)
            self.assertEqual(x["category"],"hold");read.assert_not_called()
if __name__=="__main__":unittest.main()
