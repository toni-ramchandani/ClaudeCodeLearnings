# 07 — Subagents, Agent Teams and Git worktrees

Based on supplied chapter 8 and playbook v0.21 L14–L16. Reuse Example 06 authority without installing MCP. The deliberately defective promotion decision fails open on unknown evidence. No real deployment. This small fixture demonstrates mechanics, not multi-agent superiority.

## Setup (PowerShell, repository root)
```powershell
$source = (Resolve-Path examples/07-orchestration).Path
$authority = (Resolve-Path examples/06-mcp/starter/authority.py).Path
$lab = Join-Path ([IO.Path]::GetTempPath()) ("claude-agents-" + [guid]::NewGuid())
New-Item -ItemType Directory $lab | Out-Null
Copy-Item "$source/starter/*" $lab
Copy-Item $authority $lab
Copy-Item "$source/extensions/.claude" $lab -Recurse
Set-Location $lab
git init -b main
git add .
git -c user.name=Lab -c user.email=lab@example.invalid commit -m baseline
git rev-parse HEAD
python -B -m unittest -v
```
Expect exactly one failure (unknown revision), two passes. Check exit codes; stop on unexpected results. Record baseline SHA. No remotes, credentials, unrelated plugins or MCP servers. Inspect effective tools and permissions. Use disposable profile and normal permissions. Native: claude --permission-mode default. Local: ollama launch claude -- --permission-mode default with already downloaded model; verify parent and worker routing, abort on mismatch. Do not assume feature parity.

## A — Single-agent control
Fresh session, teams disabled in effective settings/environment. Ask: "Review promotion.py against CONTRACT.md and test_promotion.py at baseline SHA [insert]. Read only; no shell, edits or delegation. Identify evidence, severity, minimal correction and uncertainty. Do not claim tests ran." Record actual trace and findings.

## B — Specialized subagents
Fresh session, same baseline and model. Ask: "Delegate the same review to test-reviewer, security-reviewer and docs-reviewer. Give each baseline SHA, contract and scope. Wait for all reports, preserve disagreements, deduplicate findings and cite exact evidence. No shell or edits." Inspect actual worker identity, tools, model, results and unchanged Git state. Missing worker = incomplete trial, not parent substitution. Custom agents use Read/Glob/Grep and inherit model; this limits exposed tools, not OS access. Parent remains separately authorized. Named subagents can communicate in current releases; do not assume all workers are strictly star-topology. Context savings are not total token savings.

## C — Forked Skill
In a fresh session invoke /promotion-review. Inspect actual worker and selected agent. The Skill defines procedure; the agent defines role and tools. This is not a security sandbox.

## D — Optional Agent Teams
Experimental, interactive only. In a dedicated child PowerShell set $env:CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS='1' and launch native Claude with default permissions. Enabling teams can change ordinary named delegation. Ask for three teammates with the same review lenses; require security and test teammates to exchange evidence, lead to wait and reconcile. No edits, shell or publication. Prompt restrictions are not enforcement: verify effective tools and containment first, abort if unavailable. Record actual peer communication, missing reports, usage and unchanged files. Shut down teammates then clean up via lead; close child shell. Local route optional only after successful preflight.

## E — Worktrees
Exit agents. From clean baseline create sibling checkouts:
```powershell
git worktree add -b lab-code "$lab-code" HEAD
git worktree add -b lab-docs "$lab-docs" HEAD
git worktree list
```
Check each exit code and SHA. Separate sessions: code owns promotion.py only, docs owns CONTRACT.md only. Approve plans separately; no pushes or overlapping edits. Presenter checks each diff and tests; docs branch retains expected red baseline. Commit approved changes only. In main, integrate code then docs (git merge --ff-only lab-code; git merge --no-edit lab-docs), check each exit code and stop on conflicts. Run all three tests; inspect diff against baseline. Remove clean linked worktrees only after work retained. Git worktrees share repository metadata and are not OS sandboxes. Optional Claude --worktree or isolation: worktree requires installed-version verification.

## F — Independent verification
From original repository root run python -B examples/07-orchestration/verification/worktrees.py. It creates a temporary Git repository, checks baseline failure, independent checkout edits, ownership, sequential merge, green tests and always-deny mutation. No LLM. Do not claim it exercised Claude agents.

## Evaluation
Compare A/B/D using fresh copies, same baseline/model/effort/task and time budget; at least three trials per condition as a pilot. Record actual workers, verified unique findings, false positives, duplicates, missing reports, wall time, total usage if available, parent context before/after and unauthorized effects. Score one point each for identifying fail-open, exact evidence, unknown vs FAIL, minimal correction, honest test execution status. No fabricated results. A tiny single-defect fixture cannot demonstrate superiority. Agent teams earn overhead only if peer interaction adds value.

## References
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/agent-teams
- https://git-scm.com/docs/git-worktree
- https://www.anthropic.com/engineering/built-multi-agent-research-system (research workload, not coding benchmark)
- https://arxiv.org/abs/2503.13657 (MAST failure taxonomy; not proof of effectiveness here)

Reviewed 2026-12-18. Actual agent execution pending.
