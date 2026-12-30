"""Capture local pair content validation alongside ordinal generation readings."""
from wallet_gte_versioned_anchor import context_for,read_versioned_anchor
from wallet_gte_local_pair_capture import validate_pair
from wallet_gte_local_generation import capture_generation
from wallet_gte_selector_content import read_selector_content
from wallet_gte_durable_declaration import read_declaration
from wallet_gte_ordinal_observation_interval import ordinal_trace
def capture_verified_trace(pair,anchor,selector,declaration,g):
    c=context_for(g)
    if c is None:return None
    def read_pair():
        r=capture_generation(pair)
        if type(r) is tuple and len(r)==4 and type(r[3]) is int and r[3]>0 and validate_pair(r[:3],c["recipient_context_digest"])["category"]=="local-pair-capture-match":return r[3]
        return None
    return ordinal_trace(dict(pair=read_pair,anchor=lambda:g if read_versioned_anchor(anchor,g) else None,selector=lambda:read_selector_content(selector),declaration=lambda:read_declaration(declaration)))
