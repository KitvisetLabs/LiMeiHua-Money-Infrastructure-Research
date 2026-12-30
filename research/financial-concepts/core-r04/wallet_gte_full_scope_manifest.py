"""Synthetic exact full scope declaration and sequential observations; no trusted simultaneity."""
from wallet_gte_versioned_anchor import context_for,read_versioned_anchor
from wallet_gte_local_pair_capture import validate_pair
from wallet_gte_local_generation import capture_generation
from wallet_gte_selector_content import read_selector_content
from wallet_gte_durable_declaration import read_declaration
from wallet_gte_localized_availability import FLAGS
ROLES=("pair","anchor","selector","declaration")
def expected_manifest(g):
    c=context_for(g)
    if c is None:return None
    return dict(version=1,scope="synthetic-complete-local-review",generation=g,recipient_context_digest=c["recipient_context_digest"],roles=list(ROLES))
def exact_manifest(m,g):
    e=expected_manifest(g)
    return e is not None and type(m) is dict and set(m)==set(e) and all(type(m[k]) is type(e[k]) and m[k]==e[k] for k in e)
def capture_observations(pair,anchor,selector,declaration,g):
    c=context_for(g)
    if c is None:return None
    row=capture_generation(pair)
    observed_pair=None
    if type(row) is tuple and len(row)==4 and type(row[3]) is int and row[3]>0 and validate_pair(row[:3],c["recipient_context_digest"])["category"]=="local-pair-capture-match":observed_pair=row[3]
    return dict(pair=observed_pair,anchor=g if read_versioned_anchor(anchor,g) else None,selector=read_selector_content(selector),declaration=read_declaration(declaration))
def project_scope(observations,manifest,independent_generation):
    out=dict(status="hold",**dict.fromkeys(FLAGS,False))
    if not exact_manifest(manifest,independent_generation):return out
    if type(observations) is not dict or set(observations)!=set(ROLES) or any(type(observations[k]) is not int or observations[k]<1 for k in ROLES):out["status"]="local-evidence-unavailable";return out
    out["status"]="local-observations-match" if all(observations[k]==independent_generation for k in ROLES) else "local-generation-hold"
    return out
