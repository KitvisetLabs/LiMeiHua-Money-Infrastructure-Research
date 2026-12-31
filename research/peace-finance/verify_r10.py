from pathlib import Path
import json
p=json.loads(Path(__file__).with_name("r10_freshness.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
s=p["scope"]
def check(c):
    if any(c[k]!=s[k] for k in ("candidate","revision","purpose","clock")):return "held_scope"
    v=c["observed"]
    if type(v) is not int or v<0:return "held_unknown"
    age=s["now"]-v
    if age<0:return "held_future"
    if age>s["max_age"]:return "held_stale"
    return "desk_fresh_only"
out=[check(c) for c in p["cases"]]
assert out==[c["expected"] for c in p["cases"]]
assert out.count("desk_fresh_only")==2
print("R10: 8 fictional freshness cases, 6 held, 2 desk only; no real timestamp or approval.")
