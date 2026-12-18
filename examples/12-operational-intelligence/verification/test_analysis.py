import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"starter"))
from analyze import analyze
RAW=(Path(__file__).resolve().parents[1]/"starter/snapshot.json").read_bytes()
class AnalysisTests(unittest.TestCase):
    def test_incident(self):
        r=analyze(RAW)
        self.assertEqual(r["denominator"],5)
        self.assertEqual(r["counts"],{"eligible":1,"blocked":3,"unknown":1})
        self.assertEqual([(x["candidate"],x["status"]) for x in r["records"]],[("R1","eligible"),("R2","blocked"),("R3","blocked"),("R4","unknown"),("R5","blocked")])
        self.assertEqual(r["records"][1]["evidence"],[["E2","old","PASS"]])
    def test_clean(self):
        d=json.loads(RAW)
        d["evidence"]=[[f"C{i}",cid,rev,"PASS"] for i,(cid,rev) in enumerate(d["candidates"])]
        d["telemetry"]=[]
        self.assertEqual(analyze(json.dumps(d).encode())["counts"],{"eligible":5,"blocked":0,"unknown":0})
    def test_empty(self):
        d=json.loads(RAW);d["candidates"]=[];d["evidence"]=[]
        self.assertEqual(analyze(json.dumps(d).encode())["denominator"],0)
    def test_orphan(self):
        d=json.loads(RAW);d["evidence"].append(["E6","absent","x","PASS"])
        with self.assertRaises(ValueError): analyze(json.dumps(d).encode())
    def test_missing(self):
        d=json.loads(RAW);d["evidence"]=[]
        self.assertEqual(analyze(json.dumps(d).encode())["counts"]["unknown"],5)
    def test_duplicate_id(self):
        import sqlite3
        d=json.loads(RAW);d["evidence"].append(d["evidence"][0])
        with self.assertRaises(sqlite3.IntegrityError): analyze(json.dumps(d).encode())
if __name__=="__main__": unittest.main()
