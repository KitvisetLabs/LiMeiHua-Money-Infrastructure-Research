"""Verify original illustrative arithmetic only; no measured peace effects."""
import json
from pathlib import Path
from fractions import Fraction as F
p=json.loads(Path(__file__).with_name("hypotheses.json").read_text(encoding="utf-8"))
assert p["actual_finance"] is p["empirical_peace_effect"] is p["production_readiness"] is None
for s,o in zip(p["scenarios"],p["outcomes"]):
    assert s["id"]==o["id"]
    assert F(sum(s["success"]),2)==o["success_pct"]
    assert abs(s["success"][0]-s["success"][1])==o["gap_pp"]
    assert sum(F(str(x)) for x in s["fee_pct"])/2==F(str(o["average_fee_pct"]))
    assert F(sum(s["appeals_resolved"])*100,sum(s["appeals_eligible"]))==o["appeal_resolution_pct"]
print("3 synthetic cases, arithmetic reproduced; no peace evidence or finance authority.")
