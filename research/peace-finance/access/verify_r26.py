from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r26_role_provenance.json").read_text(encoding="utf-8"))
r=(h/"r25_role_conflict.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def entry(role,values,source):
    return {"role":role,"values":values,"source":source,"scope":"toy-target-10/common-exclusion-count"}
a=entry("fictional-evidence-a",[0,1],p["parent_fixture_blob"]);b=entry("fictional-evidence-b",[1,2],p["parent_fixture_blob"])
def correlate(a,b):
    if not a or not b:return "held_missing"
    if [a["role"],b["role"]]!=["fictional-evidence-a","fictional-evidence-b"] or any(v["source"]!=p["parent_fixture_blob"] or v["scope"]!="toy-target-10/common-exclusion-count" for v in (a,b)):return "held_provenance"
    if any(not v["values"] or any(type(c) is not int or not 0<=c<=2 for c in v["values"]) for v in (a,b)):return "held_invalid"
    cs=set(a["values"])&set(b["values"])
    if not cs:return "held_conflict"
    return F(min(3+c for c in cs),10),F(max(min(6,5+c) for c in cs),10)
assert correlate(a,b)==(F(4,10),F(6,10))
assert correlate(a,None)==correlate(None,b)=="held_missing"
for k,val in (("source","wrong"),("role",a["role"]),("scope","other")):
    bad=dict(b);bad[k]=val;assert correlate(a,bad)=="held_provenance"
assert correlate(a,entry(b["role"],[2],p["parent_fixture_blob"]))=="held_conflict"
print("ACCESS R26: exact synthetic role provenance; six missing/conflicting controls, no actual independence.")
