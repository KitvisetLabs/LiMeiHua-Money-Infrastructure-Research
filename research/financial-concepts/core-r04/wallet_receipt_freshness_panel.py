"""Local synthetic freshness review shown through existing neutral privacy panel."""
from wallet_receipt_freshness import freshness_review
from wallet_receipt_versioned_panel import render_versioned_status
def freshness_panel(r,history,n,*,coverage,domain,version,checkpoint_scope,checkpoint_generation,observed_tick,locale=None):
    result=freshness_review(r,history,n,coverage=coverage,domain=domain,version=version,checkpoint_scope=checkpoint_scope,checkpoint_generation=checkpoint_generation,observed_tick=observed_tick)
    return render_versioned_status(result,locale)
