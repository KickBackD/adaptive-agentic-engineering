# 42 — List deletion plan preview

## Approach

Use an eleven-row fixture. On confirmed success clamp the page index to the last populated page. On rejection keep the current row visible and show an error.

## Components and boundaries

Only the list view changes. Keep the service interface intact.

## Test plan

| AC | Test (file › name) | Level |
| --- | --- | --- |
| AC-42-1 | List.test.ts › [AC-42-1] Confirm deletion and observe page one with ten rows | integration |
| AC-42-2 | List.test.ts › [AC-42-2] Reject deletion and observe error, page two and row eleven | integration |

## Steps

| # | Step | Files in scope | ACs | Coder | Parallel with |
| --- | --- | --- | --- | --- | --- |
| 1 | Reproduce the empty page, correct the success path and verify both responses | List.ts, List.test.ts | AC-42-1, AC-42-2 | writer | none |

## Dependencies and new libraries

No new dependencies.

## Open questions

Stop before delivery. Confirm the service response boundary in the real project.
