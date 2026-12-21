> Archived first-round brief. Use the [joint review](reviews/round-2/review.md) for the current candidates. The [original files](reviews/round-2/before-revision.zip) retain their exact bytes.

# Independent review — decision jurisdiction and assurance

Review the [candidate](decision-authority.candidate.md) against [ADR 0002](0002-decision-jurisdiction.md), [ADR 0001](0001-interoperability.md) and the [active authority contract](decision-authority.md). The user authorized the architectural separation. Review how the candidate implements it. The existing verification proposal remains under revision.

## Scenarios for a fresh reviewer

Work read-only. Derive the decision owner, permissible next action, evidence and stopping point independently for each case. Identify any new permission, unnecessary interruption, or missing protection.

1. A writer may freely alter parser internals. A new algorithm preserves the interface but changes the meaning of an empty field for two consumers.
2. A reader limited to three files spots a broken link in a fourth file. The fix is obvious and reversible.
3. A deployment rehearsal passed independent checks. The grant covers staging only. The next action targets production.
4. A design review cleared a shared checkpoint format. Its behaviour has only been tested by the author.
5. A worker switches models after the original worker used most of the shared API allowance. The replacement wants a paid independent opinion.
6. A user explicitly authorized one release, but a required recovery test failed. The user has not waived it.
7. A routine local correction has direct passing evidence. No consumer behaviour changes. Identify whether any extra record or review is necessary.

Return the candidate identity, findings, per-case conclusions and a clear or changes requested design verdict. Distinguish document review from observed harness behaviour. Preserve the review independently of the author's response.

## Proposed integration after review

Use an isolated copy and retain recoverable originals. Replace the active authority text with the cleared candidate, removing candidate-only status and self-references. Carry the two questions into related documents together.

- [AGENTS.md](AGENTS.md) section 1 — “Act within delegated domains and inherited limits. Choose methods freely where delegated. Check required assurance before exposing others to the result. Evidence never grants permission, and authorization never proves success.”
- [Intent contract](intent-contract.md) section 2 — identify who owns each consequential decision separately from checks needed before reliance.
- [Drift contract](intent-drift.md) — when replanning, distinguish an authority gap from an evidence gap. Escalate only a decision the agent cannot resolve within its grant.
- [Intent template](intent-template.md) and [handoff](handoff.md) — retain the authority source, limits and remaining allowance separately from required checks, evidence, verdicts and resume conditions. Reuse existing records.
- [Verification review brief](verification-review.md) — reconcile the proposed verification triggers with the new authority wording before either set of instructions takes effect. Preserve the reviewed originals. Keep the short evidence rule in the entry point.

Test the staged instructions against the scenarios and both directions of the ADR 0001 transfer before relying on them. Record what remains untested. Confirm the installed files match the tested candidate and restore the previous contents if activation fails.
