import unittest,tempfile,sqlite3,json
from pathlib import Path
from wallet_gte_selection_receipt import expected_receipt,write_selection,read_selection,PURPOSE
from wallet_retrieval_persisted_receipt import canonical
class GteSelectionReceiptTests(unittest.TestCase):
    def test_actual_temp_receipt_reopened_context_bound(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"meta.sqlite";self.assertTrue(write_selection(p,expected_receipt()))
            x=read_selection(p,PURPOSE);self.assertEqual(x["category"],"metadata-selection-only")
            for key in ("artifact_bytes_verified","rights_verified","model_executed","financial_authority"):self.assertIs(x[key],False)
            self.assertEqual(read_selection(p,"run-model")["category"],"hold")
    def test_rights_label_does_not_enable_rights_verified(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"meta.sqlite";self.assertTrue(write_selection(p,expected_receipt()))
            wrong=expected_receipt();wrong["rights_verified"]=True
            with sqlite3.connect(p) as db:db.execute("UPDATE selection SET content=?",(canonical(wrong),))
            db.close()
            self.assertEqual(read_selection(p,PURPOSE)["category"],"hold")
            self.assertFalse(write_selection(Path(d)/"invalid.sqlite",wrong))
if __name__=="__main__":unittest.main()
