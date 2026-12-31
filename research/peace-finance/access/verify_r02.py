from pathlib import Path
from fractions import Fraction as F
import json
p=json.loads(Path(__file__).with_name("r02_cashout.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_peace_effect"] is None
def bounds(n,s,f,u):
    if type(n) is not int or n<=0 or any(type(x) is not int or x<0 for x in (s,f,u)) or s+f+u!=n:return None
    return [F(100*s,n),F(100*(s+u),n)]
sizes=p["group_sizes"]
for s,e in zip(p["scenarios"],p["expected_bounds"]):
    a,b,c=(s[k] for k in ("usable","known_unusable","unknown"))
    assert [bounds(*v) for v in zip(sizes,a,b,c)]==e["groups"]
    assert bounds(sum(sizes),sum(a),sum(b),sum(c))==e["overall"]
assert bounds(None,1,0,0) is None and bounds(0,0,0,0) is None and bounds(2,1,0,0) is None
def required_cost(base,cash,required):
    if base is None or type(required) is not bool:return None
    if not required:return F(str(base))
    if cash is None:return None
    return F(str(base))+F(str(cash))
for s in p["cashout_cases"]:
    assert [required_cost(a,b,s["required"]) for a,b in zip(s["base"],s["cashout"])]==s["expected"]
print("ACCESS R02: toy bounds70–83/84–90, unknown required fee held, optional excluded and cash-required complete example5/5.")
