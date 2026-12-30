import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
class GteSingleDBScopeSnapshotTests(unittest.TestCase):
    def test_actual_single_db_wal_snapshot_is_not_current(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"all.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                db.execute("PRAGMA journal_mode=WAL")
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            with closing(sqlite3.connect(p)) as reader,closing(sqlite3.connect(p)) as writer:
                reader.execute("BEGIN")
                old=capture_row(reader);self.assertTrue(project_single_row(old,2)["single_local_row_match"])
                with writer:writer.execute("UPDATE selection SET content='{}'")
                self.assertEqual(capture_row(reader),old)
                self.assertTrue(project_single_row(capture_row(reader),2)["single_local_row_match"])
                reader.rollback()
                fresh=capture_row(reader)
                self.assertFalse(project_single_row(fresh,2)["single_local_row_match"])
                self.assertFalse(project_single_row(old,2)["global_current_verified"])
if __name__=="__main__":unittest.main()
