# Decision jurisdiction and assurance

**Round 2 candidate under [ADR 0002](0002-decision-jurisdiction.md).** The [existing contract](decision-authority.md) remains active. This document grants no new access, spending, disclosure, delegation or execution rights.

## Two questions for each consequential effect

**May I decide or perform this action?** Identify the owner, scope and limits. **What must be demonstrated before proceeding or claiming success?** Identify the assurance required at the relevant boundary. Preparing a proposal, adopting it, changing live data and publishing results are distinct effects. Assess cumulative impact across related actions.

For routine work, answer these questions in context and report the relevant check and result. No scoring system, new form or recurring sign-off is required.

## Jurisdiction — who may decide?

Use the current request, [intent baseline](intent-contract.md), working mode, existing decisions and specific assignment. A change request normally delegates ordinary local implementation choices and verification. A request for analysis delegates analysis only. Read-only review remains read-only. A tool permission cannot enlarge the assignment.

| Boundary | How to interpret it |
| --- | --- |
| Inclusive | Act only within the listed permissions, targets and effects. An omitted action is outside this grant. |
| Exclusive | Choose methods freely inside the assigned domain, subject to exclusions, invariants and inherited limits. Silence outside the domain grants nothing. |
| Reserved | The user retains the decision. Check for explicit authorization already covering the commitment. |

Combine boundaries by domain. For example, a writer may choose any local implementation preserving a public API, run integration checks only on a named staging fixture and leave live rollout to the user. The choice of an implementation method does not authorize a new destination for data.

When a mode is unspecified, use the ordinary scope of the request and existing constraints. Do not infer unrestricted discretion or demand an exhaustive list for routine work. Explicit exclusions and inherited limits bind every grant. If instructions materially conflict, investigate safely and hold the affected effect until resolved.

## Decisions reserved for the user

- Change the intended outcome, scope, agreed architecture, mandated method or acceptance standard. Accept a known limitation on the user's behalf, waive a required check or expand an agent's authority.
- Make a financial commitment, start metered usage without an applicable allowance, exceed an agreed limit or enable automatic spending. Count consumption across workers against the same allowance.
- Disclose project material to a new recipient or provider, widen access, change trust boundaries or weaken a safeguard.
- Publish, send an external communication, deploy to a live environment, destroy user data or make a change that cannot be safely reversed within the assignment.

A previously authorized release, provider route or budget may already cover the action. Check the actual terms. A subscription, available credential, successful test, reviewer endorsement or silence supplies no additional permission. If approval is missing, describe the decision, target, consequence, alternatives, recommendation and what can continue. Ask once for the smallest unresolved choice. If declined, preserve the boundary and pursue an authorized alternative.

## Minimum assurance

This section determines **when** assurance is required. The [verification candidate](verification.md) defines **what evidence suffices**. Apply all relevant obligations, including explicit user and project requirements. These are decision conditions, not a fixed sequence of tasks. Agents choose suitable methods and may add checks within their grant. They cannot lower the minimum or incur unauthorized costs to meet it.

| Obligation | Trigger and point of reliance |
| --- | --- |
| Direct evidence | Support each result when claimed. A proportionate author check normally suffices for bounded local work. |
| Independent review | Before adopting a material shared change or when explicitly required. Assess intent, trade-offs, compatibility, failure cases and recovery. Preserve the original **clear** or **changes requested** verdict. |
| Independent verification | Before relying on an affected claim when any condition below applies. Verify the particular behaviour or safeguard at risk. |

Independent verification applies when any of the following holds.

1. An applicable instruction, decision or criterion requires it.
2. A shared change materially affects consumers. Exercise the affected boundary before adoption, even with a clear design review. A purely editorial correction carries no behavioural trigger.
3. Failure could cause serious harm such as loss of persistent data, disclosure or significant financial exposure. Verify safeguards before exposure. Demonstrate recovery safely when the decision depends on being able to reverse the harm.
4. A changed or removed check creates consequential, disputed or unresolved uncertainty about the ability to detect a relevant failure. Independently challenge that coverage before relying on it. Routine equivalent test maintenance with demonstrated coverage needs no extra approval.
5. Credible conflicting observations survive ordinary investigation and could change the conclusion. Obtain independent evidence and resolve the conflict before asserting success.

A writer may replace methods within jurisdiction while preserving mandated methods, protected safeguards and detection capability. Only the user can authorize lowering a required standard. If a replacement misses a known defect, restore detection or hold the claim. An independent opinion cannot turn inadequate evidence into a pass.

Review and verification may share a qualified non-author if each judgment has its own support. Neither grants authority. The table below concerns prerequisites for the specific next effect. Evidence of that effect is gathered afterwards.

## When a decision can take effect

| Authority for this effect | Required assurance | Permitted next action |
| --- | --- | --- |
| Present | Satisfied | Proceed within the grant and verify the actual effect. |
| Present | Pending or failed | Hold the dependent effect. Investigate or prepare an isolated revision within scope. |
| Missing | Satisfied | Evidence is reusable while current. Use an authorized alternative or obtain the missing decision. |
| Missing | Pending or failed | Stay within permitted analysis or preparation. Do not incur an unapproved cost or exposure to collect evidence. |

Where editing the target immediately activates a rule, prepare a separate candidate first. Test shared instruction changes in an isolated copy before activation. Preserve recoverable prior contents and apply the [two-way transfer test](0001-interoperability.md) for affected harness behaviour. A file hash identifies a snapshot but cannot restore it.

A reviewer returns findings without modifying shared work. The writer retains decisions within the assignment. Keep the original verdict intact and link later resolutions. Recheck affected portions and dependencies. Never count a waiver as passing evidence. Only the user may explicitly waive a requirement where permitted. An exception permits only the specified effect and leaves the underlying evidence status unchanged. Identify the exact exception, retained risks and any other gates still outstanding.

## Adapt, delegate and resume

A delegator selects boundaries by domain using the task, model capability on comparable work, clarity, containment and consequences. Reliable performance can support a broader future assignment. A successful run never expands the current one. If a test fixture turns out to be live, stop before mutation. A safe local substitute may let work continue without escalation.

Pass the objective, assigned domain, limits, assurance obligations and stopping condition to authorized workers. Workers return out-of-scope choices to the coordinator first. The coordinator can resolve them only within its own grant. Apply shared budget limits across workers. A change in model or harness calls for reassessing suitability, never an automatic increase in rights.

Before acting, check target, revision, cost, expiry and revocation. Stop pending effects on withdrawal and report any consequences already incurred. For divergence, follow [drift reconciliation](intent-drift.md). Surface only unresolved choices requiring the user's authority. Continue safe independent work.

For consequential work use the [intent template](intent-template.md) and [handoff](handoff.md). Keep the following distinct.

- **Jurisdiction** — owner, domain, inclusive permissions or exclusive limits, target, source, expiry and remaining allowance.
- **Assurance** — claim, required checks, timing, current evidence, reviewer verdict, unresolved exceptions and the condition for proceeding.

A receiver checks both against the current task. Do not replay consumed approvals or rely on stale evidence. Keep pending work isolated and identify any dependent conclusions as conditional.
