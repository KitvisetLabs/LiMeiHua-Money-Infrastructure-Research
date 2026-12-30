import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_verified_ordinal_trace import capture_verified_trace
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_challenge_capsule import challenge_bytes
from wallet_gte_challenge_evidence_scope import project_challenge_evidence
class GteChallengeEvidenceScopeTests(unittest.TestCase):
    def test_actual_rewrapped_and_fresh_bytes_same_scope_not_freshness(self):
        md=digest_bytes(manifest_bytes(2))
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):self.assertTrue(w(x,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            t=capture_verified_trace(p,a,s,e,2);cap=challenge_bytes(t,md,"fixture-challenge-B");pin=digest_bytes(cap)
            before=project_challenge_evidence(cap,pin,2,"fixture-challenge-B")
            self.assertEqual(before["status"],"challenge-bytes-match-only");self.assertTrue(before["challenge_bytes_match"])
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE selection SET content='{}'")
            after=project_challenge_evidence(challenge_bytes(t,md,"fixture-challenge-B"),pin,2,"fixture-challenge-B")
            self.assertEqual(before,after)
            for k in ("fresh_capture_verified","challenge_response_authenticated","trusted_time_verified","simultaneous_state_verified","financial_authority"):
                self.assertIs(after[k],False)
            self.assertFalse(project_challenge_evidence(cap,pin,2,"fixture-challenge-A")["challenge_bytes_match"])
if __name__=="__main__":unittest.main()
