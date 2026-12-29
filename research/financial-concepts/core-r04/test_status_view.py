import unittest
from status_view import MESSAGES,view
class TestStatusView(unittest.TestCase):
    def test_locale_coverage(self):
        self.assertEqual(set(MESSAGES["en"]),set(MESSAGES["th"]))
    def test_distinct_statuses(self):
        for lang in MESSAGES:
            self.assertEqual(len(set(MESSAGES[lang].values())),7)
    def test_unavailable_retry_not_refusal(self):
        self.assertTrue(view("evidence-unavailable","th")["retry"])
        self.assertFalse(view("no-consent","th")["retry"])
    def test_always_exit_and_no_transfer(self):
        for lang in MESSAGES:
            for status in MESSAGES[lang]:
                result=view(status,lang)
                self.assertTrue(result["can_exit"])
                self.assertFalse(result["real_transfer"])
                self.assertFalse(result["translation_reviewed"])
    def test_fallback(self):
        self.assertEqual(view("duplicate","ja")["locale"],"en")
        self.assertTrue(view("duplicate","ja")["fallback"])
    def test_unknown_status(self):
        with self.assertRaises(ValueError):view("paid","th")
if __name__=="__main__":unittest.main()
