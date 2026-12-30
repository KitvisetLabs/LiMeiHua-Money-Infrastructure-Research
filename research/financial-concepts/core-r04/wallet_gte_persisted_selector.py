"""Separate offline selector fixture; not tamperproof or trusted time."""
import sqlite3
from contextlib import closing
from pathlib import Path
from wallet_gte_versioned_anchor import context_for
def create_selector(path,g):
    if context_for(g) is None:return False
    with closing(sqlite3.connect(path)) as db:
        with db:db.execute("CREATE TABLE selector(generation)");db.execute("INSERT INTO selector VALUES(?)",(g,))
    return True
def read_selector(path):
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:rows=db.execute("SELECT generation FROM selector").fetchall()
        if len(rows)==1 and context_for(rows[0][0]) is not None:return rows[0][0]
    except (sqlite3.Error,ValueError,TypeError,OSError):pass
    return None
def advance_selector(path,g):
    if context_for(g) is None:return False
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=rw",uri=True)) as db:
            db.execute("BEGIN IMMEDIATE");rows=db.execute("SELECT generation FROM selector").fetchall()
            if len(rows)!=1 or context_for(rows[0][0]) is None or g<=rows[0][0]:db.rollback();return False
            db.execute("UPDATE selector SET generation=?",(g,));db.commit()
        return True
    except (sqlite3.Error,ValueError,TypeError,OSError):return False
