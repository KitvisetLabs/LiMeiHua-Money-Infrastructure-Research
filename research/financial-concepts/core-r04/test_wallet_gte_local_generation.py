import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import digest
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_local_generation import capture_generation,validate_generation
class GteLocalGenerationTests(unittest.TestCase):
    def test_generation_change_even_when_content_unchanged(self):
        pin=digest(expected_context());expected1=1;expected2=2
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";write_pair(p)
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value INTEGER NOT NULL)");db.execute("INSERT INTO generation VALUES(1)")
            old=capture_generation(p)
            self.assertEqual(validate_generation(old,expected1,pin)["category"],"local-generation-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE generation SET value=2")
            new=capture_generation(p)
            self.assertEqual(old[:3],new[:3])
            self.assertEqual(validate_generation(old,expected2,pin)["category"],"hold")
            self.assertEqual(validate_generation(new,expected1,pin)["category"],"hold")
            self.assertEqual(validate_generation(new,expected2,pin)["category"],"local-generation-match")
            self.assertIs(validate_generation(new,expected2,pin)["global_current_verified"],False)
    def test_invalid_expected_or_missing(self):
        self.assertEqual(validate_generation(None,True,"x")["category"],"hold")
        self.assertEqual(validate_generation(None,1,"x")["category"],"hold")
if __name__=="__main__":unittest.main()
