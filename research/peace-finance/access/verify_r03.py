from pathlib import Path
import json
p=json.loads(Path(__file__).with_name("r03_deadline.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["empirical_peace_effect"] is None
def check(c):
    if c["access_gate"] is not True:return "held_rights"
    if type(c["cash_required"]) is not bool or c["required_fee_known"] is not True:return "held_unknown"
    end=c["cash_available"] if c["cash_required"] else c["wallet_use"]
    times=(c["start"],c["credit"],end)
    if any(v is None for v in times):return "held_unknown"
    if any(type(v) is not int or v<0 for v in times) or not times[0]<=times[1]<=times[2]:return "held_scope"
    return "usable_toy" if times[2]-times[0]<=p["deadline_minutes"] else "late_toy"
out=[check(c) for c in p["cases"]]
assert out==[c["expected"] for c in p["cases"]]
assert out.count("usable_toy")==3 and out.count("late_toy")==1 and sum(x.startswith("held") for x in out)==6
print("ACCESS R03: ten fictional deadline/cashout examples, 3 toy usable/1 late/6 held, no actual access.")
