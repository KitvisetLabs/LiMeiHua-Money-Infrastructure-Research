import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_declared_trigger_identity import SQL
from wallet_gte_trigger_endpoint_schema import inspect_endpoint_schema,PURPOSE
class GteEndpointIndexAdverseTests(unittest.TestCase):
    def test_endpoint_index_changes_behavior_without_literal_change(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:
                    db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
                    db.execute("CREATE TABLE unrelated(value)");db.execute("INSERT INTO unrelated VALUES(2)");db.execute("CREATE TABLE audit(value)");db.execute(SQL)
            self.assertEqual(inspect_endpoint_schema(p,2,PURPOSE),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE UNIQUE INDEX unique_audit_fixture ON audit(value)")
            self.assertEqual(inspect_endpoint_schema(p,2,PURPOSE),"single-local-row-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE unrelated SET value=2")
                with self.assertRaises(sqlite3.IntegrityError):
                    with db:db.execute("UPDATE unrelated SET value=2")
                self.assertEqual(db.execute("SELECT value FROM audit").fetchall(),[(2,)])
            self.assertEqual(inspect_endpoint_schema(p,2,PURPOSE),"single-local-row-match")
