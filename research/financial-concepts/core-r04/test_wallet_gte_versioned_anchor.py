import unittest,tempfile,sqlite3,shutil
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import context_for,write_versioned_anchor,project_versioned_anchor
class GteVersionedAnchorTests(unittest.TestCase):
    def test_actual_old_restore_held_under_declared_new_scope(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";a=Path(d)/"anchor.sqlite";bp=Path(d)/"p.old";ba=Path(d)/"a.old"
            write_pair(p);self.assertTrue(write_versioned_anchor(a,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            shutil.copyfile(p,bp);shutil.copyfile(a,ba)
            self.assertEqual(project_versioned_anchor(p,a,context_for(2),2)["status"],"local-observations-match")
            a.unlink();self.assertTrue(write_versioned_anchor(a,3))
            self.assertEqual(project_versioned_anchor(p,a,context_for(3),3)["status"],"local-generation-hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=3")
            self.assertEqual(project_versioned_anchor(p,a,context_for(3),3)["status"],"local-observations-match")
            shutil.copyfile(bp,p);shutil.copyfile(ba,a)
            self.assertEqual(project_versioned_anchor(p,a,context_for(3),3)["status"],"local-evidence-unavailable")
            self.assertEqual(project_versioned_anchor(p,a,context_for(2),3)["status"],"hold")
            self.assertEqual(project_versioned_anchor(p,a,context_for(2),2)["status"],"local-observations-match")
if __name__=="__main__":unittest.main()
