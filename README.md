# Claude Code Learnings

A release console shows four passing checks. One belongs to the previous revision. Can you find the defect and show why an incomplete repair still passes the original tests?

**[Start the live workshop](live/)** for the prompts, audience questions and setup. For a quick offline replay, run the following from the repository root with Python 3.12 and Node.js 22 or 24.

```sh
python live/lab.py replay
```

The replay runs three policies against two test suites. It needs no model, credentials or network. For the hands-on session, run `python live/lab.py prepare` to create a fresh sibling Git repository and follow the [two-terminal walkthrough](live/#1-prepare-a-clean-candidate).

## Practice labs

Start with 01–03 to practice investigation and context. Use 04–08 when you want to reuse a procedure or control access. Examples 09–13 extend the release case into browser acceptance, pull requests and recovery.

| Lab | Topic |
|---|---|
| 01 | [Execution model and agentic loop](examples/01-agentic-loop/README.md) |
| 02 | [Specification and Plan mode](examples/02-specification-and-plan/README.md) |
| 03 | [Context engineering](examples/03-context-engineering/README.md) |
| 04 | [Reusable engineering Skills](examples/04-skills/README.md) |
| 05 | [Hooks and lifecycle enforcement](examples/05-hooks/README.md) |
| 06 | [MCP and external capabilities](examples/06-mcp/README.md) |
| 07 | [Subagents, teams and worktrees](examples/07-orchestration/README.md) |
| 08 | [Plugins and distribution](examples/08-plugins/README.md) |
| 09 | [PRD to product](examples/09-prd-to-product/README.md) |
| 10 | [Testing and automated acceptance](examples/10-testing/README.md) |
| 11 | [Issue to PR](examples/11-issue-to-pr/README.md) |
| 12 | [Operational intelligence](examples/12-operational-intelligence/README.md) |
| 13 | [Durable orchestration](examples/13-durable-orchestration/README.md) |

## Evidence and limits

Use disposable workspaces, synthetic data and normal permissions. Inspect candidate code before running it. Keep credentials, private transcripts and personal settings out of Git. You can rehearse the interactive labs with Claude Code or a compatible Ollama route. Record the actual provider, model and CLI version for each trial.

Run `python -B verification/regression.py` from the root. Install the [Example 06 requirements](examples/06-mcp/starter/requirements.txt) in a separate environment and add `--mcp` for the stdio protocol probe. The harness checks intentional failures as well as repairs. It also runs the workshop replay and tests for workspace scope.

Check [Actions](https://github.com/toni-ramchandani/ClaudeCodeLearnings/actions) against your commit. The Chromium job tests two builds. It checks the Example 10 reference app, then prepares a fresh live console and applies the reference repair. Run the [browser checks](live/#5-record-exactly-what-passed) separately on your own candidate. A successful offline run cannot establish live Claude behavior, browser accessibility or release approval.
