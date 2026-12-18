---
name: review
description: Review the synthetic promotion contract without edits.
disable-model-invocation: true
---
Inspect CONTRACT.md, promotion.py, test_promotion.py and authority.py in the current project. If any is missing, report missing evidence and stop. Report at most three findings with file and line, observed evidence, expected behavior, severity and uncertainty. Distinguish unknown evidence from a failed gate. Do not execute commands, edit, delegate or authorize a release. State that tests were not executed.
