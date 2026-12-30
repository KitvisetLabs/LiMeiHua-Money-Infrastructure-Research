import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_declared_trigger_identity import SQL
from wallet_gte_trigger_endpoint_schema import inspect_endpoint_schema,PURPOSE as OLD
from wallet_gte_endpoint_index_inventory_scope import inspect_endpoint_indexes,PURPOSE
class GteEndpointIndexInventoryTests(unittest.TestCase):
    def test_endpoint_vs_unrelated_sibling_indexes(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)");db.execute("CREATE TABLE unrelated(value)");db.execute("CREATE TABLE audit(value)");db.execute(SQL)
            self.assertEqual(inspect_endpoint_indexes(p,2,PURPOSE),"single-local-row-match")
            for sql in ("CREATE UNIQUE INDEX fixture_idx ON audit(value)","CREATE INDEX fixture_idx ON unrelated(value)"):
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute(sql)
                self.assertEqual(inspect_endpoint_schema(p,2,OLD),"single-local-row-match");self.assertEqual(inspect_endpoint_indexes(p,2,PURPOSE),"hold")
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("DROP INDEX fixture_idx")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE sibling(value)");db.execute("CREATE INDEX sibling_idx ON sibling(value)")
            self.assertEqual(inspect_endpoint_indexes(p,2,PURPOSE),"single-local-row-match")
