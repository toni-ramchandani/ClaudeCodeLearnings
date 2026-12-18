import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"starter"))
from supervisor import Supervisor

def evidence(revision="r2"):
    return [dict(check=c,revision=revision,status="PASS") for c in ("unit","integration","smoke","uat")]

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/"state.db"
        self.s=Supervisor(self.path)
        self.s.create("job","r2",2,2)
        self.s.plan("job")
    def test_success(self):
        a=self.s.reserve("job")
        self.assertEqual(self.s.finish("job",a,evidence()),"verified")
        with self.assertRaises(ValueError): self.s.approve("job","r1")
        self.s.approve("job","r2")
        self.assertEqual(self.s.status("job")[2],"approved")
    def test_resume(self):
        a=self.s.reserve("job")
        s=Supervisor(self.path)
        with self.assertRaises(ValueError): s.reserve("job")
        s.abandon("job",a)
        b=s.reserve("job")
        self.assertEqual(b,2)
        with self.assertRaises(ValueError): s.finish("job",a,evidence())
        self.assertEqual(s.finish("job",b,evidence()),"verified")
        self.assertEqual(s.status("job")[3:5],(2,2))
    def test_budget(self):
        self.s.create("small","r2",3,1); self.s.plan("small")
        a=self.s.reserve("small")
        self.s.finish("small",a,[])
        self.assertIsNone(self.s.reserve("small"))
        self.assertEqual(self.s.status("small")[2:5],("exhausted",1,1))
    def test_attempt_limit(self):
        self.s.create("short","r2",1,3); self.s.plan("short")
        a=self.s.reserve("short"); self.s.finish("short",a,[])
        self.assertIsNone(self.s.reserve("short"))
    def test_invalid_evidence(self):
        for i,rows in enumerate([evidence("r1"),evidence()[:-1],evidence()[:3]+evidence()[:1], [None]*4, evidence()[:3]+[dict(check=[],revision="r2",status="PASS")],evidence()[:3]+[dict(check="uat",revision="r2",status="FAIL")]]):
            key=str(i);self.s.create(key,"r2",1,1);self.s.plan(key)
            self.assertEqual(self.s.finish(key,self.s.reserve(key),rows),"blocked")
            with self.assertRaises(ValueError): self.s.approve(key,"r2")
    def test_idempotent_create(self):
        self.s.create("job","r2",2,2)
        self.assertEqual(self.s.status("job")[2],"planned")
        with self.assertRaises(ValueError): self.s.create("job","r3",2,2)
    def test_no_approval_before_verification(self):
        with self.assertRaises(ValueError): self.s.approve("job","r2")
    def test_replayed_completion(self):
        a=self.s.reserve("job"); self.s.finish("job",a,evidence())
        with self.assertRaises(ValueError): self.s.finish("job",a,evidence())
    def test_competing_reservations(self):
        from concurrent.futures import ThreadPoolExecutor
        from threading import Barrier
        barrier=Barrier(2)
        def reserve():
            s=Supervisor(self.path)
            barrier.wait(timeout=10)
            try:
                return s.reserve("job")
            except ValueError:
                return "denied"
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures=[pool.submit(reserve) for _ in range(2)]
            self.assertCountEqual([f.result(timeout=20) for f in futures],[1,"denied"])
        self.assertEqual(self.s.status("job")[2:5],("running",1,1))

if __name__=="__main__": unittest.main()
