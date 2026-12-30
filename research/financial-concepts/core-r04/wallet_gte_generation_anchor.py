"""Separate local synthetic expectation store; not tamperproof provenance."""
import sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_generation import capture_generation,validate_generation
def create_anchor(path,value):
    if type(value) is not int or value<1:return False
    with closing(sqlite3.connect(path)) as db:
        with db:db.execute("CREATE TABLE anchor(value INTEGER NOT NULL)");db.execute("INSERT INTO anchor VALUES(?)",(value,))
    return True
def advance_anchor(path,value):
    if type(value) is not int or value<1:return False
    with closing(sqlite3.connect(path)) as db:
        db.execute("BEGIN IMMEDIATE")
        rows=db.execute("SELECT value FROM anchor").fetchall()
        if len(rows)!=1 or type(rows[0][0]) is not int or value<=rows[0][0]:db.rollback();return False
        db.execute("UPDATE anchor SET value=?",(value,));db.commit()
    return True
def read_anchor(path):
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:rows=db.execute("SELECT value FROM anchor").fetchall()
        if len(rows)==1 and type(rows[0][0]) is int and rows[0][0]>=1:return rows[0][0]
    except (sqlite3.Error,ValueError,TypeError,OSError):pass
    return None
def validate_against_anchor(pair,anchor,expected_envelope):
    return validate_generation(capture_generation(pair),read_anchor(anchor),expected_envelope)
