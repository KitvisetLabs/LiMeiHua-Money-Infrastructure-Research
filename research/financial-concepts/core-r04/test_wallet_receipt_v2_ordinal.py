import tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from wallet_receipt_current_file_fixture import write_original_fixture
from wallet_receipt_v2_ordinal import ordinal_benchmark
from test_wallet_receipt_v2_benchmark import PIN,ROW
SEQ=b'["lmh-receipt-sequence",2,[[1,"fixture-event",4,19],[2,"fixture-event",4,19]]]'
class V2OrdinalTests(unittest.TestCase):
    def test_actual_exact_sequence(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"candidate.sqlite",Path(d)/"reference.sqlite"
            for x in (p,a):write_original_fixture(x,ROW)
            out=ordinal_benchmark(p,a,sequence_bytes=SEQ,benchmark_bytes=PIN)
            self.assertEqual(out["category"],"isolated-fixture-match")
            self.assertTrue(all(v is False for k,v in out.items() if k!="category"))
    def test_altered_ordinals_zero_read(self):
        with patch("wallet_receipt_v2_benchmark.read_original_fixture") as read:
            for q,cat in [(None,"unavailable"),(SEQ.replace(b'[2,',b'[1,'),"hold"),(SEQ.replace(b'[2,',b'[3,'),"hold"),(SEQ.replace(b',2,[[',b',1,[['),"hold")]:
                out=ordinal_benchmark(None,None,sequence_bytes=q,benchmark_bytes=PIN)
                self.assertEqual(out["category"],cat)
                self.assertTrue(all(v is False for k,v in out.items() if k!="category"))
            read.assert_not_called()
if __name__=="__main__":unittest.main()
