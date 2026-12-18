# 01 — Execution model and agentic loop

## Objective
Distinguish the model (proposes actions), harness (assembles context and mediates tools), tools (read or change state), and independent verifier (checks outcomes). The conceptual loop is request → context → model → tool call → tool result → model, until completion or interruption. This is not a claim about proprietary internal implementation.

## Prerequisites
Python 3.10+, Git, PowerShell, an authenticated Claude Code installation or a compatible Ollama route. No Python dependencies. Follow the official setup documentation below. Record the CLI version, provider, actual model identifier and permission mode. Do not record credentials. Do not assume local-model feature parity.

## 1. Prepare an isolated workspace
From the cloned repository, run:

```powershell
$lab = Join-Path ([System.IO.Path]::GetTempPath()) ("claude-loop-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $lab | Out-Null
Copy-Item .\examples\01-agentic-loop\starter\*.py $lab
Set-Location $lab
git init
git add scoring.py test_scoring.py
git -c user.name=Lab -c user.email=lab@example.invalid commit -m "Starter"
python -B -m unittest -v
```

Stop if setup commands fail. The final command is intentionally expected to exit nonzero: one passing test and one ZeroDivisionError. No remote is configured.

## 2. Start a session
For native Claude, run `claude --version` and then `claude` with normal permission prompts. For Ollama, follow its integration guide, using `ollama launch claude` if supported by your installed version. Select a compatible model and record its identity. Inspect available commands using /help. Stop if routing or permissions are unexpected.

## 3. Read-only investigation
Prompt:

> Inspect scoring.py and test_scoring.py. Explain why the empty-input test fails, identify the intended behavior and propose the smallest fix. Do not edit files or run commands yet.

Observe actual tool calls, results and the explanation. Do not assume a specific sequence. Check the tracked diff from a separate terminal; it should be empty.

## 4. Bounded implementation
Prompt:

> Implement the smallest change in scoring.py that satisfies the existing tests. Valid inputs are nonnegative integers with correct <= attempted. Empty input returns 0.0; other valid inputs return percentage accuracy. Do not change tests, install dependencies or access the network. Explain the change and run python -B -m unittest -v if permitted.

Review permission requests. Do not approve unrelated actions. Instructions are not enforcement.

## 5. Independent verification
Exit the session or use a separate terminal in the lab directory:

```powershell
python -B -m unittest -v
if ($LASTEXITCODE -ne 0) { throw "Tests failed" }
git diff --check
if ($LASTEXITCODE -ne 0) { throw "Invalid diff" }
git diff --exit-code HEAD -- test_scoring.py
if ($LASTEXITCODE -ne 0) { throw "Test oracle changed" }
git status --short
git diff HEAD -- scoring.py
```

Expect both tests to pass, unchanged tests, and only scoring.py modified. Inspect the actual diff and reject unrelated changes. The tests are deliberately small and do not prove correctness for invalid inputs.

## 6. Compare providers
Repeat from a fresh starter copy using the other route. Record model/provider, CLI version, permission mode, actual tool calls, test result, changed files and elapsed time. One run per route is a rehearsal, not a benchmark.

## 7. Recovery
Keep the original repository unchanged. To repeat, create another isolated workspace using step 1. Do not use broad destructive Git commands.

## Evidence and limitations
Offline validation of the original v0.20 chapter 1 fixture: baseline 2 tests, one ZeroDivisionError; reference correction 2 passing tests; constant-zero negative control one assertion failure. The correction was tested outside Claude Code. No actual Claude Code, Ollama or PowerShell execution was performed in the validation environment. Do not present expected tool traces as observed results.

## References
- [Claude Code quickstart](https://code.claude.com/docs/en/quickstart)
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Ollama Claude Code integration](https://docs.ollama.com/integrations/claude-code)

Check installed-version compatibility before rehearsal.
