from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r16_coverage_uncertainty.json").read_text(encoding="utf-8"))
r=(h/"r15_common_support.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def coverage(a,b):
    if a is None or b is None or not 0<=a<=b<=1:return "held_unknown"
    return (a,b,1-b,1-a,"partial_only" if b<1 else "not_full_confirmed")
assert prior["a"]==[20,80] and prior["b"]==[80,0]
assert coverage(F(1,5),F(1,5))==(F(1,5),F(1,5),F(4,5),F(4,5),"partial_only")
assert coverage(*[F(*x) for x in p["group_share_bounds"]])==(F(1,5),F(2,5),F(3,5),F(4,5),"partial_only")
assert coverage(None,F(2,5))==coverage(F(2,5),F(1,5))=="held_unknown"
assert coverage(F(1,5),F(1))[-1]=="not_full_confirmed"
print("ACCESS R16: uncertain common-support mass 20–40%, excluded60–80%; full target unsupported.")
