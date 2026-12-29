import datetime as dt
import unittest
from synthetic_boundaries import ClaimRegister, period_key, resolve_locale, message

D=dt.date
start=D(2026,1,1)
end=D(2026,3,31)
day=D(2026,1,2)
def fixture(subject,period="2026-01-02",**kw):
    return dict({"synthetic":True,"asserted_verified":True,"subject":subject,"campaign":"daily-synthetic","period":period,"not_before":start,"expires":end},**kw)

class ClaimTests(unittest.TestCase):
    def setUp(self):
        self.c=ClaimRegister({"proof-A":fixture("synthetic-A"),"proof-A2":fixture("synthetic-A"),"proof-B":fixture("synthetic-B"),"proof-A-next":fixture("synthetic-A",period="2026-01-03"),"proof-unverified":fixture("synthetic-C",asserted_verified=False),"proof-other":fixture("synthetic-C",campaign="other-synthetic"),"proof-expired":fixture("synthetic-C",expires=D(2026,1,1)),"proof-malformed":{}},{"daily-synthetic":{"synthetic":True,"start":start,"end":end,"cadence":"daily"}})
    def tearDown(self):self.c.close()
    def test_one_human_fixture_not_wallet(self):
        self.assertEqual(self.c.claim("daily-synthetic","proof-A","wallet-X",day),"reserved-synthetic")
        self.assertEqual(self.c.claim("daily-synthetic","proof-A2","wallet-Y",day),"duplicate-period")
        self.assertEqual(self.c.claim("daily-synthetic","proof-B","wallet-X",day),"reserved-synthetic")
        self.assertEqual(self.c.count(),2)
    def test_new_period_needs_bound_fixture(self):
        self.assertEqual(self.c.claim("daily-synthetic","proof-A","wallet-X",day),"reserved-synthetic")
        later=D(2026,1,3)
        self.assertEqual(self.c.claim("daily-synthetic","proof-A","wallet-X",later),"proof-scope-or-time")
        self.assertEqual(self.c.claim("daily-synthetic","proof-A-next","wallet-Y",later),"reserved-synthetic")
        self.assertEqual(self.c.count(),2)
    def test_reject_missing_or_bad_fixture(self):
        for proof in ("missing","proof-unverified","proof-malformed"):
            with self.subTest(proof=proof):
                self.assertEqual(self.c.claim("daily-synthetic",proof,"wallet-X",day),"unverified-fixture")
        for proof in ("proof-other","proof-expired"):
            with self.subTest(proof=proof):
                self.assertEqual(self.c.claim("daily-synthetic",proof,"wallet-X",day),"proof-scope-or-time")
        self.assertEqual(self.c.claim("daily-synthetic","proof-A","wallet-X",D(2026,4,1)),"outside-window")
        self.assertEqual(self.c.count(),0)
    def test_requested_cadence_examples(self):
        self.assertEqual(period_key("once",start,day),"once")
        self.assertEqual(period_key("weekly",start,D(2026,1,8)),"weekly:2026-01-08")
        self.assertEqual(period_key("biweekly",start,D(2026,1,15)),"biweekly:2026-01-15")
        self.assertEqual(period_key("monthly",start,D(2026,2,1)),"2026-02")

class LocaleTests(unittest.TestCase):
    def test_device_and_manual_choice(self):
        self.assertEqual(resolve_locale("th-TH"),{"locale":"th","source":"device","fallback":True})
        self.assertEqual(resolve_locale("th-TH","en"),{"locale":"en","source":"manual","fallback":False})
    def test_unsupported_and_missing_translation_visible(self):
        self.assertEqual(resolve_locale("xx-YY"),{"locale":"en","source":"device","fallback":True})
        self.assertEqual(message("reserved","th")["locale"],"en")
        self.assertTrue(message("reserved","th")["fallback"])
        self.assertIsNone(message("missing","th")["text"])

if __name__=="__main__":
    unittest.main(verbosity=2)
