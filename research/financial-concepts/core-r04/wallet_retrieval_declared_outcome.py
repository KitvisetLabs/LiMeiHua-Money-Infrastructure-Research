"""Separately declared synthetic request/outcome, not external authority."""
from wallet_retrieval_frozen_manifest import evaluate_frozen
CASES={
    "q1":("past-local","en",["wallet","receipt","verified"],"synthetic-source-only","fixture-past-en"),
    "q2":("past-local","th",["wallet","receipt"],"synthetic-source-only","fixture-past-th"),
    "q3":("current-hold","en",["wallet","receipt"],"synthetic-source-only","fixture-current-en"),
    "q4":("unknown","en",["wallet"],"unavailable",None)
}
def expected_case(case_id,scope,locale,terms):
    if type(case_id) is not str or case_id not in CASES:return None
    case=CASES[case_id]
    if (scope,locale,terms)!=case[:3]:return None
    return dict(category=case[3],source_id=case[4],financial_authority=False,model_executed=False)
def result_admitted(case_id,scope,locale,terms,observed):
    expected=expected_case(case_id,scope,locale,terms)
    return expected is not None and type(observed) is dict and set(observed)==set(expected) and observed==expected and observed["financial_authority"] is False and observed["model_executed"] is False
def run_declared(raw,case_id,scope,locale,terms):
    hold=dict(category="hold",source_id=None,financial_authority=False,model_executed=False)
    if expected_case(case_id,scope,locale,terms) is None:return hold
    observed=evaluate_frozen(raw,scope,locale,terms)
    return observed if result_admitted(case_id,scope,locale,terms,observed) else hold
