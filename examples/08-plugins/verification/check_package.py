"""Strict lab-specific inventory check, not Claude's manifest validator."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest

MARKET = Path(__file__).resolve().parents[1] / "marketplace"
PLUGIN = "plugins/quality-review"
EXPECTED = {".claude-plugin/plugin.json", "agents/security-reviewer.md", "skills/review/SKILL.md"}

def header(text):
    # Deliberately restricted lab format, not a general YAML parser.
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("missing frontmatter")
    result = {}
    for line in lines[1:lines.index("---", 1)]:
        key, sep, value = line.partition(": ")
        if not sep or not key or not value or key in result:
            raise ValueError("invalid or duplicate frontmatter")
        result[key] = value
    return result

def validate(root):
    catalog = json.loads((root/".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    if catalog["name"] != "claude-code-learnings-lab" or len(catalog["plugins"]) != 1:
        raise ValueError("unexpected catalog")
    entry = catalog["plugins"][0]
    if entry["name"] != "quality-review" or entry["source"] != "./"+PLUGIN:
        raise ValueError("unexpected source")
    plugin = root/PLUGIN
    paths = list(root.rglob("*"))
    if any(p.is_symlink() for p in paths):
        raise ValueError("symlink not allowed")
    actual = {p.relative_to(root).as_posix() for p in paths if p.is_file()}
    if actual != {".claude-plugin/marketplace.json"} | {PLUGIN+"/"+p for p in EXPECTED}:
        raise ValueError("unexpected inventory")
    manifest = json.loads((plugin/".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    if set(manifest) != {"name","version","description","author"} or manifest["name"] != entry["name"] or manifest["version"] != "0.1.0":
        raise ValueError("unexpected manifest")
    agent = (plugin/"agents/security-reviewer.md").read_text(encoding="utf-8")
    skill = (plugin/"skills/review/SKILL.md").read_text(encoding="utf-8")
    if header(agent) != {"name":"security-reviewer","description":"Inspect fail-open paths, evidence identity and unauthorized eligibility.","tools":"Read, Glob, Grep","model":"inherit"} or header(skill) != {"name":"review","description":"Review the synthetic promotion contract without edits.","disable-model-invocation":"true"}:
        raise ValueError("unexpected component policy")
    return {name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in sorted(actual)}

class PackageTests(unittest.TestCase):
    def test_inventory(self):
        print(json.dumps(validate(MARKET), indent=2))

    def mutate(self, change):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)/"market"
            shutil.copytree(MARKET,root)
            change(root)
            with self.assertRaises(ValueError):
                validate(root)

    def test_unexpected_hook(self):
        self.mutate(lambda root: (root/PLUGIN/"hooks.json").write_text("{}"))

    def test_missing_skill(self):
        self.mutate(lambda root: (root/PLUGIN/"skills/review/SKILL.md").unlink())

    def test_source_escape(self):
        def change(root):
            p = root/".claude-plugin/marketplace.json"
            data = json.loads(p.read_text())
            data["plugins"][0]["source"] = "../other"
            p.write_text(json.dumps(data))
        self.mutate(change)

    def test_expanded_tools(self):
        def change(root):
            p = root/PLUGIN/"agents/security-reviewer.md"
            p.write_text(p.read_text().replace("tools: Read, Glob, Grep","tools: Read, Glob, Grep, Bash"))
        self.mutate(change)

    def test_duplicate_tools(self):
        def change(root):
            p = root/PLUGIN/"agents/security-reviewer.md"
            p.write_text(p.read_text().replace("tools: Read, Glob, Grep", "tools: Read, Glob, Grep\ntools: Bash"))
        self.mutate(change)

    def test_extra_skill_field(self):
        def change(root):
            p = root/PLUGIN/"skills/review/SKILL.md"
            p.write_text(p.read_text().replace("disable-model-invocation: true", "disable-model-invocation: true\nallowed-tools: Bash"))
        self.mutate(change)

if __name__ == "__main__":
    unittest.main()
