"""Deterministic local delivery rehearsal; no remote or model calls."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import sys
ROOT=Path(__file__).resolve().parents[3]
EX=ROOT/"examples"
def run(cwd,*args,expected=0,marker=None):
    r=subprocess.run(args,cwd=cwd,text=True,capture_output=True,timeout=60)
    if r.returncode!=expected or (marker and marker not in r.stdout+r.stderr):
        raise RuntimeError(f"{args}: {r.returncode}\n{r.stdout}\n{r.stderr}")
    return r.stdout.strip()
def main():
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        app=root/"candidate"
        oracle=root/"oracle"
        shutil.copytree(EX/"09-prd-to-product/starter",app)
        shutil.copytree(EX/"09-prd-to-product/verification",oracle/"verification")
        shutil.copyfile(EX/"10-testing/starter/model.mjs",app/"model.mjs")
        def verify(expected,marker):
            shutil.copytree(app,oracle/"starter",dirs_exist_ok=True,ignore=shutil.ignore_patterns(".git"))
            return run(oracle,"node","--test","--test-reporter=tap","verification/model.test.mjs",expected=expected,marker=marker)
        def git(*args): return run(app,"git",*args)
        git("init","-b","main")
        git("config","user.name","Lab")
        git("config","user.email","lab@example.invalid")
        git("add",".")
        git("commit","-m","Q-11 baseline")
        base=git("rev-parse","HEAD")
        git("switch","-c","fix/q11")
        verify(1,"not ok 2 - stale")
        shutil.copyfile(EX/"09-prd-to-product/starter/model.mjs",app/"model.mjs")
        git("diff","--check")
        if git("diff","--name-only")!="model.mjs": raise RuntimeError("scope")
        verify(0,"# pass 11")
        git("add","model.mjs")
        git("commit","-m","Q-11 restore revision identity")
        sha=git("rev-parse","HEAD")
        print(verify(0,"# pass 11"))
        if git("status","--porcelain") or git("diff","--name-only",base,sha)!="model.mjs": raise RuntimeError("scope or dirty tree")
        print(f"base={base} candidate={sha} local tests=PASS remote CI=NOT RUN human approval=PENDING")
        git("revert","--no-edit",sha)
        verify(1,"not ok 2 - stale")
        print("Revert restores known red baseline; not a production-safe rollback target.")
if __name__=="__main__": main()
