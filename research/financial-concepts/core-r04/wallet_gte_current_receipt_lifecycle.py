"""Independent synthetic expected context binds a current receipt, not history."""
from wallet_gte_current_receipt import render_receipt
from wallet_gte_localized_neutral_stage import render
def render_context(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest,expected_context):
    hold=dict(render(None,locale),continuity_verified=False)
    if type(expected_context) is not dict or set(expected_context)!={"generation","locale","receipt_digest"}:return hold
    if type(expected_context["generation"]) is not int or expected_context["generation"]!=expected_generation or type(expected_context["locale"]) is not str or expected_context["locale"]!=locale or type(expected_context["receipt_digest"]) is not str or expected_context["receipt_digest"]!=expected_receipt_digest:return hold
    return render_receipt(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale,expected_receipt_digest)
