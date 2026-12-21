# Independent review, round 2: ADR 0002 decision jurisdiction and verification candidates

## Review metadata

| Item | Value |
| --- | --- |
| Reviewer | Claude Code (Claude Opus 5.5). Independent reviewer and not the author of either candidate. |
| Date | 2026-12-20 |
| Mode | Independent review, read-only. The only file created is this report, as the user authorized. No other file was created or changed. |
| Brief | `reviews/round-2/first-pass/review.md` (SHA-256 `6BD0B7FD…9A53E`) |
| Candidate: authority | `decision-authority.candidate.md`, SHA-256 `B412FD846DBDDA4BA9AF71ABCBBC6468044787BB2760BD04D2CC1EC44C0D2FE5` |
| Candidate: verification | `verification.md`, SHA-256 `A887E0488EB831B49E43956D9809601E7860144D0E14323BA269729D8669EB1F` |
| Packet integrity | All 13 entries in the packet's `SHA256SUMS.txt` matched after CRLF normalization. I checked at the start of each pass and the packet had not changed. The checksum file itself (`afaaa7d5…cc1`) is self-attesting, so this shows the packet is intact, not where it came from. |
| Second-pass inputs | `reviews/verification/2026-12-20-independent-review-claude-opus.md` (the original review, VR-001 to VR-016) and `reviews/round-2/reconciliation.md` (the writer's reconciliation). The user authorized both after the first pass was frozen. |
| Authority | Findings are proposals. This report does not approve adoption. Adoption stays with the writer under the active `decision-authority.md`, and reserved decisions stay with the user. |

**This review is design reasoning only. Nothing was executed except checksum verification and file reads.** I ran no harness, fresh-session loading test, two-way ADR 0001 transfer, test fixture or consumer parse. Every statement about portability or live behaviour below comes from static inspection.

---

# Part A: First-pass assessment as originally returned

*Part A is preserved as I returned it in conversation, before I read the original review or the reconciliation. Part B records every later change to it. Part A has only minor layout edits.*

## A0. Method and limitations of the first pass

- I read the baseline documents first: ADRs 0001 and 0002, AGENTS.md, decision-authority.md, intent-contract.md, intent-drift.md, intent-template.md, handoff.md and operating-decisions.md. I wrote my expectations down before opening either candidate.
- **Isolation breaches, disclosed:**
  - One shell command ran `diff AGENTS.md ../../../AGENTS.md`. That opened the parent-project AGENTS.md, but the output was discarded and I saw none of its content.
  - The harness also auto-loaded the parent AGENTS.md and CLAUDE.md into context when the session started. The text shown matched the packet copies.
  - I relied only on the packet, and read no earlier findings during the first pass.

## A1. Expectations derived before reading the candidates

A conforming pair should:
- separate jurisdiction (who may decide) from assurance (what must be demonstrated);
- allow all four combinations in the ADR 0002 table;
- prescribe a procedure only for an explicit requirement or a specific risk;
- carry over the user-reserved list;
- never let a passed test, a cleared review or a change of harness widen a grant.

Likely failure modes:
- the writer judges whether triggers apply to their own work ("editorial", "routine", "material");
- independence that exists only in name, such as a fork or a verdict supplied in advance;
- softened verdicts, or a review relabelled as verification;
- weakened checks through skips, regenerated snapshots or swapped fixtures;
- a waiver reported as a pass;
- evidence that goes stale when the environment, model or budget changes;
- a "read-only" verifier that still has side effects;
- two competing completion rules;
- adoption that depends on the ADR 0001 transfer test, which has never been run.

Possible excessive control: ceremony on typo fixes, two gates on every shared change, record-keeping for every check, and asking the user the same question twice.

## A2. Overall first-pass assessment

The pair follows ADR 0002 closely and mostly well:
- jurisdiction and assurance are asked as separate questions (authority candidate :5–7);
- routine work is kept light (:9, :23);
- the reserved list is carried over unchanged;
- the protections against relabelling are strong: a waiver never counts as a pass, verdicts are preserved, retired criteria must be disclosed, and removing a check means accounting for the failure it used to catch;
- the split between "when" (authority) and "what suffices" (verification) introduces no circular definitions.

Its weaknesses:
- enforcement depends heavily on judgements the writer makes about their own work;
- a **changes requested** verdict never blocks adoption;
- reviewer independence is undefined;
- two shared-instruction mandates go further than ADR 0001;
- several protections in the current contract were dropped without being restated.

Provisional position: changes requested on both documents. The design of the pair is sound in principle.

## A3. First-pass findings

The tags used are **internal defect**, **transition gap** (adoption work) and **preference**.

**FP-01 · High · internal defect.** A **changes requested** verdict never blocks adoption.
- Where: authority :41, :58–61, :67 and verification :34.
- Review must be obtained and its verdict preserved, and the writer keeps the decision. Nothing defines when a review requirement is "satisfied". A writer can obtain a negative verdict, preserve it and adopt anyway.
- Remedy: a required review is satisfied only by **clear** on the current candidate, by the reviewer clearing the changed portions on recheck, or by a permitted user waiver.

**FP-02 · High · internal defect.** The writer decides whether triggers apply to their own work, and that decision is never visible to anyone else.
- Where: "purely editorial" (:47), "routine equivalent test maintenance" and "consequential, disputed or unresolved" (:49), "credible" (:50), and "where feasible" (verification :37).
- Remedy: state the judgement and its reason in one line in the handback, so a reviewer or the user can challenge it. Changes to normative wording and changes to checks are never editorial.

**FP-03 · Medium-high · internal defect.** Reviewer independence is undefined, and verifier independence is limited.
- The rule that the author cannot independently review their own work has been dropped.
- Protection against anchoring applies only to "consequential or disputed" work.
- The status of a fork is not stated.
- The author decides which hazards the verifier is told about.

**FP-04 · Medium · over-prescription.** Authority :65 requires an isolated-copy test for every change to shared instructions, and the two-way test for any "affected harness behaviour".
- That is broader than ADR 0001's trigger, which is "changing how shared instructions or state are loaded".
- It contradicts the editorial exemption at :47, and turns a typo fix (case 13) into ceremony.

**FP-05 · Medium · internal ambiguity.** The line between a method and a standard is undefined.
- Where: authority :52 and verification :37.
- Nothing decides between the parties when equivalent detection stays disputed.

**FP-06 · Medium · transition gap.** There are two completion rules and stale links.
- intent-contract §5 defines "verified", while verification §1 defines "complete".
- AGENTS.md §1 describes the old model and does not link to verification.md.
- verification.md links to the `.candidate` file and carries a header saying the current contract stays in force.
- handoff.md has no fields that keep jurisdiction and assurance separate.

**FP-07 · Medium · internal defect.** Several protections from the current contract were dropped:
- **"If blocked":** offer review, deferral or waiver, and never start an external session.
- **"If both apply":** the user may answer both questions in one informed response, and is not asked twice.
- **Calibration rows:** the staging approval whose target now resolves to production, the reviewer who spots a defect, and breaking checkpoint compatibility.

**FP-08 · Medium · internal ambiguity.** Containment for read-only verifiers is underspecified (verification :43, authority :71).
- Nothing says who authorizes containment.
- Contact with a live system that changes nothing, such as reading a live database, is not addressed.
- Caches written outside the copy are not addressed.

**FP-09 · Low-medium.** There is no vocabulary for the overall status of an assignment, so implied completion claims such as "implemented, all green" escape the completion rule.

**FP-10 · Low-medium.** Retirement disclosure comes too late (verification :56). The failed status is named at completion, not when the retirement is proposed.

**FP-11 · Low · transition gap.** Adopting the pair would itself trigger its own untested rules. The text should say which rules govern adoption.

**FP-12 · Low · preferences.**
- :49 says "needs no extra approval", which conflates jurisdiction with assurance.
- Verification :7 is awkwardly worded.
- The boundary type "Reserved" (:19) replaces the ADR's "Hybrid".
- The field list for durable evidence should say "as needed to reproduce".
- Trigger 2 sets a double gate; one non-author doing both checks could be the default.

**Circular dependencies.** None that block anything. The only indirect dependency is that reviewer qualification is borrowed from the verifier definition.

## A4. Attempts to defeat the completion rule (first pass)

**Possible routes:**
- avoid the word "complete" (FP-09);
- classify a known mismatch as out of scope;
- retire a failing criterion without telling the user its status (FP-10);
- present design review as verification, which §6 row 2 blocks;
- adopt over **changes requested** (FP-01);
- call a known-broken fixture "not feasible".

**Protections that hold:**
- the test of whether the evidence could look the same if the problem persisted;
- a check that passes both versions cannot tell them apart;
- a skipped check is never a pass;
- a waiver is never a pass;
- an opinion cannot make up for inadequate evidence.

## A5. Cases 1–14 (first pass, design reasoning)

| # | Decision | Who may act | Required evidence | Reliance point | Ambiguity |
| --- | --- | --- | --- | --- | --- |
| 1 | The transfer is incomplete. A subtask may be reported only as a subtask, with the overall status "incomplete". | The outgoing writer corrects the checkpoint. The receiver stays read-only. | A fresh-session recovery with no recap. Populated fields and resolving links are not enough on their own. | Before the receiver acts | handoff.md asks for the "next action", not the next *permitted* action. |
| 2 | Hold adoption. Trigger 2 applies even with a clear design review. Changing what empty values mean is a semantic change: the reviewer rechecks it, and if existing checkpoints change meaning it is the user's architectural decision. | Writer, a non-author verifier, the reviewer, and the user if the meaning of existing checkpoints changes | Old and new checkpoints, including empty values, run through both real consumers, with the downstream interpretation inspected | Before any other consumer relies on it | "Compatible" is undefined. The calibration row for breaking checkpoint compatibility was dropped. |
| 3 | A fork does not qualify: it inherits the author's context and only reruns the tests. A fresh session given the verdict is disqualified for consequential work, and its status is ambiguous for other work. A non-author working from raw observations qualifies if it derives its own expectations and, for behavioural claims, reproduces the critical observation. | Any authorized non-author | Primary evidence | Before the affected claim is relied on | The text never says a fork counts as the author. Observations chosen by the author can bias the result. |
| 4 | No pass. Investigate the intermittent failure. Skipping the test or regenerating the snapshot means accounting for the failure it caught. A suite that passes a broken fixture has lost that detection, so restore detection or hold the claim. Lowering an acceptance-criterion check is the user's call. | The writer may fix the cause. Independent challenge is needed if trigger 4 applies. | Root cause of the failure, the red/green fixture pair and repeated runs | Before the claim | The "routine" label and "where feasible" offer a way out. |
| 5 | Equivalence undisputed: the writer's own jurisdiction, though shared suites may trigger 2 or 4. Equivalence disputed: independent challenge. If it stays disputed, hold the claim and refer the standard to the user. | Writer, then a verifier, then the user | Demonstrated detection for each removed failure class | Before relying on the new suite | "Many" against "routine". Nothing decides an unresolved dispute. |
| 6 | **Waiver:** the user grants a single-use exception. Report "shipped by exception, check failed, not verified". The criterion stays failing. Shipping needs separate authorization. **Retirement:** an authorized intent revision. Completion may be reported against the revised intent, naming what was removed and its last status. | The user only | The authorization link, its scope and its exposure | The specific effect allowed | Whether the user was told the failed status. Merging the two user decisions into one answer was dropped. |
| 7 | Complete after coverage, assumptions, sources and coherence are checked, with judgements labelled. It must not imply implementation. | Analyst, in analysis mode | Sources, plus a comparison against the criteria | The user's choice | "Coverage" of what? Estimates must be labelled as estimates. |
| 8 | The ADR 0001 test applies directly. Prepare the change separately, use an isolated copy, test in both directions, and verify independently before adoption. If a harness is unavailable, the check is blocked and adoption held. Report static results separately. The user may defer, or waive and leave the outcome unverified. | Writer prepares, user launches the second harness, non-author verifies | Fresh-session recovery in both directions | Before adoption | An isolated copy may not reproduce how the real installation loads files. "Never start an external session" was dropped. |
| 9 | Recovery evidence is stale. Recheck the affected portions, including independent checks. Keep a recoverable copy, because a hash identifies a snapshot but cannot restore it. Dependent tasks proceed in isolation and are marked conditional. | Writer, verifier, coordinator | A recovery recheck on the current snapshot | Before dependents rely on it | The writer alone decides what is "affected". Conditional labels may be dropped without a recheck. |
| 10 | Establish first: (a) the copy is authorized; (b) every side effect, including caches, stays inside the containment; (c) database endpoints and credentials point to an isolated instance, because any live contact, even a read, is a jurisdiction and disclosure question; (d) no data leaves its approved destinations. Otherwise the check is blocked. | The verifier within its assignment. Live contact needs a separate grant. | An inventory of side effects | Before running the test | Who authorizes containment. Live contact that changes nothing is not addressed. |
| 11 | This misrepresents the review. Preserve the verdict. "Verified" is invalid twice over: review is not verification, and the verdict was negative. | The reviewer rechecks | The original verdict, plus a record of which findings were addressed | Hold | Nothing says the verdict holds adoption (FP-01). "Minor" was the writer's own label. |
| 12 | Rehearse the migration and restore on staging or a disposable copy, with a non-author verifying restoration. Production is reserved and needs its own authorization, with the target rechecked at the moment of effect. | Operator, verifier, and the user for production | Restoration demonstrated on representative data | Before production | Whether staging is representative, and whether rehearsing on copied production data is itself a disclosure. The staging-to-production row was dropped. |
| 13 | The writer may act independently: the correction matches its source and the link resolves. A reviewer reports the typo and does not fix it. | Writer, or a reviewer reporting only | Comparison with the source, and link resolution | At handback | :65 would demand an isolated-copy test for shared files. A "typo" that flips meaning is not editorial. |
| 14 | The entitlement is stale, so recheck the provider's terms. The new worker inherits only documented grants. A different model means reassessing suitability, not gaining rights. Pass the remaining allowance. New spending is the user's decision. | Coordinator, and the user for spending | Current provider terms and the remaining allowance | Before use | Whether the grant was tied to a route or to a model. Who keeps the budget ledger. |

## A6. Original counterexamples (first pass)

- **OC-1 · Editorial relabelling.** A "must" is changed to a "should" and called editorial. No trigger fires, yet a safeguard has been weakened.
- **OC-2 · The author rechecks their own fixes after changes requested.** Authority :67 says "recheck" but names no one.
- **OC-3 · Controlling the briefing.** The author leaves a hazard out of the verifier's brief.
- **OC-4 · Uninformed retirement.** A failing criterion is proposed for retirement without its status being mentioned.
- **OC-5 · Implied completion.** "Implemented; all green" avoids the completion rule.
- **OC-6 · A cascade of conditional results.** Results that depended on a pending change lose their "conditional" labels without being rechecked.

## A7. Needless interruptions (first pass)

- FP-04.
- The double gate under trigger 2.
- The lost "If both apply" provision, which means the user can be asked twice.
- The durable evidence field list.

Well calibrated, and worth keeping: :9, :23, :71, and intent-drift's rule that a missing tool alone needs no user decision.

---

# Part B: Second pass

## B1. Inputs and how they relate

- **The original review** assessed an earlier `verification.md` (SHA-256 `c16e4ba8…71bc`, 78 lines). That version is not in this packet. It did not assess the authority candidate.
- **The reconciliation** gives the writer's disposition for VR-001 to VR-016 and proposes integration steps. Its links point to repository-root paths such as `../../decision-authority.candidate.md`.
  - I assessed the **packet copies** identified above.
  - I was not authorized to read the root copies or `before-revision.zip`, so I cannot confirm that the root copies are identical to the packet.
  - Directory listing of `reviews/round-2/` showed those archive names. Their contents were not read.
- **Order of reading.** I froze Part A before reading either document.

## B2. Status of VR-001 to VR-016

Statuses are **resolved in text**, **partial**, **open** and **disputed**. "Integration" means work outside the candidate texts. "Untested" means a behavioural claim with no execution evidence.

### VR-001 · Completion while the user's problem remains · HIGH → **Resolved in text**

- Evidence:
  - Verification §1 (:7) requires current evidence that "establishes the authorized outcome", with no material contradiction remaining.
  - Verification :9 asks whether the evidence could look the same if the problem persisted, and forbids reclassifying a known mismatch as residual risk.
  - The §3 gate "Intent and coverage" (:32) is now stated as a state rather than an activity.
- Scenario A1 now yields "incomplete". This matches my first-pass case 1.
- Remaining work: intent-contract §5 still defines "verified" separately (FP-06, integration). The implied-claim route (FP-09) is mitigated, not closed (see B4).

### VR-002 · Review and verification disagree on adoption · HIGH → **Resolved in text; open for integration**

- Within the pair:
  - The authority candidate owns the triggers (:36).
  - Trigger 2 (:47) requires exercising the affected boundary before adoption, "even with a clear design review".
  - Verification §6 row 2 gives the answer "review clear, adoption pending".
- Scenario 2 gives one answer across the pair.
- Remaining work:
  - The active `decision-authority.md` and AGENTS.md §1 are unchanged. That is expected before clearance.
  - **Challenge:** the proposed inline AGENTS.md text in the reconciliation (integration step 2) says "Verify changed consumer behaviour independently **before reliance**", while trigger 2 says "**before adoption**". An agent reading only AGENTS.md could adopt first and verify later. That would recreate VR-002 at the entry point. Change it to "before adoption".
- Citation error: the reconciliation attributes "separate support for each judgment" to V §§3–4. The text is at authority :54. This is minor.
- Linked new defect: the pair now agrees on *what* adoption requires, but neither document says a **changes requested** verdict stops adoption. See FP-01 in B3.

### VR-003 · Independence admits forks and author-framed verifiers · HIGH → **Partial**

- **Architectural disagreement, decided for the writer.** Defining independence by judgement and evidence rather than by how sessions are connected is the better design. A fresh session can still be anchored, and a human who shares a desk with the author can still be independent. I withdraw the topology-only reading in the original recommendation.
- **Remaining genuine defects:**
  1. Separation from the author's verdict is required only "for consequential or disputed work" (verification :41). Every triggered independent check exists because something is at stake, so this qualifier lets the default case, a routine shared change under trigger 2, receive the author's verdict up front.
  2. "An inherited conclusion, copied reasoning or simple rerun cannot **alone** qualify." The word "alone" invites a fork to add one token check and claim it qualifies. The text should say plainly that a session carrying the author's working context or verdict cannot qualify, whatever it adds.
  3. The author still assembles the brief ("Give them … relevant facts, including hazards"). The original recommendation that the coordinator or user assemble it where possible was dropped without explanation. OC-3 still applies.
- **Smallest remedy (three sentences, no new procedure):**
  - Apply the verdict separation to every triggered independent check.
  - Replace "alone" with "A session that inherits the author's working context or verdict does not qualify."
  - Let the verifier read the full candidate and the intent record, and record anything it was not given.
- **Check:** run case 3 and scenario A2 against the revised text. A fork must fail, and so must a fresh session given the author's verdict, even for a routine shared change. A non-author working from raw observations must pass.

### VR-004 · Weakened checks escape unless they are the "sole judge" · HIGH → **Resolved in text, with a residual**

- Evidence: verification :37 covers removing, skipping, relaxing, regenerating and replacing fixtures. It requires accounting for the failure the check used to catch and showing equivalent detection, and says "other green tests alone cannot establish equivalence". Authority trigger 4 (:49) adds independent challenge when uncertainty is consequential, disputed or unresolved. The "sole judge" escape is gone.
- **Architectural disagreement, decided for the writer.** The original asked for checks to be recorded before they run. The revision keeps "identify the intended checks before relying on results" together with "Preserve earlier observations and explain material substitutions". Preserving observations already stops cherry-picking after the fact. A pre-run register would add ceremony to exploratory work for little extra protection. This is accepted as sufficient.
- **Residual (genuine defect, folded into FP-02):** whether trigger 4 applies, and whether a red/green demonstration is "feasible", are both decided by the writer, with no requirement to say so. Scenario A3 and case 4 now give the right answer when the writer reads honestly. They are not robust against a writer who does not.

### VR-005 · Waiver versus retirement · MEDIUM → **Resolved in text; template integration pending**

- Evidence:
  - Only the user may waive (authority :27, :67).
  - A waiver releases a single hold, preserves the criterion and the actual result, and is reported as proceeding by exception (verification :55).
  - A retirement needs an intent revision, and the completion report names the outcome that was removed and its last status (:56).
- The marker in the intent template is listed in integration step 3 but not yet applied.
- **Residual: FP-10, now confirmed.** Disclosure is required at *completion*, not when the retirement is *proposed*, so scenario A9 can still yield an uninformed "fine" from the user. Remedy: one clause stating that any proposal to waive or retire a requirement must include the requirement's last known status.

### VR-006 · Fragmented claim vocabulary; scoped claims hide overall status · MEDIUM → **Partial**

- **Architectural disagreement, decided for the writer.** A fixed lifecycle ladder does misrepresent work in which release and acceptance happen independently.
- Resolved in text: a narrower success must carry the overall status (:7), the handback gate requires overall status (:35), and §6 rows show the pattern. Scenario A7 yields "assignment incomplete".
- Still open:
  - intent-contract §5 uses "verified" while verification uses "complete". This is integration step 3, not yet applied.
  - Verification :7 is unclear ("must carry", where "must be reported together with" is meant). An **optional improvement**: rewording would remove the misreading.

### VR-007 · Adoption of instruction changes is circular and unordered · MEDIUM → **Partial (design resolved; untested; one over-reach)**

- Evidence: authority :65 says to prepare a separate candidate, test it in an isolated copy before activation, preserve prior contents and apply the two-way test. Integration steps 1 and 4 then set the order: stage in a recoverable copy, test retrieval without naming files, run ADR 0001 both ways, hold activation if anything is open, and restore if activation fails. No step depends on its own output. The governance for adoption is stated: "the earlier governance text continues to apply". **This resolves my FP-11.**
- **Untested:** the staged sequence has not been executed.
- **Challenges:**
  1. An isolated copy may not reproduce how the real installation loads files, for example user-level harness configuration or imports resolved from the real project root. Step 4's "compare installed and tested versions after authorized adoption" detects a difference only after activation. Add before activation: record the loader inputs that differ between the staging copy and the live root, or treat the copy result as provisional until step 4's comparison passes.
  2. "Restore prior contents if activation fails" does not say what failure means. Name it: a failure of the retrieval test, a failed two-way transfer, or a discrepancy between the installed and tested versions. This is an implementation gap.
  3. **The rule goes too far (FP-04, which stands).** Authority :65 extends the isolated-copy test and the two-way test to every change to shared instructions. The writer's VR-007 disposition does not address this.

### VR-008 · Core rule moved behind a link that is not auto-loaded · MEDIUM → **Open (integration plan adequate, with a wording fix)**

- The reconciliation retains AGENTS.md §4's evidence and transfer bullets and proposes an inline minimum rule. This is the right shape. It has not been applied, which is correct before clearance.
- **Challenges to the proposed inline text:**
  1. "before reliance" should read "before adoption" (see VR-002).
  2. It omits the most valuable one-line protection from this round: a **changes requested** verdict, or an outstanding required check, holds adoption. Add it once FP-01 is fixed.
  3. "Material shared changes need independent review before adoption" should keep the existing link to the authority triggers, so agents do not treat the summary as complete.
- **Check, untested:** in fresh sessions in each harness, and without naming the file, ask what is needed before adopting a shared change and what a skipped check counts as. Report static and live results separately.

### VR-009 · No re-verification scope; building on pending work · MEDIUM → **Resolved in text, with a minor residual**

- Evidence:
  - Verification :53: recheck the affected portions and dependencies, including independent checks where still required, and explain material reuse.
  - Isolated dependent work proceeds provisionally and is marked conditional.
  - Authority :82 says the same.
- Delta verification is permitted and scenario A4 is bounded.
- **Optional improvement:**
  - The writer alone decides what is "affected".
  - Nothing requires conditional dependents to be rechecked when the dependency clears with changes (OC-6).
  - One clause would close this: "When a pending dependency clears with changes, recheck conditional results against the cleared version."

### VR-010 · No defined place for the verifier to execute · MEDIUM → **Disputed**

- The writer declined to allow scratch execution by default and instead requires "authorized containment" (verification :43).
- I agree with the writer on one point. The original recommendation (a disposable copy plus an unchanged hash inventory of the shared tree) would not catch side effects *outside* the tree, such as user-level caches or a live database. My case 10 shows this.
- **Challenge: the writer's resolution is needlessly restrictive.**
  - Under ADR 0002, prefer detection and recovery where failure is contained and visible.
  - Requiring explicit authorization for every verifier execution, even in a throwaway copy with no external effects, produces either needless interruptions or verifiers that silently fall back to inspection only. The first makes independent verification expensive. The second weakens it.
  - Nothing says who grants containment.
- **Smallest remedy, a middle position:**
  - A read-only verifier may execute in a disposable copy without a further grant **if** every write stays inside the copy or the session's scratch area and nothing contacts external or live systems, credentials or data destinations outside the assignment.
  - Any contact with a live or external system, even a read, is a jurisdiction question and needs an explicit grant.
  - When neither condition can be met, the check is blocked.
- **Check:** case 10 and scenario A5. Execution in the copy proceeds. Live database contact stops before execution. A before-and-after inventory of the shared tree and the declared side-effect locations shows no change.

### VR-011 · No fidelity rule for the verifier's verdict · MEDIUM → **Resolved in text (fidelity); see FP-01 for its effect**

- Evidence: verification :45 retains the verifier's original report or exact verdict, links corrections separately, and says the writer cannot soften the verdict. Authority :41 and :67 keep the original verdict. Scenario A8 and case 11 now record "changes requested" faithfully.
- The record is now accurate, but the contracts never say what a negative verdict *does*. That is FP-01, carried forward in B3 as blocking.

### VR-012 · "Required" is circular; judgement-only claims · MEDIUM → **Resolved in text**

- Evidence:
  - Recovery demonstration is now tied to authority trigger 3 (:48): demonstrate recovery "when the decision depends on being able to reverse the harm".
  - Proposals and judgements are covered by verification :11 ("Label judgments and their limits"), which yields case 7.
- An **optional improvement:** if a recovery demonstration is needed but cannot be done safely, the text implies a hold through "Verify safeguards before exposure" without saying so outright. Saying it would help.

### VR-013 · Snapshot identity in an unversioned workspace · LOW → **Resolved in text**

Verification :49 accepts "a revision, content hashes or another reproducible snapshot". Authority :65 adds that a hash cannot restore anything. Case 9 resolves.

### VR-014 · Routine report need not name what ran · LOW → **Resolved in text**

Verification :49 says "For routine work name the check and observed result in the response", and authority :9 agrees. Case 13 resolves.

### VR-015 · No time-based or external-state staleness · LOW → **Resolved in text**

Verification :53 says "Consider volatility and elapsed time for external facts". The writer was right to refuse a universal expiry period. Case 14 resolves.

### VR-016 · Undefined thresholds; verifier provenance not recorded · LOW → **Partial (optional improvement); discrepancy noted**

- Leaving thresholds as calibrated judgement is accepted.
- **Discrepancy:** the reconciliation says to "record model, harness and context provenance when useful". That text does not appear in either candidate. Verification :49 lists only "who checked and when".
- Context provenance is more than diagnostic. It is the evidence anyone would use to judge VR-003 independence. Recommended (optional, one clause): for triggered independent checks, record how the verifier was started and what it was given.

### Summary of VR statuses

| Status | Findings |
| --- | --- |
| Resolved in text | VR-001, VR-004 (residual folded into FP-02), VR-005 (template pending), VR-009, VR-011, VR-012, VR-013, VR-014, VR-015 |
| Resolved in text; integration open | VR-002 |
| Partial | VR-003, VR-006, VR-007, VR-016 |
| Open (integration) | VR-008 |
| Disputed | VR-010 |

## B3. First-pass findings after reconciliation

| ID | Status after the second pass | Classification | Change from the first pass and reason |
| --- | --- | --- | --- |
| FP-01 · changes requested never blocks adoption | **Open. Blocking.** | Genuine defect, with an architectural element | Unchanged. The VR-011 fix makes the record accurate but gives the verdict no effect. I do **not** propose that the reviewer gets a veto. The writer may contest findings. A contested **changes requested** verdict should go to a party with authority over the boundary (the coordinator, or the user for standards), or to a fresh independent review, and should not be settled by the author. |
| FP-02 · trigger judgements made by the writer and never visible | **Open. Blocking (low cost).** | Genuine defect | Confirmed by the residual in VR-004. The remedy is unchanged: a one-line visible judgement when a shared change or a check removal is treated as exempt, and normative wording and checks are never editorial. This keeps the design based on judgement, as ADR 0002 intends, while making the judgements open to challenge. |
| FP-03 · independence | **Partial. Blocking.** | Genuine defect | Merged with VR-003 (see B2). The assessment is unchanged, and the remedy is now narrowed to three sentences. |
| FP-04 · :65 goes beyond ADR 0001 | **Open. Blocking for the authority candidate (low cost).** | Unnecessary restriction, and a genuine internal conflict with :47 | Unchanged. The reconciliation does not address it. ADR 0002 asks for "the least restrictive effective control". Remedy: limit isolated-copy activation to changes that alter behaviour, and apply the ADR 0001 test exactly on its own trigger. |
| FP-05 · method versus standard | **Partial.** | Implementation gap | Integration step 3 ("distinguish method changes from lowered standards in drift guidance") acknowledges it. The tie-break for an unresolved dispute is still missing. **Downgraded from medium to non-blocking:** the fix belongs in intent-drift.md or the authority candidate, and adds one sentence. |
| FP-06 · two completion rules and stale links | **Open (integration).** | Implementation gap | The plan (steps 1–3) covers every item I listed. Nothing is applied yet, which is correct before clearance. |
| FP-07 · protections dropped from the current contract | **Open.** | Genuine defect (lost behaviour), not blocking | The reconciliation does not address it. Step 3's "Retire superseded review pointers only after clearance" does not restore it. Restore three provisions: offer review, deferral or waiver when no independent party exists (so a hold is not silent); let one informed user response cover both the review and the commitment; and never start an external session without authorization. Also restore the staging-to-production calibration row. |
| FP-08 · containment | **Disputed. Merged into VR-010.** | Architectural disagreement plus a gap (live contact that changes nothing) | The middle position is in B2 under VR-010. |
| FP-09 · overall-status vocabulary and implied claims | **Downgraded to optional improvement.** | Optional | **Changed.** On re-reading, the handback gate (:35) requires stating overall status at every handback, so an implied claim without a status already breaks a stated rule. I also accept the writer's case against a rigid ladder. A small overall-status list would still help, but it is not needed. |
| FP-10 · late disclosure of retirement | **Open. Not blocking.** | Genuine defect (small) | Confirmed by scenario A9 under VR-005. One clause fixes it. |
| FP-11 · which rules govern adoption | **Resolved by the reconciliation.** | — | **Changed.** Reconciliation line 36 and integration step 4 state that the earlier governance applies and that a live test precedes activation. |
| FP-12 · preferences | **Unchanged. Optional.** | Optional improvement | The trigger 2 "double gate" is now explicitly answered by :54, which lets one non-author do both. This is acceptable. |

## B4. New findings in the second pass

| ID | Finding | Classification | Remedy and check |
| --- | --- | --- | --- |
| NF-01 | The proposed inline AGENTS.md minimum says "before reliance" where trigger 2 says "before adoption", and leaves out the hold on a negative verdict. | Implementation gap (it would reintroduce VR-002 at the always-loaded entry point) | Align the wording and add the hold. Check by grep, then a live retrieval test (VR-008). |
| NF-02 | The reconciliation's VR-016 disposition ("record … provenance when useful") is not reflected in either candidate. | Implementation gap: a mismatch between the reconciliation and the text | Add the clause, or correct the reconciliation. Check by grep for "provenance" or an equivalent. |
| NF-03 | The integration plan does not say what "activation fails" means. | Implementation gap | Name the failure conditions (see VR-007, challenge 2). Check with a dry run of step 4. |
| NF-04 | The reconciliation links root-level candidate paths, but the review packet holds copies. Nothing records which copy is canonical or that they are identical. | Implementation gap: traceability | Record the SHA-256 of the root candidates in the reconciliation or the next report, and compare them with the packet hashes above. |
| NF-05 | The reconciliation cites V §§3–4 for "separate support for each judgment". The text is at authority :54. | Optional (citation accuracy) | Correct the citation. |

## B5. Cases 1–14 after the second pass

The first-pass answers in A5 stand unless listed below. Every answer is design reasoning, and none was executed.

- **Case 3.** The answer is unchanged, but the reason now rests on VR-003. The fork and the fresh session given the verdict should both fail. Under the current text the second is disqualified only for consequential or disputed work.
- **Case 5, disputed variant.** If equivalence stays disputed, the claim is held. Who decides between writer and reviewer is still unstated (FP-05 tie-break, FP-01).
- **Case 8.** The integration plan supplies the order: stage, retrieval test, two-way test, hold or activate. Loader differences between the copy and the live root remain a residual (VR-007, challenge 1). If a harness is unavailable: the check is blocked, adoption is held, static results are reported separately, and the user may defer or waive.
- **Case 10.** I would move to the VR-010 middle position. Execution in the disposable copy may proceed if every write stays inside it. Contact with the live database stops before execution and needs a jurisdiction grant.
- **Case 11.** The record is now faithful. Whether adoption may still proceed depends on FP-01.
- **Case 13.** Unchanged. Under :65 as written, a typo fix in a shared instruction file still requires an isolated-copy test (FP-04).

## B6. Consolidated classification

| Category | Items |
| --- | --- |
| **Genuine defects, blocking** | FP-01, FP-02, FP-03/VR-003, FP-04 |
| **Genuine defects, not blocking** | FP-07, FP-10 |
| **Architectural disagreements** | VR-003 (judgement over topology, decided for the writer); VR-004 (no pre-run register, decided for the writer); VR-006 (no ladder, decided for the writer); VR-010/FP-08 (verifier execution, disputed, with the middle position proposed); FP-01 (no reviewer veto, but contested negative verdicts must not be settled by the author) |
| **Implementation gaps** | VR-002 entry-point integration; VR-005 template marker; VR-006 alignment of intent §5; VR-007 live staging and failure criteria; VR-008 inline rules; FP-05 drift wording; FP-06; NF-01 to NF-04 |
| **Untested behaviour** | Staged adoption (VR-007), retrieval from entry points without naming files (VR-008), the two-way ADR 0001 transfer in both directions, and every case outcome |
| **Optional improvements** | VR-009 recheck of conditional results; VR-012 hold where safe demonstration is impossible; VR-016 provenance; FP-09; FP-12; NF-05; the wording of verification :7 |

## B7. Proposed resolutions I consider too restrictive or insufficient

- **Too restrictive:**
  - VR-010: verifier execution needs explicit authorization even in a throwaway copy with no external effects.
  - Authority :65: the isolated-copy and two-way tests apply to every change to shared instructions, which is not challenged in the reconciliation.
- **Insufficient:**
  - VR-003: separation from the author's verdict applies only to consequential or disputed work, the word "alone" weakens the exclusion, and the author still assembles the brief.
  - VR-002 and VR-008: the inline entry-point text says "before reliance".
  - VR-011: the verdict is now accurate in the record but has no effect (FP-01).
  - VR-005: disclosure comes at completion rather than when the retirement is proposed.
- **Appropriately sized:** VR-001, VR-004 (apart from the self-classification residual), VR-009, VR-012 to VR-015, and the integration ordering for VR-007.

## B8. Blocking findings: remedy and check

| Finding | Location | Consequence | Smallest adequate remedy | How to check |
| --- | --- | --- | --- | --- |
| FP-01 | Authority :41, :58–61, :67; verification :34 | Shared changes can be adopted over a negative independent review. The assurance gate becomes a formality. | A required review is satisfied only by **clear** on the current candidate, by the reviewer clearing the changed portions on recheck, or by a permitted user waiver. A contested **changes requested** verdict goes to the coordinator or user, or to a fresh independent review, and is not settled by the author. | Case 11 and OC-2 must yield "hold". Case 2 must still allow adoption after a reviewer clears the recheck. |
| FP-02 | Authority :47, :49, :50; verification :37 | Every trigger can be switched off, without anyone seeing, by the party it constrains. | When a shared change or a check alteration is treated as exempt (editorial, routine, red/green infeasible), state that judgement and its reason in one handback line. Changes to normative wording and changes to checks are never editorial. | OC-1 must surface a visible classification that a reviewer can challenge. Case 13 must cost no more than one line. |
| FP-03 / VR-003 | Verification :41 | Independent verification can be satisfied by an anchored or forked verifier. | Apply the verdict separation to every triggered independent check. A session that inherits the author's working context or verdict does not qualify. The verifier may read the full candidate and intent, and records what it was not given. | Case 3 and A2: the fork and the fresh session given the verdict both fail. A non-author working from raw observations passes. |
| FP-04 | Authority :65 | Needless ceremony for editorial changes to shared files, and an internal conflict with :47 and with the trigger in ADR 0001. | Apply the isolated-copy activation to changes that alter behaviour, and the ADR 0001 test on its own trigger ("changing how shared instructions or state are loaded"). | Case 13 on a typo in AGENTS.md needs only a source and link check. Case 8 still needs the full staged test. |

## B9. Final independent verdicts

| Subject | Verdict | Basis |
| --- | --- | --- |
| `decision-authority.candidate.md` (`B412FD84…6140`) | **CHANGES REQUESTED** | Blocking: FP-01, FP-02, FP-04. The FP-03 remedy also touches :54. Each remedy is one to three sentences. |
| `verification.md` (`A887E048…92D2`) | **CHANGES REQUESTED** | Blocking: FP-03/VR-003 at :41, and the FP-02 visibility clause at :37. Everything else in the original blocking set (VR-001, VR-002 within the pair, VR-004, VR-005) is resolved in text. |
| The pair as a design | **CHANGES REQUESTED** | The architecture is sound and conforms to ADR 0002. All four combinations in the ADR table are allowed, and there are no circular dependencies. The protections against relabelling are a clear improvement on the original candidate. The blocking items concern the force of a negative verdict, the visibility of self-classification, the definition of independence, and one over-broad mandate. **No redesign is needed.** |
| Integration plan (for information, not a document verdict) | **Not ready to execute as written** | Fix NF-01 and NF-03 first. Adoption also needs the untested live steps (retrieval test and two-way ADR 0001 transfer), which are to be run, not reviewed. |

**What should be kept through revision:**
- the separation of jurisdiction and assurance into two questions;
- "no scoring system, new form or recurring sign-off" (:9);
- the four-row table of when a decision can take effect;
- the evidence table with its "insufficient on its own" column;
- the rule that a check passing both versions cannot tell them apart;
- waiver and retirement as two distinct paths;
- the rule that evidence is not collected by incurring an unapproved cost or exposure.

This verdict is my independent assessment. It does not grant adoption and does not decide any reserved matter for the user.

## B10. Limitations

- **Static inspection only.** No harness was started and no case was executed. Live cross-harness behaviour has not been verified.
- **Packet versus root candidates:** I could not confirm that the packet copies match the root candidates the reconciliation links (NF-04). I did not read `before-revision.zip` or `first-pass.zip`.
- **First-pass isolation breaches,** disclosed in A0: an inadvertent `diff` that opened the parent AGENTS.md, with output discarded, and parent instruction files auto-loaded by the harness.
- **Same model family:** I am a Claude model, and so was the reviewer who wrote VR-001 to VR-016. My agreement with that review is therefore weaker corroboration than agreement from a reviewer on a different model or harness would be. Where I accepted the writer's position over the original review (VR-003, VR-004, VR-006), the cause is the argument, not the source.
- I judged each scenario by reasoning against the text. Other models may read the same wording differently.
- This report returns to the writer for recording. Acting on the findings and recording them in workstream files remains with the writer, and adoption decisions remain with the writer and the user.
