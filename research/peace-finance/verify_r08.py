from pathlib import Path
import json
p=json.loads(Path(__file__).with_name("r08_scope.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_rights_review"] is p["empirical_peace_effect"] is None
i=p["inventory"]
def check(c):
    if c["purpose"]!=i["expected_purpose"] or c["reviewer_role"]!=i["expected_reviewer_role"]:return "held_scope"
    if c["peers"]!=i["expected_peers"] or len(c["evidence"])!=len(c["peers"]):return "held_inventory"
    if any(v!="review_only" for v in c["evidence"]):return "held_peer"
    return "desk_review_only"
assert [check(c) for c in p["cases"]]==[c["expected"] for c in p["cases"]]
assert sum(check(c).startswith("held") for c in p["cases"])==6
print("R08: seven fictional peer-scope cases, six held, one desk review only.")
