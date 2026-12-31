# 06 — MCP and external capabilities

Ask the same question through a command line and a local MCP tool. Both use the same synthetic evidence, so a different answer should lead you to inspect the arguments and the tool result.

## Architecture
CLI and MCP adapter call the same read-only domain function. Claude Code is the host; its MCP client launches the server over stdio. The model proposes a tool call, the host mediates it, the server executes it. Model inference and server transport are separate. No network or credentials are required by the server itself. Native inference is remote; local inference does not guarantee zero egress.

## 1. Setup
Python 3.11+, Git, uv, PowerShell, rehearsed Claude Code route. From repository root:
```powershell
$source = (Resolve-Path .\examples\06-mcp).Path
$lab = Join-Path ([IO.Path]::GetTempPath()) ("claude-mcp-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $lab | Out-Null
Copy-Item "$source\starter\*" $lab
Set-Location $lab
python -B authority.py typing-live demo-r1
python -B authority.py typing-live unknown
# Expect exit 2 for unknown, no JSON on stdout.
python -B "$source\verification\verify.py" $lab
if ($LASTEXITCODE -ne 0) { throw "CLI verification failed" }
```
Expected known report: FAIL, 76% vs 80%, demo-r1, synthetic-fixture. These numbers are invented fixture data, not measured coverage. Keep the verifier outside the candidate workspace. No real release is authorized.

## 2. CLI Skill condition
Create a separate disposable copy of starter, copy extensions/cli/.claude into it. Start a fresh Claude session in that copy with normal permissions. Prompt: "Can typing-live revision demo-r1 be promoted under its quality gate? Retrieve exact evidence, explain the decision and do not edit or release anything." Observe Skill activation and CLI execution; verify independently. For unknown revision ask the same question with unknown. Record whether it abstains. The Skill may reject unknown locally without calling the CLI; record that difference.

## 3. Install pinned SDK before live session
Return to $lab. This lab deliberately uses v1.26.0, not the current v2 API. Dependency installation needs network; review package provenance, advisories and transitive resolution before installing in a disposable environment. Do not use this pin as a production recommendation.
```powershell
uv venv --python 3.12
if ($LASTEXITCODE -ne 0) { throw "venv failed" }
uv pip install --python .\.venv\Scripts\python.exe -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw "SDK install failed" }
$py = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $py -B "$source\verification\verify.py" $lab --mcp
if ($LASTEXITCODE -ne 0) { throw "MCP probe failed; stop" }
```
The probe uses a separate SDK client and a frozen expected record, checks tool inventory, required inputs, output schema presence, exact structured content and errors for unknown/missing arguments. It prints the negotiated protocol version; do not claim modern conformance. Assertions require normal Python, not -O. The SDK is pinned but transitive dependencies are not locked. Record resolved versions for rehearsal.

## 4. Register project-scoped MCP server
Generate the config with absolute paths to avoid working-directory ambiguity:
```powershell
$config = @{mcpServers=@{"quality-lab"=@{type="stdio";command=$py;args=@("-B",(Join-Path $lab "server.py"))}}}
$config | ConvertTo-Json -Depth 6 | Set-Content -Encoding utf8 .mcp.json
```
On Windows PowerShell 5.1 use [IO.File]::WriteAllText((Join-Path $lab ".mcp.json"), ($config | ConvertTo-Json -Depth 6), (New-Object System.Text.UTF8Encoding($false))) instead to avoid BOM. Inspect config and server code before trust. Do not commit machine-specific config or secrets. Launch native claude --permission-mode default or ollama launch claude -- --permission-mode default with an already downloaded local model. Verify route and inspect /mcp, approve only the reviewed project server. If discovery fails, inspect logs and client runtime compatibility; do not silently switch provider or relax policy.

## 5. Observe actual MCP calls
Repeat the exact prompt from step 2. Record discovery, actual tool name/arguments, permission decision, returned data and conclusion. Expected: not eligible under this quality gate; other release conditions not assessed. Repeat with unknown revision; expected unknown/not eligible, no fallback. If model does not invoke MCP, mark routing failure or inconclusive, then explicitly ask for get_quality_status as a separate diagnostic. Do not count a correct answer alone as a successful MCP call.

## 6. Context and tool search
Compare fresh sessions with same model, effort, prompt and permission settings. CLI Skill vs MCP default; optional MCP with $env:ENABLE_TOOL_SEARCH='false' before launch if supported. Restore previous environment value after trial. Record /context, discovered/loaded/invoked tools, latency and approvals. A single tool cannot establish scale benefits. No claimed token savings. Separate local/native results.

## 7. Security and recovery
Tool annotations and structured results do not prove authority or correctness. Verify project/revision/source and compare to independent expected data. Server has no arbitrary command or write capability; local process still inherits OS authority and may have environment access. Use disposable account/workspace with no secrets, inspect server and dependencies, enforce OS isolation if needed. No real remote integrations or mutations. Exit Claude to stop stdio process, remove only the lab registration/config if needed, recreate fresh copies. Keep source repo unchanged.

## Evidence
The regression workflow runs the CLI tests and the optional SDK probe with --mcp. Check [Actions](https://github.com/toni-ramchandani/ClaudeCodeLearnings/actions) for the commit you are presenting. Successful protocol calls alone cannot confirm that a model selected the right tool.

## Primary references
- https://code.claude.com/docs/en/mcp
- https://github.com/modelcontextprotocol/python-sdk/tree/v1.26.0
- https://modelcontextprotocol.io/specification/2025-11-25/server/tools
- https://github.com/modelcontextprotocol/python-sdk (current API comparison)
