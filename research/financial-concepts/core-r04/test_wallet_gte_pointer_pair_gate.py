import unittest
from wallet_gte_pointer_pair_gate import pointer_pair_status
REV="6dde5e2ebcac02a5459a3cf310346901fa1dc8ff"
def reported():
    return [
        dict(path="model.safetensors",sha256="f5a35a10faa54da7717870af1517c9b41e9bd8e3880bc5a8e9363d4c3c63e9b0",size=610753338),
        dict(path="tokenizer.json",sha256="f59925fcb90c92b894cb93e51bb9b4a6105c5c249fe54ce1c704420ac39b81af",size=17082756)
    ]
class GtePointerPairTests(unittest.TestCase):
    def test_declared_pair_and_false_gates(self):
        x=pointer_pair_status(REV,reported())
        self.assertEqual(x["category"],"publisher-pointer-metadata-match")
        for k in ("artifact_bytes_verified","rights_verified","model_executed","financial_authority"):self.assertIs(x[k],False)
    def test_swapped_duplicate_xet_and_revision_mismatch(self):
        a,b=reported()
        for entries in ([a,a],[dict(a,sha256=b["sha256"]),b],[dict(a,size=True),b],[dict(a,sha256="978575da165aa18e556a53cca82c94fd3d308a2fca20ed3b72bde701709d4d05"),b],[dict(a,rights_verified=True),b]):
            self.assertEqual(pointer_pair_status(REV,entries)["category"],"hold")
        self.assertEqual(pointer_pair_status("main",reported())["category"],"hold")
if __name__=="__main__":unittest.main()
