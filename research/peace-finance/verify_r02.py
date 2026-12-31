"""Reproduce weighted toy numbers and fail-closed adverse gate fixtures."""
from fractions import Fraction as F
from pathlib import Path
import json
base=json.loads(Path(__file__).with_name("hypotheses.json").read_text(encoding="utf-8"))
p=json.loads(Path(__file__).with_name("r02_fixtures.json").read_text(encoding="utf-8"))
keys=("access","appeal","privacy","voluntary","fx_disclosure","liquidity","consent")
assert p["actual_finance"] is p["peace_causality"] is p["production_readiness"] is None
def weighted(vals,w):return (F(str(vals[0]))*w+F(str(vals[1]))*(100-w))/100
for s,o in zip(base["scenarios"],p["weighted"]):
    assert s["id"]==o["id"]
    for i,w in enumerate(p["group1_weights_pct"]):
        assert weighted(s["success"],w)==F(str(o["success_pct"][i]))
        assert weighted(s["fee_pct"],w)==F(str(o["fee_pct"][i]))
        assert weighted([10*x for x in s["appeals_resolved"]],w)==F(str(o["appeal_resolution_pct"][i]))
def gate(c):
    return "synthetic_pass" if all(c.get(k) is True for k in keys) else "held"
out=[gate(c) for c in p["cases"]]
assert out==[c["expected"] for c in p["cases"]]==["synthetic_pass"]+["held"]*7
for k in keys:
    for value in [None,False,1,"true"]:
        c={q:True for q in keys};c[k]=value
        assert gate(c)=="held"
print("R02: 9 weighted scenarios and 8 adverse/reference cases; 28 invalid-type controls held; no causal peace claim.")
