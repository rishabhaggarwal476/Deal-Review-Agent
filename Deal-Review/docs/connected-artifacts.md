# Connected Artifacts

Use this to answer "had we already seen this company?" from your other Claude artifacts. It is optional.

## Connect one

1. Open the **Connected Artifacts** tab and choose **+ Connect Artifact**.
2. Enter its name and link, what it is for, and whether Claude may read, write or both.
3. Choose when to sync: every review, daily, weekly or only when asked.
4. Tell Claude "Process my waiting Deal Review requests". Claude tests the connection and records the result.

Add a shared Google Sheet, Drive folder or Notion link if both artifacts use one. It is the most dependable route when the other artifact keeps no records of its own.

## How it works

The dashboard cannot open another artifact. Claude does it with your access, matches companies, and saves what it found with its origin and date. It skips anything unchanged and ignores records that came from Deal Review, so nothing goes round in circles.

## What the status means

| Status | Data exchanged? |
|---|---|
| Connected | Yes, tested by Claude |
| Manual sync | Yes, when you ask |
| Synchronisation pending | Not yet. Waiting for Claude |
| Reference only | No. The link opens, nothing more |
| Permission required | No. You need to give access |
| Connection failed | No. Claude tried and could not reach it |
| Disconnected | No. Turned off, setup kept |

## What each type can add

| Artifact | Adds |
|---|---|
| Deal sourcing | When found, original score, shortlisted or rejected. Can receive a pipeline suggestion |
| Founder outreach | Past contact, meetings, commitments. Can prepare a call plan; never sends messages |
| Portfolio monitoring | Portfolio links, competitors, valuation comparables |
| Investment CRM or memos | Past decisions, reasons, owners |
| Market or sector research | Current research to reuse |

## Conflicts and control

If two sources disagree, both versions are shown with their dates, along with which looks more reliable and why. You choose. Your decisions and notes are never overwritten, and are sent to another artifact only if you tick that option.

**Disconnect** turns a connection off and keeps the setup. **Remove** deletes the setup. Both keep records already received.

Never make a private artifact public to connect it.
