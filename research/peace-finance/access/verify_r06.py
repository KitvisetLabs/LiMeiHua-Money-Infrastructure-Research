from pathlib import Path
from fractions import Fraction as F
import json,hashlib
base=Path(__file__).with_name("r05_integrated.json").read_bytes()
p=json.loads(Path(__file__).with_name("r06_aggregate.json").read_text(encoding="utf-8"))
assert hashlib.sha1(b"blob "+str(len(base)).encode()+b"\0"+base).hexdigest()==p["parent_fixture_blob"]
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["empirical_peace_effect"] is None
rows=json.loads(base)["cases"];assert len({c["id"] for c in rows})==len(rows)
n=len(rows);u=sum(c["expected"]=="usable_toy" for c in rows);l=sum(c["expected"]=="late_toy" for c in rows)
h=sum(c["expected"].startswith("held") for c in rows);r=sum(c["expected"]=="held_rights" for c in rows)
known=[F(str(c["required_cost"])) for c in rows if c["required_cost"] is not None]
us=[F(str(c["required_cost"])) for c in rows if c["expected"]=="usable_toy"]
e=p["expected"]
assert [n,u,l,h,r,h-r]==[e[k] for k in ("eligible","usable","late","held","rights_held","other_held")]
assert [len(known),n-len(known),sum(known)]==[e["known_cost_count"],e["unknown_cost_count"],e["known_cost_sum"]]
assert sum(known)/len(known)==F(e["known_cost_mean_fraction"]) and sum(us)/len(us)==F(e["usable_cost_mean_fraction"])
assert [F(u,n),F(u+h,n)]==[F(x) for x in e["all_held_bounds"]]
assert [F(u,n),F(u+h-r,n)]==[F(x) for x in e["current_rights_held_excluded_bounds"]]
print("ACCESS R06: toy bounds25–87.5% vs rights-constrained25–75%; 6 known cost/2 unknown, no all-attempt mean.")
