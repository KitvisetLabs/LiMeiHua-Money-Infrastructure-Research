import unittest
from wallet_gte_localized_neutral_stage import render
class GteLocalizedNeutralStageTests(unittest.TestCase):
    def test_strict_public_schema(self):
        match={"observation":"sequential-local-match","simultaneous_state":None,"authority":False}
        for locale in ("en","th"):
            hold=render(None,locale)
            for wrong in ({**match,"diagnostic":"private"},{**match,"authority":0},{**match,"simultaneous_state":False},{**match,"observation":"lower-hold"},{**match,"authority":True}):
                self.assertEqual(render(wrong,locale),hold)
            self.assertEqual(render(match,locale)["status"],"sequential-local-observations-match")
        for locale in (None,"EN","xx"):
            self.assertEqual(render(match,locale),render(None,"en"))
