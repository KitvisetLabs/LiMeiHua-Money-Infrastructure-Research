import unittest
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_public_source_pin import SOURCE,render_pinned
class GtePublicSourcePinTests(unittest.TestCase):
    def test_content_scope_not_provenance(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        fixed=sha256(good).hexdigest()
        for locale in ("en","th"):
            hold=render_pinned(None,locale,SOURCE,SOURCE,fixed)
            for s,e in (("other",SOURCE),(SOURCE,"other"),("other","other"),(None,SOURCE)):
                self.assertEqual(render_pinned(good,locale,s,e,fixed),hold)
            wrong=good.replace(b'"authority":false',b'"authority":true,"authority":false')
            self.assertEqual(render_pinned(wrong,locale,SOURCE,SOURCE,fixed),hold)
            self.assertEqual(render_pinned(wrong,locale,SOURCE,SOURCE,sha256(wrong).hexdigest()),hold)
            copy=bytes(bytearray(good))
            self.assertEqual(render_pinned(copy,locale,SOURCE,SOURCE,fixed)["status"],"sequential-local-observations-match")
