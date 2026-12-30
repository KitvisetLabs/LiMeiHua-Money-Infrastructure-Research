"""Observed route metadata, not index body, content hash, or model execution."""
import json
from pathlib import Path
def observed():
    return json.loads(Path(__file__).with_name("publisher_gpt_oss20b_index_receipt_2026-12-30.json").read_text())
def compare(r):
    out=dict(category="hold",route_metadata_observed=False,index_content_verified=False,
             actual_model_run_eligible=False,model_executed=False)
    e=observed()
    if r is None:out["category"]="unavailable";return out
    if type(r) is not dict or set(r)!=set(e):return out
    if any(type(r[k]) is not type(e[k]) or r[k]!=e[k] for k in e):return out
    out.update(category="route-metadata-only",route_metadata_observed=True)
    return out
