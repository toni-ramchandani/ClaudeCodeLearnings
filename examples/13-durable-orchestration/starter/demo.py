from pathlib import Path
from tempfile import TemporaryDirectory
from supervisor import Supervisor

with TemporaryDirectory() as tmp:
    path=Path(tmp)/"state.db"
    s=Supervisor(path)
    s.create("demo","r2",2,2); s.plan("demo")
    a=s.reserve("demo")
    print("Reserved",a,s.status("demo"))
    s=Supervisor(path)
    print("Restart sees unresolved reservation",s.status("demo"))
    # Synthetic reconciliation: no external work was dispatched.
    s.abandon("demo",a)
    b=s.reserve("demo")
    rows=[dict(check=c,revision="r2",status="PASS") for c in ("unit","integration","smoke","uat")]
    print("Synthetic verification",s.finish("demo",b,rows))
    s.approve("demo","r2")
    print("Simulated approval",s.status("demo"))
