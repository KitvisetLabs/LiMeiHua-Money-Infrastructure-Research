import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_attached_object_scope import inspect_attached_scope
from wallet_gte_all_trigger_inventory_scope import inspect_trigger_scope,PURPOSE
class GteAllTriggerInventoryScopeTests(unittest.TestCase):
    def test_indirect_and_harmless_trigger_held(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)");db.execute("CREATE TABLE unrelated(value)")
            self.assertEqual(inspect_trigger_scope(p,2,PURPOSE),"single-local-row-match");self.assertEqual(inspect_trigger_scope(p,2,"other"),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TRIGGER indirect AFTER UPDATE ON unrelated BEGIN UPDATE generation SET value=new.value; END")
            self.assertEqual(inspect_attached_scope(p,2),"single-local-row-match");self.assertEqual(inspect_trigger_scope(p,2,PURPOSE),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TRIGGER indirect")
            self.assertEqual(inspect_trigger_scope(p,2,PURPOSE),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE audit(value)");db.execute("CREATE TRIGGER harmless AFTER UPDATE ON unrelated BEGIN INSERT INTO audit VALUES(new.value); END")
            self.assertEqual(inspect_attached_scope(p,2),"single-local-row-match");self.assertEqual(inspect_trigger_scope(p,2,PURPOSE),"hold")
