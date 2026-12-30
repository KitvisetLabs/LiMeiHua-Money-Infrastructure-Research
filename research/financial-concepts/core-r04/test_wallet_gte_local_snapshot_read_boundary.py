import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_local_snapshot_read_boundary import inspect_snapshot,public_snapshot
class GteLocalSnapshotReadBoundaryTests(unittest.TestCase):
    def test_real_path_adverse_and_neutral_marker(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"valid.sqlite";missing=Path(d)/"missing.sqlite";bad=Path(d)/"bad.sqlite";bad.write_bytes(b"not sqlite");write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_snapshot(p,2),"single-local-row-match")
            self.assertEqual(inspect_snapshot(p,3),"local-content-hold")
            self.assertEqual(inspect_snapshot(missing,None),"expectation-unavailable")
            for path in (missing,bad):self.assertEqual(inspect_snapshot(path,2),"local-read-unavailable")
            self.assertFalse(missing.exists())
            hold=public_snapshot(p,3)
            for path,g in ((missing,2),(bad,2),(p,None)):self.assertEqual(public_snapshot(path,g),hold)
            self.assertFalse(hold["financial_authority"]);self.assertFalse(hold["global_current_verified"])
