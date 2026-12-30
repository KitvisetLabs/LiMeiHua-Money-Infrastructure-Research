import unittest,sqlite3,tempfile
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt
from wallet_retrieval_receipt_expectation import expected_receipt_digest,read_pair_digest,receipt_digest_matches
class ReceiptExpectationTests(unittest.TestCase):
    def test_expected_before_actual_and_context_swap(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        args=("q1","past-local","en",["wallet","receipt","verified"])
        q2=("q2","past-local","th",["wallet","receipt"])
        pin=expected_receipt_digest(*args)
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt.sqlite"
            self.assertTrue(write_receipt(path,raw,*args))
            self.assertEqual(read_pair_digest(path),pin)
            self.assertTrue(receipt_digest_matches(path,*args))
            self.assertFalse(receipt_digest_matches(path,*q2))
    def test_raw_mutation_changes_observed_not_expected(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q4","unknown","en",["wallet"])
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt.sqlite";self.assertTrue(write_receipt(path,raw,*args))
            pin=expected_receipt_digest(*args)
            with sqlite3.connect(path) as db:db.execute("UPDATE receipt SET result=result||' '")
            db.close()
            self.assertNotEqual(read_pair_digest(path),pin)
            self.assertFalse(receipt_digest_matches(path,*args))
            self.assertEqual(expected_receipt_digest(*args),pin)
if __name__=="__main__":unittest.main()
