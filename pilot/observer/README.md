# Observe an architecture preview

This optional command reads local Markdown and prints JSON. It provides a startup brief and checks whether a numbered issue's evidence examples survived the [preview](../consume-architecture/SKILL.md). No installation, hook registration, shell commands from input, file writes, network calls or agent launches. Existing pilot rules and outputs remain unchanged.

## Try it offline

From the AAE root with Python 3.10+ and the standard library, run the following commands.

```powershell
python -B pilot/observer/observe.py brief pilot/observer/example
python -B pilot/observer/test_observe.py -v
```

The [example](example/packet.md) is fictional. The tests use disposable copies of the [intent](example/intent-preview.md) and [plan](example/plan-preview.md) and introduce the [feedback entry](example/feedback-entry.md) after startup. They demonstrate both a missing test row and a weak assertion that retains its IDs.

## Alongside a separately authorized preview

Use a trusted local folder and a stable copy of the observer. In PowerShell, set `$folder` to the actual packet directory. These commands can run from AAE without installing anything in the delivery project.

```powershell
$observer = 'pilot/observer/observe.py'
python -B $observer brief $folder
$baseline = python -B $observer start $folder
if ($LASTEXITCODE -ne 0) { throw $baseline }
```

The brief extracts identity, problem, direction, examples and stated boundaries from the packet. Treat them as design input. Compare with current authority, ownership and source. For the fresh-session experiment, keep this output with the observer. Give the receiver only the existing preview invocation.

Keep the original JSON in the same shell or retain it with permitted local evidence across sessions. After the director has written the preview and appended feedback, run the check with the original snapshot.

```powershell
$baseline | python -B $observer check $folder
```

| Exit | Meaning for this observation |
| --- | --- |
| 0 | Requested brief or snapshot produced, or the checked structure is covered. |
| 1 | Inspect the listed gaps against the artifacts. |
| 2 | Comparison blocked. Inspect missing or unsupported inputs, changed packet or checker, or rewritten feedback history. Recover the original baseline or reconcile changes before starting a new attempt. |

Each check reads the files anew. Keep the JSON alongside the observation if evidence retention is authorized. The hashes identify bytes. They cannot authenticate an author, restore prior files or detect every change between reads. Run against a quiescent directory. A baseline from the same untrusted writer cannot provide independent assurance.

## Supported subset

The reader recognizes the heading and table forms in the example. This is an experimental parser, not a new pilot format.

- In `packet.md`, use second-level headings from the [architecture procedure](../architecture-loop/LOOP.md), an `Issue #42` reference under Identity and distinct `- E1 …` bullets under Evidence.
- In `intent-preview.md`, the numeric `issue` and `- **AC-42-1** …` bullets under Acceptance criteria follow the native intent shape.
- In `plan-preview.md`, the Test plan table gives each AC a test and level. The Steps table begins with ticket 1 and has step, files and AC columns. The observer compares sets of IDs across the tables.
- In the appended portion of `feedback.md`, the reader understands a line like `- E1 -> AC-42-1` for each link. Multiple links may share an endpoint. It compares coverage, not whether each pairing is correct. Inspect the latest entry if several attempts were appended.

For other formats, unnumbered proposals, multiline cells, skipped checks or ambiguous mappings, inspect manually. Trace each example into the current intent, then into a credible check and ticket. Challenge the reverse direction for unjustified new scope. Confirm the first ticket is actionable, exclusions survived and the failure case would catch a bad implementation. Record missing context and the next permitted action in existing feedback.

**Stop at preview.** A clean observation establishes only that the recognized references line up. It cannot assert freshness of external facts, quality of expectations, running behaviour, independent review, permission to deliver, or permission to merge.
