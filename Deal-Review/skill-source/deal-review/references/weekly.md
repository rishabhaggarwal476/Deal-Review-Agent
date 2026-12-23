# Recurring reviews

Schedule only when asked, and only with Claude's own scheduled tasks, which need a paid plan.

1. Look for an existing Deal Review schedule. Update it; never add a second.
2. Put the private dashboard link in the task itself, never in this skill.
3. Check the next run. Tell the investor how the task handles approvals, because a run can wait if saving needs a yes.
4. Say **"schedule set up"**. After the first run has finished and its records are in the dashboard, save `settings/schedule` with `verified: true` and say **"first run checked"**.

## Task text

> Use the Deal Review skill. Dashboard: [private link]. Process waiting requests first. Then review the 14 completed days ending yesterday, India time, using the latest saved criteria and watchlists. Cover healthcare and life sciences, AI and deep tech, all stages, and acquisitions. Sync enabled connections set to every run, daily or weekly. Reconcile with earlier reviews, flag late disclosures, and leave all decisions and past recommendations unchanged. Save the results to the dashboard as a draft. Reply with a short summary, source gaps and anything that failed to save. Never approve, send or share anything.

A Monday run each week covers 14 days, so consecutive reviews share a week on purpose. That catches late disclosures. Shared deals keep one record.

If the dashboard cannot be opened, do not create another. Return the review and say nothing was saved.

## Without scheduling

> "Run this week's deal review using my saved criteria and update my dashboard."

A reminder is not an automated review. Nothing is monitored between runs.
