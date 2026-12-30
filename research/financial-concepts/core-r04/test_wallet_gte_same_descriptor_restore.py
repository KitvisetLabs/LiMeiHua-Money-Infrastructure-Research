import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_public_source_pin import SOURCE,render_pinned
from test_wallet_gte_local_file_identity import observed_identity
class GteSameDescriptorRestoreTests(unittest.TestCase):
    def test_current_identity_content_does_not_prove_uninterrupted_history(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        fixed=sha256(good).hexdigest()
        with TemporaryDirectory() as root:
            a=Path(root)/"a";a.write_bytes(good)
            with a.open("r+b") as f:
                identity=observed_identity(f)
                def replace(raw):
                    f.seek(0);f.write(raw);f.truncate();f.flush();f.seek(0)
                    self.assertEqual(observed_identity(f),identity)
                    return f.read()
                baseline=render_pinned(f.read(),"en",SOURCE,SOURCE,fixed)
                self.assertEqual(baseline["status"],"sequential-local-observations-match")
                bad=replace(good+b" ")
                self.assertEqual(render_pinned(bad,"en",SOURCE,SOURCE,fixed),render_pinned(None,"en",SOURCE,SOURCE,fixed))
                restored=replace(good)
                self.assertEqual(render_pinned(restored,"en",SOURCE,SOURCE,fixed),baseline)
                with a.open("rb") as reopened:
                    self.assertEqual(observed_identity(reopened),identity)
                    self.assertEqual(reopened.read(),restored)
