import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_verified_ordinal_trace import capture_verified_trace
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_trace_capsule_digest import expected_trace
from wallet_gte_challenge_capsule import challenge_bytes,evaluate_challenge
class GteChallengeCapsuleTests(unittest.TestCase):
    def test_old_challenge_bytes_denied_under_other_independent_label(self):
        md=digest_bytes(manifest_bytes(2));pin=digest_bytes(challenge_bytes(expected_trace(2),md,"fixture-challenge-A"))
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):self.assertTrue(w(x,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            cap=challenge_bytes(capture_verified_trace(p,a,s,e,2),md,"fixture-challenge-A")
            self.assertEqual(evaluate_challenge(cap,pin,2,"fixture-challenge-A")["status"],"sequential-local-observations-match")
            self.assertEqual(evaluate_challenge(cap,pin,2,"fixture-challenge-B")["status"],"hold")
            self.assertEqual(evaluate_challenge(cap,pin,2,"unknown")["status"],"hold")
            self.assertIs(evaluate_challenge(cap,pin,2,"fixture-challenge-A")["trusted_time_verified"],False)
if __name__=="__main__":unittest.main()
