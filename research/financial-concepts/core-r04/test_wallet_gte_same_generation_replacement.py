import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration,RAW
from wallet_gte_anchor_content import digest_text
from wallet_gte_local_snapshot_read_boundary import inspect_snapshot,public_snapshot
class GteSameGenerationReplacementTests(unittest.TestCase):
    def test_actual_content_rehash_and_restore(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_snapshot(p,2),"single-local-row-match")
            altered=RAW[2]+" "
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE declaration SET content=?,digest=?",(altered,digest_text(altered)))
                self.assertEqual(db.execute("SELECT value FROM generation").fetchone(),(2,))
            self.assertEqual(inspect_snapshot(p,2),"local-content-hold")
            self.assertEqual(public_snapshot(p,2),public_snapshot(p,None))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE declaration SET content=?,digest=?",(RAW[2],digest_text(RAW[2])))
            status=public_snapshot(p,2);self.assertEqual(status["status"],"single-local-row-match");self.assertFalse(status["global_current_verified"])
