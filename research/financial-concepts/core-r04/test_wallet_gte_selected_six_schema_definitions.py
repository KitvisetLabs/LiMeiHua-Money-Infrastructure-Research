import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_declaration_schema_definition import inspect_definition
from wallet_gte_selected_six_schema_definitions import inspect_six_definitions
class GteSixSchemaDefinitionTests(unittest.TestCase):
    def test_extra_column_outside_old_declaration_gate(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_six_definitions(p,2),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TABLE generation");db.execute("CREATE TABLE generation(value,extra)");db.execute("INSERT INTO generation(value) VALUES(2)")
            self.assertEqual(inspect_definition(p,2),"single-local-row-match")
            self.assertEqual(inspect_six_definitions(p,2),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TABLE generation");db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_six_definitions(p,2),"single-local-row-match")
