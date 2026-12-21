# Intent drift detection and reconciliation

**Decision rule.** Fix execution when the plan still works. Replan when the approach fails but the authorized outcome remains achievable. Ask the user when resolving the gap requires their judgment or authority.

Drift is a divergence between the latest authorized intent and the work being proposed, performed or claimed complete. A failing test is a signal to investigate. A passing suite can still miss the user's problem.

Apply [decision authority](decision-authority.md) to the remedy. A replan can be prepared independently while adoption of a shared change awaits review. Reconciliation never grants extra permissions.

## Detect divergence

At planning, before consequential actions, on receiving delegated work, at review, on resume and before declaring completion, compare the following. Repeat immediately when user direction changes, a key assumption fails or a result contradicts expectations.

| Compare | Look for |
| --- | --- |
| Original problem and subsequent user decisions against the current baseline | Lost exclusions, invented requirements, a preference treated as mandatory |
| Active criteria against the plan and actual diff | Missing outcomes, unrelated changes, a workaround that violates a constraint |
| Assignment against the worker's output | Wrong revision, exceeded scope, a reviewer making edits |
| Evidence against the current artifact and intended use | Stale results, checks that measure a proxy, an untested user journey |
| Next action against authority and resources | A new paid dependency, a write outside the assigned area, a decision reserved for the user |

For routine tasks use the request and available evidence directly. For durable workstreams use the [intent record](intent-contract.md) and checkpoint. Check the source of any discrepancy before acting. A newer timestamp alone does not establish authority.

## Choose the response

Apply these steps in order. Assess the consequences of the proposed remedy, even for a one-line fix.

1. **Contain and investigate.** Pause the affected action if it risks compounding the gap. Preserve the working state, identify dependent work and continue safe independent tasks. Compare expected and observed behaviour using the smallest reliable check. If the evidence disproves the concern, continue. If a check is unavailable, mark it blocked and seek an equivalent check. A missing tool alone does not require a user decision.
2. **Apply existing direction.** If the user already made the decision, follow it without requesting confirmation again. For an authorized intent change, follow the revision procedure in [the intent contract](intent-contract.md) before adjusting the plan. A reviewer suggestion or an agent's assumption cannot change the baseline.
3. **Escalate when authority is missing.** Ask if the remaining choice changes the outcome, scope, agreed architecture, required method, constraints or acceptance standard, exceeds granted permissions or budget, or leaves materially different interpretations after investigation. If no compliant path exists, explain which commitments conflict. Stop only the dependent work. An optional improvement outside scope can simply be left out.
4. **Self-correct when the plan holds.** If the cause is understood and the remedy is within the assigned mode, bounded, reversible and consistent with the plan, fix it and run the relevant checks. Keep the intent revision unchanged.
5. **Replan when the approach fails.** When steps, dependencies, sequencing or verification methods must change, choose a viable path within existing authority. Record the failed assumption, replacement approach, affected criteria and checks. Update dependent assignments before continuing. Keep the baseline unchanged. If the revised plan needs a reserved decision, return to step 3.

A read-only reviewer reports evidence and a recommended response to the writer. A delegated worker returns anything outside its remit to the coordinating agent first. The coordinator resolves it within existing authority or brings the specific decision to the user. Neither role gains write access through this procedure.

## Prevent repeated failed attempts

Retry only when new evidence, a changed condition or a different hypothesis makes the attempt informative. If the same failure recurs after a targeted correction, reassess the plan before another edit. If no viable path remains, identify the concrete blocker. Ask the user only for a decision or input they can supply. Otherwise report the blocked criterion and what would allow work to resume.

## Reconcile and verify

- Identify affected criterion IDs, dependent work and evidence. Preserve earlier observations and mark invalidated results stale. Notify affected workers before accepting further output.
- Apply the selected remedy within the current write boundary. Preserve unrelated work. Never relax a criterion simply to pass a check.
- Repeat the check that exposed the gap, test affected neighbours and compare the result with the original problem. Record the artifact version, applicable intent revision and remaining uncertainty. An approved plan change alone does not close a finding.
- Close the finding only with current evidence or an explicit decision superseding the requirement. Preserve any waiver as an unverified exception. Carry unresolved items into the handoff with an owner and resume condition.

For material drift use the optional table in the [intent template](intent-template.md). For a routine correction a concise result and check suffice. Keep the handoff as a pointer to the record.

## How to escalate

Give the user the observed gap, consequence, viable options and recommendation. Ask one specific question. Say what is paused and what can continue.

> The agreed design keeps all processing local. The requested live review depends on a hosted model, and I found no local equivalent that meets the review criteria. I recommend keeping the local boundary and deferring the hosted review. Should I defer that review or evaluate a new review method with you? No material has been sent. Local verification can continue.

## Calibration examples

| Observation | Response | Evidence needed |
| --- | --- | --- |
| A writer mistyped a checkpoint path. The agreed layout still works. | Self-correct the reference. | Resolve the path from the receiving workstream. |
| A planned comparison assumes Git history, but the workspace is unversioned and the requirement is to detect file changes. | Replan using before-and-after file inventories and content hashes covering the same files. | Demonstrate that additions, deletions and edits are detected. |
| A proposed fallback would send project material to a provider outside the approved set. | Keep the fallback off. Use an approved route if available. Escalate only if a provider decision is necessary. | Confirm route and permission before sending anything. |
| A worker returns results for I1 after the user has explicitly requested I2. | Compare affected criteria, retain valid work and replan the rest against I2. | Fresh checks for changed criteria and justification for reused evidence. |
| All import checks pass, but the receiving agent cannot recover the next permitted action. | Investigate the missing context. Correct the checkpoint or replan the transfer. Escalate only if the underlying permission is genuinely undecided. | Repeat the fresh-session test without giving a recap. |
