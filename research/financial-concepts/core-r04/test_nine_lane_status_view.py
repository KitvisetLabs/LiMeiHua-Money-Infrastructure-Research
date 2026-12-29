import unittest
from nine_lane_status_view import POSITIVE,render
class NineLaneViewTests(unittest.TestCase):
    def test_all_nine(self):
        for lane,state in POSITIVE.items():
            v=render(lane,state,"th"); self.assertEqual(v["category"],"fixture"); self.assertFalse(v["actual_authorized"])
    def test_cross_lane(self):
        self.assertEqual(render("08",POSITIVE["09"],"en")["category"],"unknown")
    def test_demo(self):
        self.assertEqual(render("02","explicit-demo-only","en")["category"],"review")
    def test_reorg(self):
        self.assertEqual(render("01","fixture-reorged","en")["category"],"review")
    def test_language(self):
        self.assertEqual(render("01","fixture-pending","th","en")["locale"],"en")
        self.assertTrue(render("01","fixture-pending","ja")["fallback"])
    def test_bad(self):
        self.assertEqual(render([],{},"th")["category"],"unknown")
        self.assertEqual(render("01","completed","en")["category"],"unknown")
    def test_exit_no_retry(self):
        for lane,state in POSITIVE.items():
            v=render(lane,state,"en");self.assertTrue(v["can_exit"]);self.assertFalse(v["can_retry"]);self.assertFalse(v["translation_reviewed"])
