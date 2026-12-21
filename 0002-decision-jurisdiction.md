# ADR 0002 — Decision jurisdiction and adaptive autonomy

**Accepted architectural principle.** The [revised authority contract](decision-authority.candidate.md) awaits independent review. The [current contract](decision-authority.md) governs execution until adoption.

## Decision

Agents exercise judgment within delegated decision boundaries. The user owns intent, architectural direction and reserved commitments. Within their assignment, agents choose methods, experiment, correct mistakes and replan. Prescribe a procedure only when an explicit requirement or a specific risk makes the sequence itself important.

**Jurisdiction answers who may decide and act. Assurance answers what must be demonstrated before relying on the result.** Determine both for the effect in question. An agent can own an implementation decision while its adoption awaits independent evidence. A user can authorize an action without attesting that it works.

## Why separate them?

A reversible local experiment with immediate feedback can tolerate mistakes. A disclosure to a new provider cannot be undone by a later test. Prefer detection and recovery where failure is contained and visible. Prevent unauthorized or irreversible effects before they occur. Stronger evidence can justify a future grant of broader discretion. It never creates that grant.

## Boundaries by decision domain

- **Inclusive (allowlist).** Only the specified actions and effects are delegated. Use when the task is narrow, capability is uncertain or consequences are difficult to contain.
- **Exclusive (denylist within scope).** The agent chooses any method inside the assigned domain that respects exclusions, protected invariants and existing limits. Unassigned domains remain outside the grant.
- **Hybrid.** Combine the two by domain in the same assignment. A writer might freely refactor a parser, use only named test environments and have no authority to publish.

The boundary follows the effect across tools, models and workers. A new session must recover the applicable grant and outstanding assurance obligations under [ADR 0001](0001-interoperability.md).

## Adaptation

The delegator considers demonstrated capability on comparable tasks, novelty, clarity of intent, observability, reversibility, containment and potential harm. Model identity can inform this judgment but cannot confer rights. Favour broader discretion when errors are easy to detect and recover. Narrow the assignment when those conditions deteriorate.

An agent can restrict its own actions, increase checks or choose a safer route. Only a party with authority over the relevant boundary can grant more discretion within its own limits. User-reserved decisions stay with the user. Remove a self-imposed precaution when its reason no longer applies. Preserve required safeguards.

## Consequences and acceptance

Use ordinary language for routine tasks. Record unusual boundaries and material decisions once, alongside intent. Avoid accumulating mandatory steps for every past failure. Before adding a rule, identify the harm, explain why existing checks cannot catch it in time, and choose the least restrictive effective control.

A conforming implementation must permit all four combinations below.

| Jurisdiction | Ordinary assurance | Stronger assurance |
| --- | --- | --- |
| Broad within scope | Writer selects a local refactor and verifies unchanged output. | Writer chooses a shared parser design within existing architecture. Independent checks precede reliance by other consumers. |
| Narrow within scope | Reader inspects named files and cites the requested facts. | Operator rehearses only a named migration on a disposable copy. A separate verifier checks restoration before a recovery claim. |

Switching harnesses, passing a test or obtaining review clearance must never turn one combination into a broader grant. A missing review holds the dependent adoption decision while authorized isolated work can continue.
