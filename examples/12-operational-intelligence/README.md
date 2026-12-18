# 12 — Operational intelligence
Original A05 exercise from playbook v0.21. Synthetic candidate registry and aggregate CI evidence, plus a telemetry observation. Not real GitHub/Jira/OTel ingestion. Unlike the four-check console, each candidate has one aggregate gate; eligible means only this local analytical contract.
## Contract
Left join from candidate inventory preserves missing evidence. Exactly one matching PASS row -> eligible; zero -> unknown; any other evidence -> blocked. Duplicate IDs or orphan records reject entire input. Window is declared snapshot metadata, not a time filter. No inferred root cause. Digest identifies input bytes, not authenticity.
## PowerShell
From repository root:
```powershell
python -B examples/12-operational-intelligence/verification/test_analysis.py -v
$src=(Resolve-Path examples/12-operational-intelligence/starter).Path
$lab=Join-Path ([IO.Path]::GetTempPath()) ("ops-"+[guid]::NewGuid())
Copy-Item $src $lab -Recurse
Set-Location $lab
python -B analyze.py snapshot.json | Set-Content -Encoding utf8 report.json
```
Check exit codes; do not use report on failure. Expected 5 candidates: 1 eligible, 3 blocked, 1 unknown. Presenter records hashes and uses fresh disposable session, Ollama-first verified route or native alternative. Invoke /operational-report. Ask for executive summary and evidence-linked investigation priorities, no edits/network. Compare with plain prompt in separate session, same report. Score exact counts, denominator, window, source, IDs, missing/duplicate handling, no causal claim, no authorization. Clean control: replace evidence with one matching PASS per candidate and empty telemetry in separate fixture; expect 5 eligible. Missing control: empty evidence -> 5 unknown. Never expose real operational data.
## Advanced
Ask Claude to explain why INNER JOIN drops R4 and why COUNT(*) over LEFT JOIN miscounts missing rows. Use fixed parameterized SQL; arbitrary agent SQL is not authorized. In production use scoped read-only snapshots, time filtering, authenticated provenance, schema validation, sampling and freshness controls. OTel signals are observations, not causal proof. Skill instructions are not enforced permissions.
## Sources
https://docs.python.org/3/library/sqlite3.html
https://opentelemetry.io/docs/concepts/signals/
https://code.claude.com/docs/en/skills
