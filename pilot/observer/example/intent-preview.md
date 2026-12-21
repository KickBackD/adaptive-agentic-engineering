---
issue: 42
title: Keep the list usable after deletion
type: feature
status: shaping
---

# 42 — List deletion preview

## Problem

Deleting the only row on the final page can leave an empty view.

## Outcome

Show the nearest populated page on success and preserve the current page on rejection.

## Acceptance criteria

- **AC-42-1** Given eleven items and page size ten, successful deletion on page two shows page one with ten rows.
- **AC-42-2** Given the same list, rejection shows an error and keeps row eleven visible on page two.

## Out of scope

No service changes, retries or concurrent edits.

## Risks and unknowns

Confirm that the service distinguishes rejection from an unknown result.

## Links

[Synthetic packet](packet.md)
