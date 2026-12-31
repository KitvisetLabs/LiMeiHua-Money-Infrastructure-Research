"""Synthetic multi-release lineage completeness and differencing checks."""
from pathlib import Path
import json,itertools
p=json.loads(Path(__file__).with_name("r07_lineage.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_rights_review"] is p["empirical_peace_effect"] is None
totals={r["id"]:r["total"] for r in p["releases"]}
required=set(itertools.combinations(totals,2))
def pair(r):
    a,b=r["added"],r["removed"]
    if a is None or b is None:return "hold_unknown"
    if any(type(n) is not int or n<0 for n in (a,b)) or totals[r["from"]]+a-b!=totals[r["to"]]:return "hold_inconsistent"
    if any(0<n<p["threshold"] for n in (a,b)):return "held_small_difference"
    return "review_only"
def scan(rows):
    keys=[(r["from"],r["to"]) for r in rows]
    if len(keys)!=len(set(keys)):return "hold_duplicate"
    if set(keys)!=required:return "hold_unknown"
    return "held" if any(pair(r)!="review_only" for r in rows) else "review_only"
assert [pair(r) for r in p["pair_relations"]]==[r["expected"] for r in p["pair_relations"]]
assert scan(p["pair_relations"])==p["candidate_result"]=="held"
assert scan(p["unknown_relations"])=="hold_unknown"
assert scan(p["pair_relations"]+[p["pair_relations"][0]])=="hold_duplicate"
print("R07: 3 synthetic pairs, cross-release 3-person difference held; missing and duplicate pairs held, no release.")
