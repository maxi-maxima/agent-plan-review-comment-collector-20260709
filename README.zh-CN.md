# agent-plan-review-comment-collector-20260709

把 AI Agent 执行计划中的评审意见、风险和待办收集成可执行报告。

## 解决的痛点
Teams now review coding-agent plans before execution, but feedback is scattered across Markdown comments, TODOs, and risk notes.

## 为什么现在值得做
GitHub Trending and developer discussions show visual agent-plan review and agent handoff workflows moving into daily engineering practice.

## 安装与运行

```bash
python -m unittest discover -s tests
python -m src.agent_plan_review_comment_collector_20260709 sample.md --json
```

## 示例输入

```text
TODO: add smoke test
RISK: migration has no rollback
Can this run offline?
```

## 示例输出

```json
{"summary":{"total":3,"ready_to_run":true},"comments":[...]}
```

## 路线图
- Support GitHub PR review export
- Add severity trend charts
- Generate agent-specific rework prompts

## 许可证
MIT
