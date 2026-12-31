"""Synthetic scoped receipt and aggregate count threat-model checks."""
from pathlib import Path
import json,hashlib
p=json.loads(Path(__file__).with_name("r06_review_scope.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_rights_review"] is p["empirical_peace_effect"] is None
def enc(v):return json.dumps(v,sort_keys=True,separators=(",",":")).encode()
def pin(v):return hashlib.sha256(v).hexdigest()
expected=enc(p["scope"]); expected_pin=pin(expected)
def check(raw,digest):
    return "desk_scope_match" if type(raw) is bytes and len(raw)<=1024 and raw==expected and digest==expected_pin and pin(raw)==digest else "hold"
assert check(expected,expected_pin)=="desk_scope_match"
for field in p["scope"]:
    v=dict(p["scope"]);v[field]="different";raw=enc(v)
    assert check(raw,expected_pin)==check(raw,pin(raw))=="hold"
assert p["scope"]["prior_release_inventory"]=="unknown"
def review(c):
    a,b=c["added_group"],c["removed_group"]
    if a is None or b is None:return "hold_unknown"
    if any(type(n) is not int or n<0 for n in (a,b,c["old_count"],c["new_count"])) or c["old_count"]+a-b!=c["new_count"]:return "hold_inconsistent"
    if any(0<n<p["toy_threshold"] for n in (a,b)):return "hold_difference"
    return "review_only"
assert [review(c) for c in p["differencing_cases"]]==[c["expected"] for c in p["differencing_cases"]]
assert sum(review(c).startswith("hold") for c in p["differencing_cases"])==4
print("R06: six receipt scope mismatch controls, four of five differencing fixtures held, no release approval.")
