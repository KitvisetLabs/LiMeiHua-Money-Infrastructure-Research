"""Original synthetic metadata lexical baseline, not embedding/model inference."""
import json
from pathlib import Path
def manifest():
    return json.loads(Path(__file__).with_name("retrieval_fixture_v1.json").read_text())
def retrieve(docs,scope,locale,terms):
    out=dict(category="unavailable",source_id=None,financial_authority=False,model_executed=False)
    if scope not in ("past-local","current-hold") or locale not in ("en","th"):return out
    if type(terms) is not list or any(type(t) is not str for t in terms):return out
    scored=[]
    for d in docs:
        if d["scope"]!=scope or d["locale"]!=locale:continue
        score=len(set(terms)&set(d["terms"]))
        if score:scored.append((score,d["id"]))
    if not scored:return out
    best=max(s for s,_ in scored)
    winners=[i for s,i in scored if s==best]
    if len(winners)!=1:out["category"]="hold";return out
    out.update(category="synthetic-source-only",source_id=winners[0]);return out
