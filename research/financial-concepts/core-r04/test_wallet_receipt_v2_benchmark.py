import tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from wallet_receipt_current_file_fixture import write_original_fixture
from wallet_receipt_v2_benchmark import benchmark_panel
ROW=("fixture-v2-benchmark","fixture-review-v2",4,19,"not-revoked","fixture-content-v2")
PIN=b'["lmh-v2-benchmark",2,"fixture-local-research","fixture-review-v2",4,19,"fixture-content-v2"]'
class V2BenchmarkTests(unittest.TestCase):
    def assert_no_authority(self,result):
        for k,v in result.items():
            if k!="category":self.assertIs(v,False)
    def test_actual_isolated_match(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"candidate.sqlite",Path(d)/"reference.sqlite"
            for x in (p,a):write_original_fixture(x,ROW)
            result=benchmark_panel(p,a,benchmark_bytes=PIN)
            self.assertEqual(result["category"],"isolated-fixture-match")
            self.assert_no_authority(result)
    def test_actual_co_rollback(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"candidate.sqlite",Path(d)/"reference.sqlite"
            for x in (p,a):write_original_fixture(x,ROW[:2]+(3,18)+ROW[4:])
            result=benchmark_panel(p,a,benchmark_bytes=PIN)
            self.assertEqual(result["category"],"hold");self.assert_no_authority(result)
    def test_wrong_contract_zero_read(self):
        with patch("wallet_receipt_v2_benchmark.read_original_fixture") as read:
            for pin,cat in [(None,"unavailable"),(PIN.replace(b"19",b"18"),"hold"),(bytearray(PIN),"hold")]:
                result=benchmark_panel(None,None,benchmark_bytes=pin)
                self.assertEqual(result["category"],cat);self.assert_no_authority(result)
            read.assert_not_called()
if __name__=="__main__":unittest.main()
