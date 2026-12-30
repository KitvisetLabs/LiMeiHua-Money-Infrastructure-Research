import unittest,tempfile,sqlite3
from pathlib import Path
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import write_envelope,read_envelope,digest
from wallet_retrieval_persisted_receipt import canonical
class GteRecipientEnvelopeTests(unittest.TestCase):
    def test_actual_receipt_independent_expected_before_write(self):
        context=expected_context();pin=digest(context)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"envelope.sqlite";self.assertTrue(write_envelope(p,context))
            result=read_envelope(p,pin);self.assertEqual(result["category"],"synthetic-envelope-match")
            self.assertIs(result["recipient_authenticated"],False);self.assertIs(result["financial_authority"],False)
    def test_cochanged_recipient_and_stored_digest_fail(self):
        context=expected_context();pin=digest(context)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"envelope.sqlite";self.assertTrue(write_envelope(p,context))
            bad=dict(context,recipient="other")
            with sqlite3.connect(p) as db:db.execute("UPDATE envelope SET content=?,digest=?",(canonical(bad),digest(bad)))
            db.close()
            self.assertEqual(read_envelope(p,pin)["category"],"hold")
            self.assertEqual(read_envelope(p,digest(bad))["category"],"hold")
if __name__=="__main__":unittest.main()
