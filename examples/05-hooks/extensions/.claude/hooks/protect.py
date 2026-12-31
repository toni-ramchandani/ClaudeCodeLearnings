import json
import os
from pathlib import Path
import sys


def main():
    try:
        event = json.load(sys.stdin)
        if event["hook_event_name"] != "PreToolUse" or event["tool_name"] not in {"Edit", "Write"}:
            raise ValueError("unexpected event")
        root = Path(os.environ["CLAUDE_PROJECT_DIR"]).resolve(strict=True)
        raw = event["tool_input"]["file_path"]
        if not isinstance(raw, str) or not raw.strip():
            raise ValueError("empty path")
        path = Path(raw)
        if not path.is_absolute():
            cwd = Path(event["cwd"])
            if not cwd.is_absolute():
                raise ValueError("relative cwd")
            path = cwd / path
        # A link can enter a protected directory or leave one. Check both names.
        for target in (Path(os.path.abspath(path)), path.resolve()):
            relative = target.relative_to(root)
            if not relative.parts or any(
                part.casefold() in {"generated", ".claude"} for part in relative.parts
            ):
                raise ValueError("protected target")
        return 0
    except (ValueError, KeyError, TypeError, OSError, RuntimeError):
        print("LAB05: edit target denied by policy.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
