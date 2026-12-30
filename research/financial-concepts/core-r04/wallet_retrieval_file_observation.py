"""Synthetic metadata observation before/after local read, not race-safe continuity."""
from wallet_retrieval_path_scope import local_fixture_path
from wallet_retrieval_read_only import render_read_only
def observe_file(root,name):
    path=local_fixture_path(root,name)
    if path is None:return None
    try:
        s=path.stat()
        return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
    except OSError:return None
def render_observation(root,name,expected,case,scope,locale,terms):
    hold=dict(status="hold",observation="unavailable-read",financial_authority=False,model_executed=False,current_state_verified=False)
    if type(expected) is not tuple or len(expected)!=5 or any(type(x) is not int for x in expected):return hold
    if observe_file(root,name)!=expected:return hold
    path=local_fixture_path(root,name)
    if path is None:return hold
    result=render_read_only(path,case,scope,locale,terms)
    if observe_file(root,name)!=expected:return hold
    return result
