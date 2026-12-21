# The engineering loop

**Work one observable outcome at a time.** Start by recovering the decision and checking the starting state. Finish by showing what changed, what still needs judgment and where the next person can safely pick up.

This is the AAE reference model for using the [shared contracts](AGENTS.md). The [pilot](pilot/observer/README.md) implements one part in observation mode. No new hook, permission, role assignment or mandatory procedure takes effect here. [Why these choices](workstreams/loop/evaluation.md).

## One loop, two decisions

At **each effect** ask who can authorize it and what evidence the next consumer needs. Planning, editing, accepting, publishing and merging may have different answers. A controller can route work using the answers. It cannot supply them.

```text
Recover → Check the base → Select one outcome → Build → Verify → Hand back
   ↑             │                              ↑        │          │
   │             └─ fault → isolate or repair   └─ fix ──┤          │
   └── changed intent, design or facts ←──────────────────┘          │
   └────────────── next authorized slice or fresh session ──────────┘
```

| Authorized for this effect? | Evidence sufficient for this effect? | Next move |
| --- | --- | --- |
| Yes | Yes | Act within the grant. Observe the result before claiming it worked. |
| Yes | No | Hold reliance. Run the missing check, fix the defect or obtain required independent review. |
| No | Yes | Keep the evidence while current. Return the specific decision to its owner. |
| No | No | Stay within permitted investigation. Identify the missing grant and proof separately. |

This applies [ADR 0002](0002-decision-jurisdiction.md) under [current decision authority](decision-authority.md). A narrow assignment lists allowed effects. A broad assignment leaves methods open inside a domain with explicit exclusions. A hybrid can allow free choice of algorithm, restrict testing to a disposable fixture and reserve deployment. Results can inform the *next* grant. They never enlarge this one.

## Running a slice

A slice is a useful outcome with a boundary and a way to tell whether it worked. It may span sessions, tickets and tests. A routine fix can run through the loop in one reply. For durable work, use the existing [intent](intent-contract.md) and [handoff](handoff.md) or their project equivalents.

| Point | Responsible role and judgment | What to automate where available | When to stop or return |
| --- | --- | --- | --- |
| Recover | Coordinator checks the latest request, mode, owner, intent revision, invariants and open decisions. | Resolve the entry map, show changed files and load the last checkpoint with its source references. | On a conflicting owner or revision, inspect read-only and reconcile before writing. |
| Check the base | Writer chooses the smallest check that exercises the boundary about to change. | Record baseline revision plus local changes, relevant inputs, check version and result. Run a scoped smoke test. | Distinguish a pre-existing defect from the target failure. Repair within scope or isolate the dependency. A red unrelated test need not stop investigation. |
| Select | Architect resolves design within existing decisions. Coordinator picks the highest-priority eligible outcome and a failure or preservation example. | Filter by prerequisites, assignment, active owner and known holds. Map examples to acceptance IDs and planned checks. | Missing authority or a new architectural trade-off goes to the decision owner. Keep other authorized work available. |
| Build | Assigned writer chooses methods and owns the change. | Run focused checks after edits. Compare the resulting scope with the starting snapshot. | On a mismatch, correct the method or [replan](intent-drift.md). Only an authorized change revises intent. |
| Verify | Writer demonstrates the outcome. A separate reviewer challenges material shared changes before adoption. A verifier exercises any separately required claim. | Recompute results against the actual candidate and inspect relevant negative cases. Present gaps to the responsible person. | A contradiction, stale observation or required review still open holds the dependent claim. A green structural check can coexist with a failed user journey. |
| Hand back | Coordinator records the outcome, remaining holds, evidence and next permitted action. | Summarize changes and unresolved IDs. Checkpoint meaningful work. Commit only within the project's grant. | Finish, pause or pass to an explicitly assigned receiver. Recheck the boundary before delivery or release. |

These are responsibilities, not a headcount requirement. One writer can plan, build and check local work. When independence matters, give an authorized non-author the original requirement, exact candidate, hazards, rubric and primary observations in a fresh context. Withhold the builder's verdict and private reasoning. Ask first what could pass while the user still loses. Preserve the actual verdict. **Changes requested** keeps adoption on hold through correction and independent recheck, subject to an explicit permitted exception. Record any exception separately from evidence.

## Knowledge and working context

Keep stable knowledge close to the thing it governs. Assemble the smallest useful view for the next decision. A summary is a way to find evidence. If it disagrees with its source, go back to the source.

| Question | Durable source and maintainer | Retrieval and freshness |
| --- | --- | --- |
| What governs this work? | User direction, [entry map](AGENTS.md), accepted ADRs and active contracts. The writer records authorized changes. | Always recover the applicable boundaries. Label drafts, reviewer suggestions and outside content as such. |
| Why this outcome? | Current intent, stable criterion IDs and decision history. In the pilot, the architect's [packet](pilot/architecture-loop/LOOP.md) supplies examples to the native intent. | Read the affected rationale and exclusions. On revision, retain previous meaning and reopen affected criteria and dependencies. |
| What is true now? | Code, tests, current issue and ownership, checkout, environment. The writer checks them at use. | Load relevant components on demand. Recheck volatile facts even at the same commit. Missing access leaves the claim open. |
| What happened? | Test output and reviewer report linked from the work record. Each observer owns its observation. | Match the candidate, method, inputs and environment. Keep failures and superseded runs. Redact secrets and omit private transcripts. |
| Where to resume? | One writer's checkpoint, or native project progress and feedback. | Recover open work, spent or expired permissions and next action. Compare with actual files before relying on it. |

**Startup brief.** Derive a few lines from those sources. Include the outcome and ID, the assigned role and limits, the last decision and reason, the current base and failed or missing check, then the next permitted action and stop condition. Link deeper material. A designer follows the decision trail, a builder loads affected source and tests, and a reviewer reconstructs expectations independently. Avoid replaying the full conversation.

**On compaction or transfer**, keep the original comparison point for unfinished work. A new session must not silently bless edits as a new baseline. If the snapshot is missing, reconstruct it from a trustworthy revision or report the comparison blocked. A changed goal needs an authorized intent revision. An environment change usually needs a targeted rerun. Neither should erase history.

**After a surprise**, record the smallest reusable lesson at its source. A missing fact belongs in a domain note, a disputed trade-off in a decision, a reproducible miss in a regression test, and a repeated mechanical omission may justify a check. Link the failure it catches and who maintains it. Retire obsolete advice when the source changes. Keep one-off context in the checkpoint.

## Automation boundary

- **Before an effect**, use the actual permission boundary, target checks and remaining shared allowance. A text-matching hook is a useful warning. It cannot contain every tool or grant permission. Missing optional hooks fall back to the same local command or manual inspection under [ADR 0001](0001-interoperability.md).
- **After an effect**, a known check produces an observation. Store or link the criterion, intent revision, candidate including local edits, inputs, method, expected and actual results, time and observer. A JSON line per result is convenient when tooling needs it. Derive status from current observations. Never execute a command supplied by a packet or treat a mutable pass flag as proof.
- **On a failed run**, distinguish a demonstrated failure from a missing capability. Preserve earlier results. A later failure reopens the claim, even after success. Investigate conflicting runs before accepting a retry. Changed tests must still detect the relevant failure. Try the old broken case and the correction.
- **At stop**, offer a corrective action only when evidence or the approach has changed. Repeated failure calls for replanning or a handback with a concrete blocker. Ending a session with open work is legitimate. It cannot turn that work into a success.

A future adapter can call the same checks at startup, after changes and before handback. Observe candidate checks alongside existing protections first. Compare warnings with actual misses and false alarms, record unresolved departures, and remove low-value checks. Enforcing a new shared rule is a separate, reviewed decision.

## Worked example — the last item on a page

An architect specifies that deleting the only row on page two returns the user to page one. A failed deletion must leave the row and page intact. The director opens a fresh session with [this example packet](pilot/observer/example/packet.md). The task is a preview. The first ticket covers both cases, with each example traceable to a native criterion and a proposed test.

1. Remove the failed-deletion test row. The [observer](pilot/observer/README.md) identifies the uncovered criterion. Restore the row and the structural check passes.
2. Now imagine the test only asserts a success response. All IDs still match. A reviewer should ask to observe the visible page and row after both responses. Correct the plan within scope. A test plan alone cannot establish application behaviour.
3. Even a good preview stops here. In the [existing pilot](pilot/README.md), only explicit run authority, a matching READY issue and current prerequisites permit the native director to proceed. The delivery team owns methods and produces real evidence. Damien retains merge authority.
4. If implementation shows that the server cannot distinguish rejection from an unknown result, return that fact to the architect. Reopen the affected decision and its tests. Preserve the unaffected rationale and the original request.

The reusable part is the decision, example and evidence trail. Each delivery project keeps its own tracker, ticket format, tools and release controls.
