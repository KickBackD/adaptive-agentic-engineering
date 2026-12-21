# Autonomy and decision authority

The user sets the outcome, architectural direction and limits. Agents choose how to deliver within those limits. **Classify the next action by its consequences.** Preparing a proposal, adopting it, applying it to live data and publishing the result are separate decisions.

These defaults apply where the user has not given more specific direction. They do not grant tool access, override external restrictions or authorize spending, delegation or disclosure by themselves.

## Decide before acting

1. **Establish the boundary.** Read the current request, [intent baseline](intent-contract.md), applicable decisions, working mode and assignment. Identify the target, affected people or systems, data destination, cumulative cost and recovery path. Consider related actions together. Splitting a change cannot reduce its consequences.
2. **Check existing authority.** An explicit request or standing instruction covering this action and target counts. Respect its limits, conditions, expiry and any later revocation. A request for options authorizes analysis. A request to implement includes ordinary local work and verification. Neither implies permission to publish.
3. **Apply the table from top to bottom.** Check user-reserved decisions first. Also satisfy any applicable review requirement. Investigate uncertainty with safe checks. If a material uncertainty remains, hold only the affected action and continue independent work.
4. **Reassess at the point of effect.** Check that the target, revision, scope, permissions and costs still match the decision. Record the outcome and verify the result. If assumptions fail, use [drift reconciliation](intent-drift.md).

| Decision | Trigger | What the agent may do |
| --- | --- | --- |
| **Explicit user approval** | The action commits the user to a new outcome, consequential trade-off or external effect listed below. | Prepare options and a safe preview within scope. Execute only when the user's authorization covers the specific commitment and any required checks are satisfied. |
| **Independent review** | The outcome and authority are clear, but another component, workstream or future session will materially depend on a changed shared behaviour. | Prepare an isolated, reversible candidate and test it. Obtain independent review before other work relies on it. |
| **Independent action** | The action fits the assignment, preserves agreed behaviour and boundaries, has bounded impact, and can be checked and safely recovered. | Decide, implement within the assigned mode, verify and report. Routine decisions need no separate log or sign-off. |

## Decisions reserved for the user

- Change the intended outcome, scope, agreed architecture, mandated method or acceptance standard. Accept a known limitation on the user's behalf, waive a required check or expand an agent's authority.
- Make a financial commitment, start metered usage without an applicable allowance, exceed an agreed limit or enable automatic spending. Count consumption across workers against the same allowance.
- Disclose project material to a new recipient or provider, widen access, change trust boundaries or weaken a safeguard.
- Publish, send an external communication, deploy to a live environment, destroy user data or make a change that cannot be safely reversed within the assignment.

A previously authorized release, provider route or budget may already cover the action. Check the actual terms. A subscription, available credential, successful test, reviewer endorsement or silence supplies no additional permission. If approval is missing, describe the decision, target, consequence, alternatives, recommendation and what can continue. Ask once for the smallest unresolved choice. If declined, preserve the boundary and pursue an authorized alternative.

## How review works

Review applies to material changes such as a compatible shared interface extension, a change to how both harnesses interpret checkpoints, or a replacement verification method used by several workstreams. Ordinary wording fixes, local refactoring and equivalent local checks remain independent. Changing the meaning of success belongs to the user.

- **Prepare.** Identify the exact candidate, intent revision, affected criteria and consumers, test evidence, uncertainties and recovery plan. If editing the shared target would immediately put a rule into effect, prepare a separate draft or diff first.
- **Review.** An authorized person or a separate authorized agent that did not author the change examines the candidate against the original intent, compatibility, failure cases and recovery path. A different model is optional. Keep automated checks as evidence. The author cannot independently review their own work.
- **Decide.** The reviewer records either **clear** with supporting evidence or **changes requested** with specific findings. The writer owns adoption within the existing assignment. Recheck materially changed portions after fixes. A reviewer cannot expand scope or approve a user-reserved decision.
- **If blocked.** Preserve the candidate and identify the missing review. Use an already authorized review path when available. If none exists, offer the user the choice to review, defer or explicitly waive this review where permitted. Never silently activate a draft, start a paid review or initiate an external session.
- **If both apply.** Review technical consequences and obtain the user's decision on the commitment. The user may cover both in one informed response. Do not repeat a decision already made. A waiver remains visible as an exception, with any unverified risks.

## Delegation, handoff and records

The coordinator can delegate only within granted authority. Pass the assigned actions, excluded effects, permitted data destinations, remaining shared budget and stopping condition. A worker returns out-of-scope decisions to the coordinator, who resolves them when already empowered. A reviewer stays read-only. A receiving harness inherits only applicable, documented grants and its assigned role. Single-use approvals cannot be replayed.

For consequential decisions, use the [intent template](intent-template.md) or link an existing decision record. Keep the source, target, limits, review result and execution status distinguishable. Hand off pending decisions with an owner and resume condition. If the target or risk changes, reopen only the affected decision. If authority is withdrawn, stop pending actions, report any effects already incurred and assess recovery within remaining authority.

## Calibration cases

| Scenario | Decision and stopping point |
| --- | --- |
| A writer fixes a broken local path and reruns the affected checks. | Independent. Preserve the agreed layout. |
| A reviewer spots that same defect. | Report it to the writer. Technical simplicity does not confer write access. |
| A writer adds an optional checkpoint field both harnesses will interpret. | Test old and new checkpoints. Review before adopting the new behaviour. |
| The change would make existing checkpoints unreadable and abandon the agreed portability guarantee. | Seek the user's architectural decision. Review compatibility and migration before adoption. |
| A plan calls for a second opinion from Opus. | Prepare the review brief. Use an existing authorized route within its limits or leave invocation to the user. A model preference alone does not authorize sending data. |
| A deployment was explicitly approved for staging. The target now resolves to production. | Stop before deployment. Correct the target if staging is still intended. Production needs its own authorization. |
