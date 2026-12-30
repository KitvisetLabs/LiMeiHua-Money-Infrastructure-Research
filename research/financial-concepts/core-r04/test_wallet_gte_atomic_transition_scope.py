import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor,RAW as A
from wallet_gte_selector_content import write_selector_content,RAW as S
from wallet_gte_durable_declaration import write_declaration,RAW as D
from wallet_gte_anchor_content import digest_text
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
class GteLocalAtomicTransitionTests(unittest.TestCase):
    def test_actual_rollback_and_commit(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"all.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            with closing(sqlite3.connect(p)) as r,closing(sqlite3.connect(p)) as w:
                def matches(db,g):return project_single_row(capture_row(db),g)["single_local_row_match"]
                def change(table,raw):w.execute(f"UPDATE {table} SET content=?,digest=?",(raw,digest_text(raw)))
                w.execute("BEGIN");w.execute("UPDATE generation SET value=3");change("anchor_content",A[3])
                self.assertFalse(matches(w,2));self.assertFalse(matches(w,3));self.assertTrue(matches(r,2));w.rollback()
                self.assertTrue(matches(w,2))
                w.execute("BEGIN");w.execute("UPDATE generation SET value=3")
                for table,raw in (("anchor_content",A[3]),("selector_content",S[3]),("declaration",D[3])):change(table,raw)
                self.assertTrue(matches(w,3));self.assertTrue(matches(r,2));w.commit()
                self.assertFalse(matches(r,2));self.assertTrue(matches(r,3));self.assertFalse(project_single_row(capture_row(r),3)["global_current_verified"])
