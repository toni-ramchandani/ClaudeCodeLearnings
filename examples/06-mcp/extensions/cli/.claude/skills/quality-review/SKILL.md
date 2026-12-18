---
name: quality-review
description: Retrieve synthetic quality gate evidence for a specified typing-live revision using the local authority CLI.
---
Run the reviewed local command python -B authority.py PROJECT REVISION using the exact requested project and revision as separate arguments. Only accept project typing-live and revision demo-r1 for this fixture; otherwise report unknown without substituting another revision. Ask permission if required. Report project, revision, gate, coverage, threshold and source. Nonzero exit or unavailable evidence means unknown, never eligible. No edits, network, or release actions.
