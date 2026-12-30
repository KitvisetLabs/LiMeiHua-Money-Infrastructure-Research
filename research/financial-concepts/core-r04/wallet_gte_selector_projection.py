"""Offline selector-store projection; public result no raw selector or path."""
from wallet_gte_persisted_selector import read_selector
from wallet_gte_versioned_anchor import context_for,project_versioned_anchor
from wallet_gte_localized_availability import FLAGS
def project_persisted_selector(pair,anchor,selector,context):
    out=dict(status="hold",**dict.fromkeys(FLAGS,False))
    if type(context) is not dict or "generation" not in context:return out
    expected=context_for(context["generation"])
    if expected is None or set(context)!=set(expected) or any(type(context[k]) is not type(expected[k]) or context[k]!=expected[k] for k in expected):return out
    g=read_selector(selector)
    if g is None:out["status"]="local-evidence-unavailable";return out
    return project_versioned_anchor(pair,anchor,context,g)
