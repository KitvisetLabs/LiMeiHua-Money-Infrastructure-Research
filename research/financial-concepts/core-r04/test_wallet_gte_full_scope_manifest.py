import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_full_scope_manifest import expected_manifest,capture_observations,project_scope
from wallet_gte_localized_availability import FLAGS
class GteFullScopeManifestTests(unittest.TestCase):
    def test_actual_complete_observations_and_declared_scope(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):self.assertTrue(w(x,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            m=expected_manifest(2);obs=capture_observations(p,a,s,e,2)
            self.assertEqual(obs,dict(pair=2,anchor=2,selector=2,declaration=2))
            self.assertEqual(project_scope(obs,m,2)["status"],"local-observations-match")
            for bad in (dict(m,roles=["pair","anchor","selector"]),dict(m,scope="wrong"),dict(m,generation=3),dict(m,version=True)):
                self.assertEqual(project_scope(obs,bad,2)["status"],"hold")
            for bad in (dict(obs,selector=None),dict(obs,selector=False),dict(obs,authority=True)):
                self.assertEqual(project_scope(bad,m,2)["status"],"local-evidence-unavailable")
            self.assertTrue(all(project_scope(obs,m,2)[k] is False for k in FLAGS))
if __name__=="__main__":unittest.main()
