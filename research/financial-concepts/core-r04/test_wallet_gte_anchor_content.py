import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_anchor_content import write_content_anchor,read_content_anchor,EXPECTED_RAW,EXPECTED_DIGEST,digest_text
class GteAnchorContentTests(unittest.TestCase):
    def test_actual_content_reopen_and_digest_cochange(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.sqlite";write_content_anchor(p);self.assertEqual(read_content_anchor(p),2)
            for raw,stored in ((EXPECTED_RAW,"0"*64),(EXPECTED_RAW+" ",digest_text(EXPECTED_RAW+" ")),(EXPECTED_RAW.replace("fixture-local-anchor","other"),digest_text(EXPECTED_RAW.replace("fixture-local-anchor","other"))),(EXPECTED_RAW.replace('"generation":2','"generation":1'),digest_text(EXPECTED_RAW.replace('"generation":2','"generation":1')))):
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("UPDATE anchor_content SET content=?,digest=?",(raw,stored))
                self.assertIsNone(read_content_anchor(p))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE anchor_content SET content=?,digest=?",(EXPECTED_RAW,EXPECTED_DIGEST));db.execute("INSERT INTO anchor_content VALUES(?,?)",(EXPECTED_RAW,EXPECTED_DIGEST))
            self.assertIsNone(read_content_anchor(p))
if __name__=="__main__":unittest.main()
