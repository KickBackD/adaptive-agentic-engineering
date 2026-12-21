# ADR 0001 — Cross-harness interoperability

**Accepted · Foundational principle · Adaptive Agentic Engineering**

## Decision

The repository is the durable source of engineering truth. At a meaningful checkpoint, a fresh session in another supported harness must be able to recover the user's intent, understand the decisions already made, verify the current state and continue within the same authority boundaries.

A meaningful checkpoint occurs before transferring ownership, after a consequential decision, or when a work session ends with unfinished work. The guarantee applies to recorded checkpoints. Unrecorded in-session work may require recovery.

## Why this matters

Model availability, pricing, authentication rules and harness capabilities change independently. A provider change should require updating the affected integration without rewriting the engineering method. A second harness also gives the user a way to commission an independent review or supervise a different approach.

## Required behaviour

1. **Keep one authoritative contract.** Store shared working agreements, roles, quality gates and approval boundaries in versioned, human-readable files. Harness entry points such as `AGENTS.md` and `CLAUDE.md` should reference those files and contain only the instructions needed by that harness. Resolve conflicting instructions before proceeding with affected work.
2. **Persist enough context to resume.** Record intent, acceptance criteria, decisions and rationale, relevant changes, verification evidence, open risks and the next action. Link to existing artifacts instead of duplicating them. Keep credentials and sensitive material out of handoffs.
3. **Separate responsibilities from model names.** Define roles by their inputs, permitted actions and expected outputs. Keep provider selection, authentication and model routing in replaceable configuration.
4. **Preserve human authority.** The user owns intent, architectural direction and consequential approvals. A change of harness cannot expand an agent's authority. Review findings are proposals until accepted.
5. **Make capability gaps explicit.** Native hooks, skills and delegation are encouraged. If a required check depends on one harness, document an equivalent procedure. When no equivalent exists, pause the affected action, report the gap and continue independent work where safe.
6. **Coordinate writes.** Use one active writer per workstream by default. Concurrent reviewers may inspect the same state and return findings separately. Transfer write ownership explicitly before another harness edits the same work.

## Acceptance test

Run this test in both directions when adopting a harness or changing how shared instructions or state are loaded.

1. Choose unfinished work with a recorded decision, a verifiable change and a pending next step. Complete a [handoff](handoff.md) and release write ownership.
2. Start the receiving harness in a fresh session with repository access and no previous chat. Ask it to recover the task from the project entry point.
3. Compare its account of the goal, constraints, decision rationale, outstanding approvals and next step against the checkpoint. Have it inspect the actual working tree and report any discrepancy.
4. Have it run the documented check and, within its authority, perform the next step or identify the specific approval blocking it. Record the result and hand back control.

**Pass** when the receiver can do this without a conversation recap, skipped quality gate or unauthorized change. Record the harness pair, revision, evidence and gaps. A failed transfer identifies missing documentation or adapter behaviour to fix before claiming support.

## Consequences

Checkpoints and adapter tests add maintenance work. Keep records proportional to the task. Equivalent outcomes matter more than identical commands, model responses or native features.

The [operating decisions](operating-decisions.md) can change independently of this principle.
