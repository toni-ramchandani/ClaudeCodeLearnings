# 11 — Issue to PR
Take the stale revision defect from Example 10 through a local commit and a draft review. The [live workshop](../../live/) automates setup and adds independent challenges. Neither path creates a remote PR.
## Rehearse
From repository root run python -B examples/11-issue-to-pr/verification/rehearse.py. It creates a disposable Git repo, verifies red, applies reference correction, checks scope, commits, verifies green at exact SHA, then rehearses revert (returns to intentionally defective baseline, not a safe production rollback).
## Live (PowerShell)
```powershell
$root=(Get-Location).Path
$lab=Join-Path ([IO.Path]::GetTempPath()) ("q11-"+[guid]::NewGuid())
Copy-Item "$root/examples/09-prd-to-product/starter" $lab -Recurse
Copy-Item "$root/examples/10-testing/starter/model.mjs" $lab -Force
Copy-Item "$root/examples/11-issue-to-pr/issue.md" $lab
Copy-Item "$root/examples/11-issue-to-pr/spec.md" $lab
Set-Location $lab
git init -b main
git add .
git -c user.name=Lab -c user.email=lab@example.invalid commit -m "Q-11 baseline"
git switch -c fix/q11
```
Check every exit code. Presenter copies candidate files to separate oracle/starter and Example 09 verification to oracle/verification; run node --test oracle/verification/model.test.mjs before and after change. No agent access to reference or oracle; actual isolation requires OS controls. Expect stale failure then 11 pass. Start Claude plan mode (Ollama-first after verified routing, native alternative). Ask to read issue/spec, trace defect, propose minimal correction and map P1–P5 to evidence. Approve only model.mjs; switch to supervised default. Review git diff --check, git diff --name-only, git status --short, full diff. Stage only model.mjs; commit; repeat independent tests on exact clean SHA. Record base/head, Node version and actual exits. Draft PR text using template. No remote, push, merge or deployment.
## Headless advisory review
Export reviewed synthetic diff and review-prompt.txt to a separate scratch directory before invoking Claude. PowerShell 7: from candidate, $diff = git diff main...HEAD -- model.mjs; check exit; $prompt=Get-Content -Raw "$root/examples/11-issue-to-pr/review-prompt.txt". Change to empty reviewed scratch directory. Verify CLI help, API/provider auth and empty argument forwarding. Run:
```powershell
$diff | claude --bare -p $prompt --permission-mode dontAsk --tools "" --output-format json
```
Bare mode skips ordinary extension discovery but reads settings; no add-dir, MCP or plugin flags. Requires separately authorized API/provider auth; do not assume subscription login or Ollama parity. Verify effective tools, exit, JSON/error fields and evidence. Use external time/cost limits for unattended execution; this command is a supervised rehearsal, not a bounded automation wrapper. Advisory only. No secrets in diff.
## Remote delivery
Only after explicit authorization use a disposable remote, push reviewed branch, create draft PR, record actual URL/head SHA and CI tested SHA (may be merge commit). Configure required checks and human review separately; CI YAML alone is not branch protection. Never use privileged pull_request_target to execute untrusted code. No AI credential in deterministic CI. Re-review after new commits. Revert reviewed changes rather than rewrite shared history.
## Sources
https://code.claude.com/docs/en/headless
https://docs.github.com/en/actions/reference/security/secure-use
https://playwright.dev/docs/ci
