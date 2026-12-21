# Example only — paginated list

## Identity

Issue #42 · packet r1 · PROPOSAL · synthetic checkout v1. No real issue or delivery grant.

## Problem and outcome

After the only row on page two is deleted, the list can look empty even though page one contains items. Show the remaining items and preserve the user's position if deletion is rejected.

## Direction

Change the page only after confirmed success. A premature jump hides a failed operation. Keep the service contract unchanged. Assume the page size is ten and the fixture has eleven rows.

## Delivery slice

One list component and its interaction tests. Exclude concurrent remote changes, retries and service changes.

## Evidence

- E1 After confirmed deletion of row eleven, page one and its ten rows are visible.
- E2 After a rejected deletion, row eleven stays visible on page two and the user sees an error.

## Authority and assurance

Preview only. Prepare a ticket and test plan. No code, issue updates or delivery. Check both visible outcomes. Stop if the service cannot distinguish success from rejection.

## History

r1 is a teaching example. No architectural commitment.
