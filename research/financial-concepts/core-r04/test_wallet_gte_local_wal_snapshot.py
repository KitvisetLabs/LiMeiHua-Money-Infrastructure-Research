import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import digest
from wallet_gte_local_pair_capture import write_pair,capture_pair,validate_pair
QUERY="SELECT envelope.content,envelope.digest,selection.content FROM envelope CROSS JOIN selection"
class GteLocalWalSnapshotTests(unittest.TestCase):
    def test_two_actual_connections_read_snapshot_after_writer_commit(self):
        pin=digest(expected_context())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";write_pair(p)
            with closing(sqlite3.connect(p)) as setup:self.assertEqual(setup.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal")
            with closing(sqlite3.connect(p)) as reader,closing(sqlite3.connect(p)) as writer:
                reader.execute("BEGIN")
                before=reader.execute(QUERY).fetchone()
                self.assertEqual(validate_pair(before,pin)["category"],"local-pair-capture-match")
                with writer:writer.execute("UPDATE envelope SET digest='changed'")
                old=reader.execute(QUERY).fetchone()
                self.assertEqual(old,before)
                self.assertIs(validate_pair(old,pin)["global_current_verified"],False)
                self.assertEqual(validate_pair(capture_pair(p),pin)["category"],"hold")
                reader.rollback()
    def test_new_observation_after_read_transaction_ends(self):
        pin=digest(expected_context())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";write_pair(p)
            with closing(sqlite3.connect(p)) as db:
                self.assertEqual(db.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal")
                with db:db.execute("UPDATE selection SET content='bad'")
            self.assertEqual(validate_pair(capture_pair(p),pin)["category"],"hold")
if __name__=="__main__":unittest.main()
