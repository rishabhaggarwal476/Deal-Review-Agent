# Records

The dashboard's saved records are the investor's single source of truth. Each is a small document at `collection/id`. Read the current records at the start of every run; chat memory is not an archive.

## Who writes what

| Collection | Holds | Written by |
|---|---|---|
| `settings` | `setup` (fund, storage, frequency), `meta` (refreshed, trackerUrl, trackerLabel), `schedule` (verified, at, next) | `setup` by the investor; the rest by Claude |
| `criteria` | `v1`, `v2`… one per version | Investor, or Claude after they confirm |
| `deals` | One per economic event | Claude |
| `reviews` | One per period and version | Claude |
| `decisions` | Per deal: call, reason, comment, owner, watch, reviewed, relationship, log | **Investor only** |
| `approvals` | Per review: by, at, version | **Investor only** |
| `links` | Connection settings | **Investor only** |
| `linkStatus` | What Claude tested and synced | Claude |
| `facts` | What each connected artifact contributed, per deal | Claude |
| `conflicts` | Two versions of the same fact | Claude |
| `resolutions` | Which version the investor chose | **Investor only** |
| `requests` | Work waiting for Claude | Page adds; Claude sets `done` or `failed` with `result` |

If the investor dictates a decision in chat, read it back and get a yes before writing it to an investor-only collection. Keep earlier values in `log`.

## Identifiers

Consistent IDs stop duplicates. They never depend on a row number or a name typed differently.

| Thing | ID |
|---|---|
| Company | `C-` + short name. One per company, across all its deals and all artifacts |
| Transaction | `D-YYYYMM-` + company + round. One per economic event |
| Review | `R-` + start + end + version, such as `R-20260601-20260614-v1` |
| Founder, investor, team member | `P-`, `I-`, `U-` + short name |
| Decision | The deal ID, with earlier versions in its log |
| Source | Its web address; keep the publication date beside it |
| Connection | Given by the dashboard, starting `L-` |

## Main shapes

Leave out what is unknown.

- **deal:** `company`, `companyId`, `aliases[]`, `website`, `business`, `sector` (Healthcare, AI, Deep tech), `stage`, `type` (Equity, Debt, Strategic, Acquisition), `date`, `dateNote`, `amount`, `currency` (`USD m`, `INR cr`), `usd` (only if a source gave it), `amountNote`, `mixed` (true if part went to existing holders), `investors`, `valuation`, `valuationKnown`, `postUsd` (US$m), `india`, `call`, `reason`, `confidence`, `fit`, `ratings` (`factor: [0-5, reason]`), `notApplicable[]`, `score`, `coverage`, `quality`, `economics`, `thesis`, `risks[]`, `questions[]`, `change`, `action`, `later[]`, `sources[]` (`name`, `url`, `date`), `relationship`, `updated`, `exception` (reason, if the call departs from the rules)
- **review:** `from`, `to`, `run`, `criteria`, `version`, `status` (`Draft`), `coverage[]` (`sector`, `level`, `why`), `dealIds[]`, `newIds[]`, `calls` (`dealId: {call, confidence, score}`, a permanent copy), `counts` (`raw`, `duplicates`, `excluded`, `unresolved`, `shared`), `misses[]`, `passes[]`, `lessons[]`, `changes[]`, `excluded[]`, `unresolved[]`, `searches[]`
- **criteria:** as in `assets/default-criteria.json`

## Saving safely

1. Put the records in one JSON file, `{collection: {id: document}}`.
2. Run `scripts/deal_tools.py score`, then `validate`. Fix everything it reports.
3. Run `docs` to split them into one file per record. It refuses to write investor-only collections.
4. Save up to 50 records at a time. For a record that already exists, read its current version first and save against that version. If it changed meanwhile, read again and merge; never force.
5. Read back the review and two deals. Then update `settings/meta`.

Running the same period again adds the next review version and updates the same deals. It never adds a second record for a deal.

## Backups

Optional, one direction only: dashboard to Google Sheets, Notion or Excel. Use `deal_tools.py workbook` for the file. Update the same sheet each time. Never read a backup over newer records.
