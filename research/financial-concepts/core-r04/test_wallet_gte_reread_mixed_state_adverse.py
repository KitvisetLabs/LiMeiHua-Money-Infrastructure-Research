import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_local_generation import capture_generation
from wallet_gte_versioned_anchor import write_versioned_anchor,read_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_verified_ordinal_trace import capture_verified_trace
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_challenge_capsule import challenge_bytes
from wallet_gte_challenge_current_reread import compare_with_local_reread
class GteRereadMixedStateAdverseTests(unittest.TestCase):
    def test_matching_reread_does_not_prove_joint_state(self):
        md=digest_bytes(manifest_bytes(2));ch="fixture-challenge-B"
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):self.assertTrue(w(x,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            cap=challenge_bytes(capture_verified_trace(p,a,s,e,2),md,ch);pin=digest_bytes(cap)
            a.unlink();self.assertTrue(write_versioned_anchor(a,3))
            self.assertEqual(compare_with_local_reread(cap,pin,2,ch,p,a,s,e)["status"],"local-evidence-unavailable")
            def change_after_pair(path,g):
                self.assertEqual(capture_generation(p)[3],2);self.assertTrue(read_versioned_anchor(a,3))
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("UPDATE generation SET value=3")
                self.assertEqual(capture_generation(p)[3],3);self.assertTrue(read_versioned_anchor(a,3))
                a.unlink();self.assertTrue(write_versioned_anchor(a,2))
                return read_versioned_anchor(path,g)
            with patch("wallet_gte_verified_ordinal_trace.read_versioned_anchor",side_effect=change_after_pair):
                result=compare_with_local_reread(cap,pin,2,ch,p,a,s,e)
            self.assertEqual(result["status"],"challenge-and-local-sequential-reread-match")
            self.assertTrue(result["local_sequential_reread_match"]);self.assertIs(result["simultaneous_state_verified"],False)
            self.assertEqual(compare_with_local_reread(cap,pin,2,ch,p,a,s,e)["status"],"local-evidence-unavailable")
if __name__=="__main__":unittest.main()
