import unittest,tempfile
from pathlib import Path
from wallet_gte_localized_availability import localized_availability,FLAGS
from wallet_gte_neutral_availability import render_availability
from wallet_gte_receiver_scope_generation import receiver_context
class GteLocalizedAvailabilityTests(unittest.TestCase):
    def test_actual_absent_files_static_locales(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"p.sqlite";a=Path(d)/"a.sqlite"
            m=render_availability(p,a,receiver_context())
            for lang in ("en","th"):
                x=localized_availability(m,lang)
                self.assertEqual(x["status"],"local-evidence-unavailable")
                self.assertEqual(x["locale"],lang)
                self.assertNotIn(str(p),str(x))
                self.assertTrue(all(x[k] is False for k in FLAGS))
            self.assertFalse(p.exists());self.assertFalse(a.exists())
    def test_scope_and_locale_adverse(self):
        m=dict(status="local-observations-match",**dict.fromkeys(FLAGS,False))
        self.assertEqual(localized_availability(m,"th")["status"],m["status"])
        for bad in (dict(m,recipient="private"),dict(m,financial_authority=0),dict(m,model_executed=True),dict(m,status=[])):
            self.assertEqual(localized_availability(bad,"th")["status"],"hold")
        for locale in ("th-TH",None,[]):
            x=localized_availability(m,locale);self.assertEqual((x["locale"],x["status"]),("en","hold"))
if __name__=="__main__":unittest.main()
