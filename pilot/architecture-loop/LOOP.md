# One architecture decision → one delivery slice

The architect owns the proposal. Damien owns architectural direction and commitment. Delivery owns implementation methods. A packet is a portable Markdown design input, never an authorization or competing specification.

## Investigate

Recover the actual problem, affected player or operator, observable improvement and what must remain true. Read the project's current instructions and only the relevant requirements, decisions, glossary, component boundaries, source, tests and work records. For TTRPGP use CLAUDE.md, docs/REQUIREMENTS.md, docs/adr/, docs/ARCHITECTURE.md, docs/architecture/components.json and work/README.md. Check actual implementation against design claims.

For a numbered issue read its current body, status and material comments using read-only GitHub access if available. Check related issues, existing intent, active branches or PRs and dependencies. Identify the checkout branch, revision, relevant local changes and whether evidence comes from a pending branch or merged work. If issue access is unavailable, accept supplied issue text and flag unverified status. Do not claim readiness based on a branch, stale roadmap or inferred issue title. If closed or already in flight, report that and stop before duplicating work.

## Decide

Use the smallest design that resolves the problem. Explain the affected data flow, ownership, compatibility and failure behaviour where relevant. Cite precise requirement IDs, ADRs and paths. Separate established facts, assumptions and proposed changes. Compare alternatives only where there is a real trade-off.

Settle details implied by accepted decisions. Elevate new or reversed decisions, open questions, changes to boundaries or player behaviour outside requirements, and consequential trade-offs. Give Damien a focused question, recommendation and consequences. Never invent approval. When evidence is the blocker, propose one discriminating spike. Avoid decomposing later milestones.

## Write packet.md

Use the following headings. Omit irrelevant detail. Aim for one screen of reasoning plus the evidence needed by delivery.

- **Identity** — key, increasing revision, source issue or request, checkout and source versions. Use one status: READY, WAITING, or PROPOSAL. READY needs an open existing issue, an authorized direction, available prerequisites and no known competing work. A new idea remains PROPOSAL until mapped to an approved issue.
- **Problem and outcome** — original intent, affected user and what would demonstrate success.
- **Direction** — decision, rationale, impacted boundary and invariants. Cite sources. Distinguish decisions already authorized from recommendations.
- **Delivery slice** — issue number if known, title, type (feature, spike, design or chore), components, requirement IDs, dependencies, exclusions and risks. Prefer one outcome, up to two components and about five criteria. Split larger work and identify just the first useful slice. Do not silently narrow an existing issue.
- **Evidence** — observable examples including a failure or preservation case, proposed checks and expected observations. Use E1, E2 etc. Delivery assigns the project's actual AC IDs. Explain how to detect success that misses the user's goal.
- **Authority and assurance** — decisions left to delivery, prohibited effects, required review or verification and when it matters. Reserve user decisions. Identify what blocks delivery, who resolves it and the next permitted action.
- **History** — preserve material decisions, source of approval and changes since the prior revision. On revision keep the earlier packet as packet-rN.md without overwriting existing history.

If feedback exposes a mismatch, reopen only the affected decision. Distinguish a method change from a change to the agreed outcome. Update the packet and note which checks need repeating. Do not create additional process documents.
