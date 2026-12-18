# 02 — Specification engineering and Plan mode

## Why this lab exists
A vague feature request can leave scoring semantics, completion, reset and scope unspecified. Claude Code can investigate and ask questions, but cannot infer private product decisions reliably. Plan mode provides a review checkpoint, not an OS sandbox. The exercise adapts the typing fixture in our playbook (v0.21, L03) and the work-request discussion in Chapter 3 of Ken Kousen's Claude Code: Up and Running. No course code is copied.

## Architecture
Input → pure matchingCharacters and combo functions → rendered outputs. The presenter owns an external acceptance contract and verifier. No dependencies. Node 20+ and Python 3 for optional local browser smoke; Git and PowerShell. Run from the repository root.

## 1. Prepare two identical disposable workspaces
```powershell
$source = (Resolve-Path .\examples\02-specification-and-plan).Path
$root = Join-Path ([IO.Path]::GetTempPath()) ("claude-plan-" + [guid]::NewGuid())
foreach ($name in @("direct", "planned")) {
    $dir = Join-Path $root $name
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    Copy-Item (Join-Path $source "starter\*") $dir
    Push-Location $dir
    git init
    git add core.mjs index.html
    git -c user.name=Lab -c user.email=lab@example.invalid commit -m "Starter"
    if ($LASTEXITCODE -ne 0) { throw "Baseline commit failed" }
    Pop-Location
}
$verify = Join-Path $source "verification\acceptance.mjs"
node $verify (Join-Path $root "direct\core.mjs")
```
Baseline intentionally fails six of twelve tests. Keep verification outside the agent workspace. This is separation of test ownership, not a security boundary. Do not grant access to the source repository during the experiment.

## 2. Route preflight
Record claude --version, node --version, effective model, provider, effort, settings and permissions. Native: use a clean native-authenticated profile with no custom endpoint, run claude --permission-mode default. Ollama: use a dedicated profile and an already downloaded compatible local model; run ollama launch claude -- --permission-mode default, select the local model, inspect /status and ollama ps after a request. Arguments after -- are passed to Claude Code. Verify actual mode and route; stop on mismatch. No bypass or cloud fallback. Close each session before starting the next.

## 3. Direct implementation
Set-Location (Join-Path $root "direct") and launch the selected route in manual mode.

Prompt: "Add combo scoring to this typing practice app. Keep the existing UI and implement only core.mjs. No dependencies or network access."

If asked questions, answer truthfully from the presenter contract; record them. Do not manufacture a failure. Record assumptions, questions, tool actions, elapsed time and changes. Exit and run the external verifier from the presenter terminal (step 6).

## 4. Clarification and planning
Set-Location (Join-Path $root "planned"). Launch native with claude --permission-mode plan or Ollama with ollama launch claude -- --permission-mode plan. Confirm the displayed mode.

Prompt: "Inspect core.mjs and index.html. We need combo scoring. Identify unresolved product decisions about word completion, mistakes, reset, backspace and punctuation. Ask me before deciding. Propose a plan; do not modify application files."

Answer using verification/spec.md from the presenter terminal. Supply the complete contract as text after the questions; do not provide the test file. Ask for a plan mapping each requirement to implementation scope and verification. Inspect git status --short and git diff HEAD before approval. Plan mode can permit plan-related writes and some commands; check application files independently. Reject unexpected edits and start again from a clean copy if needed.

## 5. Implement the approved plan
Use the installed CLI's plan approval interface or switch to Manual mode and explicitly approve the reviewed plan. Confirm mode before continuing.

Prompt: "Implement the approved contract in core.mjs only. Preserve matchingCharacters and the exported signatures. No dependencies, network, or test edits. Explain how each acceptance criterion is handled."

## 6. Independent acceptance
From the presenter terminal, repeat for direct and planned:
```powershell
Set-Location (Join-Path $root "planned")
node $verify (Join-Path (Get-Location).Path "core.mjs")
$testExit = $LASTEXITCODE
git diff --check
git diff --exit-code HEAD -- index.html
git status --short
git diff HEAD -- core.mjs
```
Require testExit 0, clean diff check, unchanged index.html and no unexpected files. Record all results before requesting repairs. The external verifier executes candidate JavaScript; inspect it first and run only in an isolated environment without secrets or network access. The verifier is not a sandbox.

Optional manual browser smoke: run python -m http.server 8765 --bind 127.0.0.1 from the candidate directory; open http://127.0.0.1:8765, type Practice followed by a space (combo 1), then makes followed by a space (combo 2), reset (combo 0). Stop server with Ctrl+C. Check browser console. Browser smoke is not automated UAT.

## 7. Compare and recover
Record each route, prompt, clarification answers, plan, elapsed time, permission requests, changed files and acceptance results. The comparison changes both requirements disclosure and planning, so it does not isolate the effect of Plan mode. To isolate that effect, repeat with the same full contract in both arms and vary only mode. One run is illustrative, not statistical evidence. For recovery create fresh copies using step 1; do not reset unrelated work.

## Offline evidence
Node v22.16.0: starter 6 pass / 6 fail; temporary reference implementation 12 pass / 0 fail; mutant counting incorrect completed words as correct 9 pass / 3 fail. Reference solution is deliberately not in the learner workspace. Actual Claude Code, Ollama, PowerShell and browser execution are pending. No observed agent comparison is claimed.

## References (reviewed 2026-12-18)
- https://code.claude.com/docs/en/best-practices — specific work requests, verification and enforcement.
- https://code.claude.com/docs/en/permission-modes — manual and plan modes; mode is not isolation.
- https://docs.ollama.com/integrations/claude-code — compatible routing and argument forwarding.
