from pathlib import Path
from fractions import Fraction as F
import json
p=json.loads(Path(__file__).with_name("r05_integrated.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["empirical_peace_effect"] is None
def cost(c):
    if type(c["cashout_required"]) is not bool or c["base_fee"] is None:return None
    if not c["cashout_required"]:return F(str(c["base_fee"]))
    if c["cash_fee"] is None:return None
    return F(str(c["base_fee"]))+F(str(c["cash_fee"]))
def check(c):
    if c["rights"] is not True:return "held_rights"
    if type(c["cashout_required"]) is not bool:return "held_need"
    if cost(c) is None:return "held_fee"
    s=c["stages"];want=["init","credit","cashout" if c["cashout_required"] else "wallet-use"]
    if [x[1] for x in s]!=want or any(x[0]!=c["id"] for x in s):return "held_scope"
    t=[x[2] for x in s]
    if any(type(x) is not int or x<0 for x in t) or not t[0]<=t[1]<=t[2]:return "held_scope"
    return "usable_toy" if t[2]-t[0]<=p["deadline"] else "late_toy"
out=[check(c) for c in p["cases"]]
assert out==[c["expected"] for c in p["cases"]]
assert [cost(c) for c in p["cases"]]==[c["required_cost"] for c in p["cases"]]
assert out.count("usable_toy")==2 and out.count("late_toy")==1 and sum(v.startswith("held") for v in out)==5
print("ACCESS R05: 8 fictional integrated cases, 2 usable/1 late/5 held; required cashout and rights separate.")
