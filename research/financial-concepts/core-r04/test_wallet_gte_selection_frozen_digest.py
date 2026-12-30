import unittest,tempfile,sqlite3,hashlib
from pathlib import Path
from wallet_gte_selection_receipt import expected_receipt,write_selection,PURPOSE
from wallet_retrieval_persisted_receipt import canonical
from wallet_gte_selection_frozen_digest import EXPECTED_SELECTION_DIGEST,read_frozen_selection
class GteFrozenSelectionTests(unittest.TestCase):
    def test_frozen_independent_expected_and_actual_reopen(self):
        self.assertEqual(hashlib.sha256(canonical(expected_receipt()).encode()).hexdigest(),EXPECTED_SELECTION_DIGEST)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sel.sqlite";self.assertTrue(write_selection(p,expected_receipt()))
            x=read_frozen_selection(p,PURPOSE);self.assertEqual(x["category"],"metadata-selection-only")
            self.assertIs(x["rights_verified"],False);self.assertIs(x["model_executed"],False)
            self.assertEqual(read_frozen_selection(p,"run-model")["category"],"hold")
    def test_actual_canonical_whitespace_mutation_held(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sel.sqlite";self.assertTrue(write_selection(p,expected_receipt()))
            with sqlite3.connect(p) as db:db.execute("UPDATE selection SET content=content||' '")
            db.close()
            self.assertEqual(read_frozen_selection(p,PURPOSE)["category"],"hold")
if __name__=="__main__":unittest.main()
