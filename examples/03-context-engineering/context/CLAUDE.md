# Typing practice
- Never persist typed user input, including in logs or browser storage.
- Preserve the storage key typingLive.passage.v1; only the selected passage index may be persisted.
- No new dependencies or network requests without explicit approval.
- Run npm test before reporting completion and report actual results.
- For nontrivial changes, propose a plan first.
- Pure logic belongs in src/core.js, storage adapters in src/storage.js, browser event wiring in src/main.js.
- Synthetic team decision for this lab: use the label "Next passage", not "Skip".
