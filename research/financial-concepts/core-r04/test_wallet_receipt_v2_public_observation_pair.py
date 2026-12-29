import tempfile,sqlite3,unittest
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from test_wallet_receipt_v2_paired_content import PIN,ROWS,SCHEMA
from wallet_receipt_v2_public_observation_pair import observation_pair_public
FIRST=b'["lmh-v2-local-observation",2,"fixture-review-v2",4,19,1,"fixture-content-v2"]'
SECOND=b'["lmh-v2-local-observation",2,"fixture-review-v2",4,19,2,"fixture-content-v2"]'
class V2ObservationPairTests(unittest.TestCase):
    def test_actual_two_reference_order_no_generation_claim(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite"
            with closing(sqlite3.connect(p)) as db:
                db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",ROWS);db.commit()
            x=observation_pair_public(p,previous=FIRST,current=SECOND,content_bytes=PIN)
            self.assertEqual(x["category"],"local-only");self.assertFalse(x["fresh_generation_verified"])
            self.assertEqual(x,observation_pair_public(p,previous=FIRST,current=SECOND,content_bytes=PIN))
    def test_reverse_duplicate_missing_no_read(self):
        with patch("wallet_receipt_v2_paired_content.Path") as read:
            for a,b,cat in [(SECOND,FIRST,"hold"),(FIRST,FIRST,"hold"),(FIRST,None,"unavailable"),(FIRST,SECOND.replace(b"19",b"18"),"hold")]:
                x=observation_pair_public(None,previous=a,current=b,content_bytes=PIN)
                self.assertEqual(x["category"],cat)
            read.assert_not_called()
if __name__=="__main__":unittest.main()
