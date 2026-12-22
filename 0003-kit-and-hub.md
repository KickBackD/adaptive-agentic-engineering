# ADR 0003 — Deliver the Kit first and test the Hub next

**Direction accepted by Damien.** The [request and scope](workstreams/kit/intent.md) establish the sequence. The [bootstrap plan](workstreams/kit/plan.md) proposes the first implementation. No installation, shared rule change or Hub deployment follows from this record.

## Context

The [TTRPGP pilot](pilot/README.md) already exchanges a design packet and feedback between fresh sessions in one checkout. Its two local skills depend on project-specific paths, roles and templates. Copying those files by hand makes subsequent configuration and updates difficult to reproduce. Moving architecture into another repository at the same time would make it hard to tell whether setup or context transfer caused a failure.

## Decision

Build a reusable, versioned AAE Kit. Start by configuring the existing TTRPGP workflow in place. Use the same configuration model for a future new-project template. Keep the [engineering loop](engineering-loop.md) usable in one repository without a Hub.

| Owner | Maintains | Checks at use |
| --- | --- | --- |
| AAE Kit | Portable procedures, templates, configuration definitions, harness adapters and setup checks | Supported versions, required capabilities and local differences |
| Product Hub, when present | Product intent, system decisions, component relationships, cross-repository dependencies and integrated acceptance | Source revisions, affected interfaces and evidence for the whole outcome |
| Component repository | Local instructions, implementation decisions, current code, tests, native tickets, plans and delivery evidence | Actual checkout, issue, ownership, prerequisites and authority |

Keep product knowledge separate from the reusable Kit. A Hub indexes component evidence with paths and revisions. Component maintainers resolve discrepancies about implementation. Changes to product intent or architectural direction return to Damien.

## Configuration and distribution

A template gives new projects a starting layout. Existing projects need a way to inspect and apply the same capabilities selectively. Use versioned inputs and a record of installed files so projects can review updates on their own schedule. Preserve local choices across upgrades. Avoid maintaining separate forks of the engineering process.

Keep project settings and role specifications editable independently of Kit sources. Generate only the adapter files the project needs. Preserve project-owned instructions and permissions. Keep provider decisions in [operating decisions](operating-decisions.md). Follow [ADR 0001](0001-interoperability.md) for portable state and [ADR 0002](0002-decision-jurisdiction.md) for authority. A profile cannot expand an execution grant.

## Next experiment — move architecture upstream

After the local comparison, try a separate local product Hub with one component. Keep the same Kit version, component intake, issue and preview rubric. Change where architecture work starts. Record any unavoidable differences in source state or available context.

1. Capture one system intent with stable criteria and a small component index. Check relevant component sources before deriving the first work order.
2. Use the existing [packet](pilot/architecture-loop/LOOP.md) as the work order. Reference the parent intent revision, relevant criteria, target repository and base, dependencies, exclusions and expected evidence. Transfer a versioned copy manually into the existing intake location.
3. Have the component map examples to native criteria and return feedback against that packet revision. On a changed parent decision, identify affected work, mark dependent evidence stale and reconcile before resuming. Keep the component tracker authoritative for delivery.
4. In a disposable case, give the Hub a stale interface description. Check that the mismatch reaches the architect before the plan relies on it. For future multi-component delivery, require an integrated observation of the user outcome before closing the parent intent.

Compare repeated explanations, missed constraints, discovery time and Hub upkeep against local architecture. Continue if the Hub reduces repeated discovery or clarifications without losing fidelity, and the benefit justifies maintenance. Retain local operation if evidence is mixed. A one-component preview leaves multi-repository delivery unproven.

## Consequences

The Kit adds version and compatibility work. The Hub adds a second location to keep current. Defer automatic dispatch, synchronized backlogs and coordinated execution until a real dependency warrants them. Test portability in a second, different project before treating TTRPGP conventions as reusable defaults. Material shared changes require [independent review](decision-authority.md) before adoption.
