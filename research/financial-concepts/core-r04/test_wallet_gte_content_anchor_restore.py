import unittest,tempfile,sqlite3,shutil
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_anchor_content import write_content_anchor,EXPECTED_RAW,digest_text
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_content_anchor_projection import project_content_anchor
class GteContentAnchorRestoreTests(unittest.TestCase):
    def test_actual_two_file_restore_passes_fixed_fixture(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";a=Path(d)/"anchor.sqlite";bp=Path(d)/"pair.backup";ba=Path(d)/"anchor.backup"
            write_pair(p);write_content_anchor(a);c=receiver_context()
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            shutil.copyfile(p,bp);shutil.copyfile(a,ba)
            self.assertEqual(project_content_anchor(p,a,c)["status"],"local-observations-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=1")
            self.assertEqual(project_content_anchor(p,a,c)["status"],"local-generation-hold")
            with closing(sqlite3.connect(a)) as db:
                raw=EXPECTED_RAW.replace('"generation":2','"generation":1')
                with db:db.execute("UPDATE anchor_content SET content=?,digest=?",(raw,digest_text(raw)))
            self.assertEqual(project_content_anchor(p,a,c)["status"],"local-evidence-unavailable")
            shutil.copyfile(bp,p);shutil.copyfile(ba,a)
            self.assertEqual(project_content_anchor(p,a,c)["status"],"local-observations-match")
            self.assertEqual(project_content_anchor(p,a,dict(c,generation=3))["status"],"hold")
if __name__=="__main__":unittest.main()
