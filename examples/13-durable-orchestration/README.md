# 13 — Durable orchestration
Extends playbook A01/L27/L28 and the ch11 bounded-loop reference. This is a deterministic local supervisor simulator, not a Claude SDK wrapper or a production workflow engine. The four-check contract is reused from Example 09; evidence is synthetic and supplied by trusted presenter, not actual test receipts.
## Run
From repository root:
```powershell
python -B examples/13-durable-orchestration/verification/test_supervisor.py -v
python -B examples/13-durable-orchestration/starter/demo.py
```
State: draft -> planned -> running -> verified -> approved; running -> blocked -> running or exhausted. SQLite BEGIN IMMEDIATE serializes transitions. Run creation is idempotent for same identity and limits; conflicting identity rejected. Reserve one synthetic unit before dispatch; no refund. Reopening DB preserves unresolved reservation; do not retry automatically. Presenter reconciles effects then abandons attempt. Old completion rejected. Revision immutable per run; new revision requires new run ID. Approval is simulated state only, not authenticated human identity.
## Live exercise
Run demo, then ask Claude in plan mode to inspect supervisor.py and explain the failure window between reservation and completion, stale attempt rejection, and why timeout is not proof of no side effects. Do not edit the supervisor. Ask for a design of a bounded worker adapter with process-tree cancellation, external verifier, immutable artifact digest and authenticated approval. Compare with Example 11 headless advisory invocation. Do not execute real unattended workers in this lab.
## Economics
Synthetic units are reservations, not tokens or dollars. For actual experiments record all attempts and total measured cost divided by independently verified successes; zero successes means undefined. Never infer real spend from this simulator.
## Production gaps
No worker dispatch, timeout, process isolation, evidence persistence, audit event log, authenticated actors, real artifact hashes, distributed leases, cancellation, external idempotency or release effects. SQLite state is not tamper-proof. Abandon requires external reconciliation, not enforced by code. Same revision is a synthetic label, not an immutable Git SHA. No actual Claude/Ollama invocation. Do not use as release authorization.
## Sources
https://www.anthropic.com/engineering/building-effective-agents
https://docs.python.org/3/library/sqlite3.html
https://code.claude.com/docs/en/headless
