import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_local_schema_type_gate import inspect_schema_type
from wallet_gte_declaration_schema_definition import inspect_definition
class GteDeclarationSchemaDefinitionTests(unittest.TestCase):
    def test_same_type_extra_column_fails_fixed_sql(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(inspect_definition(p,2),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                row=db.execute("SELECT content,digest FROM declaration").fetchone()
                with db:db.execute("DROP TABLE declaration");db.execute("CREATE TABLE declaration(content TEXT,digest TEXT,extra TEXT)");db.execute("INSERT INTO declaration(content,digest) VALUES(?,?)",row)
            self.assertEqual(inspect_schema_type(p,2),"single-local-row-match")
            self.assertEqual(inspect_definition(p,2),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TABLE declaration");db.execute("CREATE TABLE declaration(content TEXT,digest TEXT)");db.execute("INSERT INTO declaration VALUES(?,?)",row)
            self.assertEqual(inspect_definition(p,2),"single-local-row-match")
