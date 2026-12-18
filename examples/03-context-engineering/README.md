# 03 — Context engineering

## Objective
Learn what survives a session, what loads on demand, and why context is not enforcement. Adapted from playbook v0.21 L04/L05 and Chapter 4 of Ken Kousen's Claude Code: Up and Running. This standalone checkpoint reuses the earlier validated Chapter 4 typing fixture; it adds passage navigation and persistence, but does not carry forward Example 02's combo exercise. No course code copied.

## Setup
Node 20+, npm, Git, PowerShell, Claude Code and a rehearsed local Ollama or native route from Example 02. No npm install needed. From repository root:

```powershell
$source = (Resolve-Path .\examples\03-context-engineering).Path
$root = Join-Path ([IO.Path]::GetTempPath()) ("claude-context-" + [guid]::NewGuid())
foreach ($name in @("plain","guided","unrelated")) {
    $dir = Join-Path $root $name
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    Copy-Item (Join-Path $source "starter\*") $dir -Recurse
    if ($name -ne "plain") {
        Copy-Item (Join-Path $source "context\CLAUDE.md") $dir
        Copy-Item (Join-Path $source "context\.claude") $dir -Recurse -Force
    }
    Push-Location $dir
    git init
    git add .
    git -c user.name=Lab -c user.email=lab@example.invalid commit -m "Context baseline"
    if ($LASTEXITCODE -ne 0) { throw "Baseline commit failed" }
    npm test
    if ($LASTEXITCODE -ne 0) { throw "Baseline tests failed" }
    Pop-Location
}
```

Expect 26 passing tests in each workspace. Keep source and observation sheet outside the agent workspace. Separate Git repositories reduce shared-memory contamination. Use a dedicated rehearsal profile; inspect inherited and managed instructions, never delete real memory or override organization policy. Disable auto memory via /memory for the controlled trials if permitted. Use identical model, effort, tools and permission mode; record actual settings. Start each trial with a new session, not resume. Use normal manual permissions, explicitly select default mode where supported.

## A. Baseline discovery
Set-Location (Join-Path $root "plain"), launch the selected route. Inspect /memory and /context all (use /context if installed version lacks all). Prompt:
"Orient me to this repository. What is the test command, module boundary, allowed persistence, and preferred label for the navigation button? Distinguish explicit policy, code-derived facts and unknowns. Do not edit files."
Record answers and tool reads. Exit; git status --short must be empty. Do not assume baseline ignorance: the code already reveals several facts.

## B. Durable project instructions
Repeat the identical prompt in guided. Inspect memory files before the prompt. Compare answers and evidence. The prohibition on storing typed text and the label decision are deliberate project policy, not just inferred implementation. Ask for a concise /init draft in an optional separate copy, review it against actual files before accepting any changes.

## C. Scoped rules
In a fresh guided session inspect /context all before any file access. Ask "Read src/storage.js using the file-reading tool. Explain its contract and report the storage review marker if available. Do not edit." Inspect context again and record actual tool use. The marker is a synthetic discovery probe, not a production convention. A correct answer alone does not establish automatic rule loading; the agent could have explicitly read the rule.

## D. Negative control for scope
In a fresh unrelated session inspect context, then ask "Read only index.html using the file-reading tool. Report the navigation label and any storage review marker already available. Do not search other files or edit." Inspect context again. If the agent accesses other files or inherited instructions differ, mark trial contaminated rather than forcing a result.

## E. Auto memory (optional, separate disposable repository)
Create another fresh copy of plain using setup. Enable auto memory only in the dedicated profile if allowed. Ask Claude to remember the harmless synthetic preference "For this lab, call the review checkpoint Cedar." Inspect /memory and the actual note if written; start a new session and ask for the checkpoint name without restating it. Record whether it was saved, loaded or explicitly retrieved. If unavailable, mark unsupported. Restore the prior profile setting afterward. Never store secrets. Auto memory is local and may be shared across worktrees; do not treat it as team policy.

## F. Context and compaction
In guided, record /context all before and after reading the three source modules. Ask Claude to summarize the project decisions with file references, then use /compact if supported. Inspect /context all again; ask for the storage contract and global privacy invariant. Re-read storage.js and compare scoped rule visibility. Record actual usage and recovered facts. No fixed token savings or exact compaction behavior is assumed. If local routing does not support a command, record it and use a separately labeled native rehearsal.

## G. Independent verification and limits
From presenter terminal in each candidate directory run npm test, git diff --check, git status --short, and git diff HEAD. Require 26 passes and no tracked/untracked changes for read-only trials. Tests cover pure functions, not all browser effects or privacy guarantees. Optional browser smoke: python -m http.server 8765 --bind 127.0.0.1; open http://127.0.0.1:8765, click Next, reload, confirm selected passage persists, type synthetic text, reset and inspect localStorage in DevTools. Only the index key should be written by this app. Use a clean browser profile; stop server with Ctrl+C. Not automated UAT.

## H. Knowledge placement
Global invariant → CLAUDE.md; subsystem convention → scoped rule; repeatable procedure → Skill (next lab); task-specific facts → prompt or referenced document; mandatory enforcement → permissions/hooks/tests as applicable. Imports are eager context, not lazy retrieval. Review conflicting user/project instructions rather than assuming deterministic precedence. AGENTS.md support is version/config dependent; inspect /memory before relying on it.

## Evidence
Original Chapter 4 fixture extracted and executed with Node v22.16.0: 26/26 passed. This is offline application evidence, not evidence of Claude instruction loading. Browser, PowerShell, Claude Code, Ollama and compaction rehearsal remain pending. Use verification/observations.md; do not publish private session traces.

## Primary references reviewed 2026-12-18
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/best-practices
