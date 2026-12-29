"""Generated origin claim and separate local path boundary; not provenance proof."""
from pathlib import Path
from wallet_receipt_v2_ordinal import ordinal_benchmark
ORIGIN=b'["lmh-v2-origin",2,"fixture-candidate-a","fixture-reference-b","fixture-review-v2"]'
def origin_benchmark(path,anchor_path,*,origin_bytes=None,sequence_bytes=None,benchmark_bytes=None):
    if type(origin_bytes) is bytes and origin_bytes==ORIGIN:
        try:
            distinct=not Path(path).samefile(Path(anchor_path))
        except (OSError,TypeError,ValueError):
            out=ordinal_benchmark(None,None);out["origin_independence_verified"]=False;return out
        if distinct:
            out=ordinal_benchmark(path,anchor_path,sequence_bytes=sequence_bytes,benchmark_bytes=benchmark_bytes)
            out["origin_independence_verified"]=False
            return out
    out=ordinal_benchmark(None,None)
    out["category"]="unavailable" if origin_bytes is None else "hold"
    out["origin_independence_verified"]=False
    return out
