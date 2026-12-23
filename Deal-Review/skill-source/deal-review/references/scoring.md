# Scoring and recommendations

## Default mandate

India; healthcare first, then enterprise AI and deep tech; Seed to Series B; US$1–5m first cheque; 8–20% initial ownership; 7–10 years; potential for 10x gross. Stages and themes are preferences. Only cheque size, ownership and listed hard exclusions decide a call by rule. Deals outside the mandate stay visible.

## Factors

| Factor | Points | Evidence to look for |
|---|---|---|
| Team | 15 | Relevant record, completeness, retention |
| Product and defensibility | 20 | Performance, intellectual property, hard-to-copy data or process |
| Traction | 15 | Paid use, renewals, orders and collections, kept apart |
| Market and timing | 15 | Bottom-up demand, budget owner, reason for now |
| Economics | 10 | Margin, unit cost, capital needed |
| Regulation and execution | 5 | Approvals held and still needed |
| Valuation and returns | 10 | Price against progress, realistic exit |
| Co-investor contribution | 5 | A specific contribution. A famous name earns nothing |
| Mandate fit | 5 | Sector, stage, cheque, ownership |

Rate only factors with evidence, 0 to 5, with a reason: 0 demonstrated failure, 1 material weakness, 2 below expectations, 3 credible for stage, 4 strong validation, 5 exceptional independent evidence.

- **Score** = 100 × sum(points × rating ÷ 5) ÷ points assessed
- **Evidence** = points assessed ÷ points applicable

Unknown factors lower the evidence figure and are never rated 0. Inapplicable ones leave both. Always show both numbers. Below 40% evidence, a score is indicative only. If the only evidence is a roundup line, leave the deal unscored.

## What to test by sector

- **Biotech:** clinical stage and results, patents, cash to next milestone, regulatory path, manufacturing
- **Devices and diagnostics:** clinical validation, approvals, hospital adoption, procurement cycle, price per test or procedure
- **Care delivery and digital health:** payback per site, repeat visits, doctor retention, paid conversion
- **Enterprise AI:** paid renewals, depth in the workflow, own data, cost to serve, dependence on one model supplier
- **AI models and infrastructure:** compute cost, contracted demand, switching cost
- **Semiconductors and hardware:** qualification, production yield, firm orders, unit cost, capital need
- **Space and defence:** test or flight record, programme stage, production orders apart from grants, buyer concentration
- **Energy and advanced manufacturing:** output per site, offtake contracts, utilisation, payback

## The recommendation

Exactly one for each deal, applied in this order. The dashboard and `deal_tools.py` use the same rules.

1. Acquisition or pure debt: **Right to pass** (access). No minority equity was on offer. Say it is not a judgement on the business.
2. Matches a hard exclusion: **Right to pass** (mandate)
3. The largest cheque cannot reach minimum ownership: **Right to pass** (mandate). With a known price, ownership is cheque ÷ post-money. Without one, it cannot exceed cheque ÷ new money raised. Skip that second test if part of the round went to existing holders.
4. At least 40% evidence and a score below 60: **Right to pass** (price or quality)
5. Score 80 or more, at least 75% evidence and a known, credible price: **Should have done**
6. Everything else: **Should have looked closer**

Missing evidence alone never justifies a pass. If judgement should depart from the rules, record the reason in `exception`.

Confidence is High, Medium or Low in the decision, not the company. If nearly every call is the same, look for bias and say what you found; do not force a mix. When many deals land in "looked closer", rank them and name the few to act on.

For each scored deal give the strongest reasons, main risks, decisive questions, what would change the call and one action. If there is nothing specific to say, say the evidence is one roundup line.

**Returns.** Exit equity value needed = cheque × target multiple ÷ ownership after dilution. State the dilution assumed.

**Our history.** Without the investor's own records a miss is only "potential". Confirm a miss only with internal evidence. A later round alone proves nothing.

## Changing criteria

Weights must total 100. A change makes a new version. The Criteria tab lists which past calls would differ; recorded calls stay as they were.
