from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r25_role_conflict.json").read_text(encoding="utf-8"))
r=(h/"r24_conflicting_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def reconcile(a,b,ra,rb,scope):
    if (ra,rb)!=("fictional-evidence-a","fictional-evidence-b") or scope!="toy-target-10/common-exclusion-count":return "held_role_scope"
    if not a or not b or any(type(x) is not int or not 0<=x<=2 for x in a+b):return "held_invalid"
    cs=set(a)&set(b)
    if not cs:return "held_conflict"
    return F(min(3+c for c in cs),10),F(max(min(6,5+c) for c in cs),10),"desk_match_only"
def run(a,b,ra="fictional-evidence-a",rb="fictional-evidence-b",scope="toy-target-10/common-exclusion-count"):return reconcile(a,b,ra,rb,scope)
assert run([0,1],[1,2])==(F(4,10),F(6,10),"desk_match_only")
assert run([0,1],[1,2],rb="fictional-evidence-a")==run([0,1],[1,2],ra="requester")=="held_role_scope"
assert run([0],[2])=="held_conflict"
assert run([1],[1],scope="other")=="held_role_scope"
assert run([1],[])=="held_invalid"
print("ACCESS R25: distinct fictional roles and compatible constraint intersection; five holds; no real authority.")
