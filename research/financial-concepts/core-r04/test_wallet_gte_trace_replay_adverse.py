import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_local_generation import capture_generation
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_trace_capsule_digest import capsule_bytes,expected_trace,evaluate_capsule
from wallet_gte_verified_ordinal_trace import capture_verified_trace
class GteTraceReplayAdverseTests(unittest.TestCase):
    def test_old_capsule_replays_after_actual_pair_content_mutation(self):
        md=digest_bytes(manifest_bytes(2));expected=capsule_bytes(expected_trace(2),md);pin=digest_bytes(expected)
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):self.assertTrue(w(x,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            old=capsule_bytes(capture_verified_trace(p,a,s,e,2),md)
            self.assertEqual(old,expected);self.assertEqual(evaluate_capsule(old,pin,2)["status"],"sequential-local-observations-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE selection SET content='{}'")
            self.assertEqual(capture_generation(p)[3],2)
            fresh=capsule_bytes(capture_verified_trace(p,a,s,e,2),md)
            self.assertNotEqual(fresh,old);self.assertEqual(evaluate_capsule(fresh,digest_bytes(fresh),2)["status"],"hold")
            self.assertEqual(evaluate_capsule(old,pin,2)["status"],"sequential-local-observations-match")
            self.assertIs(evaluate_capsule(old,pin,2)["trusted_time_verified"],False)
if __name__=="__main__":unittest.main()
