import unittest,json
from wallet_gte_public_serialization import encode,render_bytes
class GteEscapedDuplicateTests(unittest.TestCase):
    def test_escaped_equivalent_key(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        escaped=good.replace(b'"authority"',b'"\\u0061uthority"')
        duplicate=good.replace(b'"authority":false',b'"\\u0061uthority":true,"authority":false')
        self.assertEqual(json.loads(escaped),json.loads(good))
        self.assertEqual(json.loads(duplicate),json.loads(good))
        reordered=json.dumps(json.loads(good),sort_keys=False,separators=(",",":")).encode()
        # Explicit noncanonical order independent of parse order.
        reordered=b'{"observation":"sequential-local-match","authority":false,"simultaneous_state":null}'
        for locale in ("en","th"):
            hold=render_bytes(None,locale)
            for raw in (escaped,duplicate,reordered,b'\xef\xbb\xbf'+good,good+b'\x00'):
                self.assertEqual(render_bytes(raw,locale),hold)
            self.assertEqual(render_bytes(good,locale)["status"],"sequential-local-observations-match")
