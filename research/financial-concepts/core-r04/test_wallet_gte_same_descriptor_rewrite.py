import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_public_source_pin import SOURCE,render_pinned
from test_wallet_gte_local_file_identity import observed_identity
class GteSameDescriptorRewriteTests(unittest.TestCase):
    def test_identity_does_not_bind_mutable_content(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        fixed=sha256(good).hexdigest()
        with TemporaryDirectory() as root:
            a=Path(root)/"a";a.write_bytes(good)
            with a.open("r+b") as f:
                expected=observed_identity(f)
                self.assertEqual(render_pinned(f.read(),"en",SOURCE,SOURCE,fixed)["status"],"sequential-local-observations-match")
                f.seek(0);f.write(good+b" ");f.truncate();f.flush();f.seek(0)
                self.assertEqual(observed_identity(f),expected)
                raw=f.read()
                with a.open("rb") as reopened:
                    self.assertEqual(observed_identity(reopened),expected)
                    self.assertEqual(reopened.read(),raw)
                for locale in ("en","th"):
                    hold=render_pinned(None,locale,SOURCE,SOURCE,fixed)
                    self.assertEqual(render_pinned(raw,locale,SOURCE,SOURCE,fixed),hold)
                    self.assertEqual(render_pinned(raw,locale,SOURCE,SOURCE,sha256(raw).hexdigest()),hold)
