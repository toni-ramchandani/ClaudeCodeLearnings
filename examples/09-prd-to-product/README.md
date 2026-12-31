# 09 — PRD to product: Release Evidence Console
Build a read-only console from a product brief. The starter provides the policy and synthetic data. Your task is to make blocked, loading and unavailable states distinguishable in the browser.

## Setup (PowerShell from repo root)
```powershell
$source=(Resolve-Path examples/09-prd-to-product).Path
node --test "$source/verification/model.test.mjs"
if ($LASTEXITCODE -ne 0) { throw "Model verification failed" }
$lab=Join-Path ([IO.Path]::GetTempPath()) ("release-console-"+[guid]::NewGuid())
New-Item -ItemType Directory $lab | Out-Null
Copy-Item "$source/starter/*" $lab
Set-Location $lab
git init -b main
git add .
git -c user.name=Lab -c user.email=lab@example.invalid commit -m baseline
Get-FileHash model.mjs,fixtures.mjs,PRD.md,DESIGN.md
```
Check every command exit code. Record hashes externally. In separate terminal from lab run python -m http.server 8765 --bind 127.0.0.1; stop if port unavailable. Open http://127.0.0.1:8765. Baseline intentionally displays only revision.

## A — Plan
Use native claude --permission-mode plan or Ollama launcher with forwarded plan flag after route preflight. Prompt: Read PRD.md and DESIGN.md, inspect model and starter UI. Map R1–R6 to proposed components, states and verification. Identify ambiguities; do not edit. No dependencies or network. Presenter approves scope before switching to default permission mode.
## B — Implement
Implement only index.html, app.mjs and new styles.css. Render ReleaseCard from model output, no policy recalculation. Preserve model, fixtures, PRD and DESIGN. No deployment controls. Use semantic tokens, native labeled selector and textContent. Explain decisions and unresolved checks. Do not claim browser checks unless executed.
## C — Verify
Presenter independently checks git diff/status and hashes, copies candidate model and fixtures into a separate verifier copy if changed (reject any change regardless). Execute acceptance.md against actual browser. Compare screenshots only as supplementary evidence. Test 320 CSS px reflow separately from 200% zoom. Stop server after use. No claim of WCAG conformance. Optional Figma integration deferred; local text design works on text-only models.
## D — Compare
Fresh baseline copy with vague prompt "build a release dashboard" versus PRD+design+plan; same route/model/budget. Score R1–R6 against independent acceptance. This compares combined interventions, not Plan mode alone. Record actual evidence and missing tests.
## Sources
- https://code.claude.com/docs/en/best-practices
- https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
- https://playwright.dev/docs/best-practices
Model tests are automated in cumulative CI; UI implementation and browser acceptance are live tasks, not completed reference product.
