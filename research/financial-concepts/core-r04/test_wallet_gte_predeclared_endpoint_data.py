import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_declared_trigger_identity import SQL
from wallet_gte_endpoint_index_inventory_scope import inspect_endpoint_indexes,PURPOSE as OLD
from wallet_gte_predeclared_endpoint_data import inspect_endpoint_data,PURPOSE
class GtePredeclaredEndpointDataTests(unittest.TestCase):
    def test_changed_data_prior_inventory_and_restore(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)");db.execute("CREATE TABLE unrelated(value)");db.execute("INSERT INTO unrelated VALUES(2)");db.execute("CREATE TABLE audit(value)");db.execute(SQL)
            self.assertEqual(inspect_endpoint_data(p,2,PURPOSE),"single-local-row-match")
            for value,clear in ((3,False),(2,False),("2",True),(2,True)):
                with closing(sqlite3.connect(p)) as db:
                    with db:
                        db.execute("UPDATE unrelated SET value=?",(value,))
                        if clear:db.execute("DELETE FROM audit")
                self.assertEqual(inspect_endpoint_indexes(p,2,OLD),"single-local-row-match")
                self.assertEqual(inspect_endpoint_data(p,2,PURPOSE),"single-local-row-match" if type(value) is int and value==2 and clear else "hold")
