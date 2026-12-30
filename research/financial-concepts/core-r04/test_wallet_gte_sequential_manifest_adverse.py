import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor,read_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_full_scope_manifest import expected_manifest,capture_observations,project_scope
from wallet_gte_local_generation import capture_generation
class GteSequentialManifestAdverseTests(unittest.TestCase):
    def test_interleaving_all_observations_match_without_joint_state(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            self.assertTrue(write_versioned_anchor(a,3));self.assertTrue(write_selector_content(s,2));self.assertTrue(write_declaration(e,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            m=expected_manifest(2)
            self.assertEqual(project_scope(capture_observations(p,a,s,e,2),m,2)["status"],"local-evidence-unavailable")
            def change_after_pair(path,g):
                self.assertEqual(capture_generation(p)[3],2);self.assertTrue(read_versioned_anchor(a,3))
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("UPDATE generation SET value=3")
                self.assertEqual(capture_generation(p)[3],3);self.assertTrue(read_versioned_anchor(a,3))
                a.unlink();self.assertTrue(write_versioned_anchor(a,2))
                return read_versioned_anchor(path,g)
            with patch("wallet_gte_full_scope_manifest.read_versioned_anchor",side_effect=change_after_pair):
                obs=capture_observations(p,a,s,e,2)
            self.assertEqual(obs,dict(pair=2,anchor=2,selector=2,declaration=2))
            self.assertEqual(project_scope(obs,m,2)["status"],"local-observations-match")
            fresh=capture_observations(p,a,s,e,2)
            self.assertEqual(fresh,dict(pair=3,anchor=2,selector=2,declaration=2))
            self.assertEqual(project_scope(fresh,m,2)["status"],"local-generation-hold")
if __name__=="__main__":unittest.main()
