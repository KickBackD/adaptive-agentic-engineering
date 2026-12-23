# Adaptive Agentic Engineering

**Cross-harness interoperability is a foundational architectural principle.** A person should be able to switch coding tools at a meaningful checkpoint and continue the work without reconstructing a conversation.

## AAE Kit

The [AAE Kit](kit/README.md) plans, installs, checks and rolls back the two pilot skills in a compatible checkout. The [implementation plan](workstreams/kit/plan.md) covers independent review and preview comparison. [ADR 0003](0003-kit-and-hub.md) explains why the Hub experiment follows the Kit.

## The engineering loop

The [reference model](engineering-loop.md) follows one outcome from a fresh start through verification and handback. Each role gets the context needed for its next decision. Jurisdiction determines who may act. Assurance determines when someone else can rely on the result.

The [article evaluation](workstreams/loop/evaluation.md) explains the design choices. The [architecture pilot](pilot/README.md) has an optional [read-only preview observer](pilot/observer/README.md) with a worked example. No shared rules or installed skills change through this experiment.

## Decisions and contracts

- [ADR 0001 — Cross-harness interoperability](0001-interoperability.md) defines what must survive a switch and how to test it.
- [ADR 0002 — Decision jurisdiction and adaptive autonomy](0002-decision-jurisdiction.md) separates permission to act from evidence needed for reliance. The [round-two review](reviews/round-2/opus-review-round-2.md) requested changes to the [authority draft](decision-authority.candidate.md) and [verification draft](verification.md). The current authority contract remains active.
- [Operating decisions](operating-decisions.md) records the current harnesses, model roles, subscription choices and open questions.
- [Intent contract](intent-contract.md) defines how to capture, refine, preserve and validate the outcome. Use the [intent template](intent-template.md) for durable workstreams.
- [Intent drift detection and reconciliation](intent-drift.md) explains when to self-correct, replan or ask the user for a decision.
- [Autonomy and decision authority](decision-authority.md) defines independent action, review before adoption and decisions reserved for the user.
- [Verification, evidence and quality gates](verification.md) has been revised for round 2. See the [independent review packet](reviews/round-2/first-pass.zip) and, after the first pass, the [writer reconciliation](reviews/round-2/reconciliation.md).
- [Handoff template](handoff.md) captures the minimum context needed to resume work.

Start with the decision record when adding a harness. Update the operating decisions when changing a provider, model or plan. A change to the principle itself warrants a superseding decision record.

## Shared working contracts

Edit [AGENTS.md](AGENTS.md) to change the shared rules. OpenCode reads it directly. [CLAUDE.md](CLAUDE.md) imports it with `@AGENTS.md`. This arrangement works on Windows without symlinks. Keep model selection and local permissions outside the shared rules.

The contract covers intent and authority, working modes, write ownership, verification and handoff. A new harness should load the same file through its native mechanism. Keep any harness-specific additions limited to how that harness performs the work.

For example, a reviewer can inspect a captured change while the original writer retains ownership. To switch writers instead, the outgoing writer records the checkpoint in `workstreams/<name>/handoff.md` and stops editing. The receiving session can start with this prompt.

> Resume the named workstream from its checkpoint. Before editing, report the goal, last decision, ownership, any mismatch with the working tree and the next permitted action.

To check loading, start fresh sessions at the project root and ask each to identify the working modes and checkpoint location without prompting it with the file names. Inspect Claude Code's `/memory` if the import is missing. Check project discovery and instruction settings if either harness misses the rules. Then run the two-way test in ADR 0001. Loaded instructions guide behaviour. They do not enforce file permissions or lock a workstream.

See [OpenCode rules](https://opencode.ai/docs/rules/) and [Claude Code project instructions](https://code.claude.com/docs/en/memory).
