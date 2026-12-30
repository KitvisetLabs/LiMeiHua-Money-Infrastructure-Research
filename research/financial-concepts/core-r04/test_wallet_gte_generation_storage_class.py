import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_generation_anchor import create_anchor
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_neutral_availability import render_availability
class GteGenerationStorageClassTests(unittest.TestCase):
    def test_actual_storage_class_and_numeric_affinity_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"pair.sqlite";a=Path(d)/"anchor.sqlite";write_pair(p);self.assertTrue(create_anchor(a,2));c=receiver_context()
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value INTEGER)");db.execute("INSERT INTO generation VALUES(?)",("2",))
                self.assertEqual(db.execute("SELECT typeof(value) FROM generation").fetchone()[0],"integer")
            self.assertEqual(render_availability(p,a,c)["status"],"local-observations-match")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("DROP TABLE generation");db.execute("CREATE TABLE generation(value)")
            for v,kind,wanted in ((2,"integer","local-observations-match"),(2.0,"real","hold"),("2","text","local-generation-hold"),(None,"null","local-generation-hold"),(b"2","blob","local-generation-hold")):
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("DELETE FROM generation");db.execute("INSERT INTO generation VALUES(?)",(v,))
                    self.assertEqual(db.execute("SELECT typeof(value) FROM generation").fetchone()[0],kind)
                self.assertEqual(render_availability(p,a,c)["status"],wanted)
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(render_availability(p,a,c)["status"],"local-evidence-unavailable")
if __name__=="__main__":unittest.main()
