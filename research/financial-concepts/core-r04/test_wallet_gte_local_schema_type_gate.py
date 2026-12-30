import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_local_snapshot_read_boundary import inspect_snapshot
from wallet_gte_local_schema_type_gate import inspect_schema_type
class GteLocalSchemaTypeGateTests(unittest.TestCase):
    def test_same_content_view_fails_new_scope(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_schema_type(p,2),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("ALTER TABLE declaration RENAME TO declaration_backup");db.execute("CREATE VIEW declaration AS SELECT content,digest FROM declaration_backup")
            self.assertEqual(inspect_snapshot(p,2),"single-local-row-match")
            self.assertEqual(inspect_schema_type(p,2),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP VIEW declaration");db.execute("ALTER TABLE declaration_backup RENAME TO declaration")
            self.assertEqual(inspect_schema_type(p,2),"single-local-row-match")
