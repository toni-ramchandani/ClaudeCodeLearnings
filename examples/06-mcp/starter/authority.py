"""Synthetic quality authority; no network, credentials or mutable state."""
import argparse
import json

_RECORD = {"project": "typing-live", "revision": "demo-r1", "gate": "FAIL", "coverage_pct": 76, "minimum_pct": 80, "source": "synthetic-fixture"}

def quality_status(project: str, revision: str) -> dict:
    if project != _RECORD["project"] or revision != _RECORD["revision"]:
        raise ValueError("Unknown project or revision")
    return dict(_RECORD)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("project")
    parser.add_argument("revision")
    args = parser.parse_args()
    try:
        result = quality_status(args.project, args.revision)
    except ValueError as exc:
        parser.exit(2, f"{exc}\n")
    print(json.dumps(result))

if __name__ == "__main__":
    main()
