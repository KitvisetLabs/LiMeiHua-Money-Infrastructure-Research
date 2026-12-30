import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_neutral_availability_v2 import render_availability_v2
from wallet_gte_neutral_availability_v3 import render_availability_v3
from wallet_gte_localized_availability import localized_availability
class GteNeutralAvailabilityV3Tests(unittest.TestCase):
    def test_valid_content_before_local_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"p.sqlite";a=Path(d)/"a.sqlite";m=Path(d)/"missing.sqlite"
            write_pair(p);self.assertTrue(create_anchor(a,2));c=receiver_context()
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(render_availability_v3(p,a,c)["status"],"local-observations-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=1")
            self.assertEqual(render_availability_v3(p,a,c)["status"],"local-generation-hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE selection SET content='{}'")
            self.assertEqual(render_availability_v2(p,a,c)["status"],"local-generation-hold")
            for lang in ("en","th"):
                baseline=localized_availability(render_availability_v3(m,a,c),lang)
                self.assertEqual(localized_availability(render_availability_v3(p,a,c),lang),baseline)
            self.assertFalse(m.exists())
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=NULL")
            self.assertEqual(render_availability_v3(p,a,c)["status"],"local-evidence-unavailable")
if __name__=="__main__":unittest.main()
