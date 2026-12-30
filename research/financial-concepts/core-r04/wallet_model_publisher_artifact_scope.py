"""Observed publisher size metadata, not local storage/compute or rights evidence."""
import json
from pathlib import Path
from decimal import Decimal as D
def observed():
    return json.loads(Path(__file__).with_name("publisher_artifact_scope_2026-12-30.json").read_text())
def analyze(x):
    out=dict(category="hold",actual_model_run_eligible=False,model_executed=False,local_runtime_fit_verified=False)
    if type(x) is not dict or set(x)!=set(observed()):return out
    e=observed()
    for k in e:
        if type(x[k]) is not type(e[k]) or x[k]!=e[k]:return out
    n=x["reported_safetensors_total_file_size_bytes"]
    out.update(category="metadata-size-only",decimal_gb=D(n)/D(10**9),binary_gib=D(n)/D(2**30),
               repository_weight_difference=x["reported_repository_used_storage_bytes"]-n)
    return out
