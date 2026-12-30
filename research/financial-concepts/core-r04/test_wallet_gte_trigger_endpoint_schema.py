import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_declared_trigger_identity import inspect_declared_trigger,PURPOSE as OLD,SQL
from wallet_gte_trigger_endpoint_schema import inspect_endpoint_schema,PURPOSE
class GteTriggerEndpointSchemaTests(unittest.TestCase):
    def test_destination_and_source_scope(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:
                    db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
                    db.execute("CREATE TABLE unrelated(value)");db.execute("CREATE TABLE audit(value)");db.execute(SQL)
            self.assertEqual(inspect_endpoint_schema(p,2,PURPOSE),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TABLE audit");db.execute("CREATE TABLE audit(value TEXT)")
            self.assertEqual(inspect_declared_trigger(p,2,OLD),"single-local-row-match");self.assertEqual(inspect_endpoint_schema(p,2,PURPOSE),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TABLE audit");db.execute("CREATE TABLE audit(value)");db.execute("DROP TABLE unrelated");db.execute("CREATE TABLE unrelated(value TEXT)");db.execute(SQL)
            self.assertEqual(inspect_declared_trigger(p,2,OLD),"single-local-row-match");self.assertEqual(inspect_endpoint_schema(p,2,PURPOSE),"hold")
