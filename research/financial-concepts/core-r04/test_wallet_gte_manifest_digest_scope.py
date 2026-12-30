import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_full_scope_manifest import capture_observations
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes,project_digest_scope
class GteManifestDigestScopeTests(unittest.TestCase):
    def test_actual_capture_with_frozen_manifest_before_read(self):
        raw=manifest_bytes(2);declared=digest_bytes(raw)
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            for x,w in ((a,write_versioned_anchor),(s,write_selector_content),(e,write_declaration)):self.assertTrue(w(x,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            obs=capture_observations(p,a,s,e,2)
            out=project_digest_scope(obs,raw,declared,2)
            self.assertEqual(out["status"],"sequential-local-observations-match");self.assertIs(out["simultaneous_state_verified"],False)
            for changed in (raw+b" ",raw.replace(b"synthetic-complete-local-review",b"other"),manifest_bytes(3)):
                self.assertEqual(project_digest_scope(obs,changed,digest_bytes(changed),2)["status"],"hold")
            self.assertEqual(project_digest_scope(obs,raw,"0"*64,2)["status"],"hold")
            self.assertEqual(project_digest_scope(obs,bytearray(raw),declared,2)["status"],"hold")
if __name__=="__main__":unittest.main()
