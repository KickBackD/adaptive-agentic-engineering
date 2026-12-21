# What to take from kvro's harness

**Recommendation.** Use the article's session loop as the execution pattern inside AAE. Keep the project's intent, jurisdiction and assurance rules at every decision. The largest gap here was the transition from a plausible architecture packet to observable evidence in a fresh delivery session. The [model](../../engineering-loop.md) describes the whole cycle. The [observer](../../pilot/observer/README.md) tests that transition without changing either agent's instructions.

## Source and confidence

The [linked post](https://x.com/0xkvro/status/2131709058394530010) points to kvro's [Harness Engineering course](https://x.com/i/article/2127359754771025920). I read the article text and inspected embedded implementation examples via the [public post representation](https://api.fxtwitter.com/0xkvro/status/2131709058394530010), matching both IDs. This is a code reading, not a reproduction of the author's reported 41 simulated tests or a live test of either harness.

Three distinctions matter for adoption.

- [Anthropic's comparison](https://www.anthropic.com/engineering/harness-design-long-running-apps) reports $9 and 20 minutes versus $200 and six hours. The longer run expanded the spec to 16 features and improved actual play, with defects remaining. Dividing by 16 prices planned scope. It does not establish the cost of independently accepted features. Compare equivalent outcomes, review effort and rework locally before drawing a spending conclusion.
- [LangChain's benchmark](https://blog.langchain.com/improving-deep-agents-with-harness-engineering/) reports 52.8% to 66.5% with a fixed model. Several interventions changed together. Environment discovery, verification reminders and detecting unproductive retries are plausible improvements. No single hook inherits the aggregate gain.
- [OpenAI's repository experience](https://openai.com/index/harness-engineering/), [Anthropic's incremental sessions](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) and [Böckeler's guides and sensors](https://martinfowler.com/articles/harness-engineering.html) support discoverable knowledge, scoped progress and feedback. They describe practices in different settings. No universal file layout, fixed role count or enforcement threshold follows.

## Decisions in the reference model

| Article section | Fit with AAE | Choice and consequence |
| --- | --- | --- |
| §§01, 04 · Knowledge | The shared entry map, ADRs and handoff already exist. A static packet can miss a changed issue. | **Keep and extend.** Derive a short role-specific brief, link rationale and reload volatile facts. The repo carries decisions across sessions. Project systems still own live state. |
| §§03, 05, 08 · Start and scope | The architecture pilot already requests one slice. Its preview cannot install dependencies or create commits. | **Adapt.** Preflight the relevant boundary. Select one eligible outcome by priority and ownership. Use existing issue and acceptance IDs. One feature per session is a useful default for focus, a poor limit for long work. |
| §§05–06 · Feature ledger | A separate editable list can drift from native intent and tickets. | **Replace duplicate storage with a derived view.** Capture original inputs and compare current mappings. Keep status separate from requirements. New scope needs the normal decision path. |
| §§06, 08 · Independent assessment | Self-checks catch cheap mistakes. A second opinion costs time and may share the author's assumptions. | **Separate claims.** Machine checks establish specific facts. An authorized independent reviewer challenges fitness where required. Keep design clearance, observed behaviour, acceptance and permission separate. |
| §§07–11 · Hooks and stop | A shared command can work across adapters with different event formats and blocking abilities. | **Adopt the command first.** Observe, test against known misses, then consider an adapter. Do not assume a passive event prevents an effect. Allow an incomplete handback. |
| §§12–17 · Feedback | A high pass rate could reflect a weak reviewer. Fewer warnings could mean the hook never ran. | **Measure paired outcomes.** Check real recovery, omitted cases, false alarms and reviewer escapes. Keep necessary safeguards while testing whether optional guidance still helps. |

## Where the supplied implementation can mislead

These counterexamples follow from the code in §08. They are reasons to change the design, not claims about an observed incident.

| Locate in article | Counterexample | Treatment |
| --- | --- | --- |
| Step 5, verification script and step 6, evidence lookup | A success sets a flag. A later failure does not clear it. The lookup collects any successful ID since start without binding the tested files. | Recompute from current inputs. Keep a failing rerun visible. No cached success can clear the preview check. |
| Step 6, feature comparison and session lookup | A new item already flagged as passing skips the existing-item comparison. A missing snapshot can reduce the comparison to an empty list. | Require an explicit start for comparison. Detect a changed packet, missing references and unmapped criteria. Never reconstruct a clean baseline from the candidate automatically. |
| Steps 3–5, command selection | A feature defines the shell command that judges it. Editing data can change the test or introduce a side effect. | The observer parses data only. Delivery uses separately maintained project checks within its assignment. |
| Steps 6–8, 10 · progress, protection and stopping | A note timestamp says nothing about recoverability. A blanket test-edit restriction can prevent repairing an invalid test. The pre-action guard still acts in observation mode. | Compare feedback appended for this attempt. Test the receiver's understanding. Account for changed detection capability. Keep optional observation separate from existing prevention. |

## What would change the recommendation?

In the next authorized preview, compare the receiver's account with the packet **before** supplying explanations. Record missing facts, extra prompts, unsupported mappings and first usable ticket in existing feedback. Compare observer warnings with a human inspection, including missed errors. For later authorized runs, compare the planned examples with exercised outcomes, review rework and cost per accepted slice where available. Separate preview attempts from actual deliveries.

If the observer mostly flags formatting, narrow it or drop it. If repeated omissions survive normal checks and the observer reliably identifies them, consider a reviewed integration. Confirm retrieval and [two-way transfer](../../0001-interoperability.md) before relying on changed shared loading. The [round-two review](../../reviews/round-2/opus-review-round-2.md) requested changes to both governance candidates. Its findings inform this design and remain separate from adoption.
