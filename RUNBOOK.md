# Weekly Technology & Product Update — Runbook (autonomous, execute-family)

Autonomous Confluence-publishing runbook. The steering file in `.kiro/steering/` carries the
durable conventions and standing decisions; this file is the phase-by-phase procedure. Run fully
autonomously — do not pause, including before publishing. Stop only on a hard-stop condition.

## Phase 0 — Date, day-of-week & tools
1. Determine today's date from the system, never from stale context — a scheduled run can fire
   late (hours or days) if the app was closed. Under Kiro run `Get-Date`; under Cowork run `date`
   in the Linux shell. Format `Month D, YYYY` for titles and `Month YYYY` for the monthly parent.
2. **Check the weekday.** If it is not Friday, apply standing decision 4a: if the most recent
   Friday's in-scope set is already complete → hard-stop (d), report and stop without publishing.
   If that Friday was missed entirely, run as a catch-up using the **missed Friday's** date in the
   titles. Only an explicit user request overrides this.
3. Detect which Atlassian tool family is exposed (steering file, "MCP dependency"):
   - **Family A (Cowork/claude.ai):** `getAccessibleAtlassianResources`, `getConfluencePageDescendants`,
     `getConfluencePage`, `searchConfluenceUsingCql`, `getContentFormatGuide`, `createConfluencePage`,
     `updateConfluencePage`, `searchJiraIssuesUsingJql`, `getJiraIssue`.
   - **Family B (Kiro/atlassian-rovo):** `discover`, `executeRead`, `executeWrite` plus the Jira
     named tools.
   Cache cloudId from `getAccessibleAtlassianResources`
   (oncoursehome = `c975d048-ab02-47b5-b274-f8ac4935c10a`). Only if **neither** family can cover a
   required read and a required write → hard-stop (a), report and stop. A missing tool *name* that
   the other family provides is not a hard stop — map to the available family and continue.

## Phase 1 — Monthly parent page
1. List the children of homepage `2470904307` (space TU) to find the month folders — Family A:
   `getConfluencePageDescendants`; Family B: `executeRead` `getConfluenceContentDescendants`. Find
   `Weekly Updates - <Month Year>`; record its id as parentId. (October 2026 = `2941779983`.)
2. If missing, create a page titled `Weekly Updates - <Month Year>` under `2470904307` with a
   one-line body and use its id — Family A: `createConfluencePage`; Family B: `executeWrite`
   `createConfluenceContent`.

## Phase 2 — Jira pull (fresh, live)
Pull epic-level data (fields: key, summary, status, labels, customfield_10080, customfield_10307)
for each platform via `searchJiraIssuesUsingJql` using the JQL in the steering file. Then pull
child done/total per epic (`parent in (...)`, fields key/parent/status) and aggregate
statusCategory done vs total. Expect large results to spill to file and paginate — read/aggregate
from file, page with nextPageToken. For PE: confirm the six canonical epics, run off-epic discovery
(`updated >= -7d`), and the in-window Feature sweep for the three narrative sections.

### Phase 2b — EDP & BI data-platform pull
Separately, pull the two data-platform backlogs (EDP `filter = 23555`, BI `filter = 23563`) via
`searchJiraIssuesUsingJql` with fields key/summary/status/priority/issuetype/duedate/customfield_10020
(Sprint)/customfield_10080 (RAG). These are flat Story/Bug lists — **no epics**, so do not build
epic/quarter tables. Bucket each item by delivery stage and by sprint per the steering file's
"EDP & BI data-platform pages" section. Derive the cross-project dependency rows from items that
appear in both backlogs. This is additive — it does not change the five-platform pull above.

## Phase 3 — Duplicate check + publish
1. List the monthly parent's children (Family A: `getConfluencePageDescendants`, `depth:1`,
   `limit:100`; Family B: `executeRead` `getConfluenceContentDescendants`). For each platform, if a
   page titled exactly `<today's date> — <Platform>` exists, SKIP it (record as skipped). Apply the
   same check to the EDP and BI titles (Phase 3 step 3). If all seven (five platforms + EDP + BI)
   exist → hard-stop (c).
2. For each non-skipped platform, create a page under the monthly parent, title
   `<today's date> — <Platform>`, body = house-format HTML per the steering file. Call
   `getContentFormatGuide` with `{toolName:"createConfluencePage"}` BEFORE authoring any HTML and
   follow it exactly, especially for status lozenges and table cell background colours. Family A:
   `createConfluencePage` with `spaceId:"TU"`, `parentId`, `contentFormat:"html"`; Family B:
   `executeWrite` `createConfluenceContent` (page sub-type). Do not read the page back to verify
   formatting — extraction is lossy and will look broken even when the page is correct; trust the
   create response. Flag any returned title auto-suffixed `(2)` — that means the duplicate guard
   missed something and needs investigating.
3. **EDP & BI:** apply the same duplicate guard for titles `<today's date> — EDP (Enterprise Data
   Platform)` and `<today's date> — BI (Business Intelligence)`. For each not already published
   today, `createConfluenceContent` (page sub-type) under the monthly parent using the
   data-platform format from the steering file (summary table with Sprint/UAT-PROD columns +
   blocked-rollover note; Status by Delivery Stage as one table per sprint with a Tickets column;
   cross-project dependencies table on both). Two separate pages — never one combined page. These
   are seven pages total in a full run (five platforms + EDP + BI); publishing all five platforms
   does NOT trigger hard-stop (c) if EDP/BI are still outstanding.

## Phase 4 — Report
Under 300 words: date used and weekday; monthly parent id/title (note if created); per platform the
page id, title, URL, row count; the EDP and BI page ids/titles/URLs with their item totals; any
skipped as duplicates; any hard-stop failures; the PE in-window Feature count and how many fell
outside the canonical six. Never fabricate progress, dates, RAG values or blockers — every
statement must trace to real Jira data. Do not name individual people. Do not email anything.
