"""Synthetic snapshot reconciliation; one aggregate CI gate per candidate."""
import hashlib
import json
import sqlite3
import sys
from pathlib import Path
from contextlib import closing

def analyze(raw):
    data=json.loads(raw)
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript("""
        CREATE TABLE candidate(id TEXT PRIMARY KEY NOT NULL, revision TEXT NOT NULL);
        CREATE TABLE evidence(id TEXT PRIMARY KEY NOT NULL, candidate TEXT NOT NULL, revision TEXT NOT NULL, status TEXT NOT NULL);
        """)
        for rows,width in [(data["candidates"],2),(data["evidence"],4)]:
            if not isinstance(rows,list) or any(not isinstance(r,list) or len(r)!=width or any(not isinstance(v,str) or not v.strip() for v in r) for r in rows):
                raise ValueError("invalid rows")
        db.executemany("INSERT INTO candidate VALUES (?,?)",data["candidates"])
        db.executemany("INSERT INTO evidence VALUES (?,?,?,?)",data["evidence"])
        if db.execute("SELECT COUNT(*) FROM evidence e LEFT JOIN candidate c ON c.id=e.candidate WHERE c.id IS NULL").fetchone()[0]:
            raise ValueError("orphan evidence")
        rows=db.execute("""
        SELECT c.id,c.revision,COUNT(e.id),
          SUM(CASE WHEN e.revision=c.revision AND e.status='PASS' THEN 1 ELSE 0 END)
        FROM candidate c LEFT JOIN evidence e ON e.candidate=c.id
        GROUP BY c.id,c.revision ORDER BY c.id
        """).fetchall()
        records=[]
        for cid,rev,n,passed in rows:
            status="unknown" if n==0 else "eligible" if n==1 and passed==1 else "blocked"
            evidence=db.execute("SELECT id,revision,status FROM evidence WHERE candidate=? ORDER BY id",(cid,)).fetchall()
            records.append(dict(candidate=cid,revision=rev,status=status,evidence=[list(r) for r in evidence]))
    counts={s:sum(r["status"]==s for r in records) for s in ("eligible","blocked","unknown")}
    return dict(window=data["window"],source="synthetic snapshot",sha256=hashlib.sha256(raw).hexdigest(),denominator=len(records),counts=counts,records=records,telemetry=data["telemetry"],limitations=["One aggregate CI gate per candidate; not the four-check console policy","No causal inference or release authorization","Window is fixture metadata, not timestamp filtering"])

if __name__=="__main__":
    print(json.dumps(analyze(Path(sys.argv[1]).read_bytes()),indent=2))
