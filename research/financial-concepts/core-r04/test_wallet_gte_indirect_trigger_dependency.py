import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_attached_object_scope import inspect_attached_scope,attached_objects
class GteIndirectTriggerDependencyTests(unittest.TestCase):
    def test_unrelated_trigger_changes_selected_state(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:
                    db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
                    db.execute("CREATE TABLE unrelated(value)");db.execute("INSERT INTO unrelated VALUES(2)")
                    db.execute("CREATE TRIGGER unrelated_fixture AFTER UPDATE ON unrelated BEGIN UPDATE generation SET value=new.value; END")
                self.assertEqual(attached_objects(db),())
            self.assertEqual(inspect_attached_scope(p,2),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE unrelated SET value=3")
                self.assertEqual(db.execute("SELECT value FROM generation").fetchone(),(3,))
                self.assertEqual(attached_objects(db),())
            self.assertEqual(inspect_attached_scope(p,2),"hold");self.assertEqual(inspect_attached_scope(p,3),"hold")
