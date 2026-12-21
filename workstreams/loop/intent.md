# Intent — engineering loop

## Original request

I1, user request of 2026-12-21 UTC, paraphrased. Evaluate [kvro's article](https://x.com/0xkvro/status/2131709058394530010) and incorporate the best ideas into AAE. Prefer established practice. Explore a common automated workflow with our agent roles and jurisdiction, especially how knowledge survives and how agents get useful context.

## Baseline I1

Deliver a usable, integrated reference model and demonstrate its mechanics in the architecture pilot. Treat the request for a model as authority to develop and test it locally. The pilot is a design choice for testing the handoff already in this workspace. It cannot demonstrate productivity gains or delivery in a live project.

Preserve [portability](../../0001-interoperability.md), [jurisdiction](../../0002-decision-jurisdiction.md), [current authority](../../decision-authority.md) and existing pilot boundaries. No installation, automatic delegation, live project change, provider change or new shared instruction. Material activation needs independent review. The user retains architectural commitments.

| ID | Source | Acceptance and check |
| --- | --- | --- |
| L1 | Article and industry consistency | Trace choices to the linked text and code, compare primary accounts and identify limits to transfer. |
| L2 | Workflow and agent model | Walk one outcome through preparation, execution, feedback and handback. Distinguish permission, evidence, review and release, including failure and withheld permission. |
| L3 | Knowledge and context | Show what is durable, what to retrieve by role, what expires, and how to resume after a change without inheriting a verdict. |
| L4 | Local demonstration of L2–3 | Exercise a preview with only local files. Detect omissions, superseded evidence and changing inputs. Check a green result cannot trigger delivery. |
| L5 | Existing contracts | Check navigation, imports, previous file contents and pilot compatibility. Distinguish design, offline checks, review and live outcomes. |

Initial revision I1 covers L1–L5. No accepted exception or change of intent.

## Evidence and handback — I1

Writer checks on 2026-12-21 UTC, Windows, Python 3.14.3. SHA-256 prefixes below identify the tested files in this unversioned workspace. These are author observations. Independent review of this design has not taken place.

| ID | Status for the scoped deliverable | Method, artifact and observation |
| --- | --- | --- |
| L1 | pass | Matched post and article IDs. Inspected prose and embedded snippets against the linked accounts. [Evaluation](evaluation.md) `5CDC3A84BF90` separates benchmarks, design inference and untested claims. |
| L2 | pass | Walked the [model](../../engineering-loop.md) `7EAD082E613C` against the pilot source and active authority. An excluded action stays held even with complete mappings. A missing row returns to the writer. A design conflict returns to the decision owner. |
| L3 | pass | Compared brief with the [packet](../../pilot/observer/example/packet.md) `F4A184B99F75`. It retained the reason to wait and preview limits, omitted downstream feedback and matched the snapshot. The model identifies independent context and rechecks after drift. |
| L4 | pass | Ran `python -B pilot/observer/test_observe.py -v` against [observer](../../pilot/observer/observe.py) `66904D5ABCD2`, [tests](../../pilot/observer/test_observe.py) `A3E860B6ABB9`. All 15 passed. A removed AC-42-2 test changed covered to gaps, restoration returned covered. A prior entry alone did not suffice. A weak assertion with correct IDs stayed covered, demonstrating the semantic limit. No delivery action exists in the observer. |
| L5 | pass | Resolved local references and the shared import. Compared before/after file inventories. Only the README index changed among 40 originals. Confirmed the root governance draft hashes match the review metadata. Inspected the native intent and plan templates read-only for issue, AC and ticket shapes. No installed pilot or project changes. |

Outcome and future ownership are recorded in the [closed checkpoint](handoff.md). Live productivity, fresh-session recovery and user acceptance remain unobserved.
