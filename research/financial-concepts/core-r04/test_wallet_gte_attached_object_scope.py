import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_selected_six_schema_definitions import inspect_six_definitions
from wallet_gte_attached_object_scope import inspect_attached_scope,attached_objects
class GteAttachedObjectScopeTests(unittest.TestCase):
    def test_attached_trigger_vs_unrelated_scope(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_attached_scope(p,2),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE audit(value)");db.execute("CREATE TRIGGER local_audit AFTER UPDATE ON generation BEGIN INSERT INTO audit VALUES(new.value); END")
                self.assertEqual(attached_objects(db)[0][1:3],("trigger","generation"))
            self.assertEqual(inspect_six_definitions(p,2),"single-local-row-match");self.assertEqual(inspect_attached_scope(p,2),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TRIGGER local_audit");db.execute("CREATE TABLE unrelated(value)");db.execute("CREATE TRIGGER unrelated_audit AFTER UPDATE ON unrelated BEGIN INSERT INTO audit VALUES(new.value); END")
                self.assertEqual(attached_objects(db),())
            self.assertEqual(inspect_attached_scope(p,2),"single-local-row-match")
