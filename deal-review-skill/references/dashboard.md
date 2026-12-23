# Dashboard

`assets/dashboard.html` is complete. Create the artifact from it unchanged. Do not rebuild, restyle or shorten it, and do not write deals into it: the page reads saved records and updates itself when you save them.

## Create it

1. Create a new private artifact titled **Deal Review** from `assets/dashboard.html`.
2. Turn on two abilities for it: **saved records** (`db`) and **downloads**. Keep the default access rules.
3. Check that a read of `settings` succeeds. An empty result is correct for a new workspace.

Whichever artifact tool you have, publish the bundled file from disk rather than retyping it.

## Refresh it

Save records as described in `records.md`. Open dashboards update within moments. Never republish the page to show new results. Republish only when a newer version of this skill has a newer `assets/dashboard.html`: use the same artifact so the link and the saved records stay.

## What it contains

| Tab | Purpose |
|---|---|
| Overview | Lead finding, counts, passes, lessons, capital, coverage, review status, report, approval |
| Deals | Search, combined filters, quick filters, register download, full record and the investor's decision |
| History | Past reviews, reports, changes, overrides, patterns, blind spots |
| Criteria | Run a review for any dates, edit the mandate and weights, see the effect before saving |
| Connected Artifacts | Connections, true status, last sync, conflicts |

The selector at the top switches between **Demo** and **My records**. Demo changes stay in the viewer's browser.

## What the page does by itself, and what needs Claude

By itself: filters, decisions, comments, watchlist, approval, new criteria versions, connection settings, conflict choices, reports and downloads.

Needs Claude: research, testing a connection, syncing, backups and schedules. The page saves these as **requests**. The investor says "Process my waiting Deal Review requests" or pastes the copied text. A page cannot start Claude, so never say that it can.

## Without saved records

Fill the block with id `own-data` using the same shape as `records.md`, as valid JSON with every `<` written `\u003c`, and publish the page again after each review. The page labels itself a snapshot, keeps the investor's edits in their browser, and includes them in the copied request. Apply those edits, keep the blank tracker (`assets/deal-review-tracker.xlsx`) as the lasting record, and refresh the page.

## Check before saying it is ready

Record counts match, one deal opens with its sources, and one saved decision is still there. Say which controls you did not check.
