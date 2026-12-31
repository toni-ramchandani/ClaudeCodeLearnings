"""Q-11 presenter commands. Run reviewed candidate code only in a disposable environment."""

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
EXAMPLES = HERE.parent / "examples"
PRODUCT = EXAMPLES / "09-prd-to-product"
TESTING = EXAMPLES / "10-testing"
ISSUE = EXAMPLES / "11-issue-to-pr"
DEFAULT_LAB = HERE.parent.parent / "q11"


def git(folder, *args):
    return subprocess.check_output(
        ["git", "-C", str(folder), *args], text=True, timeout=30
    ).strip()


def prepare(lab):
    # copytree refuses to reuse a workspace, including an empty directory.
    shutil.copytree(HERE / "workspace", lab)
    for path in (PRODUCT / "starter/fixtures.mjs", TESTING / "starter/model.mjs",
                 ISSUE / "issue.md", ISSUE / "spec.md", PRODUCT / "starter/PRD.md"):
        shutil.copyfile(path, lab / path.name)
    git(lab, "init", "-b", "main")
    git(lab, "add", "--force", ".")
    git(lab, "-c", "user.name=Lab", "-c", "user.email=lab@example.invalid",
        "commit", "-m", "Q-11 baseline")
    git(lab, "switch", "-c", "fix/q11")
    print(f"Lab: {lab}\nBase: {git(lab, 'rev-parse', 'main')}")


def suite(root, filename):
    result = subprocess.run(
        ["node", "--test", "--test-reporter=tap", "verification/" + filename],
        cwd=root, text=True, capture_output=True, timeout=30,
    )
    passed = re.search(r"^# pass (\d+)$", result.stdout, re.M)
    failed = re.findall(r"^not ok \d+ - (.+)$", result.stdout, re.M)
    if not passed or result.returncode != int(bool(failed)):
        raise RuntimeError(result.stdout + result.stderr)
    print(f"{filename}: {passed[1]} passed, {len(failed)} failed", flush=True)
    if failed:
        print("  Failed: " + ", ".join(failed), flush=True)
    return int(passed[1]), set(failed)


def evaluate(model):
    # Copy only the proposed policy. Test inputs and expected values come from the presenter.
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "starter").mkdir()
        (root / "starter/model.mjs").write_bytes(model)
        shutil.copyfile(PRODUCT / "starter/fixtures.mjs", root / "starter/fixtures.mjs")
        shutil.copytree(PRODUCT / "verification", root / "verification")
        shutil.copyfile(HERE / "challenge.test.mjs", root / "verification/challenge.test.mjs")
        return suite(root, "model.test.mjs"), suite(root, "challenge.test.mjs")


GREEN = ((11, set()), (6, set()))


def replay():
    broken = (TESTING / "starter/model.mjs").read_bytes()
    # A plausible but deliberately incomplete repair used as a negative control.
    limited = broken.replace(b'false?"Stale"', b'row.check==="uat" && row.revision!==revision?"Stale"')
    fixed = (PRODUCT / "starter/model.mjs").read_bytes()
    missed = {"stale unit", "stale integration", "stale smoke"}
    for name, model, expected in [
        ("Starter", broken, ((9, {"stale", "stale identity"}), (2, missed | {"stale uat"}))),
        ("UAT-only repair", limited, ((11, set()), (3, missed))),
        ("All checks", fixed, GREEN),
    ]:
        print("\n" + name, flush=True)
        if evaluate(model) != expected:
            raise RuntimeError("Unexpected result for " + name)
    print("\nReplay matched all three predictions. No model or remote calls.")


def check(lab, committed):
    base = git(lab, "rev-parse", "main")
    head = git(lab, "rev-parse", "HEAD")
    print(f"Base: {base}\nHEAD: {head}\nNode: {subprocess.check_output(['node', '-v'], text=True).strip()}")
    status = git(lab, "status", "--porcelain", "--untracked-files=all", "--ignored")
    if committed and status:
        raise ValueError("Commit check requires a clean workspace.\n" + status)
    if git(lab, "ls-files", "--others") or git(lab, "ls-files", "--unmerged"):
        raise ValueError("Unexpected files or merge conflicts.\n" + status)
    if git(lab, "diff", "--cached", "--name-only", base, "--") not in ("", "model.mjs"):
        raise ValueError("Unexpected staged changes")
    git(lab, "diff", "--check", base, "--")
    changed = git(lab, "diff", "--name-only", base, "--")
    if changed != "model.mjs" and (changed or committed):
        raise ValueError("Expected only model.mjs to change. Found: " + repr(changed))
    path = lab / "model.mjs"
    if path.is_symlink() or not path.is_file():
        raise ValueError("Expected a regular model.mjs")
    if committed:
        model = subprocess.check_output(["git", "-C", str(lab), "show", head + ":model.mjs"], timeout=30)
        print("Testing the committed policy at " + head)
    else:
        model = path.read_bytes()
        print("Testing working files. This result does not certify a commit.")
    result = evaluate(model)
    if result != GREEN:
        return 1
    print("Policy checks passed. Browser, remote CI and human approval are separate.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "check", "serve", "replay"))
    parser.add_argument("--lab", type=Path, default=DEFAULT_LAB)
    parser.add_argument("--committed", action="store_true", help="check a clean HEAD")
    args = parser.parse_args()
    if args.committed and args.action != "check":
        parser.error("--committed requires check")
    lab = args.lab.absolute()
    if args.action == "replay":
        replay()
    elif args.action == "prepare":
        prepare(lab)
    else:
        if not (lab / ".git").is_dir():
            parser.error("Prepare the disposable lab first")
        if args.action == "check":
            return check(lab, args.committed)
        print("Open http://127.0.0.1:8766 and stop with Ctrl+C.", flush=True)
        return subprocess.call(["node", str(TESTING / "verification/serve.mjs")],
                               env={**os.environ, "LAB_APP": str(lab)})
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        sys.exit(f"Lab stopped: {exc}")
    except KeyboardInterrupt:
        sys.exit(130)
