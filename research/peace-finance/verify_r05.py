"""Fictional record conflicts and conservative aggregate review rules."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json
p=json.loads(Path(__file__).with_name("r05_conflicts.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_finance"] is p["actual_appeals"] is p["empirical_peace_effect"] is None
def classify(c):
    r=c["report"]
    if c["independent"] is not True or c["eligible"] is not True or type(r) is not list or len(r)!=2:return "unknown_conflict"
    if r[0]!=r[1] or r[0] not in ("resolved","unresolved","pending"):return "unknown_conflict"
    return r[0]
ids=[c["id"] for c in p["synthetic_records"]];assert len(ids)==len(set(ids))
out=[classify(c) for c in p["synthetic_records"]];assert out==[c["expected"] for c in p["synthetic_records"]]
a=p["aggregate"];counts=Counter(out)
assert a["eligible"]==len(ids) and all(a[k]==counts[k] for k in ("resolved","unresolved","pending","unknown_conflict"))
assert F(a["resolved"],a["eligible"])==F(a["lower_fraction"])
assert F(a["resolved"]+a["pending"]+a["unknown_conflict"],a["eligible"])==F(a["upper_fraction"])
def review(c):
    cells=c["cells"];total=c["total"];k=c["k"]
    if any(type(n) is not int or n<0 for n in cells) or type(total) is not int or sum(cells)!=total:return "hold_inconsistent"
    if c["companion_previously_released"] is not False:return "hold_linked_total_and_cells"
    if any(n<k for n in cells):return "hold_total_and_cells"
    return "review_only"
assert [review(c) for c in p["privacy_cases"]]==[c["expected"] for c in p["privacy_cases"]]
assert p["privacy_cases"][0]["total"]-p["privacy_cases"][0]["cells"][1]==8
print("R05: six toy IDs, three unresolved conflicts, 1/6–5/6 bounds; 4/5 privacy examples held, none approved.")
