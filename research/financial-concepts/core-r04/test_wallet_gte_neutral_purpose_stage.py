import unittest
from hashlib import sha256
from unittest.mock import patch
from wallet_gte_complete_purpose_version import envelope,PURPOSE,VERSION
from wallet_gte_neutral_purpose_stage import local_diagnostic,public_status
class GteNeutralPurposeStageTests(unittest.TestCase):
    def test_distinct_internal_equal_public(self):
        raw=b"fixture";fixed=sha256(envelope("a","b",raw,"later",2,PURPOSE,VERSION)).hexdigest()
        base=(None,None,"a",raw,"later",None,"b",2)
        cases=[(base+("wrong",1,fixed),"scope-unavailable"),(base+(PURPOSE,1,"wrong"),"expectation-mismatch"),(base+(PURPOSE,1,fixed),"lower-hold")]
        neutral={"observation":"hold","simultaneous_state":None,"authority":False}
        with patch("wallet_gte_neutral_purpose_stage.observe_envelope",return_value=neutral):
            for args,stage in cases:
                self.assertEqual(local_diagnostic(*args),stage)
                self.assertEqual(public_status(*args),neutral)
        with patch("wallet_gte_neutral_purpose_stage.observe_envelope",return_value={"observation":"sequential-local-match"}):
            self.assertEqual(public_status(*(base+(PURPOSE,1,fixed))),{"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
