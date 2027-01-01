"""Local synthetic matched-policy consent/anti-reprisal fixture, no service authority."""
from pathlib import Path
import json
from fractions import Fraction as F
p=json.loads(Path(__file__).with_name("r01_fixture.json").read_text())
assert p["actual_people"]==0 and p["actual_funds"] is p["actual_authority"] is p["empirical_peace"] is None
def check(cases):
    if type(cases) is not list or len(cases)!=3:return "held_scope"
    if [c.get("choice") for c in cases]!=["opt_in","decline","silence"]:return "held_scope"
    for c in cases:
        if type(c.get("consent")) is not bool or c["consent"]!=(c["choice"]=="opt_in"):return "held_consent"
        if c.get("eligible") is not True or c.get("service") is not True or type(c.get("review_hours")) is not int or c["review_hours"]!=48:return "held_restriction"
        if c.get("route")!="independent" or c.get("intake_visible_to_challenged") is not False:return "held_conflict_privacy"
        if type(c.get("complaint")) is not bool:return "held_scope"
    return "matched_synthetic_only"
base=p["cases"];assert check(base)=="matched_synthetic_only"
for index in range(3):
    for key,value,expected in (("eligible",False,"held_restriction"),("service",False,"held_restriction"),("review_hours",72,"held_restriction"),("route","challenged_sole_reviewer","held_conflict_privacy"),("intake_visible_to_challenged",True,"held_conflict_privacy")):
        changed=[dict(c) for c in base];changed[index][key]=value
        assert check(changed)==expected
changed=[dict(c) for c in base];changed[2]["consent"]=True;assert check(changed)=="held_consent"
changed=[dict(c) for c in base];changed[1]["complaint"]=True;assert check(changed)=="matched_synthetic_only"
changed[1]["service"]=False;assert check(changed)=="held_restriction"
a,b=p["complaint_rate_example"];assert F(a["reported"],a["eligible"])==F(b["reported"],b["eligible"])==F(5,100)
assert F(a["reported"],a["accessible"])==F(1,20) and F(b["reported"],b["accessible"])==F(1,5)
print("NONCOERCION R01: matched opt-in/decline/silence; 17 adverse controls held; equal complaint rates do not identify harm.")
