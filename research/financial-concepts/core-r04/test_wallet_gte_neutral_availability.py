import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_neutral_availability import render_availability
class GteNeutralAvailabilityTests(unittest.TestCase):
    def test_actual_unavailable_stale_and_matched_neutral_labels(self):
        c=receiver_context()
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"p.sqlite";a=Path(d)/"a.sqlite"
            self.assertEqual(render_availability(p,a,c)["status"],"local-evidence-unavailable")
            self.assertFalse(p.exists());self.assertFalse(a.exists())
            write_pair(p);self.assertTrue(create_anchor(a,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value INTEGER NOT NULL)");db.execute("INSERT INTO generation VALUES(2)")
            match=render_availability(p,a,c);self.assertEqual(match["status"],"local-observations-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=1")
            stale=render_availability(p,a,c);self.assertEqual(stale["status"],"local-generation-hold")
            for r in (match,stale):
                self.assertNotIn("generation",r);self.assertNotIn("recipient",r);self.assertNotIn("path",r)
                self.assertIs(r["global_current_verified"],False);self.assertIs(r["financial_authority"],False)
    def test_malformed_context_generic_hold(self):
        self.assertEqual(render_availability("unused","unused",dict(receiver_context(),scope="wrong"))["status"],"hold")
if __name__=="__main__":unittest.main()
