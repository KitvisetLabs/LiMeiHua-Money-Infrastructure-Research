"""Published metadata pair admission only. No artifact bytes or inference."""
import re
REVISION="6dde5e2ebcac02a5459a3cf310346901fa1dc8ff"
EXPECTED={
 "model.safetensors":("f5a35a10faa54da7717870af1517c9b41e9bd8e3880bc5a8e9363d4c3c63e9b0",610753338),
 "tokenizer.json":("f59925fcb90c92b894cb93e51bb9b4a6105c5c249fe54ce1c704420ac39b81af",17082756)
}
def pointer_pair_status(revision,entries):
    out=dict(category="hold",artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
    if revision!=REVISION or type(entries) is not list or len(entries)!=2:return out
    seen=set()
    for e in entries:
        if type(e) is not dict or set(e)!={"path","sha256","size"}:return out
        p,d,s=e["path"],e["sha256"],e["size"]
        if type(p) is not str or p not in EXPECTED or p in seen or type(d) is not str or re.fullmatch("[0-9a-f]{64}",d) is None or type(s) is not int or (d,s)!=EXPECTED[p]:return out
        seen.add(p)
    out["category"]="publisher-pointer-metadata-match"
    return out
