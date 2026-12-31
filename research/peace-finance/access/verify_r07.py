from pathlib import Path
from fractions import Fraction as F
import hashlib,json
here=Path(__file__).parent
p=json.loads((here/"r07_cost_intervals.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean_cost"] is p["empirical_peace_effect"] is None
def read(path,pin):
    raw=path.read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==pin
    return json.loads(raw)
base=read(here/"r05_integrated.json",p["base_fixture_blob"]);prior=read(here/"r06_aggregate.json",p["parent_fixture_blob"])
rows=base["cases"];known=[c["required_cost"] for c in rows if c["required_cost"] is not None]
assert len(known)==p["known_count"] and sum(known)==p["known_sum"] and len(rows)==p["eligible"]
h=p["hypothesis"];r={c["id"]:c for c in rows}
assert r[h["unknown_fee_id"]]["required_cost"] is None and r[h["unknown_need_id"]]["required_cost"] is None
assert r[h["unknown_fee_id"]]["base_fee"]==h["base_fee"] and r[h["unknown_need_id"]]["cash_fee"]==h["cash_fee_other"]
a=[h["base_fee"]+v for v in h["cash_fee_interval"]]
b=[h["base_fee_other"]+(h["cash_fee_other"] if v else 0) for v in h["required_need_options"]]
e=p["expected_synthetic_cost_ranges"]
assert a==e["unknown_fee"] and b==e["unknown_need"]
tot=[sum(known)+a[i]+b[i] for i in (0,1)]
assert tot==e["all_total"] and [F(x,len(rows)) for x in tot]==[F(x) for x in e["all_mean"]]
assert p["rights_held"]==prior["expected"]["rights_held"] and p["usable_bounds_current_rights"]==prior["expected"]["current_rights_held_excluded_bounds"]
print("ACCESS R07: hypothetical fee ranges3–5/3–4, toy mean3.5–3.875; actual mean null, rights held unchanged.")
