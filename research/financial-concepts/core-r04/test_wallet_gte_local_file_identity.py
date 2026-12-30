import os
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_public_source_pin import SOURCE,render_pinned
def observed_identity(handle):
    row=os.fstat(handle.fileno())
    return row.st_dev,row.st_ino
class GteLocalFileIdentityTests(unittest.TestCase):
    def test_expected_open_file_identity_not_path_or_provenance(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        fixed=sha256(good).hexdigest()
        with TemporaryDirectory() as root:
            a=Path(root)/"a";b=Path(root)/"b";a.write_bytes(good);b.write_bytes(good)
            with a.open("rb") as saved:
                expected=observed_identity(saved)
                a.rename(Path(root)/"renamed")
                b.rename(a)
                with a.open("rb") as replacement:
                    self.assertNotEqual(observed_identity(replacement),expected)
                    self.assertEqual(render_pinned(replacement.read(),"en",SOURCE,SOURCE,fixed)["status"],"sequential-local-observations-match")
                with (Path(root)/"renamed").open("rb") as renamed:
                    self.assertEqual(observed_identity(renamed),expected)
                    self.assertEqual(render_pinned(renamed.read(),"en",SOURCE,SOURCE,fixed)["status"],"sequential-local-observations-match")
