import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_selected_six_schema_definitions import inspect_six_definitions
from wallet_gte_local_column_structure import inspect_structure
class GteColumnConstraintLimitTests(unittest.TestCase):
    def test_constraint_and_trigger_outside_selected_metadata(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_structure(p,2),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TABLE generation");db.execute("CREATE TABLE generation(value CHECK(value=2))");db.execute("INSERT INTO generation VALUES(2)")
                with self.assertRaises(sqlite3.IntegrityError):db.execute("UPDATE generation SET value=3")
            self.assertEqual(inspect_structure(p,2),"single-local-row-match");self.assertEqual(inspect_six_definitions(p,2),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:
                    db.execute("DROP TABLE generation");db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
                    db.execute("CREATE TABLE audit(value)");db.execute("CREATE TRIGGER local_audit AFTER UPDATE ON generation BEGIN INSERT INTO audit VALUES(new.value); END")
            self.assertEqual(inspect_six_definitions(p,2),"single-local-row-match");self.assertEqual(inspect_structure(p,2),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=2")
                self.assertEqual(db.execute("SELECT value FROM audit").fetchall(),[(2,)])
