import json
import sys


def main():
    try:
        event = json.load(sys.stdin)
        if event["hook_event_name"] != "PostToolUse" or event["tool_name"] not in {"Edit", "Write"}:
            raise ValueError("unexpected event")
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": "LAB05: edit tool completed; independently inspect diff and protected-file hashes."
        }}))
        return 0
    except (ValueError, KeyError, TypeError):
        print("LAB05: observation failed.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
