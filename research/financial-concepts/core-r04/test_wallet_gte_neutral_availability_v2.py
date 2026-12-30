import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_neutral_availability_v2 import render_availability_v2
from wallet_gte_localized_availability import localized_availability,FLAGS
class GteNeutralAvailabilityV2Tests(unittest.TestCase):
    def test_wrong_types_not_suggested_stale(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"p.sqlite";a=Path(d)/"a.sqlite";write_pair(p);self.assertTrue(create_anchor(a,2));c=receiver_context()
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)")
            for v,wanted in ((2,"local-observations-match"),(1,"local-generation-hold"),(3,"local-generation-hold"),(2.0,"hold"),("2","hold"),(b"2","hold"),(None,"hold"),(0,"hold"),(-1,"hold")):
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("DELETE FROM generation");db.execute("INSERT INTO generation VALUES(?)",(v,))
                out=render_availability_v2(p,a,c)
                self.assertEqual(out["status"],wanted)
                self.assertEqual(localized_availability(out,"th")["status"],wanted)
                self.assertTrue(all(out[k] is False for k in FLAGS))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(render_availability_v2(p,a,c)["status"],"local-evidence-unavailable")
if __name__=="__main__":unittest.main()
