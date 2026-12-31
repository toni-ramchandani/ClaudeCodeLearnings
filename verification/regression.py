"""Run published fixtures; preserve intentional red starters."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / "examples"
PY = sys.executable

def run(args, cwd, expected=0, markers=()):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=90)
    output = result.stdout + result.stderr
    print(output, flush=True)
    if result.returncode != expected or any(m not in output for m in markers):
        raise RuntimeError(f"Unexpected result: {args}, exit {result.returncode}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mcp", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        one = work / "one"
        shutil.copytree(EX / "01-agentic-loop/starter", one)
        run([PY,"-B","-m","unittest","-v"],one,1,("ZeroDivisionError","errors=1"))
        f = one / "scoring.py"
        f.write_text("def accuracy(correct, attempted):\n    return 100 * correct / attempted if attempted else 0.0\n", encoding="utf-8")
        run([PY,"-B","-m","unittest","-v"],one)
        two = work / "two"
        shutil.copytree(EX / "02-specification-and-plan/starter",two)
        verify = EX / "02-specification-and-plan/verification/acceptance.mjs"
        run(["node","--test-reporter=tap",str(verify),str(two/"core.mjs")],two,1,("# fail 6",))
        f = two / "core.mjs"
        f.write_text(f.read_text().split("export function combo")[0]+"""export function combo(expected, actual) {
  const words = expected.split(' ');
  const tokens = actual.split(' ');
  let streak = 0;
  for (let i = 0; i < tokens.length; i++) {
    const complete = i < tokens.length - 1 || (i === words.length - 1 && tokens[i] === words[i]);
    if (!complete) {
      if (i >= words.length || (i === words.length - 1 && !words[i].startsWith(tokens[i]))) streak = 0;
      break;
    }
    streak = tokens[i] === words[i] ? streak + 1 : 0;
  }
  return streak;
}
""",encoding="utf-8")
        run(["node","--test-reporter=tap",str(verify),str(f)],two,0,("# pass 12",))
        run(["node","--test","--test-reporter=tap"],EX/"03-context-engineering/starter",0,("# pass 26",))
        four = work/"four"
        shutil.copytree(EX/"04-skills/starter",four)
        shutil.copytree(EX/"04-skills/extensions/.claude",four/".claude")
        helper = four/".claude/skills/review-weather/scripts/check.py"
        run([PY,"-B",str(helper)],four,0,('"status": "PASS"',))
        f = four/"weather_service.py"
        f.write_text(f.read_text().replace("city = raw.strip()", "city = raw"),encoding="utf-8")
        run([PY,"-B",str(helper)],four,1,('"status": "FAIL"',))
        run([PY,"-B",str(EX/"05-hooks/verification/test_hooks.py"),"-v"],ROOT)
        six = EX/"06-mcp"
        run([PY,"-B",str(six/"verification/verify.py"),str(six/"starter")]+(["--mcp"] if args.mcp else []),ROOT)
        run([PY,"-B",str(EX/"07-orchestration/verification/worktrees.py")],ROOT)
        run([PY,"-B",str(EX/"08-plugins/verification/check_package.py"),"-v"],ROOT)
        run(["node","--test","--test-reporter=tap",str(EX/"09-prd-to-product/verification/model.test.mjs")],ROOT)
        run(["node",str(EX/"10-testing/verification/check.mjs")],ROOT)
        run([PY,"-B",str(EX/"11-issue-to-pr/verification/rehearse.py")],ROOT)
        run([PY,"-B",str(EX/"12-operational-intelligence/verification/test_analysis.py"),"-v"],ROOT)
        run([PY,"-B",str(EX/"13-durable-orchestration/verification/test_supervisor.py"),"-v"],ROOT)
        run([PY, "-B", str(ROOT / "live/lab.py"), "replay"], ROOT)
        run([PY, "-B", str(ROOT / "live/test_lab.py"), "-v"], ROOT)
    print("Regression completed; MCP protocol "+("checked" if args.mcp else "not requested"))

if __name__ == "__main__":
    main()
