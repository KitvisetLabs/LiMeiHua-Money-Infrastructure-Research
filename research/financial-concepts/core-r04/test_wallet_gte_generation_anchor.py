import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import digest
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor,advance_anchor,read_anchor,validate_against_anchor
def set_generation(path,n,create=False):
    with closing(sqlite3.connect(path)) as db:
        with db:
            if create:db.execute("CREATE TABLE generation(value INTEGER NOT NULL)");db.execute("INSERT INTO generation VALUES(?)",(n,))
            else:db.execute("UPDATE generation SET value=?",(n,))
class GteGenerationAnchorTests(unittest.TestCase):
    def test_independent_anchor_holds_pair_rollback_and_co_rollback_limit(self):
        pin=digest(expected_context())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";a=Path(d)/"anchor.sqlite";write_pair(p);set_generation(p,1,True)
            self.assertTrue(create_anchor(a,1));self.assertTrue(advance_anchor(a,2));set_generation(p,2)
            self.assertEqual(validate_against_anchor(p,a,pin)["category"],"local-generation-match")
            set_generation(p,1)
            self.assertEqual(validate_against_anchor(p,a,pin)["category"],"hold")
            with closing(sqlite3.connect(a)) as db:
                with db:db.execute("UPDATE anchor SET value=1")
            self.assertEqual(validate_against_anchor(p,a,pin)["category"],"local-generation-match")
            self.assertIs(validate_against_anchor(p,a,pin)["global_current_verified"],False)
    def test_monotonic_api_rejects_repeat_and_lower(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/"anchor.sqlite";self.assertTrue(create_anchor(a,2))
            self.assertFalse(advance_anchor(a,2));self.assertFalse(advance_anchor(a,1))
            self.assertEqual(read_anchor(a),2)
if __name__=="__main__":unittest.main()
