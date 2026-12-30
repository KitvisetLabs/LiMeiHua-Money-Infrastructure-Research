"""Selected actual publisher metadata, not model execution or local fit."""
import json
from pathlib import Path
from decimal import Decimal as D
def observed():
    return json.loads(Path(__file__).with_name("publisher_gpt_oss20b_resource_2026-12-30.json").read_text())
def compare(x):
    out=dict(category="hold",actual_model_run_eligible=False,model_executed=False,local_runtime_fit_verified=False)
    e=observed()
    if type(x) is not dict or set(x)!=set(e):return out
    if any(type(x[k]) is not type(e[k]) or x[k]!=e[k] for k in e):return out
    n=x["reported_safetensors_total_file_size_bytes"]
    out.update(category="metadata-size-only",decimal_gb=D(n)/D(10**9),
               binary_gib=D(n)/D(2**30),repository_difference=x["reported_repository_used_storage_bytes"]-n)
    return out
