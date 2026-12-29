import unittest
from fixture_store_status import render_store_status
def packet(state="empty-fixture-store",scope="owned-read-snapshot",n=0,b=0,l=0):
    return dict(state=state,scope=scope,rows_scanned=n,malformed_rows=b,legacy_rows=l,real_transfer=False,identity_verified=False,retry_authorized=False)
class StoreStatusTests(unittest.TestCase):
    def test_neutral_empty_two_locales(self):
        self.assertEqual(render_store_status(packet(),"th-TH")["state"],"empty-fixture-store")
        self.assertEqual(render_store_status(packet(),"en")["label"],"No fixture rows in this snapshot.")
    def test_truncation_never_consistent(self):
        self.assertEqual(render_store_status(packet("incomplete",n=10),"en")["state"],"incomplete")
        self.assertEqual(render_store_status(packet("fixture-shape-consistent",n=10,b=1),"en")["state"],"unavailable")
    def test_caller_state_explicit(self):
        self.assertEqual(render_store_status(packet("review","caller-transaction"),"en")["state"],"review")
        self.assertEqual(render_store_status(packet(scope="caller-transaction"),"en")["state"],"unavailable")
    def test_fails_closed_and_no_counts(self):
        for r in (None,dict(packet(),retry_authorized=True),dict(packet(),rows_scanned=True),dict(packet(),extra="secret"),dict(packet(),state=[])):
            out=render_store_status(r,"zz");self.assertEqual(out["state"],"unavailable");self.assertTrue(out["fallback"]);self.assertNotIn("rows_scanned",out);self.assertFalse(out["retry_authorized"])
    def test_all_other_states(self):
        for r in (packet("invalid-limit","unavailable"),packet("schema-unavailable"),packet("unavailable","unavailable"),packet("fixture-shape-consistent",n=1),packet("review",n=1,l=1)):
            self.assertEqual(render_store_status(r,"en")["state"],r["state"])
if __name__=="__main__":unittest.main()
