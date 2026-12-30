"""Independent fixture file identity and local neutral status; not provenance."""
from pathlib import Path
from hashlib import sha256
from wallet_gte_endpoint_phase_receipt import inspect_receipt
def inspect_expected_artifact(path,artifact,expected_artifact_digest,raw,phase):
    if type(expected_artifact_digest) is not str:return "hold"
    try:
        normal=Path(artifact).read_bytes()
    except (ValueError,TypeError,OSError):return "hold"
    if sha256(normal).hexdigest()!=expected_artifact_digest or len(normal)!=64:return "hold"
    try:expected=normal.decode("ascii")
    except UnicodeError:return "hold"
    return inspect_receipt(path,raw,expected,phase)
