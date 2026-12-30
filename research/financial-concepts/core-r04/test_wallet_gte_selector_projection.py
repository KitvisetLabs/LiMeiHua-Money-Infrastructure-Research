import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import context_for,write_versioned_anchor
from wallet_gte_persisted_selector import create_selector,advance_selector
from wallet_gte_selector_projection import project_persisted_selector
from wallet_gte_localized_availability import localized_availability
class GteSelectorProjectionTests(unittest.TestCase):
    def test_actual_selector_missing_and_malformed_neutral(self):
        with tempfile.TemporaryDirectory() as d:
            p,a,s,m=[Path(d)/n for n in ("p","a","s","missing")]
            write_pair(p);self.assertTrue(write_versioned_anchor(a,2));self.assertTrue(create_selector(s,2));c=context_for(2)
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)")
            self.assertEqual(project_persisted_selector(p,a,s,c)["status"],"local-observations-match")
            baseline={lang:localized_availability(project_persisted_selector(p,a,m,c),lang) for lang in ("en","th")}
            self.assertEqual(baseline["en"]["status"],"local-evidence-unavailable")
            self.assertFalse(advance_selector(m,3));self.assertFalse(m.exists())
            for v in ("2",2.0,None,b"2",0,4):
                with closing(sqlite3.connect(s)) as db:
                    with db:db.execute("UPDATE selector SET generation=?",(v,))
                for lang in ("en","th"):self.assertEqual(localized_availability(project_persisted_selector(p,a,s,c),lang),baseline[lang])
            with closing(sqlite3.connect(s)) as db:
                with db:db.execute("UPDATE selector SET generation=2");db.execute("INSERT INTO selector VALUES(2)")
            self.assertEqual(project_persisted_selector(p,a,s,c)["status"],"local-evidence-unavailable")
            self.assertEqual(project_persisted_selector(p,a,m,dict(c,scope="wrong"))["status"],"hold")
if __name__=="__main__":unittest.main()
