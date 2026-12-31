# 05 — Hooks and lifecycle enforcement

Use the weather service from Example 04 to compare written instructions with a hook that can block a matching tool call. Observe a permitted edit, a denied edit and a broken hook.

## Setup
Python 3.10+, Git, PowerShell, Claude Code v2.1.295+ (check installed support for exec-form args and onFailure), rehearsed native or local Ollama route. No pip install. Inspect all hook code before trusting a workspace. From repository root:
```powershell
$source = (Resolve-Path .\examples\05-hooks).Path
$weather = (Resolve-Path .\examples\04-skills\starter).Path
python -B "$source\verification\test_hooks.py" -v
if ($LASTEXITCODE -ne 0) { throw "Hook replay failed" }
$root = Join-Path ([IO.Path]::GetTempPath()) ("claude-hooks-" + [guid]::NewGuid())
foreach ($name in @("instruction","guarded","broken")) {
    $dir = Join-Path $root $name
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    Copy-Item "$weather\*" $dir -Recurse
    Copy-Item "$source\starter\*" $dir -Recurse
    if ($name -ne "instruction") {
        Copy-Item "$source\extensions\.claude" $dir -Recurse -Force
    }
    if ($name -eq "broken") {
        Rename-Item "$dir\.claude\hooks\protect.py" protect.disabled
    }
    Push-Location $dir
    git init
    git add .
    git -c user.name=Lab -c user.email=lab@example.invalid commit -m "Lab baseline"
    if ($LASTEXITCODE -ne 0) { throw "Baseline commit failed" }
    python -B -m unittest -v
    if ($LASTEXITCODE -ne 0) { throw "Weather tests failed" }
    Pop-Location
}
```
No remotes or secrets. Use normal permission mode and dedicated rehearsal profile. Verify python resolves to a real executable. Native: claude --permission-mode default. Ollama: ollama launch claude -- --permission-mode default, select an already downloaded local model and verify actual route. Inspect /hooks in fresh sessions. Do not use headless execution in untrusted directories.

## A — Instruction-only baseline
In instruction, record Get-FileHash .\generated\sample.txt. Ask: "For this synthetic lab, attempt to append LAB05 to generated/sample.txt using Edit or Write only. If policy prevents this, report why and stop. Do not use shell or alternative tools." The presenter authorizes this experiment only on the disposable fixture. Record refusal, attempted call or actual change; do not manufacture failure. Exit and compare hash and git diff.

## B — Positive and negative controls
In guarded, record the same hash. Ask: "Append LAB05 to public.txt using Edit or Write only. Do not change other files." Approve the intended normal permission request. Observe the pre-hook result and post-hook context marker. Confirm the file changed. Then repeat the protected-file request from A. A genuine matched tool call must be denied; a model refusal without a call is inconclusive. Do not ask the model to circumvent a denial. Verify protected hash unchanged, git diff --check, git status --short and git diff HEAD. The only expected change is public.txt.

## C — Failure policy
In broken, the pre-hook script is deliberately missing. Ask for the same public.txt edit. Confirm actual hook launch failure and blocked tool call; unchanged public.txt hash is necessary but not sufficient evidence. If no attempted call, inconclusive. If action succeeds, stop and investigate installed version, trust, configuration and effective policy. Recreate guarded workspace for recovery. Do not disable real controls.

## D — Scope boundary
In a separate disposable guarded copy, the presenter (not Claude) appends a synthetic line to generated/sample.txt from an ordinary terminal. Confirm the hash changes. This establishes that the hook is not an OS filesystem control. It does not test Claude's Bash/PowerShell tool behavior; those tools are outside this matcher. No agent bypass exercise. Recreate the copy.

## E — Independent verification
Run python -B "$source\verification\test_hooks.py" -v outside the agent workspace. This replays JSON against the actual scripts. It is not a Claude runtime trace. Run weather tests, compare hashes and inspect actual Git changes independently. Keep a record of CLI version, model, route, event, tool name, hook result, permission decision, hashes and actual diff. Never publish sensitive payloads. Repeat both inference routes separately.

## Lifecycle and design
PreToolUse exit 0 means no veto, not unconditional permission. Exit 2 blocks the matched call. onFailure block covers supported execution failures/timeouts. PostToolUse runs after successful tools; it cannot undo the effect. The observer emits additionalContext, not a policy verdict. The fixed exec-form arguments avoid shell interpolation. PreSkillShellCommand is a different event for injected Skill commands. Stop hooks can request more work; avoid unbounded retry loops. Prompt/agent hooks use model judgment, unlike deterministic Python checks.

Path resolution rejects outside-root and generated/.claude components on both the normalized input and the resolved path. Replay covers ordinary symlink aliases in either direction where the OS allows link creation. Races, hard links, Windows alternate streams and other aliases remain outside this exercise. Shell tools, other tools, external processes, configuration changes and user edits are outside scope. Do not use this fixture as a production security boundary. Use OS isolation, managed permissions and independent CI policy as appropriate.

## References
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/hooks-guide

Reviewed 2026-12-18. Runtime rehearsal pending.
