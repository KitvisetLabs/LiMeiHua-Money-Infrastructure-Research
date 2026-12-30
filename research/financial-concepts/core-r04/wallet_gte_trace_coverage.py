"""Synthetic sample declaration, never complete chronology or authority."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_localized_neutral_stage import render
SCOPE="designated-samples-only"
def render_coverage(rows,coverage,expected_count,expected_digest,locale):
    if type(coverage) is not str or coverage!=SCOPE or type(expected_count) is not int or not 1<=expected_count<=16 or type(rows) is not list or len(rows)!=expected_count or type(expected_digest) is not str:
        return render(None,locale)
    for i,row in enumerate(rows,1):
        if type(row) is not list or len(row)!=2 or type(row[0]) is not int or row[0]!=i or type(row[1]) is not str or len(row[1])!=64 or any(c not in "0123456789abcdef" for c in row[1]):
            return render(None,locale)
    if sha256(encode({"coverage":coverage,"rows":rows})).hexdigest()!=expected_digest:
        return render(None,locale)
    return render({"observation":"sequential-local-match","simultaneous_state":None,"authority":False},locale)
