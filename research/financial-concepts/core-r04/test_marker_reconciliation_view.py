import unittest,sqlite3
from marker_reconciliation_view import inspect
class MarkerReviewTests(unittest.TestCase):
    def data(self,**kwargs):
        d={"accepted":1,"pending":1,"missing":0,"orphan":0,"invalid_marker":0};d.update(kwargs);return d
    def test_baseline(self):self.assertEqual(inspect(lambda:self.data(),"accepted")["state"],"fixture-pairs-observed")
    def test_empty(self):self.assertEqual(inspect(lambda:self.data(accepted=0,pending=0),"accepted")["state"],"empty-review")
    def test_wrong_marker(self):self.assertEqual(inspect(lambda:self.data(invalid_marker=1),"accepted")["state"],"inconsistent-review")
    def test_missing_orphan(self):
        self.assertEqual(inspect(lambda:self.data(pending=0,missing=1),"accepted")["state"],"inconsistent-review")
        self.assertEqual(inspect(lambda:self.data(pending=2,orphan=1),"accepted")["state"],"inconsistent-review")
    def test_unavailable(self):
        def fail():raise sqlite3.OperationalError("fixture locked")
        r=inspect(fail,"accepted");self.assertEqual(r["state"],"unavailable-review");self.assertFalse(r["retry_authorized"])
    def test_impossible(self):
        for d in (self.data(missing=2),self.data(accepted=True),self.data(pending=2),{}):self.assertEqual(inspect(lambda:d,"accepted")["state"],"malformed-review")
    def test_no_actual(self):
        r=inspect(lambda:self.data(),"accepted");self.assertFalse(r["actual_delivery_verified"]);self.assertFalse(r["actual_payment_verified"])
