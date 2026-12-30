import unittest,tempfile,sqlite3
from pathlib import Path
from wallet_gte_selection_receipt import expected_receipt,write_selection,PURPOSE
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import write_envelope,read_envelope,digest
from wallet_gte_selection_frozen_digest import read_frozen_selection
from wallet_gte_separate_read import combine,read_separately
class GteSeparateReadTests(unittest.TestCase):
    def test_actual_separate_files_and_mutation_between_observations(self):
        with tempfile.TemporaryDirectory() as d:
            e=Path(d)/"e.sqlite";s=Path(d)/"s.sqlite";ctx=expected_context();pin=digest(ctx)
            self.assertTrue(write_envelope(e,ctx));self.assertTrue(write_selection(s,expected_receipt()))
            self.assertEqual(read_separately(e,s,pin)["category"],"separate-local-observations-match")
            old_envelope=read_envelope(e,pin)
            with sqlite3.connect(e) as db:db.execute("UPDATE envelope SET digest='wrong'")
            db.close()
            later=read_frozen_selection(s,PURPOSE)
            combined=combine(old_envelope,later)
            self.assertEqual(combined["category"],"separate-local-observations-match")
            self.assertIs(combined["simultaneous_state_verified"],False);self.assertIs(combined["financial_authority"],False)
            self.assertEqual(read_separately(e,s,pin)["category"],"hold")
    def test_forged_flag_or_missing_not_combined(self):
        self.assertEqual(combine(None,None)["category"],"hold")
        e=dict(category="synthetic-envelope-match",recipient_authenticated=True,artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
        s=dict(category="metadata-selection-only",artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
        self.assertEqual(combine(e,s)["category"],"hold")
if __name__=="__main__":unittest.main()
