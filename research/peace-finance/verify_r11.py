from pathlib import Path
import json,hashlib
p=json.loads(Path(__file__).with_name("r11_changed_evidence.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
def pin(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":")).encode()).hexdigest()
pins={k:pin(p["evidence_"+k]) for k in ("v1","v2")}
assert pins["v1"]!=pins["v2"]
def check(c):
    if c["inventory_known"] is not True:return "held_inventory"
    if c["reviewed"] not in pins or c["current"] not in pins or pins[c["reviewed"]]!=pins[c["current"]]:return "held_changed_evidence"
    v=c["observed"]
    if type(v) is not int or v<0:return "held_unknown"
    age=p["clock"]["now"]-v
    if age<0:return "held_future"
    if age>p["clock"]["max_age"]:return "held_stale"
    return "desk_fresh_only"
out=[check(c) for c in p["cases"]]
assert out==[c["expected"] for c in p["cases"]] and out.count("desk_fresh_only")==1
print("R11: six fictional changed-evidence checks, five held; only desk freshness, no approval.")
