# Weekly Technology & Product Update — Project

Automates the weekly Friday report: pulls fresh Jira data for five platforms (Claims, Contact
Center, Digital, Platform Engineering, Infosec) and publishes one Confluence page per platform
into the TU space, plus two data-platform pages (EDP and BI) in a flat-backlog format. A separate
Jira email rule then links to whatever was published that day.

## Folder contents
- `.kiro/steering/weekly-tech-update.md` — always-on steering: conventions, Jira sources,
  Confluence targets, standing decisions, HTML format, MCP tool mapping. Loads automatically in
  this project.
- `RUNBOOK.md` — the phase-by-phase procedure.
- `README.md` — this file, including the prompt to paste in a new session.

## How it runs

**Automatically (Cowork).** Scheduled task `weekly-tech-updates`, cron `0 11 * * 5` = **Fridays at
11:00 Central**, local time. It reads `RUNBOOK.md` and the steering file from this folder each run
and reports back when done. Scheduled tasks only fire while the Claude desktop app is open; if the
app was closed at 11:00 the task runs at next launch, which is why Phase 0 re-derives the date and
checks the weekday. Manage it with "list my scheduled tasks" / "update the weekly tech update task".

**Manually, in a new session.** Open this folder as the workspace (Kiro: so the steering loads;
Cowork: select it as the folder), confirm an Atlassian MCP server is connected, and paste the
prompt below.

## Prompt to paste

```
Run the Weekly Technology & Product Update pipeline per RUNBOOK.md and the project steering,
fully autonomously end to end. Determine today's date from the system first. Pull fresh live
Jira data for all five platforms, run the duplicate check against this month's parent page, and
publish the Confluence pages for any platforms not already published today. Do not pause for
confirmation at any point, including before publishing — follow the standing decisions and stop
only on a hard-stop condition. Report back when done.
```

That's all it needs — the steering supplies every convention, source, and standing decision, so
the prompt stays short.

## Notes
- Seven pages: five platforms (Claims, Contact Center, Digital, Platform Engineering, Infosec) plus
  EDP and BI as two separate data-platform pages. Business Initiatives, MOT, and Oracle EBS remain
  out of scope (produced by other processes).
- Publish before the email rule fires (Fri 22:00 UTC = 5pm CDT / 4pm CST) so the email links the
  fresh pages.
- The pipeline is an AI-judgement task, not a deterministic script: numbers (counts, status, RAG,
  bucketing) are exact from Jira; prose is synthesized.
