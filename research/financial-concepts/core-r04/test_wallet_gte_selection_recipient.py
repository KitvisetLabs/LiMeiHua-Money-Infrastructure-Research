import unittest,tempfile
from pathlib import Path
from wallet_gte_selection_receipt import expected_receipt,write_selection
from wallet_gte_selection_recipient import expected_context,present_selection
class GteSelectionRecipientTests(unittest.TestCase):
    def test_actual_read_matches_synthetic_recipient_context_only(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sel.sqlite";self.assertTrue(write_selection(p,expected_receipt()))
            x=present_selection(p,expected_context())
            self.assertEqual(x["category"],"synthetic-recipient-context-match")
            for k in ("artifact_bytes_verified","rights_verified","model_executed","financial_authority","recipient_authenticated"):self.assertIs(x[k],False)
    def test_wrong_recipient_scope_or_pointer_cannot_upgrade(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sel.sqlite";self.assertTrue(write_selection(p,expected_receipt()))
            c=expected_context()
            for x in (dict(c,recipient="other"),dict(c,purpose="run-model"),dict(c,source_selection_digest="wrong"),dict(c,recipient_authenticated=True),None):
                self.assertEqual(present_selection(p,x)["category"],"hold")
if __name__=="__main__":unittest.main()
