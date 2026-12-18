# 10 — Evidence-driven TDD and browser acceptance
Chapter 10 describes a production-only startup failure despite green tests. This lab applies the same evidence-governance lesson to Example 09, not a reproduction of that incident. A stale-revision defect is intentionally introduced. Independent tests remain in the presenter checkout. Reference UI is supplied separately; never copy it into the agent's workspace before the task.
## Offline red/green/mutation
From repo root: node examples/10-testing/verification/check.mjs. It runs the exact Example 09 oracle against a stale mutant, corrected model, missing-UAT mutant and always-deny mutant. Expected red is not infrastructure failure. The prior oracle independently enumerates four required checks. No LLM required.
## Live TDD (PowerShell)
Create disposable candidate from Example 09 starter, overwrite model.mjs with Example 10 starter/model.mjs. Initialize Git and record hashes of fixtures/PRD/design. Copy the prior verification folder into a separate presenter-owned directory alongside a copy of candidate starter (tests import ../starter). Run node --test on the external model.test.mjs. Confirm stale failure. Ask Claude in plan mode to diagnose without edits; approve only model.mjs change. Prompt: restore exact revision comparison; do not weaken tests or alter fixtures. Run external oracle against fresh copy of candidate. Then implement presentation per Example 09. No agent access to presenter verifier or reference UI; separate OS permissions needed for actual enforcement. Agent-authored tests are supplemental, not acceptance oracle. Compare hashes and diff.
## Browser verification
From repo root in PowerShell:
```powershell
$lab=(Resolve-Path examples/10-testing).Path
$source=(Resolve-Path examples/09-prd-to-product/starter).Path
$env:LAB_APP=Join-Path ([IO.Path]::GetTempPath()) ("release-uat-"+[guid]::NewGuid())
Copy-Item $source $env:LAB_APP -Recurse
Copy-Item "$lab/reference/*" $env:LAB_APP
Add-Content "$env:LAB_APP/index.html" '<link rel="stylesheet" href="styles.css">'
Set-Location "$lab/verification"
npm install --ignore-scripts
npx playwright install chromium
npx playwright test
```
Check each exit code. Reference uses corrected Example 09 model. For live candidate set LAB_APP to reviewed candidate directory instead. Browser tests define an explicit presentation contract: heading Candidate: demo-r2, status Eligibility: state, list items check: status (revision). Share this contract before implementation. Test six scenarios, keyboard transition and narrow viewport. Server binds loopback, refuses existing server via config, serves allowlisted files only. Browser tests abort external requests but do not prove no attempted external requests. Manual focus visibility, zoom, full accessibility and absence of all release actions remain required. Chromium only. Package version pinned, transitive lock pending. Browser install requires network. No production data.
## Evidence layers
Unit: deterministic policy. Integration: existing MCP SDK probe in Example 06 (separate authority, not console ingestion). Smoke: Playwright starts local server and navigates actual page. Automated acceptance: visible state transitions. Human UAT: presenter validates usability and approves requirements, not replaced by browser tests. No production-profile integration claim. Review diff, verify protected files and retain traces locally; do not publish secrets.
## Sources
https://playwright.dev/docs/best-practices
https://playwright.dev/docs/test-webserver
https://code.claude.com/docs/en/best-practices
