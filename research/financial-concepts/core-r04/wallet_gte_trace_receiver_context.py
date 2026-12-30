"""Synthetic fixed receiver purpose/version, never authority."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE,render_coverage
from wallet_gte_localized_neutral_stage import render
PURPOSE="synthetic-sample-review"
VERSION=1
def scoped_digest(purpose,version,count,digest):
    return sha256(encode({"purpose":purpose,"version":version,"coverage":SCOPE,"count":count,"sample_digest":digest})).hexdigest()
def render_scoped(rows,coverage,count,digest,purpose,version,expected_scope,locale):
    if type(purpose) is not str or purpose!=PURPOSE or type(version) is not int or version!=VERSION or type(count) is not int or not 1<=count<=16 or type(digest) is not str or len(digest)!=64 or type(expected_scope) is not str:
        return render(None,locale)
    if scoped_digest(purpose,version,count,digest)!=expected_scope:
        return render(None,locale)
    return render_coverage(rows,coverage,count,digest,locale)
