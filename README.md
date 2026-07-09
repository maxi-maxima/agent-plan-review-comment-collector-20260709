# agent-plan-review-comment-collector-20260709

Collects structured review comments from AI agent plan files and turns them into a concise action report.

## Pain point
Teams now review coding-agent plans before execution, but feedback is scattered across Markdown comments, TODOs, and risk notes.

## Why now
GitHub Trending and developer discussions show visual agent-plan review and agent handoff workflows moving into daily engineering practice.

## Install and run

```bash
python -m unittest discover -s tests
python -m src.agent_plan_review_comment_collector_20260709 sample.md --json
```

## Example input

```text
TODO: add smoke test
RISK: migration has no rollback
Can this run offline?
```

## Example output

```json
{"summary":{"total":3,"ready_to_run":true},"comments":[...]}
```

## Roadmap
- Support GitHub PR review export
- Add severity trend charts
- Generate agent-specific rework prompts

## License
MIT
