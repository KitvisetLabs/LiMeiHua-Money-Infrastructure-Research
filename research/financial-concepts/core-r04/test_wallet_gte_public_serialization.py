import unittest
from wallet_gte_public_serialization import encode,render_bytes
class GtePublicSerializationTests(unittest.TestCase):
    def test_duplicate_and_noncanonical_bytes(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        for locale in ("en","th"):
            hold=render_bytes(None,locale)
            variants=(good+b' ',good.replace(b'"authority":false',b'"authority":true,"authority":false'),good.replace(b'"authority":false',b'"authority":0'),good[:-1],b'\xff',b'['*257,b'{"x":NaN}')
            for raw in variants:self.assertEqual(render_bytes(raw,locale),hold)
            self.assertEqual(render_bytes(good,locale)["status"],"sequential-local-observations-match")
        self.assertEqual(render_bytes(good,"xx"),render_bytes(None,"en"))
