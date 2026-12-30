import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import digest
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor,validate_against_anchor
from wallet_gte_receiver_generation import validate_receiver
class GteReceiverGenerationTests(unittest.TestCase):
    def test_fixed_receiver_generation_holds_actual_co_rollback(self):
        pin=digest(expected_context());receiver=2
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";a=Path(d)/"anchor.sqlite";write_pair(p);self.assertTrue(create_anchor(a,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value INTEGER NOT NULL)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(validate_receiver(p,a,receiver,pin)["category"],"local-generation-match")
            for path,table in ((p,"generation"),(a,"anchor")):
                with closing(sqlite3.connect(path)) as db:
                    with db:db.execute("UPDATE "+table+" SET value=1")
            self.assertEqual(validate_against_anchor(p,a,pin)["category"],"local-generation-match")
            self.assertEqual(validate_receiver(p,a,receiver,pin)["category"],"hold")
            self.assertEqual(validate_receiver(p,a,1,pin)["category"],"local-generation-match")
    def test_receiver_unknown_holds(self):
        self.assertEqual(validate_receiver("unused","unused",None,"x")["category"],"hold")
if __name__=="__main__":unittest.main()
