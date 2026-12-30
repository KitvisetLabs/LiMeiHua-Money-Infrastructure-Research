import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair,validate_pair
from wallet_gte_local_generation import capture_generation
from wallet_gte_versioned_anchor import write_versioned_anchor,read_versioned_anchor,context_for
from wallet_gte_selector_content import write_selector_content,read_selector_content
from wallet_gte_durable_declaration import write_declaration,read_declaration
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_ordinal_observation_interval import ordinal_trace,project_ordinal_trace
class GteOrdinalObservationIntervalTests(unittest.TestCase):
    def test_actual_ordered_reads_still_not_joint_proof(self):
        raw=manifest_bytes(2);dg=digest_bytes(raw)
        with tempfile.TemporaryDirectory() as d:
            p,a,s,e=[Path(d)/n for n in ("p","a","s","e")];write_pair(p)
            self.assertTrue(write_versioned_anchor(a,3));self.assertTrue(write_selector_content(s,2));self.assertTrue(write_declaration(e,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            def p_read():
                r=capture_generation(p)
                self.assertEqual(validate_pair(r[:3],context_for(2)["recipient_context_digest"])["category"],"local-pair-capture-match")
                return r[3]
            def a_read():
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("UPDATE generation SET value=3")
                a.unlink();self.assertTrue(write_versioned_anchor(a,2))
                return 2 if read_versioned_anchor(a,2) else None
            trace=ordinal_trace(dict(pair=p_read,anchor=a_read,selector=lambda:read_selector_content(s),declaration=lambda:read_declaration(e)))
            out=project_ordinal_trace(trace,raw,dg,2)
            self.assertEqual(out["status"],"sequential-local-observations-match");self.assertTrue(out["ordinal_trace_complete"])
            self.assertIs(out["trusted_time_verified"],False);self.assertIs(out["simultaneous_state_verified"],False)
            self.assertEqual(capture_generation(p)[3],3)
            for bad in (list(reversed(trace)),trace[:3], [dict(trace[0],start=True)]+trace[1:], [dict(trace[0],end=3)]+trace[1:]):
                result=project_ordinal_trace(bad,raw,dg,2)
                self.assertFalse(result["ordinal_trace_complete"]);self.assertEqual(result["status"],"local-evidence-unavailable")
if __name__=="__main__":unittest.main()
