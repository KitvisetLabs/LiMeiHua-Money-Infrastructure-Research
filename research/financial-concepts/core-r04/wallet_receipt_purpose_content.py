"""Offline exact content boundary, not authentic consent or permission."""
from wallet_receipt_purpose_panel import purpose_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
def content_purpose_panel(r,history,n,*,purpose_scope=None,purpose_bytes=None,locale=None,**kwargs):
    if type(purpose_bytes) is not bytes or purpose_bytes!=_EXPECTED:
        result=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        result["simultaneous_state_verified"]=False
        return result
    return purpose_panel(r,history,n,purpose_scope=purpose_scope,locale=locale,**kwargs)
