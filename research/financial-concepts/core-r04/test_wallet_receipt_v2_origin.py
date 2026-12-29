import tempfile,unittest,os
from pathlib import Path
from unittest.mock import patch
from wallet_receipt_current_file_fixture import write_original_fixture
from wallet_receipt_v2_origin import origin_benchmark
from test_wallet_receipt_v2_benchmark import PIN,ROW
from test_wallet_receipt_v2_ordinal import SEQ
ORIGIN=b'["lmh-v2-origin",2,"fixture-candidate-a","fixture-reference-b","fixture-review-v2"]'
class V2OriginTests(unittest.TestCase):
    def call(self,p,a,origin=ORIGIN):
        return origin_benchmark(p,a,origin_bytes=origin,sequence_bytes=SEQ,benchmark_bytes=PIN)
    def check(self,x,cat):
        self.assertEqual(x["category"],cat)
        self.assertTrue(all(v is False for k,v in x.items() if k!="category"))
    def test_distinct_files_are_not_provenance(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"candidate.sqlite",Path(d)/"anchor.sqlite"
            for x in (p,a):write_original_fixture(x,ROW)
            self.check(self.call(p,a),"isolated-fixture-match")
    def test_same_inode_holds_before_content(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"candidate.sqlite",Path(d)/"alias.sqlite"
            write_original_fixture(p,ROW);os.link(p,a)
            with patch("wallet_receipt_v2_benchmark.read_original_fixture") as read:
                self.check(self.call(p,a),"hold");read.assert_not_called()
    def test_missing_or_wrong_origin(self):
        with patch("wallet_receipt_v2_benchmark.read_original_fixture") as read:
            self.check(self.call(None,None,None),"unavailable")
            self.check(self.call(None,None,b"wrong"),"hold")
            self.check(self.call(None,None),"unavailable")
            read.assert_not_called()
if __name__=="__main__":unittest.main()
