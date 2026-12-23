# Deal Review

**Which Indian venture deals did we miss, and which were we right to pass on?**

Deal Review is a Claude Skill for venture capital and private equity teams. It researches funding rounds and acquisitions in healthcare, AI and deep tech, tests each one against your criteria, and shows the reasoning and sources in a private dashboard.

![Dashboard overview](screenshots/1-overview.png)

**[Quick start](#quick-start)** · **[Try the demo](#try-the-demo)** · **[Sample report](samples/sample-review.md)** · **[Sample assessment](samples/sample-assessment.md)** · **[Known limitations](docs/integrations-and-limitations.md)**

## Quick start

1. Download **[Deal-Review-Claude-Skill.zip](Deal-Review-Claude-Skill.zip)**. Do not unzip it.
2. In Claude on the web or desktop, open [claude.ai/plugins](https://claude.ai/plugins), choose **Add**, then **Upload plugin**, and pick the ZIP. If your sidebar says **Customize**, use Customize › Skills › Upload skill.
3. Start a new chat and paste the instruction in [START-HERE.md](START-HERE.md).
4. Choose **Explore the demo** or **Use recommended defaults**.

Nothing to host, code or buy. Stuck? See [Installation](docs/installation.md) or [Troubleshooting](docs/troubleshooting.md).

## Try the demo

**Without a Claude account:** download [demo/dashboard-demo.html](demo/dashboard-demo.html) and open it in your browser. Choose **Explore the demo**.

**With the skill installed:** say "Explore the Deal Review demo".

The demo is a completed review of June 2026: 37 real deals, each linked to its public sources. Try three things:

1. Open **Rekise Marine** and follow its source links.
2. In **Criteria**, change the maximum cheque from 5 to 20 and apply it. GPS Renewables moves from "Right to pass" to "Should have looked closer".
3. Open the report and download it.

The [verification guide](docs/verification.md) shows how to check any recommendation in ten minutes.

## Example recommendations

| Deal | Recommendation | Why |
|---|---|---|
| Rekise Marine, seed, US$9.7m | Should have looked closer | Says it has delivered a vessel. Order value and price undisclosed. |
| Immuneel Therapeutics, Series B, ₹100 crore | Should have looked closer | Approved cell therapy on sale. Patient numbers and price undisclosed. |
| Ethereal Machines, Series B, US$28.5m | Right to pass, on price | Valued at about 128 times reported FY25 revenue. |
| Sarvam AI, Series B, US$234m | Right to pass, on mandate | A US$5m cheque would buy about 0.3%. |

None of the 37 reached "Should have done". Undisclosed prices were the main reason.

![Deal assessment](screenshots/2-assessment.png)

## What to say to Claude

- "Run this week's review"
- "Review 1 to 14 March 2026"
- "Change our criteria to Series A and B, medical devices only"
- "Connect my deal sourcing artifact"
- "Process my waiting Deal Review requests"
- "Run this every Monday at 7 am"

## How deals are assessed

Nine factors, 100 points, all editable: team, product, traction, market, economics, regulation, valuation, co-investors and mandate fit. Two numbers always appear together: the **score**, and **how much evidence** supports it. A deal with only one line of press coverage stays unscored. Missing evidence alone never becomes a pass. Read the [methodology](docs/methodology.md).

**Change the criteria** in the Criteria tab. You see which past recommendations would differ before saving. Earlier versions and recorded recommendations stay as they were.

![Changing criteria](screenshots/3-criteria.png)

## Historical reviews and weekly runs

Choose any past dates in the Criteria tab, or ask in chat. Past reviews use only evidence published by the end of the period. For recurring reviews, ask Claude to schedule them. This needs a paid plan, and nothing runs by itself until Claude has checked the schedule.

## Connecting other artifacts

Connect a deal sourcing, outreach, portfolio, CRM or research artifact by name and link, to see whether you had already found, met or rejected a company. Claude does the exchange; the dashboard shows the true status. Some artifacts can only be linked, and are labelled **Reference only**. Read the [guide](docs/connected-artifacts.md).

![Connected Artifacts](screenshots/4-connected-artifacts.png)

## Sources, records and privacy

- **Sources:** public press, company announcements and stock exchange filings. Paid databases only through your own access.
- **Your records** are saved in your own private dashboard. Google Sheets, Google Drive and Notion are optional backups.
- **This download** contains public June 2026 research and no fund data, accounts or keys. Your records never come back here.
- Claude does not contact founders or share anything unless you tell it to.

## What your Claude plan allows

| | Free | Paid plans |
|---|---|---|
| Demo, criteria, scoring, reports | Yes | Yes |
| Research | Within your usage limits | Within your usage limits |
| Records saved in the dashboard | No. Snapshot plus workbook | Yes |
| Exchange with other artifacts | Limited | Yes, where the other artifact allows it |
| Scheduled reviews | No | Yes |

Plans change; [Claude's help centre](https://support.claude.com) is the authority. Work accounts may need an administrator to allow uploads.

## Known limitations

- Public sources miss small rounds and most valuations. Each review says where coverage is thin.
- The dashboard cannot start Claude. Research and syncing run when you ask, or on a schedule.
- A link to another artifact does not give access to its data.
- Recommendations are research support, not investment advice.

[Full list](docs/integrations-and-limitations.md) · [Version history](CHANGELOG.md) · [Licence](LICENSE)

## In this repository

| Item | Use |
|---|---|
| **Deal-Review-Claude-Skill.zip** | **The only file to upload to Claude** |
| START-HERE.md | The instruction to paste after installing |
| demo/ | Dashboard you can open in a browser |
| samples/ | June 2026 report, one assessment, transaction register |
| docs/ | Guides |
| skill-source/ | The same skill, unzipped, for reading |
