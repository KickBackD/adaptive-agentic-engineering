# Verification, evidence and quality gates

**Round 2 candidate under [ADR 0002](0002-decision-jurisdiction.md).** The [active contract](decision-authority.md) remains in force. Assess this proposal together with [decision jurisdiction and minimum assurance](decision-authority.candidate.md), which owns the triggers for independent review and verification.

## 1. Completion rule

Claim the assignment complete only when current evidence establishes the authorized outcome, every active criterion passes, constraints hold and applicable assurance obligations are met. No material contradiction may remain. A narrower success must carry the overall assignment status.

Ask whether the evidence could look the same if the original problem persisted. If so, obtain discriminating evidence or leave that outcome unverified. Record a known mismatch as an open criterion or [drift finding](intent-drift.md). An agent cannot classify it away as residual risk.

Use the [intent baseline](intent-contract.md) to distinguish the assigned deliverable from longer-term impact. A requested proposal can be complete after checking coverage, assumptions, sources and coherence. Label judgments and their limits. Do not imply implementation, deployment, observed impact or user acceptance. If any is itself required, it remains a condition of completion.

## 2. Evidence of the result

Choose checks that could expose the relevant failure. These examples illustrate sufficient methods without prescribing tools.

| Claim | Evidence that can establish it | Insufficient on its own |
| --- | --- | --- |
| A document or reference is correct | Inspect the changed content against its source and resolve affected references from the reader's location. | File exists or renders |
| A defect is fixed | Reproduce the symptom when feasible, exercise the failing case after correction and check adjacent behaviour. Explain any missing baseline. | Patch looks plausible |
| Components work together | Exercise the changed boundary with representative inputs and inspect the downstream result, including a relevant failure path. | Isolated mocks or a successful build |
| A constraint is preserved | Test a case that should be refused or unchanged. Compare state before and after. | Happy path succeeds |
| A performance target is met | Compare measurements under stated equivalent loads against the agreed threshold. Report variability. | One favourable run |
| A user outcome is achieved | Observe the intended workflow or obtain the agreed user evidence. | Technical checks alone |

## 3. Quality gates

Assess these conditions at the point of reliance. They do not require separate ceremonies.

| Gate | Evidence needed |
| --- | --- |
| Intent and coverage | Together the checks establish the requested outcome on the identified candidate. Address material omissions even when all listed tests pass. |
| Preservation | Relevant failure paths, existing consumers, constraints and required recovery remain covered. Explain any material gap. |
| Independent assurance | Where triggered, preserve the review decision and separate verification results for affected claims. An outstanding required check holds reliance. |
| Handback | State overall status, what ran and what happened, including material exceptions, outstanding work and the next owner. |

For durable work, identify the intended checks before relying on results. Preserve earlier observations and explain material substitutions. A writer can choose another method within the grant. Removing, skipping or relaxing an assertion, regenerating expected output or replacing a fixture requires accounting for the failure it used to catch. Demonstrate equivalent detection with a known broken case and corrected case where feasible, or an independent reference or equivalent challenge. A check passing both versions cannot distinguish them. Other green tests alone cannot establish equivalence.

## 4. Independent evidence

A qualified verifier is an authorized non-author who derives expectations from the requirement, identifies plausible failure cases and substantiates a conclusion from primary evidence. Give them the exact candidate and relevant facts, including hazards. For consequential or disputed work protect independent judgment by separating the initial assessment from the author's verdict, for example with a fresh context. An inherited conclusion, copied reasoning or simple rerun cannot alone qualify. A different model is optional.

Reproduce the critical observation or independently examine primary evidence appropriate to the claim. For behavioural claims require evidence of the exercised boundary. If the method is disputed, use a different method. Read-only reviewers must leave shared state unchanged. Run mutating checks only in authorized containment, such as a disposable copy with isolated dependencies. Otherwise report the check blocked.

Retain the verifier's original report or exact verdict with its observations, method, scope and limitations. Link subsequent corrections separately. The writer cannot soften the verdict. Investigate discrepancies against versions, inputs and assumptions. Resolve on evidence rather than agreement counts.

## 5. Evidence lifecycle and exceptions

For routine work name the check and observed result in the response. For durable work use the [intent record](intent-template.md) and link evidence from the [handoff](handoff.md). Identify criterion, intent revision, tested state including local edits, environment, method, expected and observed result, who checked and when. A revision, content hashes or another reproducible snapshot can identify the state. Keep secrets out of records.

Use **open**, **pass**, **fail**, **blocked** or **stale**. A skipped check gives no pass. Missing access or budget leaves a required check blocked. Inapplicability requires a reason grounded in scope. Investigate intermittent failures before relying on a later success.

Reassess affected evidence when intent, artifacts, inputs, methods or environmental assumptions change. Consider volatility and elapsed time for external facts. Recheck the affected portions and dependencies, including independent checks where still required. Explain material reuse. Isolated dependent work may proceed provisionally within authority. Mark its results conditional until dependencies clear.

- **Waiver.** Only an explicit, permitted user exception can release a specified hold. Link the authorization, scope and exposure. Preserve the active criterion and actual result, including failure or blockage. Report proceeding by exception, never a verified pass.
- **Retirement.** Only an authorized intent revision changes the required outcome. Preserve the former criterion, history and reason. When reporting completion against revised intent, name any failed or blocked outcome removed from scope and its last known status.

## 6. Calibrating the claim

| Observation | Defensible handback |
| --- | --- |
| Parser tests pass, but the requested import fails | Assignment incomplete. Parser checks passed. End-to-end import failed. |
| A shared format has design clearance and only author tests | Review clear. Adoption pending independent consumer verification. |
| A local wording correction matches its source and its link resolves | Correction complete. Source and link checked. |
| Entry files resolve without a live handoff | Static references checked. Cross-harness continuity remains unverified under [ADR 0001](0001-interoperability.md). |
