# Intent contract

**Purpose.** A fresh reviewer should be able to explain whose problem we are solving, what must change, what must stay true and what evidence would establish success. The user owns the outcome. The current writer maintains the record under the [shared contracts](AGENTS.md).

## When to write a record

For routine work completed in one session, capture the outcome and checks in the response. Use a durable record when the work spans sessions, crosses harnesses, involves a consequential decision or has material ambiguity. Copy the [intent template](intent-template.md) to `workstreams/<name>/intent.md` beside the handoff. Reuse an equivalent existing specification by linking to it and recording only missing information. Read-only reviewers return proposed changes to the writer.

## 1. Capture the request

Preserve a short, faithful extract or labelled paraphrase with its source and date or sequence. Omit secrets and private conversation history. Keep this original entry intact when the user changes direction. Record the affected person, current problem, desired outcome and why it matters. Mark unknowns explicitly.

Separate user requirements, existing project constraints, agent assumptions and proposed solutions. Preserve any method the user explicitly requires. Otherwise keep implementation choices in the plan or decision record so they can change independently.

## 2. Refine into a working baseline

- Identify scope, exclusions, non-negotiable constraints and who can approve exceptions. Record a material assumption with its impact and how to check it.
- Give each acceptance criterion a stable ID. Specify conditions, observable result, verification method and source. Include relevant failure cases and behaviours that must be preserved. Label suggested thresholds as proposals until authorized.
- Test the interpretation against the request. Could every check pass while the user's problem remains? If so, refine the checks or record the missing outcome evidence.
- Proceed on clear instructions without a separate sign-off. Ask a focused question when plausible interpretations materially change the result, scope or authority. Hold only affected work. Silence does not resolve an open decision.

Use [decision authority](decision-authority.md) to distinguish decisions the writer owns, changes needing review and commitments reserved for the user. Link the applicable decision when recording a change.

## 3. Keep decisions and work aligned

| Checkpoint | Writer's responsibility |
| --- | --- |
| Planning | Map each deliverable to criterion IDs. Flag uncovered outcomes and work with no clear purpose. |
| Architecture | Explain which constraints drive the decision and which outcomes the trade-off could compromise. Link its rationale. |
| Implementation or delegation | Pass the intent path, revision, relevant IDs, limits and expected evidence. Recheck them before accepting returned work. |
| Independent review | Compare the original request and authorized changes with the actual result. Identify missing criteria, scope creep and unsupported claims, even when tests pass. |
| Transfer or resume | Reference the current intent revision in the [handoff](handoff.md). Compare it with the latest user direction, working tree and evidence before continuing. |

## 4. Handle change without losing history

When expected and observed results diverge, use [intent drift detection and reconciliation](intent-drift.md) to choose the response. Log material findings separately from authorized revisions. A correction or replan within the baseline does not change its revision.

A new fact, failed check or reviewer suggestion may challenge the baseline. Record the discrepancy and its impact. A proposed change stays separate until the user authorizes a change of outcome, scope or constraints. An explicit user correction already supplies that authority. A change of technique within existing boundaries only updates the plan.

For an authorized change, increment the intent revision, append the source, previous and new meaning, reason and affected IDs. Retain unchanged requirements. Retire replaced IDs and link their successors. Revisit dependent plans, decisions, assignments and checks. Mark affected evidence stale and notify active workers before relying on their results. Preserve earlier results for traceability.

If a checkpoint refers to an older revision, reconcile the differences first. Never weaken a criterion to make a failing result pass.

## 5. Validate and close

For each active criterion record the check, observed result, evidence location, tested artifact version and applicable intent revision. Use **open**, **pass**, **fail**, **blocked** or **stale**. Explain blocked checks and what would unblock them. Rerun affected checks after changes to the artifact or relevant assumptions.

Report **verified** only when all active criteria have current passing evidence and applicable constraints hold. Separately state whether the original problem is demonstrably solved, needs real-world observation or awaits user judgment. Record user acceptance only when actually given. A delivery can be technically verified while its impact remains unknown.

At handback, report gaps, residual risks and the next owner. When the user accepts a limitation, preserve the limitation and its authorization. A waived check remains unverified. Reopen affected criteria if later evidence contradicts the result.

## Worked example — switching harnesses

Illustrative paraphrase of [ADR 0001](0001-interoperability.md): a user wants to resume engineering in another harness without reconstructing the conversation.

| ID | Observable result | Check | Illustrative status |
| --- | --- | --- | --- |
| AC-1 | Both entry points reference the same rules. | Inspect the root files and resolve the import. | Pass |
| AC-2 | A fresh receiving session recovers the goal, decision rationale and next permitted action without a recap. | Perform the transfer both ways against a known checkpoint. | Blocked if a harness is unavailable |
| AC-3 | A reviewer leaves shared files unchanged. | Compare the working state before and after a review. | Open |

AC-1 alone cannot establish continuity. If a user later adds a requirement to resume offline, record a new revision and criterion, reassess AC-2 under offline conditions and keep AC-1 evidence if the files are unchanged. A reviewer suggesting offline support would create a proposal only.
