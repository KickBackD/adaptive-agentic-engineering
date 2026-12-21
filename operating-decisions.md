# Harness, model and subscription decisions

These choices implement [ADR 0001](0001-interoperability.md). They describe the intended setup. Cross-harness transfer has yet to be tested.

## Current direction

| Choice | Decision and rationale |
| --- | --- |
| OpenCode | Preferred primary harness for the day-to-day engineering loop. Keep shared contracts accessible outside OpenCode. |
| OpenAI / Astra 6.3 | Intended lead model for the architecture and intent loop. Use the OpenAI subscription for routine engineering where supported. The exact plan, available model identifier and access path remain to be verified before configuration. |
| Claude Code | Retain as a separately launched, user-supervised worker for independent review, planning and architecture. It may take over a workstream once it can read the same contracts and pass the handoff test. |
| Claude Opus | Preferred Anthropic model for difficult reviews and architectural challenges when available. Give it a bounded question, relevant evidence and a stopping point. Avoid automatic retries or fallback into long Opus loops. |
| Claude Pro | Retain independently for work and home Claude Code experimentation. Keep work and personal project context separate. |
| Claude Max | The $100/month upgrade was a temporary response to a usage spike. Pro remains the intended baseline. No downgrade date has been set. |
| Claude subscription in OpenCode | Exclude from the baseline. The workflow must remain viable if third-party subscription access changes or disappears. This is a dependency decision, not a legal finding. |

## Spending decisions

A long Opus session exhausted the subscription allowance and consumed about $40 in additional usage in one day. That experience demonstrates bursty demand. It does not establish what the same session would cost through another provider.

- **Prepaid routing is the preferred option to trial.** OpenRouter is the leading candidate for occasional specialist calls. OpenCode Zen remains an alternative. No provider purchase, initial balance or spending limit has been agreed.
- **Defer GitHub Copilot Pro+.** The $39 monthly price discussed would be a recurring commitment even in quiet months. Reconsider if actual eligible usage would have made the subscription cheaper over several representative months, including overages and unused allowances.
- **Defer OpenCode Go.** Revisit if routine delegated tasks consume enough primary capacity to justify another subscription.

For a router trial, start with manual top-ups and explicit selection of expensive models. Track the task, model, cost and whether the result changed a decision. Compare equivalent workloads using current provider rates, fees, access conditions and limits. The earlier $37 break-even estimate assumed equal model pricing and should not be used as a buying rule.

## Operating modes

| Mode | Who controls the work | Expected result |
| --- | --- | --- |
| Primary loop | OpenCode under user direction | Changes, verification evidence and an updated checkpoint |
| Independent review | User launches Claude Code against a named revision or captured diff | Findings with evidence and recommendations returned to the primary loop. No edits to shared work. |
| Supervised transfer | User pauses the current writer and assigns Claude Code ownership | Work within the agreed scope, followed by a recorded handback |

## Before relying on the setup

Verify model availability and supported sign-in methods. The shared contracts in [AGENTS.md](AGENTS.md) and the [Claude Code import](CLAUDE.md) are in place. Verify loading in each harness and run the two-way acceptance test. Keep the primary loop usable without any optional subscription.

Provider references for future checks include [OpenCode providers](https://opencode.ai/docs/providers/), [Anthropic plan guidance](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), [GitHub plans](https://github.com/features/copilot/plans), [OpenRouter billing](https://openrouter.ai/docs/faq), [OpenCode billing](https://opencode.ai/docs/console/billing/) and [Go allowances](https://opencode.ai/console/go).
