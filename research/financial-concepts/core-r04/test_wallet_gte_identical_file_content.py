import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_public_source_pin import SOURCE,render_pinned
class GteIdenticalFileContentTests(unittest.TestCase):
    def test_separate_fixture_paths_same_content(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        fixed=sha256(good).hexdigest()
        with TemporaryDirectory() as root:
            a=Path(root)/"a";b=Path(root)/"b"
            a.write_bytes(good);b.write_bytes(good)
            self.assertFalse(a.samefile(b))
            for locale in ("en","th"):
                baseline=render_pinned(a.read_bytes(),locale,SOURCE,SOURCE,fixed)
                self.assertEqual(baseline["status"],"sequential-local-observations-match")
                self.assertEqual(render_pinned(b.read_bytes(),locale,SOURCE,SOURCE,fixed),baseline)
                b.write_bytes(good+b" ")
                self.assertEqual(render_pinned(b.read_bytes(),locale,SOURCE,SOURCE,fixed),render_pinned(None,locale,SOURCE,SOURCE,fixed))
                b.write_bytes(good)
