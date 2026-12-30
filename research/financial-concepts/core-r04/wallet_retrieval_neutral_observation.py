"""Neutral read evidence labels; no identity, authority or model."""
from wallet_retrieval_single_capture import capture,validate_capture
def render(result,observation):
    category=result["category"]
    status={"synthetic-source-only":"local-fixture-match","unavailable":"declared-unavailable","hold":"hold"}[category]
    return dict(status=status,observation=observation,financial_authority=False,model_executed=False,current_state_verified=False)
def render_past(row,case,scope,locale,terms):
    return render(validate_capture(row,case,scope,locale,terms),"historical-capture")
def render_observed(path,case,scope,locale,terms):
    row=capture(path)
    return render(validate_capture(row,case,scope,locale,terms),"local-read-at-observation" if row is not None else "unavailable-read")
