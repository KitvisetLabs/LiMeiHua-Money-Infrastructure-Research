import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor,read_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_full_scope_manifest import expected_manifest,capture_observations
from wallet_gte_sequential_neutral_status import project_sequential_scope
from wallet_gte_localized_availability import FLAGS
class GteSequentialNeutralStatusTests(unittest.TestCase):
    def test_actual_interleaving_only_sequential_label(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            self.assertTrue(write_versioned_anchor(a,3));self.assertTrue(write_selector_content(s,2));self.assertTrue(write_declaration(e,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            def change(path,g):
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("UPDATE generation SET value=3")
                a.unlink();self.assertTrue(write_versioned_anchor(a,2));return read_versioned_anchor(path,g)
            with patch("wallet_gte_full_scope_manifest.read_versioned_anchor",side_effect=change):obs=capture_observations(p,a,s,e,2)
            m=expected_manifest(2);out=project_sequential_scope(obs,m,2)
            self.assertEqual(out["status"],"sequential-local-observations-match");self.assertIs(out["simultaneous_state_verified"],False)
            self.assertTrue(all(out[k] is False for k in FLAGS));self.assertNotIn(str(p),str(out))
            self.assertEqual(project_sequential_scope(capture_observations(p,a,s,e,2),m,2)["status"],"local-generation-hold")
            self.assertEqual(project_sequential_scope(obs,dict(m,scope="wrong"),2)["status"],"hold")
if __name__=="__main__":unittest.main()
