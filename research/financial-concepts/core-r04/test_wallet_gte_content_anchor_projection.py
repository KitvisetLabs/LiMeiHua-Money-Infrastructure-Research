import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_anchor_content import write_content_anchor,EXPECTED_RAW,digest_text
from wallet_gte_content_anchor_projection import project_content_anchor
from wallet_gte_localized_availability import localized_availability
class GteContentAnchorProjectionTests(unittest.TestCase):
    def test_actual_integer_only_and_cochanged_anchor_denied(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"p.sqlite";a=Path(d)/"content.sqlite";old=Path(d)/"integer.sqlite";m=Path(d)/"absent.sqlite"
            write_pair(p);write_content_anchor(a);self.assertTrue(create_anchor(old,2));c=receiver_context()
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(project_content_anchor(p,a,c)["status"],"local-observations-match")
            self.assertEqual(project_content_anchor(p,old,c)["status"],"local-evidence-unavailable")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=1")
            self.assertEqual(project_content_anchor(p,a,c)["status"],"local-generation-hold")
            with closing(sqlite3.connect(a)) as db:
                raw=EXPECTED_RAW.replace("fixture-local-anchor","other")
                with db:db.execute("UPDATE anchor_content SET content=?,digest=?",(raw,digest_text(raw)))
            for lang in ("th","en"):
                self.assertEqual(localized_availability(project_content_anchor(p,a,c),lang),localized_availability(project_content_anchor(p,m,c),lang))
            self.assertFalse(m.exists())
if __name__=="__main__":unittest.main()
