"""Public projection for sequential local fixture observations."""
from wallet_gte_receipt_expected_artifact import inspect_expected_artifact
def public_observation(path,artifact,pin,raw,phase):
    status=inspect_expected_artifact(path,artifact,pin,raw,phase)
    return {"observation":"sequential-local-match" if status=="single-local-row-match" else "hold","simultaneous_state":None,"authority":False}
