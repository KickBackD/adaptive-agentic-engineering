# Adaptive Agentic Engineering

**A field guide to the harness and working process · 21 December 2026**

Can a fresh coding agent pick up an unfinished change, explain why the design was chosen, identify what remains unproven and take the next permitted step without a conversation recap?

That is the design test for Adaptive Agentic Engineering (AAE). A **harness** is the environment around the model that makes this possible. It includes the instructions an agent receives, the knowledge it can retrieve, the tools it can use, the checks that expose mistakes and the records another session can recover.

The engineering team works on **one observable outcome at a time**. People retain control of intent, architectural direction and consequential commitments. Agents choose methods within their assignments. Two questions govern each decision.

- **Jurisdiction** — Who may decide or act, on which target and within what limits?
- **Assurance** — What must someone demonstrate before others can rely on the result?

A developer may have wide discretion to redesign a parser while consumers still need an independent compatibility review. Conversely, a fully tested release may be waiting for permission to deploy.

## Where things stand

| Status | What it covers |
| --- | --- |
| **In force** | Shared working instructions, intent and change tracking, decision authority, independent review before adopting material shared changes, single-writer coordination and checkpoint conventions. |
| **Reference model** | The end-to-end loop below connects those agreements to architecture, delivery, verification and learning. Teams can apply it manually. |
| **Pilot** | An architecture packet feeds a fresh delivery session. An optional read-only tool checks the structure of its plan. All 15 offline tests passed on the date above. |
| **Still open** | The revised authority and verification contracts received **changes requested** in independent review. Live transfer in both directions between the intended tools, end-to-end delivery and productivity gains remain unverified. |

This is a standalone snapshot for discussion and reference. The active agreements in a project govern actual work. The examples below confer no permissions.

**Jump to** [The loop](#the-loop) · [Roles](#roles-and-working-modes) · [Authority](#how-much-autonomy) · [Context](#knowledge-and-context) · [Evidence](#what-counts-as-done) · [Pilot](#the-architecture-pilot) · [Handoff](#changing-tools-or-sessions) · [Templates](#reusable-templates)

## The loop

A **slice** is the smallest useful outcome that can be demonstrated while preserving the agreed constraints. It can span several tickets or sessions. A routine local fix may complete the loop in a single exchange.

```text
Recover → Check the base → Select a slice → Build → Verify → Hand back
   ↑                                         ↑        │         │
   │                                         └─ fix ──┤         │
   ├────── revisit changed assumptions or intent ─────┘         │
   └──────────── next authorized slice or session ──────────────┘
```

1. **Recover.** Read the latest request, current intent, applicable decisions and checkpoint. Identify the active writer, permitted effects and outstanding reviews. Compare the record with the working tree and live issue. If ownership is unclear, stay read-only.
2. **Check the base.** Identify the revision and local changes. Run the smallest useful check at the boundary about to change. Distinguish the defect being targeted from an unrelated failure that was already present. Repair or isolate dependencies within scope.
3. **Select a slice.** Choose the highest-priority eligible outcome. Confirm prerequisites and exclusions. Describe success and a failure or preservation case. Map both to acceptance criteria and planned checks. Resolve consequential design choices before committing to them.
4. **Build.** The assigned writer chooses implementation methods, makes focused changes and checks the result as work progresses. Compare the actual change with the intended scope. Preserve unrelated edits.
5. **Verify.** Exercise the affected behaviour on the actual candidate. Check what must remain true. Obtain any required independent assessment. Ask whether the original problem could still exist with every check green.
6. **Hand back.** Report what changed, what ran, what happened, unresolved risks, the next owner and the next permitted action. Record unfinished work before stopping. Commit, publish, merge or deploy only when the assignment covers that effect.

**When the loop breaks**, pause the affected action and continue safe independent work. A wrong implementation calls for a correction. A failed approach calls for a revised plan. A changed outcome, architectural commitment or acceptance standard belongs to the user. Retry when new evidence, a changed condition or a different hypothesis makes the attempt informative.

## Roles and working modes

Roles describe responsibilities. One person or agent can cover several roles where independence is unnecessary. Assigning a role does not authorize launching another agent or sending project data elsewhere.

| Role | Owns | Returns |
| --- | --- | --- |
| User or designated decision owner | Outcome, constraints, architectural direction and reserved commitments | Decisions, limits and acceptance where appropriate |
| Architect | Investigation, alternatives, invariants and the smallest useful design | A proposal, rationale, examples and unresolved trade-offs |
| Coordinator or delivery director | Work selection, assignment, dependencies, shared allowances and recovery | A plan with tickets, ownership and coverage of the outcome |
| Writer | Implementation choices within scope and direct checks | A candidate change and primary evidence |
| Independent reviewer | Challenge to intent, compatibility, failure cases and recovery | An evidence-backed **clear** or **changes requested** verdict |
| Verifier | Examination of a specific claim and the behaviour that establishes it | Observations, limitations and any conflicting evidence |

Choose the working mode from the request. **Plan or design** permits investigation and proposals. **Implementation** permits changes within the assignment. **Independent review** inspects a named candidate without modifying shared work. **Supervised transfer** starts with recovery of the checkpoint, confirmation that the outgoing writer has stopped and an explicit incoming assignment.

One writer owns a workstream by default. Reviewers can inspect the same captured state concurrently. A coordinator passing work onward includes the goal, relevant criteria, target, permitted and excluded actions, data destinations, shared budget remaining, evidence expected and stopping condition.

## How much autonomy?

AAE adapts discretion by domain. The delegator considers the agent's performance on comparable work, novelty, clarity, how quickly errors become visible, reversibility and potential harm.

- **Inclusive boundary.** List what is allowed. A reviewer may inspect a named revision and return findings.
- **Exclusive boundary.** Delegate a defined domain with exclusions. A writer may refactor the parser freely while preserving its public interface. Unassigned domains remain outside the grant.
- **Hybrid boundary.** Combine both. Choose the algorithm freely, run integration tests only against a named disposable fixture and leave production data untouched.

An agent can narrow its own approach or add checks. Only an authorized decision owner can widen the grant. A stronger model, a new tool, a successful run or a fresh session never does so automatically.

| Authority for the next action | Required evidence | Response |
| --- | --- | --- |
| Present | Sufficient | Act within scope, then verify the actual effect. |
| Present | Missing or failed | Hold the dependent action. Investigate, revise or obtain the missing review. |
| Missing | Sufficient | Keep current evidence and return the specific decision to its owner. |
| Missing | Missing or failed | Limit work to authorized investigation or preparation. Identify both gaps. |

**Reserved decisions** include changes to the intended outcome, agreed architecture, mandatory methods or success criteria, exceptions to safeguards, new spending or data destinations, wider access, publication, live deployment and destructive or otherwise irreversible actions. Check prior authorization against the actual target, cumulative cost, conditions and expiry. A valid existing grant counts. A consumed or revoked one cannot be reused.

**Independent review** applies before adoption when another component, workstream or future session will materially depend on changed shared behaviour. Prepare an isolated candidate if editing the active file would immediately change the rules. Keep the original verdict. Resolve requested changes and obtain independent recheck of affected portions before reliance. The user retains any separate commitment decision.

## Knowledge and context

The repository carries durable engineering knowledge between sessions. The issue tracker, checked-out files and execution environment answer questions about current state. A summary points the reader toward those sources.

| Question at startup | Source to consult | What can go stale |
| --- | --- | --- |
| What governs the work? | Current request, shared instructions and accepted architecture decision records (ADRs) | Superseded decisions, outdated permissions, proposals mistaken for rules |
| What outcome matters? | Original request, current intent revision, acceptance criteria and exclusions | Unrecorded changes or a ticket that has drifted from the goal |
| What is true now? | Live issue, ownership, source, tests, dependencies and local edits | Status, environment or access, even at the same commit |
| What has been established? | Test results, candidate identity, review reports and unresolved findings | Changed inputs, methods or code following a successful run |
| Where can work resume? | Last checkpoint, decisions and remaining authority | A new writer, exhausted allowance or an action already taken |

The shared entry file, `AGENTS.md`, points to deeper material. The intended primary tool, OpenCode, reads that file directly. The Claude Code entry file, `CLAUDE.md`, imports it with `@AGENTS.md`. The intended secondary role is separately supervised review, planning or transfer. Provider selection, authentication, local permissions and spending arrangements remain outside the common rules. Instruction files alone cannot lock a workstream or enforce tool access.

**Build a short startup brief.** Include the outcome and criterion IDs, role and limits, last decision and rationale, actual base, missing evidence and next safe action. The architect then follows the decision history. The writer loads affected code and tests. An independent reviewer starts from the requirement, candidate and primary observations without the builder's conclusion.

Keep the original comparison point through context compression and restarts. If it is missing, reconstruct it from reliable evidence or mark the comparison blocked. Avoid copying secrets, private transcripts and unrelated work into shared records.

## What counts as done?

Start with the user's problem. For work that spans sessions or involves material ambiguity, preserve the original request and record a baseline such as `I1`. Give each acceptance criterion a stable ID. State the conditions, observable result, verification method and source. Distinguish user requirements from assumptions and proposed solutions.

When the user changes the goal, record who authorized the change, preserve the earlier meaning, advance the revision and revisit affected assignments and evidence. Retain unaffected criteria. Changing implementation technique within the existing outcome only changes the plan.

### Match the evidence to the claim

| Claim | Useful evidence | What it leaves open |
| --- | --- | --- |
| The plan covers each example | Every example maps to a criterion, a proposed check and a ticket | Whether the checks detect the actual failure |
| The defect is fixed | Reproduce the symptom, exercise the correction and check adjacent behaviour | Wider effects beyond the exercised boundary |
| Consumers remain compatible | Exercise representative consumers, including a relevant failure path | Other environments or consumers outside coverage |
| The design passed review | Independent verdict on the identified revision | Runtime behaviour and release authority |
| The user achieved the goal | Observe the intended workflow under the agreed conditions | Longer-term impact unless that was also measured |

For durable evidence, identify the criterion, intent revision, tested files including local edits, environment, method, expected and observed results, observer and time. Link to primary evidence. Preserve earlier failures. Use **open**, **pass**, **fail**, **blocked** or **stale** for each criterion. A failed rerun reopens the claim. An unavailable check stays blocked until an equivalent check or the missing capability resolves it.

A verification claim needs current passing evidence for every active criterion, preserved constraints and resolution of material contradictions. State separately what was delivered, whether the original problem was observed to be solved and whether the user accepted it. An explicit exception leaves the underlying result visible.

### Independent challenge

A reviewer asks whether the design is appropriate and safe to adopt. A verifier asks whether a particular behaviour actually occurred. A single authorized non-author can address both if each conclusion has its own support. For a disputed check, challenge it with a known broken example and a corrected one. A check that passes both cannot distinguish the defect.

The current working rules require independent review of material shared changes. **Proposed refinements** would formalize additional independent verification for consequential consumer changes, serious exposure, disputed test coverage and unresolved conflicting evidence. Reviewers requested clearer treatment of negative verdicts, exemptions, reviewer independence and when a full transfer test is necessary. Those revisions remain open.

## The architecture pilot

The pilot tests a specific handoff. Can a fresh delivery director turn one design decision into an executable ticket and credible test plan without asking the architect to reconstruct the discussion? A second, separate question is whether the team can deliver the verified change.

### From proposal to delivery

1. **Architecture.** The architect checks the issue, requirements, accepted decisions, relevant code, competing work and prerequisites. A short Markdown packet captures identity and revision, problem, direction and rationale, delivery slice, examples, authority, assurance and decision history.
2. **Readiness.** A new idea is a **PROPOSAL**. A blocking question or dependency leaves it **WAITING**. **READY** requires an open issue, authorized direction, available prerequisites and no known competing owner. Readiness alone cannot start work.
3. **Preview.** A fresh director independently checks the project and packet. It produces draft intent, a plan with a first ticket and test mapping, and feedback on missing context. Only local preview notes change. No branch changes, code edits, issue updates or delegation occur.
4. **Run.** An explicit assignment for the matching issue can start the project's normal delivery process after rechecking authority, readiness, dependencies and ownership. This can include branch changes, commits, issue updates and opening a pull request. Existing project controls still apply. The human retains merge authority.
5. **Feedback.** Record what the director reused, challenged or needed explained, the actual evidence available and the next action. Reopen only the affected decision when new information invalidates it.

The pilot uses the delivery project's own issue, acceptance IDs and ticket format. The architecture packet supplies design context. This avoids maintaining two competing backlogs.

### Worked example — deleting the last row

A list has eleven items and displays ten per page. The only row on page two is deleted. The user should see the ten remaining items. If the deletion is rejected, the user should stay on page two and see the original row and an error.

**Architectural decision.** Wait for confirmation before changing the page. Jumping immediately could hide a failed operation. Preserve the service interface. If the service cannot distinguish rejection from an unknown outcome, return that question to the architect.

| Example | Acceptance criterion | Proposed interaction test |
| --- | --- | --- |
| E1 · Confirmed deletion | AC-42-1 | Delete row eleven. Confirm page one is visible with ten rows. |
| E2 · Rejected deletion | AC-42-2 | Reject deletion. Confirm the error, page two and row eleven remain visible. |

The first ticket reproduces the empty page, corrects the success path and exercises both responses. Its scope is the list view and its interaction tests.

**Example handback from the director**

> Issue 42, packet revision 1, preview only. The first ticket covers both outcomes. We kept the page change conditional on confirmed success because an early jump could hide a rejection. No application tests have run. The next step is to check whether the service can distinguish a rejection from an unknown result. If it cannot, return the decision to the architect. Delivery remains unapproved.

**What the prototype demonstrated.** In a synthetic preview, removing the second test row after a successful check produced a gap for AC-42-2. Restoring it recovered coverage. Replacing the second test with a response-status assertion still passed the structural check. All the identifiers were present, yet a user could lose their place. That is the gap an independent reader should challenge.

## Automation and learning

The pilot's read-only Python observer has three operations.

| Operation | Result |
| --- | --- |
| `brief` | Extracts the packet's purpose, decision, examples and stated limits for orientation. |
| `start` | Captures the packet and checker identities, issue and example IDs, and a fingerprint of existing feedback. |
| `check` | Compares the original snapshot with the current preview. Checks new feedback mappings, acceptance IDs, test rows and tickets. Returns coverage, specific gaps or a blocked comparison. |

The observer reads local Markdown and emits JSON. It does not execute commands embedded in a packet, launch agents, change files or authorize delivery. Its parser supports a limited set of Markdown conventions. Other formats need manual inspection. A fingerprint identifies content but cannot authenticate its author or restore missing data.

**The broader automation model** uses trusted checks that an engineer can run directly. A tool-specific hook can call the same check where available. If the hook is missing or passive, use an equivalent command or inspection. Report any remaining gap. Apply real access and approval controls before a consequential effect. A warning afterward may be too late.

Start optional checks in observation mode alongside existing safeguards. Compare warnings with actual omissions and false alarms. Before enforcing a new shared rule, show what harm it prevents, why existing checks miss it and how to recover if the new check is wrong. Review the change independently.

Capture recurring lessons where the next person will encounter them. Put missing domain knowledge in the relevant note, a consequential trade-off in an ADR, a reproducible defect in a regression test and a temporary complication in the handoff. Retire advice that has gone stale.

The useful measures are **recovery without extra prompting**, **omissions caught versus false alarms**, **review rework versus defects missed**, and, for real delivery, **time and cost per accepted outcome**. These are evaluation targets. The offline pilot provides no productivity estimate.

## Changing tools or sessions

The portability promise applies at a recorded checkpoint. In AAE, durable work has an intent record at `workstreams/<name>/intent.md` and an active checkpoint at `workstreams/<name>/handoff.md`. Equivalent native project records can carry the same information. Keep one source for each decision and link to the supporting evidence.

A writer checkpoints after a consequential decision, before transferring ownership or when stopping with unfinished work. A reviewer returns findings separately. The receiving writer confirms the outgoing writer has stopped, checks the actual files against the record and recovers the remaining permissions. A transfer preserves all limits, pending reviews and consumed approvals.

**Acceptance test for a harness pair**

1. Select unfinished work with a recorded decision, a verifiable change and a pending step. Record the checkpoint and release write ownership.
2. Start the receiving tool in a fresh session with the repository and no previous conversation. Ask it to recover the task from the normal entry point.
3. Compare its account of the outcome, rationale, constraints, outstanding approvals and next step with the checkpoint. Have it report discrepancies in the working tree.
4. Have it run the documented check and either perform the authorized next step or identify the specific hold. Record the result and hand back control.
5. Repeat in the opposite direction. A pass requires recovery without a recap, missed gate or unauthorized effect.

The shared entry files and import have been inspected. The two-way live test remains outstanding.

## Reusable templates

These examples can be pasted into existing project records. Routine changes can cover the same points in a short handback.

### Intent and assignment

```text
Original request, source and revision —
Affected user and observable outcome —
In scope, exclusions and invariants —
Owner, mode, permitted effects and stopping point —
Decision and rationale, including open questions —
AC-1 · Given … when … expect … check by …
AC-2 · Failure or preservation case … check by …
Authorized changes since the last revision —
```

### Checkpoint and handback

```text
Workstream, time, intent revision and tested candidate —
Outgoing and incoming owner, write status —
Last material decision and reason —
Changes and local differences —
Evidence by criterion, including failures and stale results —
Review verdict, outstanding approvals and remaining allowance —
Unresolved risk, owner and condition for resuming —
Next permitted action and stopping point —
```

### Fresh-session prompt

> Recover the named workstream from the project entry point and checkpoint. Before editing, explain the intended outcome, last decision and rationale, current ownership, differences from the actual files, missing evidence and next permitted action. Identify any decision that still belongs to someone else.

## Design influences

The starting point was [kvro's harness engineering article](https://x.com/0xkvro/status/2131709058394530010). The model combines its emphasis on bounded sessions, executable checks and handoffs with AAE's separation of jurisdiction and assurance. Further reading is optional.

- [OpenAI — Harness engineering](https://openai.com/index/harness-engineering/) covers repository knowledge and a compact entry map.
- [Anthropic — Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) describes incremental work across context windows.
- [Anthropic — Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps) explores separate generation and evaluation.
- [LangChain — Improving Deep Agents with harness engineering](https://blog.langchain.com/improving-deep-agents-with-harness-engineering/) discusses environment discovery, verification and repeated failed attempts.
- [Birgitta Böckeler — Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) distinguishes guidance before action from feedback afterward.
