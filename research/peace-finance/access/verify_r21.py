from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r21_exclusion_relation.json").read_text(encoding="utf-8"))
r=(h/"r20_asymmetric_exclusion.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def report(n,a,b,ea,eb,relation,scope):
    if scope!="same-target" or relation not in ("disjoint","subset","exactly-one","unknown"):return "held_scope"
    if relation=="unknown":return "held_relation"
    c={"disjoint":0,"subset":min(ea,eb),"exactly-one":1}[relation]
    if c>min(ea,eb) or ea+eb-c>n or a>n-ea or b>n-eb:return "held_relation"
    return {"relation":relation,"denominator":n,"shared_bounds":(F(max(0,a+b-(n-c)),n),F(min(a,b,n-ea-eb+c),n))}
assert report(10,6,7,3,2,"disjoint","same-target")["shared_bounds"]==(F(3,10),F(5,10))
assert report(10,6,7,3,2,"exactly-one","same-target")["shared_bounds"]==(F(4,10),F(6,10))
assert report(10,6,7,3,2,"subset","same-target")["shared_bounds"]==(F(5,10),F(6,10))
assert report(10,6,7,3,2,"unknown","same-target")=="held_relation"
assert report(10,6,7,3,2,"subset","different-target")=="held_scope"
print("ACCESS R21: disjoint3–5, common1 4–6, contained5–6, same denominator10; unknown relation held.")
