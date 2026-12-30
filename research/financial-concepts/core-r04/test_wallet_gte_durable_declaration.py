import unittest,tempfile,sqlite3,shutil
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import context_for,write_versioned_anchor
from wallet_gte_selector_content import write_selector_content,RAW as SELECTOR_RAW
from wallet_gte_anchor_content import digest_text
from wallet_gte_durable_declaration import write_declaration,project_durable_declaration,read_declaration
class GteDurableDeclarationTests(unittest.TestCase):
    def test_actual_four_file_restore_and_domain_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];files=[p,a,s,e];backup=[Path(str(x)+".old") for x in files]
            write_pair(p);self.assertTrue(write_versioned_anchor(a,2));self.assertTrue(write_selector_content(s,2));self.assertTrue(write_declaration(e,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            for x,y in zip(files,backup):shutil.copyfile(x,y)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):
                x.unlink();self.assertTrue(w(x,3))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=3")
            self.assertEqual(project_durable_declaration(p,a,s,e,context_for(3))["status"],"local-observations-match")
            for x,y in zip(files[:3],backup[:3]):shutil.copyfile(y,x)
            self.assertEqual(project_durable_declaration(p,a,s,e,context_for(3))["status"],"local-evidence-unavailable")
            self.assertEqual(project_durable_declaration(p,a,s,e,context_for(2))["status"],"hold")
            shutil.copyfile(backup[3],e)
            self.assertEqual(project_durable_declaration(p,a,s,e,context_for(2))["status"],"local-observations-match")
            with closing(sqlite3.connect(e)) as db:
                with db:db.execute("UPDATE declaration SET content=?,digest=?",(SELECTOR_RAW[2],digest_text(SELECTOR_RAW[2])))
            self.assertIsNone(read_declaration(e))
            self.assertEqual(project_durable_declaration(p,a,s,e,context_for(2))["status"],"local-evidence-unavailable")
if __name__=="__main__":unittest.main()
