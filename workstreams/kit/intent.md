# Intent — AAE Kit

## Original request

1. Damien asked whether a configurable repository kit and a separate architecture hub would accelerate the pilot and expansion to more repositories.
2. Damien then directed “Let's move forward with the Kit as the next deliverable and the Hub as the next experiment. Document the architectural direction and put together an implementation plan for bootstrapping the TTRPGP pilot.”

## I3 — reversible installation

4. Damien requested “Let's move forward with P2 and implement configuration, reversible installation and rollback, then test it against a clean repo and the existing TTRPGP pilot.”

I3 extends I2 to local apply and rollback tests. Keep K1–K5, including read-only doctor and dry-run. Preserve existing pilot files, settings and unrelated work. No live delivery, publication or shared adoption. [P2 evidence](handoff.md) covers the following outcomes.

| ID | Expected result | Verification |
| --- | --- | --- |
| K6 | Persist settings, create three missing files, retain external matches and repeat without changes | Clean compatible checkout, mixed ownership and existing pilot |
| K7 | Remove only verified creations and recover an interrupted attempt | Injected failure, file replacement, content edits, corrupt record and rollback tests |
| K8 | Leave TTRPGP as found after the test | Compare Git status, file bytes, identities, modification times and test-only paths |

## I2 — read-only implementation

3. Damien requested “Let's move forward with P1 and implement the read-only bootstrap planner and doctor commands, then test them against the existing TTRPGP pilot.”

Retain K1–K3. Extend K2 through the P1 checks below. This grant covers AAE implementation, disposable tests and read-only TTRPGP inspection. It leaves installation, live preview and delivery outside scope.

| ID | Observable result from P1 | Evidence |
| --- | --- | --- |
| K4 | Detect the checkout and configuration, classify three files and distinguish preview prerequisites from optional capabilities | [Fixture tests](../../kit/test_aae.py) and [live inventory](handoff.md) |
| K5 | Reject invalid settings and redirected paths, report conflicts and preserve the inspected checkout | [Read-only checks](handoff.md) |

## I1 — original planning scope

Make the sequence, ownership boundaries and first implementation steps recoverable by a fresh writer. Preserve TTRPGP's native delivery process. [ADR 0003](../../0003-kit-and-hub.md) records the decision. The [plan](plan.md) proposes implementation choices, including a local configuration format and CLI. These can change within the agreed boundaries.

This assignment covers documentation and planning. Implementation, installation, live sessions, delivery and Hub creation remain future work. The assumption that TTRPGP can keep its existing skill locations is checked again at P0. If the project changes, update the mapping before applying anything.

| ID | Source | Acceptance and check | I1 evidence |
| --- | --- | --- | --- |
| K1 | Direction in request 2 | Distinguish Kit, Hub and component ownership and explain sequencing | [Decision and consequences](../../0003-kit-and-hub.md) |
| K2 | Both requests | Trace the existing pilot through configuration, installation, verification and recovery with observable exit criteria | [P0 through P4](plan.md) |
| K3 | Request 1 and pilot constraints | Define a comparison that detects lost context, preserves authority and separates Hub value from setup | [Preview comparison](plan.md) and [Hub experiment](../../0003-kit-and-hub.md) |

## History and handback

I1 captures the initial decision and planning scope. I2 authorizes P1 and adds K4–K5. See the [checkpoint](handoff.md) for inspection results and outstanding live evidence.
