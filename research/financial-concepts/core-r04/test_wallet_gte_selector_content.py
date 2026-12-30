import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_anchor_content import digest_text
from wallet_gte_selector_content import RAW,write_selector_content,read_selector_content
class GteSelectorContentTests(unittest.TestCase):
    def test_exact_scope_digest_and_cochange_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"selector.sqlite";m=Path(d)/"absent.sqlite"
            self.assertTrue(write_selector_content(p,2));self.assertEqual(read_selector_content(p),2)
            for raw in (RAW[2]+" ",RAW[2].replace("synthetic-selector-review","other"),RAW[2].replace("synthetic-local-pair","other"),RAW[2].replace('"version":1','"version":2')):
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("UPDATE selector_content SET content=?,digest=?",(raw,digest_text(raw)))
                self.assertIsNone(read_selector_content(p))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE selector_content SET content=?,digest=?",(RAW[3],digest_text(RAW[3])))
            self.assertEqual(read_selector_content(p),3)
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("INSERT INTO selector_content VALUES(?,?)",(RAW[3],digest_text(RAW[3])))
            self.assertIsNone(read_selector_content(p));self.assertIsNone(read_selector_content(m));self.assertFalse(m.exists())
if __name__=="__main__":unittest.main()
