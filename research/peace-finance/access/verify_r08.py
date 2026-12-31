from pathlib import Path
from fractions import Fraction as F
import json,hashlib
here=Path(__file__).parent
p=json.loads((here/"r08_unbounded.json").read_text(encoding="utf-8"))
raw=(here/"r07_cost_intervals.json").read_bytes()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(raw)
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean_cost"] is p["empirical_peace_effect"] is None
assert [p["eligible"],p["known_count"],p["known_sum"]]==[prior[k] for k in ("eligible","known_count","known_sum")]
assert F(p["known_sum"],p["eligible"])==F(p["conditional_floor_nonnegative"])
assert F(p["known_sum"]+prior["hypothesis"]["base_fee"]+prior["hypothesis"]["base_fee_other"],p["eligible"])==F(p["required_base_assumption_floor"])
assert p["conditional_ceiling"] is p["scenario_ceiling"] is None
def compare(c):
    a,b=c["left"],c["right"]
    if type(a["attempts"]) is not int or type(b["attempts"]) is not int or a["attempts"]!=b["attempts"]:return "held_denominator"
    if a["scope"]!=b["scope"]:return "held_scope"
    return "coverage_compare_only"
assert [compare(c) for c in p["comparison_cases"]]==[c["expected"] for c in p["comparison_cases"]]
assert p["rights_held"]==prior["rights_held"] and p["current_rights_bounds"]==prior["usable_bounds_current_rights"]
print("ACCESS R08: conditional floors2.75/3.5, no upper or actual mean, three incomparable cases held, rights unchanged.")
