# Weekly Technology & Product Update

An AI-run pipeline that pulls live Jira data and publishes seven Confluence pages to the `TU` space each week:

1. Claims
2. Contact Center
3. Digital
4. Platform Engineering
5. Infosec
6. EDP (Enterprise Data Platform)
7. BI (Business Intelligence)

Counts, statuses and RAG values come straight from Jira. The prose (summaries, accomplishments, watch items) is written by the agent from that data.

## Files

| File | Purpose |
|---|---|
| `RUNBOOK.md` | The phase-by-phase procedure the agent follows. |
| `.kiro/steering/weekly-tech-update.md` | Conventions and standing decisions: Jira sources, page format, hard-stop rules. Loads automatically in Kiro when this folder is the workspace. |

The runbook sends the agent to the steering file for every convention, so keep both files together.

## Prerequisites

- An agent that can run the runbook. This was built and run in **Kiro** with the `atlassian-rovo` MCP server. The steering file also describes the Cowork tool names.
- The Atlassian MCP server connected, with read access to Jira and write access to Confluence.
- Access to the Jira filters named in the steering file (23180, 23339, 23321, 23337, 23555, 23563) and the PE epics.
- Permission to create pages in Confluence space `TU` under the `Weekly Updates - <Month Year>` parent.

## How to run it

1. Open this folder as the workspace (so the steering file loads).
2. Confirm the Atlassian MCP server is connected.
3. Paste this prompt:

```
Run the Weekly Technology & Product Update per RUNBOOK.md and the project steering,
fully autonomously. Publish all seven pages: Claims, Contact Center, Digital,
Platform Engineering, Infosec, EDP and BI. Determine today's date from the system first.
Pull fresh live Jira data, check this month's parent page for duplicates, and publish
any page not already published today. Do not pause for confirmation. Report back when done.
```

The agent then:

1. Reads the system date and checks the weekday.
2. Finds or creates the `Weekly Updates - <Month Year>` parent under the TU homepage.
3. Pulls Jira data one query at a time.
4. Skips any page whose exact title already exists, and publishes the rest.
5. Reports page IDs, links, EDP and BI item totals and the notable changes.

Page titles use an em dash, for example `December 23, 2026 — Claims`.

### Running on a day that is not Friday

The runbook publishes weekly on Friday. On another weekday it stops if the latest Friday's set is already complete. If you ask for an off-cycle run explicitly, say so in the prompt (for example "today is Dec 23, run it anyway"). The pages are then titled with today's date.

### Timing

A full run takes about 30 to 40 minutes. The Friday email rule queries Confluence at 22:00 UTC, so start early enough that all seven pages exist before then. A page published after that time will not be linked by that day's email.

## What to check after a run

- The parent page has exactly seven new children, with no `(2)` suffixes.
- Spot-check counts against Jira for one platform.
- Read the agent's report for judgement calls it flagged.

## Known gaps in the current spec

These came up in recent runs and are not yet written into `RUNBOOK.md` or the steering file. Mention them in the prompt if they matter:

- **Claims filter drift.** Filter 23180 can return feature-level rows and omit Done epics. If it does, read the epics by key.
- **PE Feature sweep.** Use `parent IS EMPTY OR parent NOT IN (...)` so Features with no parent epic are counted as outside the six epics.
- **Pagination.** The Digital children query and the EDP and BI filters return more than one page. Page with `nextPageToken` until `isLast` is true.
- **BI sprints.** The BI board leaves several sprints marked active. Count each item once, under the sprint with the latest start date.
- **Extra statuses.** EDP and BI also use Unit Testing, Code Review, Dev Complete, On Hold and Selected for Development. The steering bucket list does not name them.
- **Pure Q1 2027 epics.** Epics labelled only `Q1_2027` conflict with the "no 2027 section" rule. The agent has been placing them in a Q1 2027 section.

## Scope

Business Initiatives, MOT and Oracle EBS pages are produced by other processes and are out of scope.
