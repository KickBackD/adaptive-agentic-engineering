# AAE Kit — pilot setup and recovery

From an AAE Git checkout with Python 3.10+ and Git on PATH, run these commands in PowerShell.

```powershell
.\kit\aae.cmd init --profile pilot --target C:\src\TTRPGP --dry-run --project TTRPGP --non-interactive
.\kit\aae.cmd doctor --target C:\src\TTRPGP --project TTRPGP --non-interactive
```

Use `python -B kit/aae.py` in place of `.\kit\aae.cmd` on other platforms. Supply a trusted local checkout or a folder inside it. Git discovers its root. The two commands above are read-only. No command launches a harness or fetches issues.

## Install and roll back

Use a quiet checkout with one writer. The project must already have the [native prerequisites](../workstreams/kit/plan.md) and ignored output directory policy. A blank Git repository needs those prerequisites first. Publishing new files requires local hard-link support. The source and destination end up as independent files.

After inspecting the plan, use the first command to apply. The second previews removal. Use the third only when ready to remove the installation.

```powershell
.\kit\aae.cmd init --profile pilot --target C:\src\TTRPGP --project TTRPGP --apply
.\kit\aae.cmd rollback --target C:\src\TTRPGP --dry-run
.\kit\aae.cmd rollback --target C:\src\TTRPGP --apply
```

Apply recomputes the plan, preserves existing matches as external and creates missing files exclusively. An unchanged repeat apply is a no-op. The local record in `spikes/aae/output/_kit/install.json` stores schema, AAE HEAD, source hashes, ownership, file identities and created skill directories. Keep this ignored record with the checkout. Its checksum detects accidental edits. Only use records you trust.

Rollback preflights the set, preserves external files and user settings, and removes unchanged Kit-owned files, empty Kit-created skill folders and the record. Missing files need no removal. With no record it does nothing. Neither command upgrades or overwrites existing skills. Git-tracked deletions block installation.

### Interrupted work

If an operation stops after the initial record is published, keep the record and run rollback with `--dry-run`. Check reported paths before `--apply`. Pending and partially rolled back records support another rollback attempt. A changed, replaced or newly tracked Kit file blocks removal. Preserve edits separately and reconcile with the owner before retrying. If the record is missing or corrupt, recover a trusted copy or inspect manually. A hard process stop can leave temporary `.aae-*` files or empty directories. Inspect them individually. Avoid cleaning ignored output indiscriminately because it may also contain project settings and pilot notes.

## Reading the result

- **Create** means the destination is absent. **Match** means identical bytes, regardless of ownership. **Conflict** means the destination differs or is a directory. The printed SHA256 identifies the working source even if it differs from AAE HEAD.
- **Preview file checks** cover the three matches, required [project paths](../workstreams/kit/plan.md) and local output policy. Doctor checks whether Git ignores the output directory and settings path and whether any output files are tracked. It checks presence and type of native prerequisites. It cannot establish their correctness, live issue eligibility, actual skill loading or delivery authority.
- A missing run-batch skill affects delivery only. The optional observer check reports the AAE script's presence. Neither is needed for preview.

| Exit | init | doctor | rollback |
| --- | --- | --- | --- |
| 0 | Valid plan or successful apply | All preview file checks pass | Valid plan, completed or nothing to remove |
| 1 | Conflict or failed prerequisite | Failed prerequisite, missing or conflicting pilot file | Unused |
| 2 | Invalid input, interrupted operation or unresolved state | Inspection or record error | Unsafe removal or operation error |

## Configuration

The [pilot manifest and defaults](aae.py) are local to this version. Apply creates `spikes/aae/output/_kit/project.json` only when absent. Existing settings supply partial overrides using the [P2 example](../workstreams/kit/plan.md). Edit this user-owned file to persist a different project label or observer preference (`optional` or `disabled`). Unknown keys and incompatible settings fail inspection. An invocation never rewrites existing settings.

An explicit `--project` takes precedence over the configured label. Otherwise the checkout name is the default. If the package name differs and no label is supplied, the CLI prompts on a terminal or asks for `--project` when prompting is unavailable. The label never selects a path. Stack hints and remote presence are informational.

## Regression tests

```powershell
python -B kit/test_aae.py -v
```

Tests use disposable Git checkouts, including a clean commit with native fixtures. They cover mixed ownership, repeated apply, unchanged inspection, blocked edits, interruption and recovery. See the [handback](../workstreams/kit/handoff.md) for the TTRPGP result.
