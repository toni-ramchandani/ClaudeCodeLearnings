# Claude Code Learnings

Practical, evidence-driven tutorials for Claude Code, from the agentic loop to advanced engineering workflows.

## Examples

| ID | Topic | Status |
|---|---|---|
| 01 | [Execution model and agentic loop](examples/01-agentic-loop/README.md) | Offline fixture verified; Claude runtime rehearsal pending |
| 02 | [Specification and Plan mode](examples/02-specification-and-plan/README.md) | Offline acceptance tests verified; runtime rehearsal pending |
| 03 | [Context engineering](examples/03-context-engineering/README.md) | Offline reference verified; runtime rehearsal pending |
| 04 | [Reusable engineering Skills](examples/04-skills/README.md) | Offline fixture and helper verified; runtime rehearsal pending |
| 05 | [Hooks and lifecycle enforcement](examples/05-hooks/README.md) | Cumulative CI passed; runtime pending |
| 06 | [MCP and external capabilities](examples/06-mcp/README.md) | Cumulative CI passed including SDK probe; runtime pending |
| 07 | [Subagents, teams and worktrees](examples/07-orchestration/README.md) | Cumulative CI passed; runtime pending |
| 08 | [Plugins and distribution](examples/08-plugins/README.md) | Cumulative CI passed; runtime pending |
| 09 | [PRD to product](examples/09-prd-to-product/README.md) | Model CI passed; UI live task |
| 10 | [Testing and automated acceptance](examples/10-testing/README.md) | Offline and Chromium CI passed; runtime pending |
| 11 | [Issue to PR](examples/11-issue-to-pr/README.md) | Cumulative CI passed; runtime pending |
| 12 | [Operational intelligence](examples/12-operational-intelligence/README.md) | Cumulative CI passed; runtime pending |
| 13 | [Durable orchestration](examples/13-durable-orchestration/README.md) | Published; CI and runtime pending |

All 13 examples published. Full runtime rehearsal remains pending.

## Working convention

Use disposable local workspaces, normal permission prompts, synthetic data and independent verification. Never commit credentials or session transcripts. Ollama is the primary rehearsal route; native Claude is the alternative. Compatibility is measured, not assumed.

## Regression verification

Run `python -B verification/regression.py` from the repository root. Install Example 06 requirements and add `--mcp` for protocol verification. Intentional red starters are checked as negative controls, not treated as passing applications. See [Actions](https://github.com/toni-ramchandani/ClaudeCodeLearnings/actions) for commit-specific results. Runtime rehearsal remains separate.
