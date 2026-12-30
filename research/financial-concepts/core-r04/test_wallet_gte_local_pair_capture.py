import unittest,tempfile,sqlite3
from pathlib import Path
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import digest
from wallet_gte_local_pair_capture import write_pair,capture_pair,validate_pair
class GteLocalPairCaptureTests(unittest.TestCase):
    def test_actual_single_query_pair_and_later_mutation(self):
        pin=digest(expected_context())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";write_pair(p)
            row=capture_pair(p);result=validate_pair(row,pin)
            self.assertEqual(result["category"],"local-pair-capture-match")
            self.assertIs(result["local_pair_single_capture"],True);self.assertIs(result["global_current_verified"],False)
            with sqlite3.connect(p) as db:db.execute("UPDATE envelope SET digest='wrong'")
            db.close()
            self.assertEqual(validate_pair(row,pin)["category"],"local-pair-capture-match")
            self.assertEqual(validate_pair(capture_pair(p),pin)["category"],"hold")
    def test_duplicate_or_missing_pair_hold(self):
        pin=digest(expected_context())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";write_pair(p)
            with sqlite3.connect(p) as db:db.execute("INSERT INTO selection SELECT * FROM selection")
            db.close()
            self.assertIsNone(capture_pair(p));self.assertEqual(validate_pair(None,pin)["category"],"hold")
if __name__=="__main__":unittest.main()
