"""Read only designated regular synthetic fixture files; no provenance or history."""
from pathlib import Path
from wallet_gte_receipt_policy_review_set import check_review_set
def check_artifacts(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if type(paths) is not list or len(paths)!=2:return hold
    raws=[]
    try:
        for path in paths:
            p=Path(path)
            if not p.is_file():return hold
            with p.open("rb") as f: raw=f.read(513)
            if len(raw)>512:return hold
            raws.append(raw)
    except (OSError,ValueError,TypeError):return hold
    result=check_review_set(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,raws,pins,raw_reviews,expected_reviews_digest)
    if not result["declared_observed_set_match"]:return hold
    return dict(result,synthetic_review_artifacts_match=True)
