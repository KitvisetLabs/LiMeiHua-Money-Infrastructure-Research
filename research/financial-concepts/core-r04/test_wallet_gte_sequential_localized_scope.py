import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_full_scope_manifest import expected_manifest,capture_observations
from wallet_gte_sequential_neutral_status import project_sequential_scope
from wallet_gte_sequential_localized_scope import localize_sequential
from wallet_gte_localized_availability import FLAGS
class GteSequentialLocalizedScopeTests(unittest.TestCase):
    def test_actual_local_marker_and_forgeries(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):self.assertTrue(w(x,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            mark=project_sequential_scope(capture_observations(p,a,s,e,2),expected_manifest(2),2)
            for lang in ("th","en"):
                out=localize_sequential(mark,lang);self.assertEqual(out["status"],"sequential-local-observations-match");self.assertIs(out["simultaneous_state_verified"],False)
                for bad in (dict(mark,simultaneous_state_verified=True),dict(mark,simultaneous_state_verified=0),dict(mark,observation_method="atomic"),dict(mark,status="local-observations-match"),dict(mark,recipient="private")):
                    self.assertEqual(localize_sequential(bad,lang)["status"],"hold")
                self.assertTrue(all(out[k] is False for k in FLAGS))
            self.assertEqual(localize_sequential(mark,"th-TH")["status"],"hold")
if __name__=="__main__":unittest.main()
