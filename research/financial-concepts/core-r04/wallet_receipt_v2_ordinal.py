"""Independent exact V2 ordinal contract, isolated benchmark only."""
from wallet_receipt_v2_benchmark import benchmark_panel
SEQ=b'["lmh-receipt-sequence",2,[[1,"fixture-event",4,19],[2,"fixture-event",4,19]]]'
def ordinal_benchmark(path,anchor_path,*,sequence_bytes=None,benchmark_bytes=None):
    if type(sequence_bytes) is bytes and sequence_bytes==SEQ:
        return benchmark_panel(path,anchor_path,benchmark_bytes=benchmark_bytes)
    out=benchmark_panel(None,None,benchmark_bytes=None)
    if sequence_bytes is not None:out["category"]="hold"
    return out
