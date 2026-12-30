"""Independent-declaration comparison only; no authenticated or persistent authority."""
from wallet_gte_selector_content import read_selector_content
from wallet_gte_versioned_anchor import context_for,project_versioned_anchor
from wallet_gte_localized_availability import FLAGS
def project_content_selector(pair,anchor,selector,context,independent_generation):
    out=dict(status="hold",**dict.fromkeys(FLAGS,False))
    expected=context_for(independent_generation)
    if expected is None or type(context) is not dict or set(context)!=set(expected) or any(type(context[k]) is not type(expected[k]) or context[k]!=expected[k] for k in expected):return out
    if read_selector_content(selector)!=independent_generation:
        out["status"]="local-evidence-unavailable";return out
    return project_versioned_anchor(pair,anchor,context,independent_generation)
