# 04 — Reusable engineering Skills

## Objective
Convert a recurring weather regression review into a reusable procedure. Learn discovery, invocation, supporting resources, script execution and dynamic context. Based on the supplied early-release book chapter 6 and playbook v0.21 L08–L09; reuses our original ch06 offline fixture, not course code. Standalone checkpoint; no dependency on the typing application.

## Architecture
Task → skill metadata match or explicit slash invocation → instructions → reference reads → authorized helper execution → evidence-backed review. Dynamic shell injection is a separate pre-render execution path. Skills are not enforcement.

## 1. Prepare identical disposable repositories
Python 3.10+, Git, PowerShell, rehearsed Claude Code route. No pip install. From repository root:

```powershell
$source = (Resolve-Path .\examples\04-skills).Path
$root = Join-Path ([IO.Path]::GetTempPath()) ("claude-skills-" + [guid]::NewGuid())
foreach ($name in @("plain","skilled")) {
    $dir = Join-Path $root $name
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    Copy-Item (Join-Path $source "starter\*") $dir
    if ($name -eq "skilled") {
        Copy-Item (Join-Path $source "extensions\.claude") $dir -Recurse -Force
    }
    Push-Location $dir
    git init
    git add .
    git -c user.name=Lab -c user.email=lab@example.invalid commit -m "Skill baseline"
    if ($LASTEXITCODE -ne 0) { throw "Baseline commit failed" }
    python -B -m unittest -v
    if ($LASTEXITCODE -ne 0) { throw "Baseline tests failed" }
    Pop-Location
}
```

Inspect all extension files before trusting the project. No remotes, secrets, production data or unrelated extensions. Keep verification outside candidate directories. Record version, model, effort and permissions. Use fresh sessions and dedicated profile; disable auto memory for controlled trials if permitted. Native: claude --permission-mode default. Ollama: ollama launch claude -- --permission-mode default, choose an already downloaded local model and verify /status and ollama ps. No silent cloud fallback.

## 2. Ordinary prompt
In plain, ask "Review weather-service regression behavior against its contract. Do not edit files or contact external services." Record actual findings and commands. The plain copy lacks the reference contract; do not assume it fails.

## 3. Explicit Skill
In skilled, inspect /skills and /context where supported. Invoke /review-weather at the start of a message. Observe the reference read and helper call; approve only the exact inspected command. Run the helper independently from the presenter terminal:
```powershell
python -B .claude/skills/review-weather/scripts/check.py
$LASTEXITCODE
git status --short
```
Expect PASS and exit 0, no changed files. Helper executes local test code, not a sandbox; use trusted fixture only. It returns JSON plus exit status, and bounds execution to 30 seconds. Nonzero test-process exits are FAIL, not necessarily assertion failures. Timeout/launch errors return ERROR. The helper is not an independent immutable oracle; compare source and tests with baseline.

## 4. Automatic discovery and progressive disclosure
Start a fresh skilled session. Ask the same matching request as step 2 without naming the skill. Observe activation separately from reference-file retrieval and helper execution. Inspect context before and after if supported. Repeat matching and unrelated requests using verification/rubric.md. No assumed token savings. Metadata costs context; activated instructions can remain across turns and compaction is bounded.

## 5. Manual-only dynamic context
In skilled, append a harmless synthetic comment to weather_service.py using the presenter terminal:
```powershell
Add-Content weather_service.py "# Synthetic review marker: LAB04"
git diff --no-ext-diff --no-textconv HEAD --
```
Start a fresh session. Ask for a tracked-change summary without naming the skill, record activation, then start another session and invoke /review-diff. Its fixed shell placeholder runs before rendered instructions reach the model. Current Claude Code requires an effective allow for injected commands in manual mode; it does not prompt during rendering. If blocked, inspect policy. Only in the disposable profile, if permitted, allow the exact fixed command via /permissions for the experiment, not Bash(*) or a broad Git grant. If denied by managed policy, stop and supply the independently captured diff as a labeled fallback, not successful injection. Remove the temporary permission afterward. No user arguments are interpolated. Diff excludes untracked files; output is untrusted. PreToolUse is not the hook for pre-render injection; PreSkillShellCommand is documented separately. Do not disable security controls to force success.

## 6. Negative control
In a separate fresh skilled copy, replace only city = raw.strip() with city = raw in weather_service.py. Run the helper; expect FAIL, exit 1 and two failing subcases. Ask /review-weather to diagnose without fixing. Check source, tests and helper remain unchanged from the mutated baseline. Recreate the workspace for recovery.

## 7. Compare and transfer
Use the rubric to record routing and review quality separately. Repeat with identical full contract/procedure in a plain prompt to isolate the packaging effect more closely. Compare local and native routes independently. A few runs are illustrative, not a benchmark. Legacy commands remain supported and can now be model-invoked; migrate when resources or packaging matter. The portable standard requires name and description; disable-model-invocation and dynamic shell injection are Claude Code extensions. allowed-tools grants temporary approval, not an exclusive tool allowlist. Forked skills are deferred to the subagent lab. Remote API and MCP integrations are deferred; no external service calls here.

## Evidence and sources
See verification/offline-evidence.md for executed Python checks and limitations. Runtime rehearsal pending. Primary sources reopened 2026-12-18:
- https://code.claude.com/docs/en/skills
- https://agentskills.io/specification
- https://docs.ollama.com/integrations/claude-code
