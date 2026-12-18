# Release Evidence Console — read-only synthetic product
User: release engineer reviewing demo-r2. Goal: distinguish eligible evidence from blocked or unavailable evidence without authorizing deployment.
R1 Show exact candidate revision and four required checks: unit, integration, smoke, uat.
R2 Eligible only when every required check appears exactly once, has PASS and matches candidate revision. Missing, duplicate, unexpected, stale or nonpassing evidence blocks.
R3 Loading and unavailable are distinct from blocked; neither implies eligibility. Never substitute another revision.
R4 Display textual status and reasons, including stale revision identity. No approval, deployment, external services or persistence.
R5 Keyboard-operable scenario selector, visible focus, semantic headings/list/status, 200% zoom and 320 CSS px reflow without horizontal scrolling. No color-only meaning.
R6 Use local synthetic scenarios; label synthetic data. No external assets or dependencies.
Non-goals: authentication, production release policy, real CI ingestion, real release actions. Eligibility is not approval.
