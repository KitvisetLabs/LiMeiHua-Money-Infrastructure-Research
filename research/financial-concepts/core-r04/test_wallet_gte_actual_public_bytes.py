import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from hashlib import sha256
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_declared_trigger_identity import SQL
from wallet_gte_endpoint_phase_receipt import receipt,inspect_receipt
from wallet_gte_receipt_expected_artifact import inspect_expected_artifact
from wallet_gte_sequential_artifact_public import public_observation
from wallet_gte_declared_observation_purpose import observe,PURPOSE
from wallet_gte_purpose_receipt import purpose_bytes,observe_receipt
from wallet_gte_declaration_epoch import epoch_bytes,observe_epoch
from wallet_gte_persisted_epoch import read_epoch
from wallet_gte_epoch_endpoint_linkage import observe_linkage
from wallet_gte_complete_expectation import scope_bytes,observe_complete
from wallet_gte_complete_purpose_version import envelope,observe_envelope,PURPOSE,VERSION
from wallet_gte_neutral_purpose_stage import public_status,local_diagnostic
from wallet_gte_localized_neutral_stage import render
from wallet_gte_public_serialization import encode,render_bytes
class GteActualPublicBytesTests(unittest.TestCase):
    def test_noncoexisting_observations_match(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";a=Path(d)/"expected.txt";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)");db.execute("CREATE TABLE unrelated(value)");db.execute("INSERT INTO unrelated VALUES(2)");db.execute("CREATE TABLE audit(value)");db.execute(SQL)
            declaration=epoch_bytes(2);declared_pin=sha256(declaration).hexdigest();e=Path(d)/"epoch";e.write_bytes(declaration)
            raw=receipt("later");a.write_bytes(sha256(raw).hexdigest().encode());pin=sha256(a.read_bytes()).hexdigest()
            complete_pin=sha256(scope_bytes(pin,declared_pin,raw,'later',2)).hexdigest()
            envelope_pin=sha256(envelope(pin,declared_pin,raw,'later',2,PURPOSE,VERSION)).hexdigest()
            self.assertEqual(public_observation(p,a,pin,raw,"later"),{"observation":"hold","simultaneous_state":None,"authority":False})
            def advance_after_artifact_read(*args):
                a.unlink()
                with closing(sqlite3.connect(p)) as db:
                    with db:db.execute("UPDATE unrelated SET value=3")
                return inspect_receipt(*args)
            with patch("wallet_gte_receipt_expected_artifact.inspect_receipt",side_effect=advance_after_artifact_read):
                self.assertEqual(public_status(p,a,pin,raw,"later",e,declared_pin,2,PURPOSE,VERSION,envelope_pin),{"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
            self.assertFalse(a.exists())
            self.assertEqual(inspect_expected_artifact(p,a,pin,raw,"later"),"hold")
            a.write_bytes(sha256(raw).hexdigest().encode())
            self.assertEqual(public_status(p,a,pin,raw,"later",e,declared_pin,2,PURPOSE,VERSION,envelope_pin),{"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
            for wrong in ("simultaneous-state",None,"authority"):
                self.assertEqual(observe_epoch(p,a,pin,raw,"later",str(wrong).encode(),declared_pin,2),{"observation":"hold","simultaneous_state":None,"authority":False})
            e.unlink();self.assertEqual(public_status(p,a,pin,raw,"later",e,declared_pin,2,PURPOSE,VERSION,envelope_pin),{"observation":"hold","simultaneous_state":None,"authority":False})
            old=epoch_bytes(1);e.write_bytes(old)
            self.assertEqual(observe_linkage(p,a,pin,raw,"later",e,declared_pin,1),{"observation":"hold","simultaneous_state":None,"authority":False})
            self.assertEqual(observe_linkage(p,a,pin,raw,"later",e,sha256(old).hexdigest(),1),{"observation":"hold","simultaneous_state":None,"authority":False})
            e.write_bytes(declaration)
            self.assertEqual(public_status(p,a,pin,raw,"later",e,declared_pin,2,PURPOSE,VERSION,envelope_pin),{"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
            # Restore earlier endpoint, receipt artifact and epoch together.
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE unrelated SET value=2");db.execute("DELETE FROM audit")
            old_raw=receipt("initial");a.write_bytes(sha256(old_raw).hexdigest().encode());e.write_bytes(old)
            old_pin=sha256(a.read_bytes()).hexdigest();old_epoch_pin=sha256(old).hexdigest()
            neutral={"observation":"hold","simultaneous_state":None,"authority":False}
            self.assertEqual(observe_linkage(p,a,pin,old_raw,"initial",e,declared_pin,1),neutral)
            self.assertEqual(observe_linkage(p,a,old_pin,old_raw,"initial",e,declared_pin,1),neutral)
            self.assertEqual(observe_linkage(p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1),{"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
            self.assertEqual(observe_complete(p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,complete_pin),neutral)
            changed_pin=sha256(scope_bytes(old_pin,old_epoch_pin,old_raw,"initial",1)).hexdigest()
            self.assertEqual(observe_complete(p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,changed_pin),{"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
            self.assertEqual(observe_envelope(p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,PURPOSE,VERSION,envelope_pin),neutral)
            changed_envelope=sha256(envelope(old_pin,old_epoch_pin,old_raw,"initial",1,PURPOSE,VERSION)).hexdigest()
            self.assertEqual(observe_envelope(p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,PURPOSE,VERSION,changed_envelope),{"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
            self.assertEqual(observe_envelope(p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,"authority",VERSION,changed_envelope),neutral)
            cases=[((p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,"authority",VERSION,changed_envelope),"scope-unavailable"),((p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,PURPOSE,VERSION,envelope_pin),"expectation-mismatch")]
            e.unlink()
            cases.append(((p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,PURPOSE,VERSION,changed_envelope),"lower-hold"))
            for args,stage in cases:
                self.assertEqual(local_diagnostic(*args),stage)
                self.assertEqual(public_status(*args),neutral)
                for locale in ("en","th"):
                    self.assertEqual(render_bytes(encode(public_status(*args)),locale),render(None,locale))
            e.write_bytes(old)
            positive=public_status(p,a,old_pin,old_raw,"initial",e,old_epoch_pin,1,PURPOSE,VERSION,changed_envelope)
            for locale in ("en","th"):
                self.assertEqual(render_bytes(encode(positive),locale)["status"],"sequential-local-observations-match")
                self.assertEqual(render_bytes(encode({**positive,"diagnostic":"private"}),locale),render(None,locale))
            self.assertEqual(render(positive,"xx"),render(None,"en"))
            wire=encode(positive)
            duplicate=wire.replace(b'"authority":false',b'"authority":true,"authority":false')
            for locale in ("en","th"):
                self.assertEqual(render_bytes(duplicate,locale),render(None,locale))
                self.assertEqual(render_bytes(wire+b" ",locale),render(None,locale))
