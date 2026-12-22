# Bootstrap the TTRPGP pilot with the AAE Kit

**First release goal** — reproduce the two local skills from a pinned AAE source, recognize an existing installation safely and demonstrate that a fresh director can still plan one issue without a recap. [ADR 0003](../../0003-kit-and-hub.md) sets the direction. [P1 and P2 commands](../../kit/README.md) are available locally. P3 and P4 remain open.

## P0 — Capture the starting point (K2, K3)

At planning time AAE was at `7f0bb40`. TTRPGP was at `087aa89` on `intent/354-scene-with-built-character`. Both skill directories were untracked. All three installed files matched the sources byte for byte. The pilot output path matched the project's Git ignore rule. A matching file says nothing about who owns it.

| Source in AAE | Destination relative to TTRPGP |
| --- | --- |
| [Architecture entry](../../pilot/architecture-loop/SKILL.md) | `.claude/skills/architecture-loop/SKILL.md` |
| [Portable procedure](../../pilot/architecture-loop/LOOP.md) | `.claude/skills/architecture-loop/LOOP.md` |
| [Preview intake](../../pilot/consume-architecture/SKILL.md) | `.claude/skills/consume-architecture/SKILL.md` |

Before any live change, recheck both revisions, branches, relevant local edits, file hashes and active writer. Do not switch branches or assume the example issue is available. With an authorized pilot owner, choose one open, unclaimed issue and capture the existing [preview](../../pilot/README.md) using the comparison below. Offline implementation can proceed independently.

**Exit** — a reproducible inventory and a separately identified baseline observation or recorded gap. Missing live evidence leaves the comparison open.

## P1 — Build the read-only planner first (K1, K2)

First ticket for the Kit writer. Implement a small local CLI under `kit/` with a pilot manifest and disposable tests. Python 3.10+ and the standard library are a proposed starting point shared with the [observer](../../pilot/observer/README.md). Keep the existing pilot sources in place.

```powershell
.\kit\aae.cmd init --profile pilot --target C:\src\TTRPGP --dry-run --project TTRPGP
.\kit\aae.cmd doctor --target C:\src\TTRPGP --project TTRPGP
```

- Detect the checkout root, project name, presence of a remote and stack hints from local metadata. Confirm ambiguous choices interactively. Allow equivalent noninteractive input. Do not contact remotes, store credentials or require a remote to preview.
- Resolve the pilot defaults and project overrides into one validated configuration. Show the source revision, exact paths, planned changes and blockers. Fail before writes on unknown schema versions, unsupported options, duplicate destinations or paths escaping the target, including through junctions.
- Check the native prerequisites below. Report missing capabilities with their impact. Keep optional observer availability separate from intake readiness.

| Dependency | Expected project path |
| --- | --- |
| Project instructions and work process | `CLAUDE.md`, `work/README.md` |
| Architecture references | `docs/REQUIREMENTS.md`, `docs/adr/`, `docs/ARCHITECTURE.md`, `docs/architecture/components.json` |
| Delivery role and templates | `.claude/agents/director.md`, `work/_templates/intent.md`, `work/_templates/plan.md` |
| Native skills | `.claude/skills/{shape-intent,plan-intent}/SKILL.md` for preview, `run-batch/SKILL.md` for later delivery only |
| Local notes | `spikes/aae/output/<key>/` must remain ignored for the pilot |

**Exit** — dry-run and doctor leave the fixture unchanged. A fresh compatible fixture reports three creates. A copy of the observed installation reports three existing matches. A modified skill reports a conflict with its path. Missing native prerequisites cannot yield a ready preview.

## P2 — Add configuration and reversible installation (K2, K6–K8)

Implemented and tested in [I3](handoff.md). The CLI provides explicit rollback with a dry-run mode. Project settings survive rollback.

Proposed local project settings in `spikes/aae/output/_kit/project.json` keep pilot state outside tracked files. The leading underscore keeps this directory outside the intake key grammar. Keep the installation record alongside the settings. Use a separate portable configuration export for later projects.

```json
{
  "schema": 1,
  "profile": "pilot",
  "project": "TTRPGP",
  "delivery": "native",
  "director": ".claude/agents/director.md",
  "defaultMode": "preview",
  "observer": "optional"
}
```

Resolve the director reference against the installed intake instructions. Initially reject incompatible path overrides with a clear diagnostic. Test a supported variation by disabling observer suggestions while preserving the same preview behaviour. Defer custom agent generation and other profiles.

Add explicit `aae init --profile pilot --target <root> --apply`. Recheck the plan immediately before writing. Record the Kit revision, schema, relative paths, ownership and hashes. Keep project configuration user-owned. No edits to native instructions, agent definitions, Git settings, branches, issues or permissions.

| Observed state | Apply and recovery behaviour |
| --- | --- |
| Missing | Create exclusively and record Kit ownership. Remove only unchanged Kit-created files on explicit rollback. |
| Identical and pre-existing | Record as external. Preserve on re-run, upgrade and removal. |
| Different, locally modified or changed since planning | Stop before replacement. Show the difference and leave resolution to the owner. |
| Interrupted write | Retain a recovery record. Reverse only verified creations from this attempt and report unresolved paths. |

**Exit** — a second apply produces no changes. Test partial installs, mixed ownership, an interrupted write, local edits and rollback. Compare the whole fixture before and after recovery, accounting for explicitly retained settings. Preserve existing notes, unrelated files and both original skill directories.

## P3 — Review and rehearse (K1, K2)

Run the fixture suite on Windows, including spaces in paths. Run `python -B pilot/observer/test_observe.py -v` from AAE and exercise the example manually. Check that both skill entry points resolve their local references. Verify the proposed change list against the real checkout read-only.

Give an independent reviewer the exact candidate, inventory, allowed effects, negative cases and recovery results before shared adoption. Resolve findings and recheck changed portions. If instruction or state loading changes, run the [two-way transfer test](../../0001-interoperability.md) and report static and live results separately. Leave unsupported harnesses explicit.

**Exit** — record the candidate, reviewer verdict, checks and remaining holds. No shared adoption on outstanding required changes. A successful dry-run on the real checkout establishes detection only.

## P4 — Compare fresh previews (K2, K3)

With authorization and exclusive use of the target, rehearse installation on a clean disposable copy with equivalent native prerequisites. Keep the original untracked files intact. On the real checkout expect reuse, so demonstrate actual file creation separately on the copy.

1. For both P0 and P4 use the same eligible issue, packet revision, base, harness and project inputs. Preserve earlier notes and isolate attempts so the receiver cannot reuse an earlier plan. Recheck ownership and relevant facts. If they changed materially, record the mismatch and obtain a comparable baseline.
2. Follow the [observer procedure](../../pilot/observer/README.md) for each attempt. Give a fresh director only `/consume-architecture <issue> preview`. Retain the attempt's own snapshot, feedback and results. Stop before run.
3. Inspect each example against its native criterion, expected observation and test. Check the failure case, exclusions, first ticket and files in scope. Record setup time, manual corrections, follow-up prompts, omitted constraints and any unintended writes. Compare with P0 side by side.

**Exit** — the director produces an executable first ticket and credible checks for every outcome without a design recap. No lost constraints, delivery actions or unrelated changes. Record regressions even when structural checks pass. Report setup savings only if observed. A preview cannot establish shipped behaviour.

## After the pilot

Use the [Hub experiment](../../0003-kit-and-hub.md) to vary the architecture source while holding intake fixed. Keep automatic dispatch, upgrades, new-project scaffolding and additional harness adapters outside this first release. Use a second project to separate reusable defaults from TTRPGP-specific assumptions.
