import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_selected_six_schema_definitions import inspect_six_definitions
from wallet_gte_local_column_structure import inspect_structure
from wallet_gte_attached_object_scope import inspect_attached_scope,attached_objects
class GteAttachedIndexScopeTests(unittest.TestCase):
    def test_explicit_index_and_null_sql_autoindex(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
                with db:db.execute("CREATE INDEX idx_fixture ON generation(value)")
                self.assertEqual(attached_objects(db)[0][1:3],("index","generation"))
            self.assertEqual(inspect_six_definitions(p,2),"single-local-row-match");self.assertEqual(inspect_attached_scope(p,2),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP INDEX idx_fixture")
            self.assertEqual(inspect_attached_scope(p,2),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TABLE generation");db.execute("CREATE TABLE generation(value UNIQUE)");db.execute("INSERT INTO generation VALUES(2)")
                self.assertEqual(attached_objects(db)[0][1:4],("index","generation",None))
                with self.assertRaises(sqlite3.IntegrityError):db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_structure(p,2),"single-local-row-match");self.assertEqual(inspect_attached_scope(p,2),"hold")
