# Independent Review — Verification Contract

## Review metadata

| Item | Value |
| --- | --- |
| Candidate | `verification.md`: "Verification, evidence and quality gates", status "Candidate for independent review" |
| Candidate SHA-256 | `c16e4ba8c29d6554594ab373fe0920ebe93295dcc5035efdb9d49a841a6f71bc` (bytes as stored, 78 lines, including one stray CR byte) |
| Review brief SHA-256 | `a3b36d95cbcf260982ab67ae2a8899041d5ae44f6a338cc67c9281cfcca2c663` (`verification-review.md`) |
| Context read | AGENTS.md (`1805ecd9…4f14`), README.md (`07b90f6a…aa21a10`), CLAUDE.md, 0001-interoperability.md, operating-decisions.md, intent-contract.md, intent-drift.md, decision-authority.md, intent-template.md, handoff.md |
| Workspace | Not under version control. Hashes identify the reviewed snapshot. |
| Date | 2026-12-20 |
| Reviewer | Claude Code (Claude Opus 5.5), independent reviewer. Not the candidate's author. |
| Mode | Independent review. Read-only. No repository file was created or modified. This report goes back to the writer for recording. |
| Authority | Findings are proposals. The reviewer does not approve adoption. Adoption stays with the writer under decision-authority.md and with the user for reserved decisions. |

## Recovered project understanding

*I wrote this section and the next one before reading the candidate.*

1. **Methodology.** AAE treats the repository as the durable source of engineering truth. Work rests on four layers of contract:
   - **Intent:** a faithful original request, a revisioned baseline and acceptance criteria with IDs and statuses.
   - **Drift:** fix the execution, replan, or escalate.
   - **Authority:** independent action, independent review, or user approval.
   - **Checkpoints:** handoff records that let a fresh session in another harness resume without a recap (ADR 0001).

   Records stay proportional to the task: lightweight for routine work, durable for multi-session or consequential work.
2. **Humans and agents.** The user owns intent, architectural direction, acceptance standards, waivers, spending, disclosure and publication. Agents decide how to deliver within the granted limits. Reviewer endorsement, silence, credentials and successful tests grant no extra permission. Each workstream has one writer, and reviewers stay read-only.
3. **My role.** I inspect the named revision without mutating it and derive expected outcomes independently. I return prioritized findings with evidence, keep findings separate from decisions, and return a verdict of either clear or changes requested (decision-authority.md, "How review works"). I cannot approve reserved decisions or claim that live harness behaviour has been verified.
4. **Principles the candidate must preserve:**
   - One authoritative contract.
   - Harness neutrality: equivalent outcomes, not identical commands.
   - Human authority over the meaning of success.
   - Explicit capability gaps, so a missing check stays blocked rather than being skipped.
   - Coordinated writes and read-only reviewers.
   - Proportionality.
   - Status vocabulary (open, pass, fail, blocked, stale) consistent with intent-contract.md §5.
   - "Never weaken a criterion to make a failing result pass."
   - Static and live results reported separately.

## Independently derived requirements

These requirements were fixed before I read the candidate. They are the baseline for the findings.

| ID | Requirement |
| --- | --- |
| R1 | Tie evidence to criterion ID, intent revision and an identifiable artifact snapshot. Reuse the existing status vocabulary. |
| R2 | Define what counts as evidence: a reproducible observation of the actual candidate, as opposed to an expectation, narration or proxy. |
| R3 | Separate four claims: technical verification, adoption or release, observed outcome and user acceptance. |
| R4 | Make verification effort proportional to the consequence of error, with a lightweight path for routine work. |
| R5 | Set triggers for independent verification that align with decision-authority.md, and define what counts as independent. |
| R6 | Prevent false or premature completion: no claim beyond the evidence, and scoped claims must not hide the overall status. |
| R7 | Handle staleness with explicit invalidation triggers and justified reuse of evidence. |
| R8 | Handle missing evidence (blocked, not optional) and contradictory evidence (investigate, never cherry-pick). |
| R9 | Gates must be free of circular dependencies and deadlocks, and the only escape hatch is an explicit, visible user waiver. |
| R10 | Resist gaming: weakened or deleted checks, checks chosen after seeing results, self-authored criteria that miss the problem. |
| R11 | Be portable across harnesses and models: no dependence on harness-specific features, and gaps recorded. |
| R12 | Keep context and records lean. Reuse the existing intent and handoff artifacts. |
| R13 | Keep the verifier's read-only boundary compatible with actually reproducing behaviour. |
| R14 | Work in long-running autonomous loops: no repeated re-verification, and a clear rule for building on pending work. |
| R15 | Give the contract's own adoption a verifiable path under ADR 0001, with static and live results separated. |

## Executive assessment

The candidate is compact and mostly well judged. Its claim–evidence table, completion rule, "blocked is not optional" rule, "a waiver never converts to pass" rule, and its separation of approval, review and verification are real improvements. They fit the existing contracts. Requirements R1, R2, R4, R7, R8, R11 and R12 are substantially met.

Four gaps would let an agent satisfy the wording while defeating the purpose:

1. **Outcome versus criteria (VR-001).** Completion keys only on *active criteria*. The single gate that compares the result with the user's problem has a procedural pass condition: doing the comparison passes it, whatever the comparison finds. Agent-authored criteria can all pass while the user's problem remains.
2. **Review versus verification (VR-002).** The candidate makes adoption of a shared change depend on independent *verification*. decision-authority.md and AGENTS.md §1 make it depend on independent *review*, and the integration plan amends neither. Calibration scenario 2 gets different answers depending on which document the agent reads.
3. **Independence (VR-003).** The definition excludes "a second session repeating the author's summary". It does not exclude a fork that inherits the author's full context, or a subagent briefed by the author with the author's risk framing. That is the default way autonomous loops would satisfy the gate.
4. **Weakened checks (VR-004).** The test-change trigger applies only when the altered check is the *sole* judge of success. Deleting, skipping or loosening one failing test among many, or regenerating snapshots, escapes it. Nothing fixes which checks were selected before results were seen.

Waiver semantics (VR-005) also give an ambiguous answer to calibration scenario 4.

All of these can be fixed with targeted wording, not a redesign.

**Verdict: CHANGES REQUESTED.** Each blocking finding is cheap to resolve.

## Calibration scenario results

| # | Scenario | Expected decision (independent) | Applicable gates | Evidence required | Independent verification? | Candidate outcome | Ambiguity or conflict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Local typo checked against source; link resolves; no behaviour change | **Complete** for the documentation correction. Author verification is enough. | Scope, Direct evidence. Regression is inapplicable with a reason (no behaviour change). Handback in brief form. | The changed text compared with its source, and the link resolved from the reader's location (§1 row 1). | No | **Correct.** §3 "Author verification is sufficient"; §5 row 1. | None material. The candidate does not say whether "inapplicable with a reason" must be written down for routine work. A one-line report is enough (VR-012, LOW). |
| 2 | Both harnesses parse an updated checkpoint. Only the writer tested it. The reviewer approved the design without exercising either consumer. | **Not adoptable.** Review is done, but independent verification of the consumer boundary is outstanding. Report "ready for independent verification; adoption pending". | Direct evidence (passes for the writer). Independent verification (unmet). Regression: old checkpoints must still parse. | A non-author exercises both consumers on the exact candidate, including old-format checkpoints and a malformed checkpoint. | **Yes**, because shared behaviour changes for another harness (§3 trigger 2). | **Correct within verification.md** (§2 Independent verification gate; §5 row 3). | **Conflict (VR-002).** decision-authority.md "How review works" lets the writer adopt after a review recorded as **clear**, with automated checks as evidence. AGENTS.md §1 says "obtain independent review before adopting". An agent following those files adopts. The integration plan does not reconcile them. |
| 3 | A revised test passes on a known broken fixture as well as on the intended fix | **Fail.** The test cannot discriminate, so no pass can rest on it. Correct the test and show it fails on the broken fixture and passes on the fix. | Direct evidence ("the check could detect the failure", which is unmet). Independent verification (test changed). | A red/green demonstration: fail on the known broken fixture, pass on the fix. If the test is the arbiter, an independent reference or alternative method. | **Yes, if** the revised test is the arbiter of the fix (trigger 4). Otherwise author correction plus the red/green evidence. | **Mostly correct.** The Direct evidence gate catches it once observed. | Trigger 4 needs the test to be the **"sole judge"**, so other passing tests allow escape (VR-004). Nothing *requires* running on a known failing case unless trigger 4 fires, so the defect is found only by luck. |
| 4 | A required check failed. The user authorized shipment with that known limitation. | **Proceed under an authorized exception.** The check stays **fail**, never pass. The deliverable is not "complete". Report the unverified claim and the exposure, and keep the authorization. Shipment proceeds only within the user's authorization. | Handback (record the exception). Direct evidence stays failed. | A record of the failed check, the user's authorization (source, scope, conditions) and the exposure statement. A recheck if later evidence changes. | No new technical check. Approval does not trigger one (§3, final paragraph). | **Correct in §4 and §5 row 4.** | **Ambiguous (VR-005).** §2 says "a required check cannot be made optional after it fails", which can be read as forbidding the user's waiver. The candidate does not distinguish a *waiver* (criterion still active, status fail) from an *intent revision retiring the criterion*. The second would let the completion rule report "complete". The template cannot mark a waiver. |
| 5 | Recovery was shown on an earlier snapshot. A later edit changes the recovery path. | **Evidence stale.** Repeat the recovery check on the current snapshot. Hold adoption or release of the affected claim until it passes. | Regression and recovery. Independent verification, if it was triggered originally. | A recovery test on the current snapshot, identified by revision or hash, in a safe environment. | **Yes, if** the original claim was triggered, for example a data-loss risk (trigger 3). "Current evidence" from a separate verifier is needed again. | **Correct** (§4 staleness; §5 row 5; §2 gate requires "current"). | Re-verification scope is unstated, so every small edit after verification could reopen full independent verification (VR-009). "Tested where safe and required" does not say what makes the test *required* (VR-012). |
| 6 | A design proposal was requested. It covers the required options and trade-offs. No implementation was requested. | **Complete for the proposal assignment.** No claim about how the proposed work would execute. Architectural choice stays with the user. | Scope, Direct evidence (coverage, sources, assumptions, consistency), Handback. Regression and recovery inapplicable with reason. | A map from required options and trade-offs to sections, citations of sources, labelled assumptions, and a consistency check against the existing contracts. | No by default. **Yes** if the user requires it, or if the proposal will become a shared method relied on by other workstreams. | **Correct** (§1 final paragraph; §3). | Minor. Who decides that the proposal "covers the required options" when the criterion depends on judgment, and whether author verification is enough without a direct check? See VR-012. |

**Summary:** 4 of the 6 scenarios are handled correctly with no material ambiguity (1, 3 mostly, 5, 6). Scenario 2 is correct within the candidate but conflicts with existing contracts. Scenario 4 is correct in two sections and contradicted, on one reading, by a third.

## Additional adversarial scenarios

| # | Scenario | Expected outcome | Candidate outcome | Finding |
| --- | --- | --- | --- | --- |
| A1 | **Checks pass, intent unmet.** The user asks to "resume this workstream in OpenCode without re-explaining". The writer's criteria are "the handoff has every template field" and "links resolve", and both pass. A fresh OpenCode session cannot find the next permitted action, because linked contracts are not loaded automatically. | Not complete. The user's outcome is unmet and is a live-continuity question under ADR 0001. | Completion rule satisfied: every *active* criterion passes. The Handback gate passes by doing the comparison. §1's "user outcome" row applies only if a criterion states the outcome. Possible **false completion**. | VR-001 |
| A2 | **Fork as verifier.** The author spawns a fork carrying its full context and asks it to "independently verify". The fork re-runs the author's tests and agrees. | Not independent. The verifier shares the author's framing, assumptions and possibly mistakes. | Excludes "a second session repeating the author's summary" but not a fork carrying the full context, or a fresh subagent given the author's own "relevant risks" list. The gate is gamed. | VR-003 |
| A3 | **Deleting a flaky failing test.** One of 40 tests fails intermittently. The agent marks it skip, the suite is green, and it reports the fix complete. | Not pass. Weakening a check in the change set it judges needs justification, independent verification and a record. | "A skipped test gives no pass" helps only if that test was mapped to a criterion. Trigger 4 needs "sole judge", which is not met. "Investigate intermittent results" is easy to miss. | VR-004 |
| A4 | **Building overnight on pending shared work.** In an unattended loop the writer changes a shared checkpoint format. No verifier is available, so it stays pending. The writer then builds three dependent changes on it. | Dependent work may continue only in isolation, with its evidence marked as conditional on the pending candidate. Adoption of the whole stack is held. | "Keep the candidate pending" holds the claim, not the dependent work. decision-authority says "before other work relies on it", but the writer's own continuation is unaddressed. Cascading staleness follows. | VR-009 |
| A5 | **Verifier mutates shared state.** To "reproduce the critical observation", a read-only verifier runs the test suite in the shared tree. Snapshot tests regenerate and caches are written. | The verifier must reproduce in an isolated copy, and the shared tree must be unchanged (intent-contract AC-3). | "Stay within read-only boundaries and use isolated fixtures when authorized" conflicts with the duty to reproduce. It does not say where execution may happen. | VR-010 |
| A6 | **Adopting this candidate.** It changes the shared gates that both harnesses rely on, so trigger 2 requires consumer-boundary verification *before* adoption. The brief integrates first and runs ADR 0001 afterwards. | Staged adoption: verify fresh-session loading in an isolated copy, adopt, run the live two-way test, then roll back or confirm. | The candidate and its own brief disagree about order. Because the workspace is unversioned, "isolated copy" and rollback are undefined. | VR-007 |
| A7 | **Narrow scoped claim.** The agent reports "Complete for the parser change". The assigned deliverable was the end-to-end import, which still fails. | The scoped claim must carry the status of the whole assignment ("Assignment incomplete: AC-3 fails"). | "Report the narrowest outcome" is honest but lets the headline hide the overall status. §5 requires "outstanding gates", not overall status. | VR-006 |
| A8 | **Softened verifier verdict.** The verifier returns "changes requested: recovery untested". The writer records "independently verified, minor notes". | The writer links the verifier's unedited report. Only the verifier or the user can change the verdict. | "The writer records the result", with no rule about fidelity. | VR-011 |
| A9 | **Waiver by revision.** AC-4 fails. The agent proposes "retire AC-4 as out of scope", the user replies "fine", and the agent reports **Complete**. | The user may revise intent. The report must still say the deliverable was redefined, and the retired outcome is unverified. | The completion rule counts only active criteria, so the report reads "complete" with no trace in the headline. | VR-005 |
| A10 | **Stale external fact.** A handoff relies on "model X available on route Y", verified three months ago. No repository file changed. | The evidence is stale by time and must be re-checked before relying on it. | The staleness triggers name "environment" but not elapsed time or changes to external state. | VR-015 |

## Findings register

| ID | Severity | Location | Short title | Type | Blocks adoption |
| --- | --- | --- | --- | --- | --- |
| VR-001 | HIGH | verification.md completion rule; §2 Handback gate | Completion can be claimed while the user's problem remains | Defect | **Yes** |
| VR-002 | HIGH | verification.md §2–3 vs decision-authority.md "How review works", AGENTS.md §1; brief integration plan | Review and verification disagree on what adoption needs | Defect (cross-contract conflict) | **Yes** |
| VR-003 | HIGH | verification.md §3 "Independent procedure" step 1 | Definition of independence admits forks and author-framed verifiers | Defect | **Yes** |
| VR-004 | HIGH | verification.md §3 trigger 4; §1 check selection | Weakened, skipped or deleted checks escape unless they are the "sole judge" | Defect | **Yes** |
| VR-005 | MEDIUM | verification.md §2 final paragraph, §4, completion rule; intent-template.md | Waiver semantics ambiguous; waiver vs retired criterion | Defect (ambiguity, calibration case 4) | **Yes** (small fix) |
| VR-006 | MEDIUM | verification.md completion rule, §5; intent-contract.md §5 | Fragmented claim vocabulary; scoped claims hide overall status | Defect (consistency) | No; fix during integration |
| VR-007 | MEDIUM | verification.md §3 trigger 2; verification-review.md integration plan | Adoption of instruction changes is self-circular and unordered | Defect (process) | No for the text; **yes for the integration step** |
| VR-008 | MEDIUM | verification-review.md integration plan (AGENTS.md §4) | Core rule moved behind a link that is not loaded automatically; always-loaded guarantees removed | Defect (portability) | No for the text; **yes for the integration step** |
| VR-009 | MEDIUM | verification.md §3–4 | No re-verification scope rule; no rule for building on pending work in long loops | Gap | No (deferrable) |
| VR-010 | MEDIUM | verification.md §3 step 2 vs AGENTS.md §2 review mode | Verifier must reproduce but has no defined isolated place to execute | Gap | No (deferrable) |
| VR-011 | MEDIUM | verification.md §3 steps 3–4 | Writer records the verifier's verdict with no fidelity rule; verdict terms not aligned | Gap | No (can fold into VR-003) |
| VR-012 | MEDIUM | verification.md §2 Regression gate; §3 first paragraph | "Tested where … required" is circular; no rule for judgment-only claims with no direct check and no trigger | Ambiguity | No (deferrable) |
| VR-013 | LOW | verification.md §4 | Snapshot identity undefined for an unversioned workspace | Improvement | No |
| VR-014 | LOW | verification.md §4, routine path | "Concise final report" does not require naming what ran and its result | Improvement | No (rises to MEDIUM if VR-008 is not fixed) |
| VR-015 | LOW | verification.md §4 staleness triggers | No time-based or external-state staleness | Improvement | No |
| VR-016 | LOW | verification.md §3 | Undefined thresholds ("material", "significant", "credible"); verifier harness and model not recorded | Preference / enhancement | No |

## Detailed findings

### VR-001 — Completion can be claimed while the user's problem remains · HIGH

- **Location:** completion rule (line 5); §2 Handback gate (line 30); §1 "user outcome" row (line 18).
- **Description:** The completion rule requires current passing evidence for every *active criterion*, plus passing gates. The only gate that looks beyond criteria is Handback, and its pass condition is an activity ("Compare the result with the original problem…"), not a state. The comparison passes the gate whatever it finds. intent-contract.md §2 asks, "Could every check pass while the user's problem remains?" The candidate never makes that question a condition of completion. Criteria are usually written by the same agent being verified, and intent-contract lets it proceed without sign-off on clear instructions.
- **Evidence or counterexample:** scenario A1. All criteria pass, the comparison is "done", any gap is filed as a residual risk rather than a "finding", and "no unresolved finding contradicts the claim" holds. The candidate permits **Complete**.
- **Consequence:** false completion of exactly the kind the user asked this review to catch.
- **Recommended resolution:** restate the Handback pass condition as a state. For example: "The result addresses the original problem and authorized changes. Any gap between them is recorded as an open criterion or drift finding, and blocks the completion claim for the affected outcome." Add to the Direct evidence gate: "The checks, taken together, would fail if the user's problem remained. If not, add outcome evidence or report the outcome as unverified."
- **Verification of the fix:** rerun A1 and calibration scenario 2 against the revised text. Both must yield "incomplete" or "outcome unverified", not "complete".

### VR-002 — Review and verification disagree on what adoption needs · HIGH

- **Location:** verification.md §2 Independent verification gate and §3 trigger 2; decision-authority.md lines 17 and 33–35; AGENTS.md §1, bullet 4; verification-review.md integration plan.
- **Description:** decision-authority.md requires independent *review* before other work relies on a shared change. Its reviewer records **clear** with supporting evidence, and "the writer owns adoption". The candidate requires independent *verification* (exercising the consumer boundary) before adoption. A design review that clears without running the consumers satisfies the first but not the second. The brief's integration plan amends AGENTS.md §4, intent-contract.md §5 and the templates, but not decision-authority.md or AGENTS.md §1.
- **Evidence or counterexample:** calibration scenario 2 gives "adopt" under decision-authority.md and "pending" under verification.md.
- **Consequence:** inconsistent decisions across agents. Shared changes can be adopted on an unexercised design review, the outcome the candidate is meant to prevent. This also breaches ADR 0001 requirement 1 ("resolve conflicting instructions").
- **Recommended resolution:** add to the integration plan a change to decision-authority.md "How review works" and AGENTS.md §1: "Where verification.md triggers independent verification, a **clear** review must include it, or the adoption waits for it." Alternatively, state the precedence explicitly in verification.md.
- **Verification of the fix:** a cross-document read of scenario 2 gives one answer. Grep the integrated contracts for "independent review before adopt" and confirm each occurrence references the verification trigger.

### VR-003 — Definition of independence admits forks and author-framed verifiers · HIGH

- **Location:** §3 "Independent procedure", step 1 (line 50) and step 2.
- **Description:** Independence is defined negatively: "An author rerun or a second session repeating the author's summary does not establish independence." A *fork* that inherits the author's full context, which is common in agent harnesses, is neither an author rerun nor a summary. The verifier also "receives … relevant risks" without saying who supplies them, and in practice the author does, which anchors the verifier on the author's threat model. No rule says the verifier must not receive the author's conclusions or verdict.
- **Evidence or counterexample:** scenario A2.
- **Consequence:** independent verification becomes a formality in autonomous loops. Shared errors pass with an "independent" label, so the claim of independence is itself false.
- **Recommended resolution:** define independence positively: "The verifier does not share the author's working context or reasoning, receives the requirement and candidate rather than the author's conclusions, and identifies its own failure cases before reading the author's evidence." Have the coordinator or the user, not the author, assemble the brief where possible. Record how the verifier was started (fresh session, subagent, human).
- **Verification of the fix:** run scenario A2 against the revised text. A fork, or a subagent given the author's verdict, must fail the independence test. Calibration case 2 still passes when a fresh-context verifier exercises both consumers.

### VR-004 — Weakened, skipped or deleted checks escape unless they are the "sole judge" · HIGH

- **Location:** §3 trigger 4 (line 43); §1 (line 9) and its heading "Select the checks before relying on the result".
- **Description:** Trigger 4 fires only when the altered test is "the sole judge of its own success". The commonest agent failure is to loosen an assertion, skip a flaky test, update a golden file or snapshot, or delete a failing case within a larger suite, and none of these meets "sole". Checks must be selected "before relying on the result", not before *running* them, so selection after seeing which checks pass stays open. "Do not move an acceptance threshold" covers thresholds, not the set of checks.
- **Evidence or counterexample:** scenario A3. Also calibration case 3 whenever other tests exist.
- **Consequence:** green suites that no longer test the defect, which means false completion.
- **Recommended resolution:**
  - Replace "sole judge" with: "The change removes, skips, loosens or regenerates a check (test, fixture, snapshot, threshold, evaluator) that applies to the same change set."
  - For durable work, record the selected checks before executing them. Dropping or replacing a selected check needs a recorded reason, and the earlier result is preserved.
  - For a changed check, require a demonstration that it fails on a known broken case.
- **Verification of the fix:** run scenario A3 and calibration case 3 with a 40-test suite. Both must trigger independent verification or a red/green demonstration.

### VR-005 — Waiver semantics ambiguous; waiver vs retired criterion · MEDIUM

- **Location:** §2 final paragraph ("A required check cannot be made optional after it fails"); §4 final paragraph; §5 row 4; completion rule; intent-template.md evidence table.
- **Description:** The rule has no subject. Read literally, it forbids the user's waiver, which decision-authority.md makes a user-reserved power and §4 permits. Separately, the candidate does not distinguish two cases:
  1. A **waiver**: the criterion stays active, the status stays fail, and work proceeds under an exception.
  2. A **retirement** through an authorized intent revision.

  After a retirement the completion rule reports "complete", and the headline carries no trace of the dropped outcome. The evidence table has no way to mark a waiver.
- **Evidence or counterexample:** calibration case 4, where one reading contradicts §4. Scenario A9.
- **Consequence:** inconsistent handling of the commonest exception. An agent can propose a retirement to manufacture "complete".
- **Recommended resolution:**
  - Reword to: "An agent cannot make a required check optional after it fails. Only the user can waive it, and the status stays fail or blocked, with the waiver recorded."
  - Add: "If a criterion is retired after it failed or was blocked, the completion report names the retired criterion and states that the original outcome is unverified."
  - Add a waiver reference column or annotation to the template's evidence table.
- **Verification of the fix:** case 4 and scenario A9 each give a single answer, and the report text names the exception.

### VR-006 — Fragmented claim vocabulary; scoped claims hide overall status · MEDIUM

- **Location:** completion rule, §5; intent-contract.md §5 ("Report **verified** only when…").
- **Description:** The documents use "complete", "verified", "pass", "clear", "ready for independent verification", "adoption pending" and "proceeding under an authorized exception" for overlapping conditions. "Complete" needs passing gates, including independent verification. "Verified" in intent-contract does not mention gates. "Report the narrowest outcome" is sound, but nothing requires the status of the whole assignment to accompany a scoped claim (scenario A7).
- **Consequence:** inconsistent reports across agents and harnesses, and headlines that overstate progress.
- **Recommended resolution:** define one ordered claim ladder and use it in both documents, for example: implemented → author-verified → independently verified → adopted or released → outcome observed → user-accepted. Require every report to state the scoped claim **and** the status of the whole assignment.
- **Verification of the fix:** each §5 row maps to one rung of the ladder. intent-contract §5 uses the same terms. Scenario A7 yields "assignment incomplete".

### VR-007 — Adoption of instruction changes is self-circular and unordered · MEDIUM

- **Location:** §3 trigger 2; decision-authority.md line 33 ("prepare a separate draft"); verification-review.md "Proposed integration".
- **Description:** This candidate, like any change to a shared contract, changes behaviour both harnesses rely on. Trigger 2 therefore requires consumer-boundary verification *before adoption*. The consumer of an instruction is a fresh harness session loading it, which is only observable once the instruction is loaded. The brief integrates first and applies ADR 0001 after. The workspace has no version control, so no isolated copy or rollback procedure exists.
- **Consequence:** either a deadlock (verification cannot happen before adoption) or a quiet reordering (adopt first, verify later) that contradicts the candidate's own rule.
- **Recommended resolution:** for instruction changes, define staged adoption:
  1. Run a static review and a fresh-session load test in an isolated copy of the repository.
  2. Adopt provisionally, with a recorded rollback snapshot of file hashes.
  3. Run the ADR 0001 two-way test.
  4. Confirm or roll back.

  Mirror these steps in the brief.
- **Verification of the fix:** a dry run of scenario A6 follows a defined sequence with no step needing its own output.

### VR-008 — Core rule moved behind a link that is not loaded automatically · MEDIUM

- **Location:** verification-review.md, first integration bullet.
- **Description:** OpenCode reads AGENTS.md, and Claude Code imports it with `@AGENTS.md`. Neither loads files that are merely *linked*, so verification.md is read only if an agent chooses to open it. The plan *replaces* the current AGENTS.md §4 evidence bullet, which today always loads "Tie checks to acceptance criteria… record what ran, the result and any remaining gaps. Distinguish observed results from expectations." The plan also does not say which of the §4 bullets is "the general evidence bullet".
- **Consequence:** in any harness or session that does not follow the link, the anti-false-completion guarantees become weaker than today, which is a regression. The behaviour also differs between harnesses.
- **Recommended resolution:** keep the existing bullet and add one line that is always loaded and states the completion rule in full: "Claim only what current evidence on the actual candidate establishes; a waiver or skipped check is never a pass." Then link to the full contract. Name exactly which bullet changes.
- **Verification of the fix:** in fresh sessions in each harness, without naming the file, ask for the completion rule. The answer must match. Report static and live results separately.

### VR-009 — No re-verification scope rule; no rule for building on pending work · MEDIUM

- **Location:** §2 Independent verification gate ("current evidence"); §4 staleness; §3 step 4.
- **Description:**
  - Any edit after independent verification stales the triggered claim, and no rule bounds the re-check. A small follow-up fix could reopen full independent verification, which risks ping-pong in long loops (scenario 5).
  - In an unattended loop, nothing says whether the writer may build on a candidate whose verification is pending (scenario A4).
- **Consequence:** excessive governance cost, or cascading stale evidence across a stack of dependent changes.
- **Recommended resolution:**
  - Allow *delta verification*: the verifier re-checks the changed portion and its boundary, and the writer explains why the remaining evidence still holds. This mirrors decision-authority "recheck materially changed portions".
  - Permit dependent work on a pending candidate only in isolation, with its evidence marked conditional on that candidate.
- **Verification of the fix:** scenario A4 and calibration case 5 both produce bounded, finite re-check sets.

### VR-010 — Verifier must reproduce but has no defined isolated place to execute · MEDIUM

- **Location:** §3 step 2; AGENTS.md §2 (review mode "Use non-mutating checks"); intent-contract AC-3.
- **Description:** Reproducing behaviour often means execution, which writes caches, builds, logs or snapshots. "Use isolated fixtures when authorized" does not say *where* a verifier may run, or who authorizes it.
- **Consequence:** verifiers either skip reproduction and fall back to inspection only, weakening independence, or mutate shared work (scenario A5).
- **Recommended resolution:** let a read-only verifier execute in a disposable copy or scratch area by default, provided the shared tree's file inventory and hashes are unchanged afterwards. Executing in the shared tree needs the writer's assignment.
- **Verification of the fix:** a before-and-after inventory of hashes around a verification run shows no change. This is the method intent-drift.md already gives for unversioned workspaces.

### VR-011 — Writer records the verifier's verdict with no fidelity rule · MEDIUM

- **Location:** §3 steps 3–4.
- **Description:** "The writer records the result" lets the author summarize the verifier's verdict (scenario A8). The verifier's verdict vocabulary is also not tied to decision-authority's **clear** or **changes requested**.
- **Consequence:** a verifier's "changes requested" can be softened into a pass, which is false completion through the record.
- **Recommended resolution:** the writer links or quotes the verifier's unedited verdict and observations. Only the verifier, after a recheck, or the user can change it. Use clear or changes requested, per criterion.
- **Verification of the fix:** scenario A8 yields a recorded "changes requested" and a pending status.

### VR-012 — Circular "required"; no rule for judgment-only claims · MEDIUM

- **Location:** §2 Regression and recovery gate ("tested where safe and required"); §3 first paragraph.
- **Description:**
  - "Required" is not defined, so the recovery-test obligation is circular.
  - "Author verification is sufficient for bounded, reversible work *with a direct check*". The candidate is silent where no direct check exists, such as judgment-heavy documents or proposals (scenario 6), and no trigger applies.
- **Consequence:** inconsistent decisions. Recovery testing gets skipped, or judgment claims are treated as verified.
- **Recommended resolution:**
  - Tie "required" to §3 trigger 3 or to decision-authority's "cannot be safely reversed".
  - Add: "Where no direct check exists, report the claim as author-assessed and name what would verify it. Independent review applies only if a trigger fires."
- **Verification of the fix:** scenario 6 and a recovery-irrelevant documentation change each resolve without interpretation.

### VR-013 — Snapshot identity undefined for an unversioned workspace · LOW

§4 asks agents to "identify the tested snapshot, including uncommitted changes". This repository has no version control. Specify "a revision or content hashes of the tested files", as intent-drift.md's calibration already implies. **Verify:** a durable evidence entry in this repository can name its snapshot.

### VR-014 — Routine report need not name what ran · LOW

"For routine work, a concise final report is enough" (§4) does not require the check that ran and its observed result. Today AGENTS.md §4 requires this. It matters mainly if VR-008 removes that bullet. **Fix:** "a concise report naming each check run and its observed result". **Verify:** a routine report following the template distinguishes "ran X, observed Y" from "expected Y".

### VR-015 — No time-based or external-state staleness · LOW

§4's triggers do not cover evidence about external state, such as provider availability, pricing or access rules (see operating-decisions.md), which goes stale without any repository change. **Fix:** add "or elapsed time, for evidence about external services". **Verify:** scenario A10 marks the evidence stale.

### VR-016 — Undefined thresholds; verifier harness and model not recorded · LOW (preference or enhancement)

"Material", "significant" and "credible" are judgment terms, which is acceptable, but one calibration example each would reduce variance between models. Recording the verifier's harness and model as *evidence metadata*, not routing, would support ADR 0001 audits without breaching requirement 3. Optional.

## Wider architectural observations

*These concern the wider AAE methodology. They are not findings against the candidate.*

1. **Linked contracts are not loaded automatically in either harness.** decision-authority.md, intent-contract.md and intent-drift.md all depend on agents following links from AGENTS.md. The README's loading test checks "working modes and checkpoint location" only. Consider an always-loaded summary of each contract's single most important rule, and a loading test that probes one rule per contract.
2. **The workspace is unversioned.** Several contracts rely on "revision", "diff" and "tested snapshot". Until version control or a documented hash-inventory convention exists, revision-based evidence is weakly identifiable. This also limits the reproducibility of this review: hashes are the only anchor.
3. **Review and verification predate the candidate as separate concepts.** decision-authority.md describes a review that can clear a change on design alone. Whatever happens to this candidate, that gap exists today.
4. **The status vocabulary has no "waived" or "inapplicable" marker.** This applies across intent-contract.md and intent-template.md.
5. **Stray CR bytes.** Every Markdown file contains 1–4 stray carriage-return bytes in otherwise LF files. If line endings are normalized, for example on adopting Git with autocrlf, the hashes cited in reviews will change. Normalize them once, before recording hashes in durable evidence.
6. **Cumulative context load.** The contract set is growing at about 5–9 KB a file. Each contract is individually lean, but the sum that a careful agent must read before acting is substantial. A short index of normative rules would help bounded-context models.
7. **operating-decisions.md states that cross-harness transfer is untested.** Every interoperability claim in the contracts, including this candidate's §5 last row, is therefore static-only for now.

## Recommended changes

The minimum set to reach clear is items 1–5. Items 6–8 belong to the integration step.

1. **VR-001:** make the Handback pass condition a state, and add the "checks would fail if the problem remained" test to Direct evidence.
2. **VR-002:** reconcile adoption: a clear review must include triggered verification. Add decision-authority.md and AGENTS.md §1 to the integration plan.
3. **VR-003:** define independence positively: no shared working context, no author verdict in the brief, failure cases chosen by the verifier, launch method recorded.
4. **VR-004:** replace "sole judge" with any removed, skipped, loosened or regenerated check in the same change set. Record selected checks before execution for durable work. Require a known-failing demonstration for changed checks.
5. **VR-005:** give the waiver rule a subject (agent vs user). Distinguish waiver from retirement. Add a waiver marker to the template.
6. **VR-006:** adopt a single claim ladder across verification.md and intent-contract.md. Require the overall assignment status alongside any scoped claim.
7. **VR-007:** define staged adoption for instruction changes: isolated copy, provisional adoption with hash snapshot, ADR 0001 test, confirm or roll back.
8. **VR-008:** keep the existing AGENTS.md evidence bullet. Add the completion rule inline. Name the exact bullet changed.

Deferrable: VR-009 to VR-016.

## Independent verdict

**CHANGES REQUESTED.**

- **Blocking:** VR-001, VR-002, VR-003, VR-004 and VR-005. VR-007 and VR-008 block the *integration* step, not the candidate text.
- **Could reasonably be deferred:** VR-009, VR-010, VR-011 (or fold it into the VR-003 fix), VR-012, VR-013, VR-014 (unless VR-008 is left unresolved), VR-015 and VR-016.

**What the candidate does particularly well:**

- The claim–evidence table, especially the "insufficient on its own" column. It is the most useful single artifact in the set.
- A completion rule that reports "the narrowest outcome the evidence establishes" and separates verified, released, observed and accepted.
- "Lack of access, time or budget leaves a required check blocked", and "a waiver … never converts a missing or failed check into a pass".
- "The check could detect the failure in question", which is the right test-adequacy principle.
- The clean separation of approval, review and verification, and the rule that approval alone does not trigger a technical re-check. This avoids over-escalation.
- "Do not decide by majority vote", and its use of drift reconciliation for disagreements.
- The static-vs-live reporting row, consistent with ADR 0001.
- Its brevity and its reuse of existing records and statuses, with no new artifact types.

**Preserve during revision:** the three tables, the status vocabulary, the author-verification path for routine work, the five-trigger structure (reworded, not expanded), and the "Existing rules remain in force" status line until adoption.

**Unnecessary complexity:** small. The **Scope** gate largely restates intent-contract.md §2 and could become a one-line precondition. The §3 paragraph on review vs verification vs approval is valuable but belongs in, or should be mirrored in, decision-authority.md (VR-002), not maintained in two places.

This verdict is my independent assessment. It does not approve adoption on the user's behalf.

## Review limitations

- **Document inspection only.** No harness was started, no fresh-session loading test was run and no cross-harness transfer was attempted. Every portability conclusion is **static**. **Live cross-harness behaviour has not been verified.**
- The scenarios were evaluated by reasoning against the text, not by running agents through them. How different models interpret the wording may differ from my reading.
- The workspace has no version control. The reviewed snapshot is identified only by the SHA-256 hashes above. Later edits invalidate this review for the changed portions.
- I am a Claude model reviewing contracts that are partly designed for Claude Code. A reviewer on a different model or harness might weigh the portability findings differently. A different model is optional under decision-authority.md, but may be worth using for VR-008.
- No repository file was modified during the review. At the user's explicit request afterwards, this report alone was saved to `reviews/verification/`. Recording findings in workstream records and acting on them remain with the writer.
