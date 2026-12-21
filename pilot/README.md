# Architecture pilot 01 — TTRPGP

**Experiment.** Can a fresh director turn a single architecture decision into a useful ticket and test plan without Damien repeating the design? Then can the existing team ship a verified change? These are separate outcomes.

Start Claude Code in C:\src\TTRPGP using the normal Claude subscription. No alternate inference route is required. The two installed skills are local, uncommitted additions. This folder holds their source copies. The [portable procedure](architecture-loop/LOOP.md) describes the Markdown exchange for a later OpenCode adapter.

1. Start with one current open issue. Example: `/architecture-loop 350`. The #349 intent lists buildLevel, respec, changeRemade and their checkBuild under #350. Check the actual issue and current ownership before proceeding. If already in progress, choose an unclaimed issue. Do not switch branches just to preview.
2. Address a focused question if raised. Repeat the same command with your direction appended. Review the resulting packet under `spikes/aae/output/350/`.
3. Start a fresh Claude session in the same checkout. Send only `/consume-architecture 350 preview`. Inspect intent-preview.md, plan-preview.md and feedback.md. An observable first ticket, preserved constraints and a credible test for each outcome without a verbal recap count as a successful transfer. Record any missing context. Correct only what impedes progress.
4. When ready to authorize the native one-issue workflow, start fresh and use `/consume-architecture 350 run`. This can change branches, create commits, update GitHub and open a PR. Use it only after the previous work is clear and prerequisites are met. Damien merges. Never run two directors in the same checkout.
5. Compare the real verification evidence with the outcome. Capture what the director reused, questioned or discarded and whether it needed extra prompting. Return feedback to the architecture loop only for a material gap.

These notes are ignored by Git. Keep a copy before cleaning the checkout or moving machines. Bring feedback.md and the related packet back to AAE for evaluation. No further framework review is a prerequisite for this pilot.
