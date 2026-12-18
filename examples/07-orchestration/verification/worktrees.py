"""Presenter-owned deterministic integration rehearsal, not an agent simulation."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

EX = Path(__file__).resolve().parents[2]
def git(cwd, *args):
    return subprocess.check_output(["git", "-C", str(cwd), *args], text=True, stderr=subprocess.STDOUT, timeout=30).strip()

def test(cwd, expected):
    result = subprocess.run([sys.executable,"-B","-m","unittest","-v"],cwd=cwd,capture_output=True,text=True,timeout=30)
    print(result.stdout + result.stderr)
    if result.returncode != expected or (expected and "FAIL: test_unknown_revision" not in result.stderr):
        raise RuntimeError("Unexpected test outcome")

def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        main, a, b = (root / name for name in ("main","code","docs"))
        shutil.copytree(EX/"07-orchestration/starter",main)
        shutil.copy2(EX/"06-mcp/starter/authority.py",main)
        git(main,"init","-b","main")
        git(main,"config","user.name","Lab")
        git(main,"config","user.email","lab@example.invalid")
        git(main,"add",".")
        git(main,"commit","-m","baseline")
        baseline = git(main,"rev-parse","HEAD")
        test(main,1)
        git(main,"worktree","add","-b","lab-code",str(a),baseline)
        git(main,"worktree","add","-b","lab-docs",str(b),baseline)
        original = (main/"promotion.py").read_bytes()
        f = a/"promotion.py"
        f.write_text(f.read_text().replace("return True  # intentional fail-open defect","return False"),encoding="utf-8")
        assert (b/"promotion.py").read_bytes() == original == (main/"promotion.py").read_bytes()
        test(a,0)
        git(a,"add","promotion.py")
        git(a,"commit","-m","fix unknown revision")
        f = b/"CONTRACT.md"
        f.write_text(f.read_text()+"\nUnknown evidence is not a passing gate.\n",encoding="utf-8")
        git(b,"add","CONTRACT.md")
        git(b,"commit","-m","clarify contract")
        assert git(main,"diff","--name-only",baseline,"lab-code") == "promotion.py"
        assert git(main,"diff","--name-only",baseline,"lab-docs") == "CONTRACT.md"
        git(main,"merge","--ff-only","lab-code")
        git(main,"merge","--no-edit","lab-docs")
        test(main,0)
        f = main/"promotion.py"
        fixed = f.read_bytes()
        f.write_text(f.read_text().replace('return result["gate"] == "PASS"',"return False"),encoding="utf-8")
        result = subprocess.run([sys.executable,"-B","-m","unittest","-v"],cwd=main,capture_output=True,text=True,timeout=30)
        assert result.returncode == 1 and "FAIL: test_known_pass_gate" in result.stderr
        f.write_bytes(fixed)
        assert not git(main,"status","--porcelain")
        git(main,"worktree","remove",str(a))
        git(main,"worktree","remove",str(b))
        print("Worktree integration and always-deny negative control PASS")

if __name__ == "__main__":
    main()
