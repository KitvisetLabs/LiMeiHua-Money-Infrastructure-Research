"""Synthetic local metadata sample, not trusted timestamp or history."""
import os,stat
from pathlib import Path
from wallet_gte_receipt_policy_review_set import check_review_set
def snapshot(st):
    return (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)
def check_metadata(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,expected_metadata):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(paths) is not list or len(paths)!=2 or type(expected_metadata) is not list or len(expected_metadata)!=2:return hold
    if any(type(i) is not tuple or len(i)!=4 or any(type(n) is not int or n<0 for n in i) for i in expected_metadata) or expected_metadata[0][:2]==expected_metadata[1][:2]:return hold
    raws=[]
    try:
        for path,expected in zip(paths,expected_metadata):
            p=Path(path)
            if not p.is_file():return hold
            with p.open("rb") as f:
                before=os.fstat(f.fileno())
                if not stat.S_ISREG(before.st_mode) or snapshot(before)!=expected:return hold
                raw=f.read(513); after=os.fstat(f.fileno())
                if snapshot(after)!=expected or len(raw)>512 or len(raw)!=expected[2]:return hold
            raws.append(raw)
    except (OSError,ValueError,TypeError):return hold
    result=check_review_set(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,raws,pins,raw_reviews,expected_reviews_digest)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_metadata_sample_match=True)
