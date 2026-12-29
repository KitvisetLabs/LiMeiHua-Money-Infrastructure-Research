import sqlite3,tempfile,unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch
from test_wallet_receipt_v2_paired_content import PIN,ROWS,SCHEMA
from wallet_receipt_v2_public_reference import observed_public
REF=b'["lmh-v2-local-observation",2,"fixture-review-v2",4,19,1,"fixture-content-v2"]'
class V2PublicReferenceTests(unittest.TestCase):
    def test_actual_exact_repeated_reference_no_freshness(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite"
            with closing(sqlite3.connect(p)) as db:
                db.execute(SCHEMA);db.executemany("INSERT INTO fixture_pair_content VALUES (?,?,?,?,?,?)",ROWS);db.commit()
            one=observed_public(p,observation_bytes=REF,content_bytes=PIN,locale="th")
            two=observed_public(p,observation_bytes=REF,content_bytes=PIN,locale="th")
            self.assertEqual(one,two);self.assertEqual(one["category"],"local-only")
            self.assertFalse(one["fresh_generation_verified"]);self.assertFalse(one["origin_independence_verified"])
            self.assertNotIn("fixture-content",str(one))
    def test_wrong_reference_zero_actual_reads(self):
        with patch("wallet_receipt_v2_paired_content.Path") as path:
            for ref,cat in [(None,"unavailable"),(REF.replace(b"19",b"18"),"hold"),(REF.replace(b",1,",b",2,"),"hold")]:
                self.assertEqual(observed_public(None,observation_bytes=ref,content_bytes=PIN)["category"],cat)
            path.assert_not_called()
if __name__=="__main__":unittest.main()
