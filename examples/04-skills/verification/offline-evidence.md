# Offline validation, 2026-12-18

Python 3.13.5, extracted v0.20 ch06 weather fixture, temporary workspace with new helper at its intended installed path.
- python -B -m unittest -v: 3 methods passed (11 subcases).
- python -B .claude/skills/review-weather/scripts/check.py: PASS, exit 0.
- Mutation: replace city = raw.strip() with city = raw. Helper FAIL, exit 1; whitespace-only input and trimmed client argument assertions failed.
- Restored original source.

No Claude Code, Ollama, PowerShell or Skill runtime execution. Helper timeout/error branches not exercised. No full historical regression or official skills-ref validation. Published text should be checked against this evidence before rehearsal.
