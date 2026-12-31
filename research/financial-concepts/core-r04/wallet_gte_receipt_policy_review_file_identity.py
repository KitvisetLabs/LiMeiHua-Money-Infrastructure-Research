"""Local synthetic file identity and content scope, not trusted provenance."""
import os,stat
from pathlib import Path
from wallet_gte_receipt_policy_review_set import check_review_set
def identity(st):return (st.st_dev,st.st_ino)
def check_identities(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,expected_ids):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(paths) is not list or len(paths)!=2 or type(expected_ids) is not list or len(expected_ids)!=2:return hold
    if any(type(i) is not tuple or len(i)!=2 or any(type(n) is not int or n<0 for n in i) for i in expected_ids) or expected_ids[0]==expected_ids[1]:return hold
    raws=[]
    try:
        for path,expected in zip(paths,expected_ids):
            p=Path(path)
            if not p.is_file():return hold
            with p.open("rb") as f:
                before=os.fstat(f.fileno())
                if not stat.S_ISREG(before.st_mode) or identity(before)!=expected:return hold
                raw=f.read(513);after=os.fstat(f.fileno())
                if identity(after)!=expected or len(raw)>512:return hold
            raws.append(raw)
    except (OSError,ValueError,TypeError):return hold
    result=check_review_set(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,raws,pins,raw_reviews,expected_reviews_digest)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_local_file_identity_match=True)
