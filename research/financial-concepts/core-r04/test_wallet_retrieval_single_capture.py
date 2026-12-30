import unittest,sqlite3,tempfile
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt
from wallet_retrieval_single_capture import capture,validate_capture
class SingleCaptureTests(unittest.TestCase):
    def test_one_capture_both_checks_and_later_mutation(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        args=("q1","past-local","en",["wallet","receipt","verified"])
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt.sqlite";self.assertTrue(write_receipt(path,raw,*args))
            old=capture(path)
            self.assertEqual(validate_capture(old,*args)["source_id"],"fixture-past-en")
            with sqlite3.connect(path) as db:db.execute("UPDATE receipt SET result=result||' '")
            db.close()
            self.assertEqual(validate_capture(old,*args)["source_id"],"fixture-past-en")
            self.assertEqual(validate_capture(capture(path),*args)["category"],"hold")
    def test_unavailable_capture_and_wrong_context(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        args=("q4","unknown","en",["wallet"])
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt.sqlite";self.assertTrue(write_receipt(path,raw,*args))
            row=capture(path);self.assertEqual(validate_capture(row,*args)["category"],"unavailable")
            self.assertEqual(validate_capture(row,"q1","past-local","en",["wallet","receipt","verified"])["category"],"hold")
            self.assertEqual(validate_capture(None,*args)["category"],"hold")
if __name__=="__main__":unittest.main()
