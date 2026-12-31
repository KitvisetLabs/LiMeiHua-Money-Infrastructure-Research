"""Verify invented availability and fee arithmetic, not real remittance outcomes."""
from fractions import Fraction as F
from pathlib import Path
import json
p=json.loads(Path(__file__).with_name("r01_access.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_authority"] is p["actual_peace_effect"] is None
sizes=p["cohort_sizes"];n=sum(sizes)
def cost(s):
    xs=[s[k] for k in ("sender_fee","fx_margin","receiver_required_fee")]
    if any(x is None for x in xs):return None
    return sum(F(str(x)) for x in xs)
for s in p["scenarios"]:
    assert all(0<=u<=c<=n0 for u,c,n0 in zip(s["usable"],s["rail_credit"],sizes))
    assert F(sum(s["rail_credit"])*100,n)==s["expected_credit_pct"]
    assert F(sum(s["usable"])*100,n)==s["expected_usable_pct"]
    assert abs(F(s["usable"][0]*100,sizes[0])-F(s["usable"][1]*100,sizes[1]))==s["expected_gap_pp"]
    assert cost(s)==s["expected_required_cost"] and s["optional_cash_fee"] is None
    for k in ("sender_fee","fx_margin","receiver_required_fee"):
        bad=dict(s);bad[k]=None;assert cost(bad) is None
a,b=p["scenarios"]
assert a["expected_credit_pct"]>b["expected_credit_pct"] and a["expected_usable_pct"]<b["expected_usable_pct"]
assert a["usable"][0]>b["usable"][0]
print("ACCESS R01: toy credit96/90 vs usable70/84, gaps40/4, required cost4/3; no actual access or funds.")
