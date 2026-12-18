# 08 — Plugins and distribution

Adapted from Chapter 8 Plugins and playbook L17. The original reference bundles a manual review Skill and read-only security reviewer. This increment preserves that scope and adds a local marketplace and independent inventory checks. No executable hooks, MCP, mods, credentials or dependencies. Packaging is not a sandbox.

## Setup
From repository root, PowerShell:
```powershell
$source = (Resolve-Path examples/08-plugins).Path
$market = Join-Path $source marketplace
$plugin = Join-Path $market plugins/quality-review
$lab = Join-Path ([IO.Path]::GetTempPath()) ("claude-plugin-" + [guid]::NewGuid())
New-Item -ItemType Directory $lab | Out-Null
Copy-Item examples/07-orchestration/starter/* $lab
Copy-Item examples/06-mcp/starter/authority.py $lab
python -B "$source/verification/check_package.py" -v
if ($LASTEXITCODE -ne 0) { throw "Package checks failed" }
claude --version
claude plugin validate --help
claude plugin validate $plugin --strict
if ($LASTEXITCODE -ne 0) { throw "Plugin validation failed" }
claude plugin validate $market
if ($LASTEXITCODE -ne 0) { throw "Marketplace validation failed" }
Set-Location $lab
```
If installed CLI lacks strict validation, record version and use documented supported flags; inspect warnings. Use disposable profile, no unrelated extensions or secrets. Review source and record Git revision plus inventory hashes. Hashes are fingerprints, not signatures. Do not give the agent access to the independent verifier or package editing task.

## A — Local load
Start native Claude: claude --plugin-dir $plugin --permission-mode default. Inspect /plugin, /skills and /agents where supported. Invoke /quality-review:review. Expected: fail-open finding, exact evidence, no edits, no claim tests ran. Explicitly ask for the plugin security reviewer in a separate turn; record actual worker identity. Skill does not automatically delegate. Exit and restart without --plugin-dir; confirm namespaced Skill absent in clean profile. Compare filesystem hashes/diff independently. Local Ollama route: verify launcher supports forwarding --plugin-dir and selected local model before using; no parity assumption.

## B — Local marketplace (optional persistent configuration)
Only in a dedicated disposable Claude profile with no preexisting marketplace or plugin of the same name. Record current plugin list. From lab:
```powershell
claude plugin marketplace add $market
claude plugin install quality-review@claude-code-learnings-lab --scope project
claude plugin list
claude plugin details quality-review
```
Check exit codes and effective inventory after each command. Marketplace registration modifies configuration even if plugin install is project scoped. Restart session without --plugin-dir, invoke same namespaced Skill. Never load both paths simultaneously. Inspect actual configuration changes. Cleanup after exit:
```powershell
claude plugin uninstall quality-review@claude-code-learnings-lab --scope project
claude plugin marketplace remove claude-code-learnings-lab
claude plugin list
```
Confirm no lab components remain in fresh session. Do not remove existing user plugins. Verify installed CLI syntax before use. No remote marketplace registration or publication.

## C — Negative controls and release governance
Run check_package.py; tests reject missing Skill, unexpected executable component inventory, escaping catalog source and expanded tool declaration. These are lab-specific checks, not a general plugin schema or security scanner. Review full content, not only frontmatter markers. Actual Claude validator and runtime activation are separate gates.
For an upgrade exercise, create a separate reviewed copy with a new version, compare source and inventory, validate, load in fresh disposable profile, then exit and load the original copy to rehearse rollback. Do not claim marketplace downgrade or cache behavior from local load. Production rollout requires immutable reviewed revision, dependency inventory, permission review, approval, staged deployment and tested rollback. A version string alone is not a pin. No automatic update experiment here.

## D — Decision and evidence
Compare standalone project Skill/agent vs packaged components using same fixture/model/prompt. Record namespace, actual activation, findings, context footprint if supported, hashes, changes and cleanup. No inference performance claim. Plugin is distribution; Skill is procedure; agent is role; hook is lifecycle action; MCP is external capability. Avoid packaging unstable single-project instructions.

## Sources reviewed 2026-12-18
- Supplied EPUB chapter 8 Plugins; playbook v0.21 L17; reference archive v0.20 ch08/review-plugin.
- https://code.claude.com/docs/en/plugins/overview
- https://code.claude.com/docs/en/plugins/manifest-reference
- https://code.claude.com/docs/en/plugins/create-marketplace

Static checks and runtime validation are separate. Actual Claude/Ollama activation, marketplace installation and rollback pending.
