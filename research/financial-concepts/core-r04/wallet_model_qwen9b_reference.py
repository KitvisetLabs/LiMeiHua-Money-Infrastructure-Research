"""Pinned publisher tree display values, no model execution or resource fit."""
import json
from pathlib import Path
from decimal import Decimal as D
def observed():
    return json.loads(Path(__file__).with_name("publisher_qwen35_9b_reference_2026-12-30.json").read_text())
def compare(x):
    out=dict(category="hold",actual_model_run_eligible=False,model_executed=False,local_runtime_fit_verified=False)
    e=observed()
    if type(x) is not dict or set(x)!=set(e):return out
    if any(type(x[k]) is not type(e[k]) or x[k]!=e[k] for k in e):return out
    shard=sum(map(D,x["listed_shard_display_gb"]))
    out.update(category="pinned-reference-only",listed_display_sum_gb=shard,
               display_difference_gb=shard-D(x["repository_display_gb"]))
    return out
