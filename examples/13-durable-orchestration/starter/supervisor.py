"""Local single-run supervisor. Trusted presenter calls only; no model or release effects."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path

REQUIRED = frozenset(("unit", "integration", "smoke", "uat"))

class Supervisor:
    def __init__(self, path: Path):
        self.path = path
        with self.tx() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS run(
                id TEXT PRIMARY KEY, revision TEXT NOT NULL, state TEXT NOT NULL,
                attempts INTEGER NOT NULL, spent INTEGER NOT NULL,
                max_attempts INTEGER NOT NULL, budget INTEGER NOT NULL)""")
    @contextmanager
    def tx(self):
        db = sqlite3.connect(self.path, isolation_level=None)
        try:
            db.execute("BEGIN IMMEDIATE")
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()
    def create(self, key, revision, max_attempts, budget):
        if any(not isinstance(s,str) or not s.strip() for s in (key,revision)):
            raise ValueError("identity")
        if any(type(n) is not int or n<=0 for n in (max_attempts,budget)):
            raise ValueError("limits")
        with self.tx() as db:
            db.execute("INSERT OR IGNORE INTO run VALUES (?,?, 'draft',0,0,?,?)",
                       (key,revision,max_attempts,budget))
            row=self.row(db,key)
            if (row[1],row[5],row[6])!=(revision,max_attempts,budget):
                raise ValueError("conflicting run identity")
    def row(self,db,key):
        row=db.execute("SELECT * FROM run WHERE id=?",(key,)).fetchone()
        if row is None: raise ValueError("unknown run")
        return row
    def status(self,key):
        with self.tx() as db: return self.row(db,key)
    def plan(self,key):
        with self.tx() as db:
            if self.row(db,key)[2]!="draft": raise ValueError("state")
            db.execute("UPDATE run SET state='planned' WHERE id=?",(key,))
    def reserve(self,key):
        # Commit reservation BEFORE any external work. No automatic replay.
        with self.tx() as db:
            _,_,state,attempts,spent,limit,budget=self.row(db,key)
            if state not in ("planned","blocked"): raise ValueError("state")
            if attempts>=limit or spent+1>budget:
                db.execute("UPDATE run SET state='exhausted' WHERE id=?",(key,))
                return None
            db.execute("UPDATE run SET state='running',attempts=attempts+1,spent=spent+1 WHERE id=?",(key,))
            return attempts+1
    def finish(self,key,attempt,evidence):
        with self.tx() as db:
            _,revision,state,current,*_=self.row(db,key)
            if state!="running" or type(attempt) is not int or attempt!=current:
                raise ValueError("stale completion")
            valid=isinstance(evidence,list) and len(evidence)==4
            seen=set()
            if valid:
                for item in evidence:
                    if not isinstance(item,dict):
                        valid=False; break
                    check=item.get("check")
                    if not isinstance(check,str) or check not in REQUIRED or check in seen or item.get("revision")!=revision or item.get("status")!="PASS":
                        valid=False; break
                    seen.add(check)
            result="verified" if valid and seen==REQUIRED else "blocked"
            db.execute("UPDATE run SET state=? WHERE id=?",(result,key))
            return result
    def abandon(self,key,attempt):
        # Presenter reconciles uncertain effects before abandoning. No refund.
        with self.tx() as db:
            row=self.row(db,key)
            if row[2]!="running" or type(attempt) is not int or row[3]!=attempt:
                raise ValueError("state or attempt")
            db.execute("UPDATE run SET state='blocked' WHERE id=?",(key,))
    def approve(self,key,revision):
        with self.tx() as db:
            row=self.row(db,key)
            if row[2]!="verified" or row[1]!=revision: raise ValueError("not verified for revision")
            db.execute("UPDATE run SET state='approved' WHERE id=?",(key,))
