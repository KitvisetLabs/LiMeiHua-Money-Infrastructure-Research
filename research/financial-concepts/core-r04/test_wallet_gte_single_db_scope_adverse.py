import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
class GteSingleDBScopeAdverseTests(unittest.TestCase):
    def test_actual_duplicate_missing_type_and_cross_domain(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"all.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                db.execute("CREATE TABLE generation(value)")
                db.execute("INSERT INTO generation VALUES(2)")
                original=capture_row(db)
                self.assertTrue(project_single_row(original,2)["single_local_row_match"])
                db.execute("INSERT INTO generation VALUES(2)")
                self.assertIsNone(capture_row(db))
                db.execute("DELETE FROM generation")
                self.assertIsNone(capture_row(db))
                db.execute("INSERT INTO generation VALUES(2.0)")
                self.assertEqual(type(capture_row(db)[3]),float)
                self.assertFalse(project_single_row(capture_row(db),2)["single_local_row_match"])
                db.execute("UPDATE generation SET value=2")
                db.execute("UPDATE declaration SET content=?,digest=?",original[6:8])
                self.assertFalse(project_single_row(capture_row(db),2)["single_local_row_match"])
                db.execute("UPDATE declaration SET content=?,digest=?",original[8:10])
                out=project_single_row(capture_row(db),2)
                self.assertTrue(out["single_local_row_match"]);self.assertFalse(out["global_current_verified"])
