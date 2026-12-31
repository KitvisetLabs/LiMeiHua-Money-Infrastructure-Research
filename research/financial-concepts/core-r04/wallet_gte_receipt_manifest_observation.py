"""Synthetic current report with declared observation scope, not continuity evidence."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_request_manifest import render_manifest,REQUESTS
from wallet_gte_localized_neutral_stage import render
def observation_pin(manifest_digest,request,ordinal):
    return sha256(encode({"scope":"synthetic-current-observation","manifest_digest":manifest_digest,"request":request,"ordinal":ordinal})).hexdigest()
def observe(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest,raw_context,request,expected_request,raw_manifest,manifest_digest,ordinal,expected_observation_pin):
    hold=dict(render(None,locale),continuity_verified=False)
    if type(ordinal) is not int or not 1<=ordinal<=3 or type(manifest_digest) is not str or len(manifest_digest)!=64 or type(request) is not str or request not in REQUESTS or type(expected_observation_pin) is not str:return hold
    if observation_pin(manifest_digest,request,ordinal)!=expected_observation_pin:return hold
    result=render_manifest(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest,raw_context,request,expected_request,raw_manifest,manifest_digest)
    if result["status"]!="sequential-local-observations-match":return hold
    return dict(result,synthetic_observation_scope_match=True)
