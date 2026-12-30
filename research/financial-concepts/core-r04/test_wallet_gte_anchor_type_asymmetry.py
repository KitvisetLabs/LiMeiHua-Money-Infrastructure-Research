import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_neutral_availability_v2 import render_availability_v2
from wallet_gte_localized_availability import localized_availability,FLAGS
class GteAnchorTypeAsymmetryTests(unittest.TestCase):
    def test_actual_anchor_invalid_and_pair_invalid_distinct(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";a=Path(d)/"anchor.sqlite";write_pair(p)
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            with closing(sqlite3.connect(a)) as db:
                with db:db.execute("CREATE TABLE anchor(value)")
            c=receiver_context()
            for v,wanted in ((2,"local-observations-match"),(1,"local-generation-hold"),(3,"local-generation-hold"),("2","local-evidence-unavailable"),(2.0,"local-evidence-unavailable"),(None,"local-evidence-unavailable"),(b"2","local-evidence-unavailable"),(0,"local-evidence-unavailable")):
                with closing(sqlite3.connect(a)) as db:
                    with db:db.execute("DELETE FROM anchor");db.execute("INSERT INTO anchor VALUES(?)",(v,))
                out=render_availability_v2(p,a,c);self.assertEqual(out["status"],wanted)
                self.assertTrue(all(out[k] is False for k in FLAGS))
            with closing(sqlite3.connect(a)) as db:
                with db:db.execute("DELETE FROM anchor");db.execute("INSERT INTO anchor VALUES(2)")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value='2'")
            self.assertEqual(localized_availability(render_availability_v2(p,a,c),"en")["status"],"hold")
            with closing(sqlite3.connect(a)) as db:
                with db:db.execute("UPDATE anchor SET value='2'")
            self.assertEqual(localized_availability(render_availability_v2(p,a,c),"en")["status"],"local-evidence-unavailable")
if __name__=="__main__":unittest.main()
