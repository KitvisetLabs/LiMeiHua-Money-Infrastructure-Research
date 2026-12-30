import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor
from wallet_gte_receiver_scope_generation import receiver_context,evaluate_context
class GteReceiverScopeGenerationTests(unittest.TestCase):
    def test_exact_synthetic_receiver_scope_and_generation(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";a=Path(d)/"anchor.sqlite";write_pair(p);self.assertTrue(create_anchor(a,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value INTEGER NOT NULL)");db.execute("INSERT INTO generation VALUES(2)")
            c=receiver_context();r=evaluate_context(p,a,c)
            self.assertEqual(r["category"],"synthetic-receiver-scope-match");self.assertIs(r["recipient_authenticated"],False)
            for wrong in (dict(c,scope="other"),dict(c,generation=1),dict(c,version=True),dict(c,recipient_context_digest="wrong"),dict(c,authority=True)):
                self.assertEqual(evaluate_context(p,a,wrong)["category"],"hold")
    def test_context_missing_does_not_open_paths(self):
        self.assertEqual(evaluate_context("unused","unused",None)["category"],"hold")
if __name__=="__main__":unittest.main()
