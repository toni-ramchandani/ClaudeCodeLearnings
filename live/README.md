# Four passing checks. Would you trust this release?

The console marks `demo-r2` eligible. Its UAT result belongs to `demo-r1`. Your job is to use Claude Code to find where identity gets lost, review a one-file repair and challenge the tests before you sign off.

This is a synthetic, read-only product. The release labels belong to its data. The real Git commit identifies the code you tested. Keep those identities separate.

## Before going live

Use a disposable environment without credentials or production data. Install Git, Python 3.12 and Node.js 22 or 24. Run from the repository root. The replay requires no packages, model or network.

```sh
python --version
node --version
git --version
python live/lab.py replay
```

Replay compares three predetermined policies. Keep the output out of view until the audience has voted. For the interactive part, verify `claude --version`, authentication and effective permission mode in advance. If using [Ollama](https://docs.ollama.com/integrations/claude-code), rehearse that route separately. Record the actual provider and model. If routing, authentication or feature support differs, use replay and label it as an offline demonstration.

## Run of show

| Minutes | What to show | Audience decision |
|---|---|---|
| 0–5 | Show the four records before the code. | Would you accept the release? Name the deciding field. |
| 5–16 | Trace the stale fixture in Plan mode. | Does the UI or the policy own this bug? |
| 16–31 | Make one change and run the public probe. | Which input would disprove the fix? |
| 31–43 | Compare the original and challenge suites. | What does the UAT-only patch miss? |
| 43–56 | Review with the skill and a fresh reviewer. Compare a hook with an MCP lookup. | Which decisions belong in code? |
| 56–67 | Check the committed revision. Investigate a missing record and a restart. | Which evidence survives a new commit? |
| 67–75 | Try a different product rule and take questions. | What must you clarify before coding? |

For a shorter broadcast, keep the first 43 minutes and the commit check. Leave extension labs for the replay audience.

## 1. Prepare a clean candidate

In terminal A, from the repository root, run each command separately.

```sh
python live/lab.py prepare
python live/lab.py check
```

The first command creates a **new sibling directory** called `q11` with its own local Git history and no remote. Save the printed base SHA. If it already exists, choose a fresh path with `--lab ../q11-next` on every workshop command and adapt the path below. No reset or overwrite is necessary.

The starter check exits 1. Look for exactly two failures in the original suite and four in the challenge suite. A syntax error, missing tool or different count is a setup problem. This verifier executes candidate JavaScript with your permissions. Review code first and isolate untrusted work at the OS level. Separate folders alone do not block access.

Optional browser view in a third terminal from the repository root:

```sh
python live/lab.py serve
```

Open [the local console](http://127.0.0.1:8766/). The selected stale scenario initially shows eligible. Use Ctrl+C to stop the server. If the port is occupied, keep the other process intact and use the console output from the public probe.

## 2. Investigate before editing

In terminal B, starting at the same repository root:

```sh
cd ../q11
node probe.mjs
claude --permission-mode plan
```

Expect the public probe to fail on the stale scenario. Inspect the workspace and its project instructions before granting trust. Use a dedicated profile without unrelated integrations. Keep the verification directory outside the agent's assigned work. In Claude Code:

> Read issue.md, spec.md and PRD.md. Trace the stale scenario from fixtures.mjs through releaseCard to the UI. Cite the first line where the result diverges from the rule. Predict both probe outputs. Show a one-file plan and wait. Do not edit or run commands.

Look for the first wrong decision in model.mjs. If Claude proposes changing the display, ask what a second client of releaseCard would receive. Confirm that the working files are unchanged with `git status --short` and `git diff HEAD` from another terminal in the candidate. Plan mode is a review step. Keep normal permission controls in place.

## 3. Implement and try to disprove it

Approve a specific plan, then use a supervised editing mode. Check permissions on the installed version. Give Claude this request:

> Change only model.mjs. Each required check must appear exactly once, pass and match the candidate revision. Preserve the observed revision when blocking a stale row. Keep loading and unavailable distinct. Run node probe.mjs if permitted. Show the diff and stop before committing.

Inspect with `git diff HEAD`, `git diff --check HEAD` and `git status --short`. Reject unrelated changes. The public probe covers only the positive example and the stale UAT decision.

Ask chat for a one-field counterexample before revealing the answer. In terminal A:

```sh
python live/lab.py check
python live/lab.py replay
```

The first command tests the working candidate. Replay uses temporary copies and never edits that candidate. Even if Claude produces the right answer first, use the deliberately narrow patch to examine how the original tests could mislead a reviewer. Never attribute that patch to a model run.

| Policy | Original tests passed | New tests passed |
|---|---:|---:|
| Starter | 9/11 | 2/6 |
| Revision comparison for UAT only | 11/11 | 3/6 |
| Revision comparison for every check | 11/11 | 6/6 |

The six tests vary the stale check over all four names, reverse matching rows and substitute a duplicate for a missing result. They also change the revision labels. These are finite examples. A passing score does not prove the policy correct for every input.

## 4. Ask for an independent explanation

In the candidate, run `/review-release` to request a manual review. Then start a fresh session in the same candidate and ask:

> Use the evidence-reviewer subagent to find one input the public probe misses. Return its prediction and supporting line. Do not edit files or execute commands.

Check that the named agent actually ran. Its tool list is Read, Grep and Glob. If unavailable, make a separate manual review and label the difference. A convincing objection needs a reproducer. For live extensions, see [hooks](../examples/05-hooks/), [MCP](../examples/06-mcp/), [worktrees and teams](../examples/07-orchestration/) and [plugins](../examples/08-plugins/). Each uses its own disposable setup.

## 5. Record exactly what passed

In terminal B, after leaving Claude Code, inspect the full diff and compare the original base against the SHA you saved. Stop on an unexpected file or nonzero exit. Only the presenter commits.

```sh
git rev-parse main
git status --short
git diff --check HEAD
git diff HEAD
git add model.mjs
git diff --cached
git -c user.name=Lab -c user.email=lab@example.invalid commit -m "Check each result against the candidate revision"
```

Back in terminal A:

```sh
python live/lab.py check --committed
```

The command requires a clean worktree, checks the file list against local main and reads the policy from the printed commit. It rejects extra files, including local settings. Inspect unexpected changes. If the session created settings, preserve them separately and start clean if needed. The command does not authenticate the local baseline or run a browser. Use [the review template](../examples/11-issue-to-pr/pr-template.md) to record the results.

Refresh the browser after editing. Stale must show **blocked** and **uat: Stale (demo-r1)**. Select eligible and confirm the old revision disappears. Check loading, unavailable, missing and failed separately. For automation use [Example 10](../examples/10-testing/) with LAB_APP pointing to the reviewed q11 directory. Report the browser, CI and human review separately. This exercise never pushes, merges or deploys.

## 6. Change the question

Run `python examples/13-durable-orchestration/starter/demo.py`. A restart leaves the first reservation running. Determine whether any external effect occurred before a retry. The simulator uses synthetic units and trusted input.

For a take-home exercise, [Example 02](../examples/02-specification-and-plan/) asks when a typed word counts. Predict the result of deleting a space before looking at the contract. Bring back one input, one expected result and a reason the original tests might miss it.

## Sources and further practice

- [Claude Code team workflow tips](https://support.claude.com/en/articles/14554000-claude-code-power-user-tips) and [Claude Code best practices](https://code.claude.com/docs/en/best-practices) cover planning and verification.
- [Anthropic on evaluating agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) separates the conversation from the observable outcome.
- [GitHub workflow events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) distinguishes PR head and merge revisions.
- [Shen and Tamkin](https://arxiv.org/abs/2601.20245) study skill formation during an unfamiliar coding task. [Cemri et al.](https://arxiv.org/abs/2503.13657) classify failures across multi-agent systems.
- [Brown and Wilson](https://doi.org/10.1371/journal.pcbi.1006023) discuss live coding and learner predictions. [YouTube Help](https://support.google.com/youtube/answer/2524549) explains polls and live Q&A.
