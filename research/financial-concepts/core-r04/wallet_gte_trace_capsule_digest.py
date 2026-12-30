"""Synthetic canonical trace capsule, no signature or time authority."""
import json
from wallet_retrieval_persisted_receipt import canonical
from wallet_gte_manifest_digest_scope import manifest_bytes,digest_bytes
from wallet_gte_ordinal_observation_interval import project_ordinal_trace
def capsule_bytes(trace,manifest_digest):
    return canonical(dict(version=1,scope="synthetic-ordinal-trace",manifest_digest=manifest_digest,trace=trace)).encode("utf-8")
def expected_trace(g):
    return [dict(role=role,start=2*i+1,end=2*i+2,value=g) for i,role in enumerate(("pair","anchor","selector","declaration"))]
def evaluate_capsule(capsule,declared_capsule_digest,independent_generation):
    raw_manifest=manifest_bytes(independent_generation)
    if raw_manifest is None:return project_ordinal_trace(None,None,None,independent_generation)
    md=digest_bytes(raw_manifest)
    expected=capsule_bytes(expected_trace(independent_generation),md)
    if type(capsule) is not bytes or type(declared_capsule_digest) is not str or capsule!=expected or declared_capsule_digest!=digest_bytes(expected) or digest_bytes(capsule)!=declared_capsule_digest:
        return project_ordinal_trace(None,None,None,independent_generation)
    return project_ordinal_trace(json.loads(capsule)["trace"],raw_manifest,md,independent_generation)
