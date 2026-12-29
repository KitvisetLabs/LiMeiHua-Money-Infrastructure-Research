"""Independent fixed checkpoint manifest; synthetic only, not trusted time."""
from wallet_receipt_freshness_panel import freshness_panel
from wallet_receipt_versioned_panel import render_versioned_status
# Independently declared immutable test oracle; never constructed from submission.
_EXPECTED=("lmh-checkpoint-fixture",1,"fixture-review-a",3,10,20,
"f1714f275e8ded25e2f57320538b1e69007c56b50b2cc1d500be4e002a4373ef",
"0817d404501cd1572d59275e7cec79fd87654520d4d9147b75f6a18e7674588b")
def manifest_panel(r,history,n,*,coverage,manifest,observed_tick,locale=None):
    if type(manifest) is not tuple or len(manifest)!=len(_EXPECTED) or any(type(a) is not type(b) or a!=b for a,b in zip(manifest,_EXPECTED)):
        return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    return freshness_panel(r,history,n,coverage=coverage,domain="lmh-wallet-fixture",version=1,checkpoint_scope=manifest[2],checkpoint_generation=manifest[3],observed_tick=observed_tick,locale=locale)
