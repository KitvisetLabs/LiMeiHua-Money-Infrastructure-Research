"""Exact independent manifest bytes gate; does not authenticate origin."""
import hashlib,json
from wallet_gte_full_scope_manifest import expected_manifest
from wallet_gte_sequential_neutral_status import project_sequential_scope
from wallet_retrieval_persisted_receipt import canonical
def manifest_bytes(g):
    m=expected_manifest(g)
    return canonical(m).encode("utf-8") if m is not None else None
def digest_bytes(raw):return hashlib.sha256(raw).hexdigest()
def project_digest_scope(observations,raw,declared_digest,independent_generation):
    expected=manifest_bytes(independent_generation)
    if expected is None or type(raw) is not bytes or type(declared_digest) is not str or raw!=expected or declared_digest!=digest_bytes(expected) or digest_bytes(raw)!=declared_digest:
        return project_sequential_scope(None,None,independent_generation)
    return project_sequential_scope(observations,json.loads(raw),independent_generation)
