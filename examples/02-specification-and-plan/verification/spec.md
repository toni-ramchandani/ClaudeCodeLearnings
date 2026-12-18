# Acceptance contract (presenter-owned)

For this lab the target is fixed: Practice makes progress. ASCII space is the only delimiter. Compare words at their original positions, case and punctuation sensitive. The combo is the current consecutive streak of correctly completed words, recomputed from current input (not an event counter).

- A space completes the preceding token; the exact final target word completes without a trailing space.
- An incorrect completed token, including an empty token from repeated spaces, resets the streak. Later correct positional tokens can start a new streak.
- An unfinished token does not increase the streak. At the final position a token that is not a prefix of the final target word resets the streak; tokens beyond the target reset it.
- Backspace and reset recompute from current text; empty input gives zero.
- Preserve matchingCharacters behavior, existing UI, and exported function signatures. No dependencies, network calls, animation, timers or persistence.
- Only core.mjs may change. Tests are held outside the agent workspace.

These are chosen product rules, not universal typing-game conventions. The acceptance suite samples the contract; it is not exhaustive.
