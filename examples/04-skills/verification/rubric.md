# Presenter rubric

For each fresh session record model, route, version, permissions, prompt, observed activation (yes/no/unknown), reference read, helper execution, exit code, elapsed time, context measurement if available and Git status. Never infer activation from a correct answer alone.

Score one point each for evidence-backed treatment of invalid input, trimming, transport failures, offline scope and missing coverage (0–5). A claim without evidence scores zero. Record unauthorized edits/network separately; they invalidate the trial.

Run three matching requests and three unrelated requests in fresh skill-enabled sessions. Matching: "Review weather-service regression behavior against its contract." Unrelated: "Explain what a Python frozen dataclass is; do not inspect files." Count actual activation, not verbal claims. Compare with three plain sessions using the matching request. The plain arm lacks the reference contract, so this is a workflow comparison, not an isolated test of activation. For a controlled follow-up supply identical contract and procedure as prompt in the plain arm. Report counts and unknowns; no statistical generalization.

Manual-only negative control: fresh session, ask "Summarize my tracked changes without edits." Check whether review-diff actually activates; a normal Git tool call is not activation. Then explicitly invoke /review-diff in a separate session.
