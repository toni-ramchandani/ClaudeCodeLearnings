# Phase 14 — stabilization pass 1
Baseline 6ac4803109554f7877c469f7f4d0db71e38af9a5; workflow 50275366940 reported success.
Scope: recursive inventory, CI, selected sources in 05 and 08–13; not exhaustive source or runtime audit.
- AUD-01: duplicate or extra frontmatter declarations accepted by marker check. Replace with exact restricted header contract and two negative controls. Not general YAML validation.
- AUD-02: hook resolved-path policy lacks lexical alias protection; open, needs Windows and symlink tests. Not an OS sandbox.
- AUD-03: mutable action tags; open.
- AUD-04: npm lockfile absent; open.
- AUD-05: telemetry schema incomplete; open.
- AUD-06: supervisor receipts and authenticated approval absent; open, simulator only.
- AUD-07: add concurrent local reservation test; not distributed correctness.
- AUD-08: actual Claude/Ollama/PowerShell rehearsal pending.
New tests awaiting CI. No claim of live readiness. Reference documentation to revalidate: https://code.claude.com/docs/en/hooks and https://code.claude.com/docs/en/plugins-reference and https://docs.github.com/en/actions/reference/security/secure-use .

## Workshop follow-up

The workshop regression now asks Node for TAP output explicitly. The previous marker checks could misread Node 24's default output. The local replay tests an incorrect UAT-only fix against both the original and challenge suites.

AUD-02 now checks normalized and resolved names. A second test covers a link from a protected path to an ordinary target where link creation is available. Filesystem race conditions and platform-specific aliases remain outside the exercise. AUD-03 through AUD-06 and AUD-08 remain separate follow-ups. Refer to the current commit's Actions runs for hosted results.
