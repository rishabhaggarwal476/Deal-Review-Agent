# Connected Artifacts

The dashboard page cannot open or change another artifact. **Claude** does the exchange, using the investor's own access. Entering a link gives no access by itself.

## Ways to exchange, in order of preference

| Method | Use when | Status to record |
|---|---|---|
| `records` | The other artifact saves records and Claude's artifact tools can read them | Connected |
| `shared` | Both use one Google Sheet, Drive folder or Notion workspace that Claude is authorised to open | Connected |
| `page` | Claude can read the page but it saves no records | Connected, read only |
| `manual` | The investor pastes or attaches an export | Manual sync |
| `none` | The link opens and nothing else works | Reference only |

Writing needs `records` or `shared`, access that allows it, and ownership or editing rights. Docs, sheets and decks are read with their own tools. Chats and projects are not artifacts.

## Test a connection

1. Read `links/<id>`. Stop if it is turned off.
2. Try the methods above in order, reading only. Do not write to test. If a tool asks the investor for permission, let them answer; if they decline, record `permission`.
3. Work out which records are companies, and how its fields map to those below. If unsure, show one example and ask.
4. Save `linkStatus/<id>`: `result` (`ok`, `permission`, `failed`), `method`, `testedAt` (time now, in UTC), `message` in one plain sentence. Mark the request done.

Never record success for something you did not do.

## Sync

Run for each enabled link at the start of a review if set to every run, or when asked. Respect its access setting.

**Read.** Build `incoming.json`:

`{"link": {"id", "name", "type", "access"}, "method", "complete", "records": [{"recordId", "company", "aliases", "website", "modifiedAt", "origin", "fields": {…}}]}`

Fields: `foundOn`, `shortlisted`, `reviewed`, `rejected`, `decision`, `decidedOn`, `rejectionReason`, `score`, `rationale`, `followUp`, `owner`, `notes`, `lastContact`, `founderResponse`, `meetings`, `commitments`, `portfolio`, `portfolioLink`, `comparable`, `research`, and public facts `amount`, `valuation`, `stage`, `business` with `sourceUrl`. Set `complete` to true only if you read every record, because only then does "not found" mean anything.

Run `deal_tools.py reconcile`. It matches by website, then name; attaches facts with their origin and time; lists conflicts; skips unchanged records; and ignores records that came from Deal Review, so nothing circulates. Uncertain matches go to the investor. A company with no deal here is listed, not created.

**Write.** Only for access that allows it, and only what was asked: a pipeline suggestion, a comparable, a research note. Run `deal_tools.py outgoing`, then add the new records to a collection the other artifact already uses, in its own format. Keep `origin` and `originId`. Never edit or delete its existing records. Include the investor's notes and decisions only if "may also send our notes and decisions" is on. Show what will be sent before the first write to an artifact.

**Record it.** Save the facts, conflicts and `linkStatus` with counts, then read one record back on each side.

## What to look for

| Type | Questions |
|---|---|
| Deal sourcing | When found, shortlisted, rejected, original score and reasoning, reviewed, followed up. Did sourcing miss it? |
| Founder outreach | Past contact, replies, meetings, call notes, commitments. Prepare a call plan if asked; never send anything |
| Portfolio monitoring, MIS analysis | Portfolio company, competitor, customer, supplier, acquirer or valuation comparable |
| Investment CRM, committee memos | Past decisions, rejection reasons, owners, comments |
| Market intelligence, sector research | Current research to reuse. Use it as context, with its date |

**Missed or passed?** Rejected before the round: an intentional pass. Found or shortlisted before the round and never decided: a possible or genuine miss. Not in a completely read source: never previously evaluated. Otherwise: unknown. Say which artifact the answer came from.

## Conflicts

Keep both versions with source and time. Recommend one: a primary source over a report, then a dated source over an undated one, then the newer. Explain it in one sentence. The investor chooses. Until then the deal keeps its current value.

## Turning off

Off means no reading or writing; the settings stay. Removing deletes the settings only. Daily and weekly sync need a verified schedule.
