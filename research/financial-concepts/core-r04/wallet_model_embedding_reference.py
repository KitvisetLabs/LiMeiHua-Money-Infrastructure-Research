"""Observed embedding metadata only, never retrieval truth or financial authority."""
import json
from pathlib import Path
from decimal import Decimal as D
def observed():
    return json.loads(Path(__file__).with_name("publisher_qwen_embedding06b_reference_2026-12-30.json").read_text())
def compare(x):
    out=dict(category="hold",actual_model_run_eligible=False,model_executed=False,financial_authority=False,retrieval_quality_verified=False)
    e=observed()
    if type(x) is not dict or set(x)!=set(e):return out
    if any(type(x[k]) is not type(e[k]) or x[k]!=e[k] for k in e):return out
    out.update(category="retrieval-reference-only",display_size_difference_gb=D(x["repository_display_gb"])-D(x["listed_weight_display_gb"]))
    return out
