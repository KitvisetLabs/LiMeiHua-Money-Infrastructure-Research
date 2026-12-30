import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_localized_availability import localized_availability
from wallet_gte_neutral_availability import render_availability
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor
class GteErrorMinimizationTests(unittest.TestCase):
    def test_actual_different_unavailable_causes_same_projection(self):
        with tempfile.TemporaryDirectory() as d:
            paths=[Path(d)/name for name in ("missing","bad-pair","bad-anchor","valid-pair","valid-anchor","empty")]
            m,bp,ba,p,a,z=paths
            bp.write_bytes(b"arbitrary pair fixture");ba.write_bytes(b"arbitrary anchor fixture")
            write_pair(p);self.assertTrue(create_anchor(a,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value INTEGER NOT NULL)");db.execute("INSERT INTO generation VALUES(2)")
            with closing(sqlite3.connect(z)) as db:
                with db:db.execute("CREATE TABLE unrelated(value INTEGER)")
            before={x:x.read_bytes() for x in paths if x.exists()}
            c=receiver_context()
            for lang in ("en","th"):
                baseline=localized_availability(render_availability(m,a,c),lang)
                self.assertEqual(baseline["status"],"local-evidence-unavailable")
                for pair,anchor in ((p,m),(bp,a),(p,ba),(z,a),(p,z)):
                    self.assertEqual(localized_availability(render_availability(pair,anchor,c),lang),baseline)
                self.assertNotEqual(localized_availability(render_availability(p,a,c),lang),baseline)
                self.assertEqual(localized_availability(render_availability(p,a,dict(c,scope="wrong")),lang)["status"],"hold")
            self.assertFalse(m.exists())
            self.assertEqual({x:x.read_bytes() for x in paths if x.exists()},before)
if __name__=="__main__":unittest.main()
