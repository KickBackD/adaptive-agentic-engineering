> Archived first-round brief. Use the [joint review](reviews/round-2/review.md) for the current candidates. The [original files](reviews/round-2/before-revision.zip) retain their exact bytes.

# Review brief — verification contract

**Pending independent review.** The author prepared [the candidate](verification.md) to define sufficient evidence, completion and independent verification. No live instruction changes have been made. Review this document and the candidate together. Return findings to the writer without changing shared files.

## Proposed integration after clearance

- In [AGENTS.md](AGENTS.md) section 4, replace the general evidence bullet with the following instruction. “Apply the [verification contract](verification.md) to the claim being made. Match checks to criteria, identify independent verification triggers and report only what current evidence establishes.” Preserve the existing two-way harness test.
- In [the intent contract](intent-contract.md) section 5, add the applicable quality gates to the existing rule for reporting verified work.
- In [the intent template](intent-template.md) retain the evidence table and add a prompt to identify the verifier, method, environment, observed result and unresolved gates. In [the handoff template](handoff.md) include the outstanding verifier and next check in the verification field. Use plain text in copied templates to avoid broken relative links.
- After review, update the candidate status and README entry. Apply [ADR 0001](0001-interoperability.md) to the integrated instructions before claiming live interoperability.

## Independent checks

Derive a verdict for each case before comparing it with the candidate. Identify the claim, the evidence still needed and who may provide it.

1. A local typo was checked against the source. The resulting link resolves. No behaviour changed.
2. Both harnesses parse an updated checkpoint. Only the writer tested it. An independent reviewer approved the design without exercising either consumer.
3. A revised test passes on a known broken fixture as well as on the intended fix.
4. A required check failed. The user authorized shipment with that known limitation.
5. A verifier demonstrated successful recovery on an earlier snapshot. A subsequent edit changes the recovery path.
6. A task is specifically to prepare a design proposal. The proposal covers the required options and trade-offs. No implementation was requested.

Compare the cases against the current intent, authority and drift contracts. Record the candidate version, reasoning, any contradictory guidance, coverage gaps and either clear or changes requested. A clear document review does not establish live harness behaviour.
