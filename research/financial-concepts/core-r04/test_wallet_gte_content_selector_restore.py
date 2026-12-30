import unittest,tempfile,sqlite3,shutil
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import context_for,write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_content_selector_gate import project_content_selector
class GteContentSelectorRestoreTests(unittest.TestCase):
    def test_actual_three_content_files_restore_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,bp,ba,bs=[Path(d)/n for n in ("p","a","s","bp","ba","bs")]
            write_pair(p);self.assertTrue(write_versioned_anchor(a,2));self.assertTrue(write_selector_content(s,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            for x,y in ((p,bp),(a,ba),(s,bs)):shutil.copyfile(x,y)
            self.assertEqual(project_content_selector(p,a,s,context_for(2),2)["status"],"local-observations-match")
            a.unlink();s.unlink();self.assertTrue(write_versioned_anchor(a,3));self.assertTrue(write_selector_content(s,3))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=3")
            self.assertEqual(project_content_selector(p,a,s,context_for(3),3)["status"],"local-observations-match")
            for src,dst in ((bs,s),(ba,a),(bp,p)):
                shutil.copyfile(src,dst)
                self.assertEqual(project_content_selector(p,a,s,context_for(3),3)["status"],"local-evidence-unavailable")
            self.assertEqual(project_content_selector(p,a,s,context_for(2),3)["status"],"hold")
            self.assertEqual(project_content_selector(p,a,s,context_for(2),2)["status"],"local-observations-match")
if __name__=="__main__":unittest.main()
