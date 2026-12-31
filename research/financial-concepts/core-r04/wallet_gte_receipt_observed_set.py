"""Synthetic declared observation set, not an authenticated event log."""
import json
from hashlib import sha256
from wallet_gte_public_serialization import encode,unique
from wallet_gte_receipt_manifest_observation import observation_pin
REQUESTS=("fixture-a","fixture-b","fixture-a")
def record(manifest_digest,request,ordinal,report):
    if type(report) is not dict or report.get("synthetic_observation_scope_match") is not True or report.get("continuity_verified") is not False:return None
    return {"ordinal":ordinal,"request":request,"observation_pin":observation_pin(manifest_digest,request,ordinal),"report_digest":sha256(encode(report)).hexdigest()}
def hexpin(x):
    return type(x) is str and len(x)==64 and all(c in "0123456789abcdef" for c in x)
def check_set(observed,raw_expected,expected_digest,manifest_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(observed) is not list or len(observed)!=3 or type(raw_expected) is not bytes or len(raw_expected)>2048 or not hexpin(expected_digest) or not hexpin(manifest_digest) or sha256(raw_expected).hexdigest()!=expected_digest:return hold
    try:
        fixed=json.loads(raw_expected.decode("ascii"),object_pairs_hook=unique)
        if type(fixed) is not list or len(fixed)!=3 or encode(fixed)!=raw_expected:return hold
        for rows in (fixed,observed):
            for i,(row,request) in enumerate(zip(rows,REQUESTS),1):
                if type(row) is not dict or set(row)!={"ordinal","request","observation_pin","report_digest"} or type(row["ordinal"]) is not int or row["ordinal"]!=i or type(row["request"]) is not str or row["request"]!=request or not hexpin(row["report_digest"]) or row["observation_pin"]!=observation_pin(manifest_digest,request,i):return hold
        if encode(observed)!=raw_expected:return hold
    except (ValueError,TypeError,UnicodeError,RecursionError):return hold
    return {"declared_observed_set_match":True,"continuity_verified":False}
