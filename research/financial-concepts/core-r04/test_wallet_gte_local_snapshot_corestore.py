import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor,RAW as A
from wallet_gte_selector_content import write_selector_content,RAW as S
from wallet_gte_durable_declaration import write_declaration,RAW as D
from wallet_gte_anchor_content import digest_text
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
class GteLocalSnapshotCorestoreTests(unittest.TestCase):
    def test_actual_backup_restore_and_independent_generation(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"live.sqlite";saved=Path(d)/"old.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
                with closing(sqlite3.connect(saved)) as backup:db.backup(backup)
                with db:
                    db.execute("UPDATE generation SET value=3")
                    for table,raw in (("anchor_content",A[3]),("selector_content",S[3]),("declaration",D[3])):
                        db.execute(f"UPDATE {table} SET content=?,digest=?",(raw,digest_text(raw)))
            with closing(sqlite3.connect(p)) as db:
                self.assertTrue(project_single_row(capture_row(db),3)["single_local_row_match"])
                with closing(sqlite3.connect(saved)) as backup:backup.backup(db)
            with closing(sqlite3.connect(p)) as db:
                row=capture_row(db)
                self.assertFalse(project_single_row(row,3)["single_local_row_match"])
                old=project_single_row(row,2);self.assertTrue(old["single_local_row_match"]);self.assertFalse(old["global_current_verified"])
