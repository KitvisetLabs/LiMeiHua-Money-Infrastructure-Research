import unittest
from unittest.mock import patch
from wallet_receipt_observation_reference import observation_reference_panel
from test_wallet_receipt_repeated_phase import OBS,R
REFERENCE=("fixture-independent-observation","fixture-event",3,18,OBS)
class ObservationReferenceTests(unittest.TestCase):
    def test_missing_and_mismatch_before_invocation(self):
        with patch("wallet_receipt_observation_reference.repeated_phase_panel") as fn:
            for ref,obs,cat in ((None,OBS,"unavailable"),((*REFERENCE[:2],4,19,OBS),OBS,"hold"),(REFERENCE,None,"hold"),(("fixture-other",*REFERENCE[1:]),OBS,"hold")):
                out=observation_reference_panel(R,[],2,reference=ref,observations=obs)
                self.assertEqual(out["category"],cat);self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_exact_reference_forward(self):
        with patch("wallet_receipt_observation_reference.repeated_phase_panel",return_value={"category":"review","fresh_generation_verified":False}) as fn:
            out=observation_reference_panel(R,[],2,reference=REFERENCE,observations=OBS)
            self.assertFalse(out["fresh_generation_verified"])
            fn.assert_called_once_with(R,[],2,locale=None,observations=OBS)
if __name__=="__main__":unittest.main()
