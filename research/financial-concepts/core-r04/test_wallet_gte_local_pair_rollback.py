import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import digest
from wallet_gte_local_pair_capture import write_pair,capture_pair,validate_pair
class GteLocalPairRollbackTests(unittest.TestCase):
    def test_actual_transaction_rollback_then_reopen(self):
        pin=digest(expected_context())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";write_pair(p);before=capture_pair(p)
            with closing(sqlite3.connect(p)) as db:
                db.execute("BEGIN");db.execute("UPDATE envelope SET digest='bad'");db.execute("UPDATE selection SET content='bad'")
                inside=db.execute("SELECT envelope.content,envelope.digest,selection.content FROM envelope CROSS JOIN selection").fetchone()
                self.assertEqual(validate_pair(inside,pin)["category"],"hold")
                db.rollback()
            reopened=capture_pair(p);self.assertEqual(reopened,before)
            self.assertEqual(validate_pair(reopened,pin)["category"],"local-pair-capture-match")
    def test_committed_partial_change_reopened_held(self):
        pin=digest(expected_context())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";write_pair(p)
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE envelope SET digest='bad'")
            result=validate_pair(capture_pair(p),pin)
            self.assertEqual(result["category"],"hold")
            self.assertIs(result["global_current_verified"],False);self.assertIs(result["financial_authority"],False)
if __name__=="__main__":unittest.main()
