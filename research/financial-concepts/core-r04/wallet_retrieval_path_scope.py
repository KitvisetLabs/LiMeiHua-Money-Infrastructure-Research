"""Synthetic fixture directory restriction; not race-safe filesystem authorization."""
from pathlib import Path
from wallet_retrieval_read_only import render_read_only
from wallet_retrieval_localized import localized
def local_fixture_path(root,name):
    if type(name) is not str or name!="receipt.sqlite":return None
    try:
        base=Path(root).resolve(strict=True)
        candidate=base/name
        if not base.is_dir() or candidate.is_symlink() or not candidate.is_file() or candidate.resolve(strict=True).parent!=base:return None
        return candidate
    except (OSError,ValueError,TypeError,RuntimeError):return None
def render_scoped(root,name,case,scope,locale,terms,display_locale):
    path=local_fixture_path(root,name)
    if path is None:
        marker=dict(status="hold",observation="unavailable-read",financial_authority=False,model_executed=False,current_state_verified=False)
    else:marker=render_read_only(path,case,scope,locale,terms)
    return localized(marker,display_locale)
