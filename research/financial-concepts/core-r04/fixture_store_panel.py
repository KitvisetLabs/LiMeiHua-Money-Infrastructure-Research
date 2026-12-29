"""Offline fixture store audit and neutral status adapter, no real finance."""
from fixture_store_audit import audit_fixture_store
from fixture_store_status import render_store_status
def audit_store_status(db,*,locale=None,max_rows=1000):
    return render_store_status(audit_fixture_store(db,max_rows=max_rows),locale)
