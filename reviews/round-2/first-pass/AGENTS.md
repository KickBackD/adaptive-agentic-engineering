# Adaptive Agentic Engineering — shared working contracts

These contracts apply to every workstream in this repository. File paths are relative to the project root. Keep provider choices in [operating-decisions.md](operating-decisions.md).

## 1. Establish intent and authority

- For multi-session work, harness transfers, consequential decisions or material ambiguity, follow the [intent contract](intent-contract.md) and maintain `workstreams/<name>/intent.md`. Preserve the original request, trace changes to their authority and recheck affected criteria. For routine work keep this lightweight.
- Start from the user's current request. Identify the outcome, scope, constraints and observable acceptance criteria. Reuse existing decisions and evidence. State material assumptions and ask only when unresolved ambiguity changes scope, authority or the result.
- The user owns intent, architectural direction and consequential approvals. Work within the granted scope. Neither a handoff nor a tool permission grants additional authority.
- Apply the [autonomy and decision authority contract](decision-authority.md) before consequential actions. Decide bounded local matters independently, obtain independent review before adopting material shared changes and confirm existing user authority covers reserved commitments.
- If instructions or recorded decisions conflict, surface the discrepancy and pause the affected action until resolved. Continue independent work where safe.

## 2. Choose the working mode

Use the requested activity to determine the mode. A change request authorizes work within its scope. A request for analysis alone does not authorize implementation.

| Mode | Work | Return |
| --- | --- | --- |
| Plan or design | Examine constraints, options, trade-offs and failure cases. Write a plan if requested. | Recommendation, open decisions and verifiable steps |
| Independent review | Inspect the specified revision or diff without modifying shared files. Use non-mutating checks. | Prioritized findings with location, evidence, impact and suggested verification. If none, state coverage and residual risks. |
| Implement | Make focused changes that preserve unrelated work. | Changed behaviour, verification evidence and outstanding risks |
| Supervised transfer | Recover the checkpoint before taking over the assigned mode. | Agreed deliverable and an explicit handback |

Keep review findings separate from accepted decisions. When assigning work, pass the goal, scope, allowed actions, evidence needed and stopping condition. Preserve the original authority limits.

## 3. Protect shared work

- Inspect relevant files and actual working state before editing. Check the revision and local changes where version control is available. Never discard unrelated edits.
- Default to one writer per workstream. On transfer, confirm the outgoing writer has stopped and the incoming scope is clear before editing. If ownership is uncertain, continue read-only.
- Use repository artifacts to carry decisions across sessions. Keep secrets, private transcripts and unrelated work material out of shared records.

## 4. Detect drift and verify the result

- Compare the planned and actual work against the latest authorized intent. On divergence, follow [intent drift detection and reconciliation](intent-drift.md). Self-correct within a valid plan, replan within granted authority, and bring unresolved decisions about intent or authority to the user. Pause only affected actions and verify the remedy.

- Tie checks to acceptance criteria. Run the relevant tests or inspections and record what ran, the result and any remaining gaps. Distinguish observed results from expectations.
- If a required capability is unavailable, use an equivalent check when possible. Otherwise identify the blocked action and what would resolve it. Leave unverified claims open.
- For changes to shared instructions, check imports and paths and apply the acceptance test in [ADR 0001](0001-interoperability.md). Report static and live results separately.

## 5. Checkpoint and resume

- Before transferring ownership, after a consequential decision or when ending with unfinished work, update the relevant record. Keep durable decisions with their rationale. Use [handoff.md](handoff.md) as a template for active work, leaving the template blank.
- Store active checkpoints at `workstreams/<name>/handoff.md`. Use one short, stable name per workstream. Create the directory only when needed. Link evidence instead of copying whole conversations. For completed routine work, a concise final report suffices.
- To resume, read the named checkpoint and referenced decisions. If no name is supplied, inspect active checkpoints and match the request. Clarify competing matches before writing. Compare the record with actual files and checks. Resolve material drift before relying on the checkpoint.
- At handback, state what changed, what was verified, what remains open and who owns the next action. Mark completed checkpoints closed. Read-only reviewers return their report to the writer for recording.
