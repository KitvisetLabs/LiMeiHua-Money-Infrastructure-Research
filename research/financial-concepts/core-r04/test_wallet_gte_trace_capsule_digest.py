import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_local_generation import capture_generation
from wallet_gte_versioned_anchor import write_versioned_anchor,read_versioned_anchor
from wallet_gte_selector_content import write_selector_content,read_selector_content
from wallet_gte_durable_declaration import write_declaration,read_declaration
from wallet_gte_ordinal_observation_interval import ordinal_trace
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_trace_capsule_digest import capsule_bytes,expected_trace,evaluate_capsule
class GteTraceCapsuleDigestTests(unittest.TestCase):
    def test_actual_read_capsule_exact_and_cochanged_trace_denied(self):
        md=digest_bytes(manifest_bytes(2));expected=capsule_bytes(expected_trace(2),md);pin=digest_bytes(expected)
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):self.assertTrue(w(x,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            trace=ordinal_trace(dict(pair=lambda:capture_generation(p)[3],anchor=lambda:2 if read_versioned_anchor(a,2) else None,selector=lambda:read_selector_content(s),declaration=lambda:read_declaration(e)))
            capsule=capsule_bytes(trace,md)
            self.assertEqual(capsule,expected)
            self.assertEqual(evaluate_capsule(capsule,pin,2)["status"],"sequential-local-observations-match")
            for changed in (capsule+b" ",capsule_bytes(trace,"0"*64),capsule_bytes(list(reversed(trace)),md),capsule_bytes([dict(trace[0],value=3)]+trace[1:],md)):
                self.assertEqual(evaluate_capsule(changed,digest_bytes(changed),2)["status"],"hold")
            self.assertIs(evaluate_capsule(capsule,pin,2)["trusted_time_verified"],False)
if __name__=="__main__":unittest.main()
