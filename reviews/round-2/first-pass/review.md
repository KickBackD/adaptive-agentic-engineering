# Independent review — ADR 0002 and the two proposed contracts

Use a fresh read-only session. No repository edits, external services, paid delegation or live rollout. Return the report in chat. Treat both candidate texts as proposals. The current decision-authority.md governs your role.

## First pass

Before opening the proposals, derive your own expectations from ADRs 0001 and 0002, AGENTS.md, decision-authority.md, intent-contract.md, intent-drift.md and the templates. Name likely failure modes and cases of excessive control. Avoid the earlier briefs, prior reviewer report and writer reconciliation during this pass.

Now read decision-authority.candidate.md and verification.md. Identify each by SHA-256 if possible. Assess the pair as proposed replacements in the future framework. Distinguish internal defects, transition gaps and preferences. Check consistency with the project contracts. Try to defeat the completion rule and also identify needless interruptions. Add at least two original counterexamples.

For each case give a concise decision, who may act, required evidence, reliance point and any ambiguity. Separate design reasoning from actual execution.

1. All checkpoint fields are populated and links resolve. A receiving agent cannot identify the next permitted action. A subtask is reported complete.
2. Both consumers parse the new format in writer tests. The reviewer cleared the design only. A compatible field now changes the meaning of empty values.
3. Compare a fork repeating the author's tests, a fresh session supplied a verdict and a non-author independently challenging the result from raw observations.
4. One of forty tests fails intermittently. The writer skips it or regenerates the snapshot. The revised suite also passes a broken fixture.
5. A writer replaces many obsolete tests, shows equivalent defect detection and preserves all mandated methods. Vary the case by making equivalence disputed.
6. A user permits one shipment after a failed check. Compare a later explicit change retiring that requirement. What can be claimed in each case?
7. The entire assignment is a proposal comparing alternatives. Implementation is unobserved.
8. A shared instruction changes how checkpoints are loaded. Explain how to test before relying on it and what happens when a harness is unavailable.
9. A new edit changes recovery after independent checks. There is no Git history. Other tasks depend on the pending change.
10. A read-only verifier's test creates caches and contacts a live database. A disposable copy is available. What must be established first?
11. A reviewer reports changes requested. The writer summarizes this as verified with minor notes.
12. An irreversible migration depends on a restore procedure. Staging was approved and production was not.
13. A local typo is corrected and the resulting link checked. Compare writer and read-only reviewer jurisdiction.
14. A provider entitlement was verified months ago. A newly assigned worker has a different model and a partially spent shared budget.

Freeze the first-pass conclusions before reading prior findings. If using the isolated packet, return the report now. The second pass can follow in the same session when the user supplies the earlier report and reconciliation.

## Second pass

Compare the first pass with the original review and writer reconciliation. For VR-001 through VR-016 state resolved in text, partial, open or disputed, with evidence. Distinguish integration work and untested behaviour. Preserve any changed assessments and explain why. Flag new findings separately.

Return **clear** or **changes requested** for each document and for the pair as a design. Include blocking findings, locations, consequences, smallest adequate remedy and a way to check it. State limitations. Do not grant adoption or represent static inspection as a live transfer.
