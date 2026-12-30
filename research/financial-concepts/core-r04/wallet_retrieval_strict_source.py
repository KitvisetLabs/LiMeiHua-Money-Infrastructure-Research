"""Offline schema gate; no model or authority."""
from wallet_model_retrieval_fixture import retrieve
SCOPES=("past-local","current-hold")
LOCALES=("en","th")
def valid_terms(terms):
    return type(terms) is list and bool(terms) and all(type(t) is str and bool(t.strip()) and t==t.strip() for t in terms) and len(set(terms))==len(terms)
def admit_retrieval(docs,scope,locale,terms):
    hold=dict(category="hold",source_id=None,financial_authority=False,model_executed=False)
    if type(docs) is not list or not docs:return hold
    seen=set()
    for d in docs:
        if type(d) is not dict or set(d)!={"id","scope","locale","terms"}:return hold
        ident=d["id"]
        if type(ident) is not str or not ident.startswith("fixture-") or ident in seen:return hold
        if type(d["scope"]) is not str or d["scope"] not in SCOPES or type(d["locale"]) is not str or d["locale"] not in LOCALES or not valid_terms(d["terms"]):return hold
        seen.add(ident)
    if type(scope) is not str or type(locale) is not str or not valid_terms(terms):return hold
    return retrieve(docs,scope,locale,terms)
