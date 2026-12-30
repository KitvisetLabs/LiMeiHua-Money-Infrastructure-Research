"""Selected publisher metadata vs frozen registry; offline assessment only."""
import json
from pathlib import Path
from wallet_model_observed_preflight import observed
def refresh():
    return json.loads(Path(__file__).with_name("publisher_metadata_refresh_2026-12-30.json").read_text())
def compare(r):
    x=dict(category="hold",metadata_revision_match=False,actual_model_run_eligible=False,model_executed=False,real_transfer=False)
    if r is None:x["category"]="unavailable";return x
    if type(r) is not dict or set(r)!=set(refresh()):return x
    s=observed()
    if type(r["version"]) is not int or r["version"]!=1 or r["source"]!=refresh()["source"] or r["checked_date_utc"]!="2026-12-30":return x
    if r["model_id"]!=s["model_id"] or r["revision"]!=s["metadata_revision"]:return x
    if r["last_modified"]!=s["metadata_observed"] or r["license_tag"]!=s["declared_license_label"]:return x
    if r["actual_artifact_bytes_verified"] is not None:return x
    if r["pipeline_tag"]!="image-text-to-text" or r["quantization_tag"]!="fp8":return x
    x["metadata_revision_match"]=True;x["category"]="metadata-match-only";return x
