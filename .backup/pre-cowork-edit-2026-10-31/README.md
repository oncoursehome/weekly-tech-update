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

## How to run in a new session
1. Open this folder (`weekly-tech-update`) as the workspace in Kiro, so the steering loads.
2. Make sure the `atlassian-rovo` MCP server is connected (and ideally autoApprove-configured —
   see the steering file's MCP section).
3. Paste the prompt below.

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
