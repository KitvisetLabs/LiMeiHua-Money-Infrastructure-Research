"""Isolated generated fixture benchmark; never a validated wallet stack."""
from wallet_receipt_current_file_fixture import read_original_fixture
EXPECTED=("fixture-v2-benchmark","fixture-review-v2",4,19,"not-revoked","fixture-content-v2")
BENCHMARK=b'["lmh-v2-benchmark",2,"fixture-local-research","fixture-review-v2",4,19,"fixture-content-v2"]'
def benchmark_panel(path,anchor_path,*,benchmark_bytes=None):
    out={"category":"unavailable","full_stack_verified":False,"fresh_generation_verified":False,"simultaneous_state_verified":False,"real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False}
    if benchmark_bytes is None:return out
    if type(benchmark_bytes) is not bytes or benchmark_bytes!=BENCHMARK:
        out["category"]="hold";return out
    p=read_original_fixture(path);a=read_original_fixture(anchor_path)
    if p is None or a is None:return out
    out["category"]="isolated-fixture-match" if p==EXPECTED and a==EXPECTED else "hold"
    return out
