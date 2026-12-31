from pathlib import Path
from collections import Counter
import json
p=json.loads(Path(__file__).with_name("r15_partial_vector.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
e=dict(p["expected_vector"])
def check(rows):
    ids=[r[0] for r in rows]
    dup=sorted(k for k,n in Counter(ids).items() if n>1)
    if dup:return "held_inventory",["duplicate:"+k for k in dup]
    r=dict(rows);extra=sorted(set(r)-set(e));missing=sorted(set(e)-set(r))
    if extra:return "held_inventory",["unexpected:"+k for k in extra]
    if missing:return "held_partial",["missing:"+k for k in missing]
    changes=sorted(k for k in e if e[k]!=r[k])
    if changes:return "held_changed",["changed:"+k for k in changes]
    return "desk_match_only",[]
out=[check(c["observed"]) for c in p["cases"]]
assert out==[(c["expected"],c["change_notice"]) for c in p["cases"]]
assert sum(a.startswith("held") for a,b in out)==5
print("R15: six fictional partial/change cases, five held; draft change notices only, no communications or approval.")
