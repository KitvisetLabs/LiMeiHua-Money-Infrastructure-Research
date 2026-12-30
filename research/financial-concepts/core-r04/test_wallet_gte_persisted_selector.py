import unittest,tempfile,sqlite3,shutil
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import context_for,write_versioned_anchor,project_versioned_anchor
from wallet_gte_persisted_selector import create_selector,read_selector,advance_selector
class GtePersistedSelectorTests(unittest.TestCase):
    def test_actual_third_file_co_restore_adverse(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,bp,ba,bs=[Path(d)/n for n in ("p","a","s","bp","ba","bs")]
            write_pair(p);self.assertTrue(write_versioned_anchor(a,2));self.assertTrue(create_selector(s,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            for x,y in ((p,bp),(a,ba),(s,bs)):shutil.copyfile(x,y)
            self.assertTrue(advance_selector(s,3));self.assertEqual(read_selector(s),3);self.assertFalse(advance_selector(s,2));self.assertFalse(advance_selector(s,3))
            a.unlink();self.assertTrue(write_versioned_anchor(a,3))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=3")
            self.assertEqual(project_versioned_anchor(p,a,context_for(3),read_selector(s))["status"],"local-observations-match")
            shutil.copyfile(bp,p);shutil.copyfile(ba,a)
            self.assertEqual(project_versioned_anchor(p,a,context_for(3),read_selector(s))["status"],"local-evidence-unavailable")
            shutil.copyfile(bs,s);self.assertEqual(read_selector(s),2)
            self.assertEqual(project_versioned_anchor(p,a,context_for(2),read_selector(s))["status"],"local-observations-match")
if __name__=="__main__":unittest.main()
