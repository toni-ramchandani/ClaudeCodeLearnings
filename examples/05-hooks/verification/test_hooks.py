import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HOOKS = Path(__file__).resolve().parents[1] / "extensions/.claude/hooks"

class HookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        (self.root / "generated").mkdir()

    def run_hook(self, script, payload, *, root=True):
        env = dict(os.environ)
        env.pop("CLAUDE_PROJECT_DIR", None)
        if root:
            env["CLAUDE_PROJECT_DIR"] = str(self.root)
        return subprocess.run([sys.executable, "-B", str(HOOKS / script)],
                              input=payload, text=True, capture_output=True,
                              env=env, timeout=10)

    def event(self, path, tool="Edit", name="PreToolUse"):
        return json.dumps(dict(hook_event_name=name, tool_name=tool,
                               cwd=str(self.root), tool_input={"file_path":path}))

    def test_paths(self):
        for path, expected in [
            ("public.txt", 0), (str(self.root / "public.txt"), 0),
            ("generated/sample.txt", 2), ("GENERATED/new.txt", 2),
            ("../outside.txt", 2), ("generated/../public.txt", 0),
            ("nested/generated/x", 2), (".claude/settings.json", 2),
            ("", 2), (None, 2), (".", 2)]:
            for tool in ("Edit", "Write"):
                with self.subTest(path=path, tool=tool):
                    result = self.run_hook("protect.py", self.event(path, tool))
                    self.assertEqual(result.returncode, expected, result.stderr)

    def test_invalid(self):
        for payload in ("{", "{}", "null", "[]", self.event("public.txt", "Bash"),
                        self.event("public.txt", name="PostToolUse")):
            with self.subTest(payload=payload):
                self.assertEqual(self.run_hook("protect.py", payload).returncode, 2)
        self.assertEqual(self.run_hook("protect.py", self.event("public.txt"), root=False).returncode, 2)

    def test_symlink(self):
        try:
            (self.root / "alias").symlink_to(self.root / "generated", target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symlink creation unavailable")
        self.assertEqual(self.run_hook("protect.py", self.event("alias/sample.txt")).returncode, 2)

    def test_link_out_of_protected_directory(self):
        public = self.root / "public.txt"
        public.touch()
        try:
            (self.root / "generated" / "link.txt").symlink_to(public)
        except (OSError, NotImplementedError):
            self.skipTest("symlink creation unavailable")
        for tool in ("Edit", "Write"):
            event = self.event("generated/link.txt", tool)
            self.assertEqual(self.run_hook("protect.py", event).returncode, 2)

    def test_post(self):
        result = self.run_hook("observe.py", self.event("public.txt", name="PostToolUse"))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["hookSpecificOutput"]["hookEventName"], "PostToolUse")
        self.assertEqual(self.run_hook("observe.py", "{}").returncode, 1)

if __name__ == "__main__":
    unittest.main()
