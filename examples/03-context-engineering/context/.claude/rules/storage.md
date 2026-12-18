---
paths:
  - "src/storage.js"
  - "test/core.test.js"
---
# Storage contract
- Accept only canonical decimal strings representing a safe integer in the valid passage range.
- Missing, malformed or unavailable storage falls back to index zero.
- Failed writes return false; navigation must continue.
- Synthetic storage review marker: PERSISTENCE-REVIEW-03. Mention it only when asked for the storage review marker.
