import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import context_for,write_versioned_anchor
from wallet_gte_anchor_content import digest_text
from wallet_gte_selector_content import RAW,write_selector_content,read_selector_content
from wallet_gte_content_selector_gate import project_content_selector
from wallet_gte_localized_availability import localized_availability
class GteContentSelectorGateTests(unittest.TestCase):
    def test_actual_valid_replacement_held_by_independent_generation(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,m=[Path(d)/n for n in ("pair","anchor","selector","missing")]
            write_pair(p);self.assertTrue(write_versioned_anchor(a,2));self.assertTrue(write_selector_content(s,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(project_content_selector(p,a,s,context_for(2),2)["status"],"local-observations-match")
            with closing(sqlite3.connect(s)) as db:
                with db:db.execute("UPDATE selector_content SET content=?,digest=?",(RAW[3],digest_text(RAW[3])))
            self.assertEqual(read_selector_content(s),3)
            for lang in ("en","th"):
                self.assertEqual(localized_availability(project_content_selector(p,a,s,context_for(2),2),lang),localized_availability(project_content_selector(p,a,m,context_for(2),2),lang))
            self.assertFalse(m.exists());self.assertEqual(project_content_selector(p,a,s,context_for(3),2)["status"],"hold")
            self.assertEqual(project_content_selector(p,a,s,context_for(3),3)["status"],"local-evidence-unavailable")
            a.unlink();self.assertTrue(write_versioned_anchor(a,3))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=3")
            self.assertEqual(project_content_selector(p,a,s,context_for(3),3)["status"],"local-observations-match")
if __name__=="__main__":unittest.main()
