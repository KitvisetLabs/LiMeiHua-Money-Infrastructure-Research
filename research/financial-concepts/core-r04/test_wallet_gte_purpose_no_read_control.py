import unittest
from unittest.mock import patch
from wallet_gte_declared_observation_purpose import observe,PURPOSE
class GtePurposeNoReadControlTests(unittest.TestCase):
    def test_wrong_purpose_no_path_access(self):
        class UnexpectedPath:
            def __fspath__(self):raise AssertionError("unexpected access")
        p=UnexpectedPath()
        neutral={"observation":"hold","simultaneous_state":None,"authority":False}
        with patch("wallet_gte_declared_observation_purpose.public_observation",side_effect=AssertionError("unexpected read")) as read:
            for wrong in (None,False,"simultaneous-state","authority",PURPOSE+" "):
                self.assertEqual(observe(p,p,None,None,None,wrong),neutral)
            read.assert_not_called()
        with patch("wallet_gte_declared_observation_purpose.public_observation",return_value=neutral) as read:
            self.assertEqual(observe(p,p,None,None,None,PURPOSE),neutral)
            read.assert_called_once_with(p,p,None,None,None)
