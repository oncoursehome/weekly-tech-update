---
inclusion: always
---

# Weekly Technology & Product Update — Project Steering

This steering file governs the weekly report pipeline: pull fresh Jira data for five platforms and publish one Confluence page per platform into the TU space, every Friday. The downstream Friday email automation then links to whatever was published that day. This is a dedicated project folder, so this steering always applies here.

**Canonical prompt:** the full runbook is `RUNBOOK.md` in this folder. That is the source of truth for the exact phases; this file records the durable conventions and standing decisions so behavior is consistent across sessions.

## Schedule

- Runs **every Friday**. Always confirm the real date from the system at the start — never trust a stale date from context, which may be hours or days old if a scheduled run fired late. Under Kiro use `Get-Date`; under Cowork run `date` in the Linux shell. Use the result for titles (`Month D, YYYY`) and the monthly parent (`Month YYYY`).
- **Scheduled trigger:** Cowork scheduled task `weekly-tech-updates`, cron `0 11 * * 5` evaluated in the user's local (Central) time — Fridays at 11:00 CST. Scheduled tasks only fire while the Claude desktop app is open; if it was closed at 11:00 the task runs at next launch, which is exactly why Phase 0 re-derives the date from the system.
- The companion **email automation** (a Jira rule, separate from this pipeline) fires Friday on cron `0 0 22 ? * FRI` (22:00 UTC = 5:00pm CDT / 4:00pm CST) and queries Confluence `created >= startOfDay()`. So the pages must be published **earlier the same Friday** for the email to link them. Jira automation cron is always UTC and does not follow DST.

## Scope — five platforms + the two data-platform pages

**Five platforms:** Claims, Contact Center, Digital, Platform Engineering, Infosec.

**Two data-platform pages:** EDP (Enterprise Data Platform) and BI (Business Intelligence) — see the dedicated "EDP & BI data-platform pages" section below. These are now produced by this pipeline as **two separate pages** (not one combined page).

Business Initiatives, MOT, and Oracle EBS also publish weekly to the TU space but are produced by other people/processes — **out of scope**. Do not generate them; their absence is not a failure. (Historically BI/EDP were in that same out-of-scope bucket; as of this revision the pipeline owns the EDP and BI pages itself.)

## Confluence targets

- Site cloudId: `oncoursehome.atlassian.net` (UUID `c975d048-ab02-47b5-b274-f8ac4935c10a`)
- Space: `TU`; space homepage id `2470904307`
- Monthly parent page: `Weekly Updates - <Month Year>`. For October 2026 this is id `2941779983`. Find it under the homepage each run; create it if missing (do not assume a hardcoded id across months).
- Page titles use an **em dash**: `October D, YYYY — <Platform>`.

## Jira sources

| Platform | JQL source |
|---|---|
| Claims | `filter = 23180 OR key = CLM-7618` |
| Contact Center | `filter = 23339 OR key IN (NCS-9704, NCS-9477)` |
| Digital | `filter = 23321 OR key IN (NGDP-8553, NGDP-8388, NGDP-8164, SMCS-135)` (filter grows often) |
| Infosec | `filter = 23337` (no quarter labels at epic level → single "Security Initiatives (No Quarter Breakdown)" section) |
| Platform Engineering | NOT filter 23244. Canonical epics PE-23252, PE-24174, PE-23778, PE-23677, PE-23779, PE-23640 (from Confluence page 2775515140) + off-epic discovery + in-window Feature sweep |

RAG custom fields: `customfield_10080` (`.value` Green/Amber/Red), `customfield_10307` (reason; may be stale — do not copy stale reasons into notes).

## Standing decisions (run autonomously — do NOT ask)

Run end to end without pausing, **including before publishing**. Only stop-and-report on a hard-stop condition (below); everything else, proceed as stated.

1. **Confluence pages only.** Do not build Word documents unless explicitly asked for a one-off.
2. **Most recent data always.** Pull Jira live every run. Prior pages are a structural template only — live Jira wins for every value.
3. **Standardize the format** on the full house format (below). Fix off-spec prior pages rather than copying the inconsistency forward.
4. **Duplicate guard.** Before creating, list the monthly parent's children. If a page titled exactly `<today's date> — <Platform>` already exists, **skip it** (never overwrite, never create a `(2)`). A set from a *different date* earlier the same week is NOT a duplicate — publish today's anyway, **subject to the day-of-week guard below**.

4a. **Day-of-week guard (off-Friday runs).** The duplicate guard matches on exact date only, so a run on a non-Friday would happily create a second dated set for the same week. Before publishing, check the weekday of the system date:
   - **It is Friday** → proceed normally.
   - **It is not Friday** → check whether a complete in-scope set already exists for the most recent Friday in the same month. If it does, **publish nothing** and report that the week is already covered (treat as hard-stop (d)). If the most recent Friday was missed entirely, a catch-up run is legitimate — publish, but title the pages with the **missed Friday's** date, not today's, so the weekly series stays on Fridays.
   - A user explicitly asking for an off-cycle set overrides this guard. The guard exists to stop *automation* from quietly doubling up, not to block a deliberate request.
5. **PE Risks & Blockers:** do not mine individual ticket comments; source from Feature summaries/status. If nothing explicit, render "No risks or blockers explicitly stated in ticket comments this week" plus a note that comments were not mined. Never invent risks.
6. **Data hygiene:** keep raw done/total but state the Cancelled caveat when `statusCategory` counts Cancelled children as done. Never override a real non-null RAG — a Done epic with genuine Red RAG stays Red (e.g. Digital NGDP-4188).
7. **Large queries** routinely spill to a file and paginate — read/aggregate from the file and page with `nextPageToken` until `isLast`. This is normal; do not stop.
8. **Bucketing:** multi-quarter epics → the quarter they end in; KTLO epics → KTLO section; epics carrying `Q1_2027` are capped at Q4 2026 (do not create a 2027 section); omit empty sections.

### Hard-stop conditions (the only reasons to stop)
- (a) An Atlassian API/tool fails or the MCP server/toolset is disconnected or changed so a required Confluence/Jira tool is unavailable.
- (b) A platform's data can't be retrieved such that publishing would require inventing values — publish the platforms that succeeded, report the one that failed.
- (c) All of today's in-scope pages already exist (nothing to do) — i.e. all seven: the five platforms plus EDP and BI. If only some exist, publish the rest; publishing the five platforms does not by itself trigger this stop while EDP/BI are outstanding.
- (d) It is not Friday and the most recent Friday's in-scope set is already complete — see standing decision 4a. Report and stop.

## Confluence HTML format

- Section order per page: header line → RAG Legend → "Status as of <date>:" summary → quarter sections (Q3 2026 → Q4 2026 → Q1 2027 → KTLO → Q2 2026 → Q1 2026, omit empty) → **[PE only: Initiative Updates → Risks & Blockers → Updates Outside the Epics]** → Key Accomplishments → Watch Items → Sources footer.
- Table columns: Business Value | Roadmap Initiative | Epic | Status | Features Done/Total | % Complete | RAG Status & Notes.
- Status lozenge: `<span data-type="status" data-color="COLOR" data-status-style="bold">Label</span>` with COLOR ∈ {neutral, purple, blue, red, yellow, green}. Done→green; In Progress/In Development/In UAT/Ready for QA/In Refinement→blue; To Do/Backlog/Ready for Sprint Planning/In Analysis→neutral; Blocked→red.
- Cell background: `<td data-background="#HEX" style="background-color: #HEX">` with Green `#ABF5D1`, Amber `#FFF0B3`, Red `#FFBDAD`, Not Set `#F4F5F7`. (The API converts these to `ac:structured-macro` status macros and `data-highlight-colour` cells automatically — correct, not an error.)
- Watch Items prefixed `⚠ Watch Item N — `.

## EDP & BI data-platform pages

EDP and BI are the two data-platform workstreams. They are published as **two separate Confluence pages** (one per project) under the same monthly parent as the five platforms, titled `October D, YYYY — EDP (Enterprise Data Platform)` and `October D, YYYY — BI (Business Intelligence)` (em dash, same date format). The duplicate guard, monthly-parent logic, and publish mechanics are identical to the five platforms.

### Jira sources

| Project | JQL source |
|---|---|
| EDP (Enterprise Data Platform) | `filter = 23555` (Jira project ED) |
| BI (Business Intelligence) | `filter = 23563` (Jira project DATA) |

These backlogs are **flat lists of Stories and Bugs — no epics/features**. So do NOT build the epic/quarter tables used for the five platforms. Roll up by **delivery stage, RAG health, sprint, and priority** instead.

Fields to pull (evidence view): `key`, `summary`, `status`, `priority`, `issuetype`, `duedate`, Sprint `customfield_10020` (value is an array of sprint objects; the active one has `state:"active"`), RAG `customfield_10080`. Sprint names look like `EDP 2026.10.2` and `BI Sprint 26.10.3`.

### Delivery-stage buckets (map each item's status)

- **Done** → statusCategory Done.
- **In UAT / Ready for PROD** → statuses `In UAT`, `Ready for PROD`.
- **In Development / QA** → statuses `In Development`, `In QA`, `In Progress`, `Fix In Progress`.
- **Not Started** → statuses `Ready for Dev`, `In Analysis` (To Do category).
- **Blocked** → status `Blocked`.

RAG cut: Amber = `customfield_10080` Amber; Red is driven by Blocked. Count exactly from Jira; reconcile buckets to the total.

### Page structure (house format, business-readable)

1. Header line (date + source filter link) → RAG Legend.
2. **Executive Summary** sentence + a summary table with columns, in order: **Sprint | Total Items | Done | In UAT / Ready for PROD | In Progress | Not Started | Blocked | Overall Health**. The columns must sum to Total (In Progress = Dev/QA + any Fix-In-Progress; In UAT/Ready-for-PROD and Blocked are their own columns).
3. **Overall status note** under the summary table stating the standing rule (below).
4. **Status by Delivery Stage — one table per sprint.** Title each table with its sprint, e.g. `Status by Delivery Stage — Sprint 26.10.3 (current, …)`. No Sprint column inside the tables. Columns: **Delivery Stage | Count | Tickets | Notable Items**, where **Tickets** lists every ticket in that row as `browse/KEY` hyperlinks. If a project's active work is all in one sprint (typical for EDP), a single table is fine. Flag Amber/at-risk items inline in their stage row.
5. **Key Accomplishments**, **Watch Items & Blockers** (⚠-prefixed), and a **Cross-Project Dependencies (EDP ↔ BI)** table (same table on both pages) → Sources footer.

### Cross-project dependencies (always call out)

EDP builds pipelines/ingestion; BI builds reporting on top, so EDP blockers cascade into BI. Map initiatives that appear in both backlogs and give each a direction + status. Known recurring ones: CaptivateIQ commissions (ED-2774 → DATA-429), Dispatch/Claims data (ED-2682 → DATA-24), Partner Email Interactions (ED-2767 → DATA-349), AmplifAI adherence feed (ED-2781 / DATA-427), AmplifAI AQM prod incident (ED-2792 / DATA-528), Noetix → Snowflake/Looker migration. Re-derive from live data each run; keys change.

### Standing decisions (EDP & BI)

- **Two separate pages**, never one combined page.
- **Blocked-rollover rule:** a blocked item with no target end date normally rolls into the next sprint — this is **expected, not a slip**. Do NOT let such blockers force the project-level Overall Health to Amber/Red. Overall Health reflects genuine schedule/delivery risk; expected rollovers are called out in the status note instead. (This is why BI can be Blocked-heavy yet Green overall.)
- BI has no `Ready for PROD` status in its workflow, so its "In UAT / Ready for PROD" bucket is all In UAT — note that on the page.
- Counts are exact from Jira; prose is synthesized. The At-Risk (Amber) items are a RAG cut that overlaps the stage rows — flag inline, do not double-count in stage totals.

## MCP dependency (important)

This pipeline depends entirely on an Atlassian MCP server for both Jira reads and Confluence writes. **Which tool family is exposed depends on the host**, so Phase 0 must detect the family rather than assume one. Both families can do everything this pipeline needs — only the call shape differs.

**Family A — named tools. This is what Cowork / claude.ai exposes (verified Oct 31, 2026).** There is no `discover`, `executeRead` or `executeWrite` here. Use:

| Pipeline step | Named tool |
|---|---|
| Resolve cloudId | `getAccessibleAtlassianResources` |
| List monthly parent's children (duplicate check) | `getConfluencePageDescendants` (`pageId`, `depth:1`, `limit:100`) |
| Read a prior page (template) | `getConfluencePage` |
| Search by CQL | `searchConfluenceUsingCql` |
| Body-format guidance (call BEFORE authoring HTML) | `getContentFormatGuide` with `{toolName:"createConfluencePage"}` |
| Create a page | `createConfluencePage` (`cloudId`, `spaceId:"TU"`, `parentId`, `title`, `body`, `contentFormat:"html"`) |
| Edit an existing page | `updateConfluencePage` |
| Jira pulls (all platforms + EDP/BI) | `searchJiraIssuesUsingJql`, `getJiraIssue` |

**Family B — execute-family (`atlassian-rovo` under Kiro; config at `~/.kiro/settings/mcp.json`).** Confluence operations are reached through `discover` + `executeRead` / `executeWrite`, which take a top-level `cloudId`, a `name` (the operation), and a flat `inputs` object. Operation names: `getConfluenceContentDescendants`, `getConfluenceContent`, `searchConfluence`, `createConfluenceContent` (sub-type page), `updateConfluenceContent` (read the draft first via `getConfluenceContent(draft=true, detail=full)` for the `snapshotToken`, then pass `body {format:html,value}` or granular `edits`). If an operation's inputs are unknown, run `discover` first — never guess an operation name.

**Hard-stop (a) applies only when *neither* family can cover a required step** — not merely because one family's tool names are absent. Detect which family is present, map to it, and proceed.

Jira sources are identical in both families: EDP = `filter = 23555`, BI = `filter = 23563`; pull Sprint `customfield_10020` for the per-sprint tables.

### Verified reference values (re-check if a run fails)

Confirmed live Oct 31, 2026 via Family A: cloudId `c975d048-ab02-47b5-b274-f8ac4935c10a`; TU homepage `2470904307` lists the month folders; October 2026 parent `2941779983`; filters 23180+CLM-7618 (14 issues), 23321+4 keys (51), 23337 (6), 23339+2 keys (25), 23555 (35), 23563 (59) all resolve to distinct counts; all six PE canonical epics resolve.

For a fully hands-off run under Kiro, `atlassian-rovo` should autoApprove: `getAccessibleAtlassianResources`, `discover`, `executeRead`, `executeWrite`, `searchJiraIssuesUsingJql`, `getJiraIssue`, `searchConfluence`, `getConfluenceContent`, `createConfluenceContent`, `updateConfluenceContent`. Do NOT autoApprove `executeDestructive`. Under Cowork the equivalent is pre-approving the Atlassian connector's write tools (`createConfluencePage`, `updateConfluencePage`) in permission settings — otherwise a scheduled, non-interactive run can stall at the first publish with nothing to answer the prompt.

## Known environment constraints

- **Two possible hosts.** Kiro on Windows/PowerShell (`Get-Date`), or Cowork, whose shell is a Linux sandbox (`date`, no PowerShell). Phase 0 must use whichever is available — see RUNBOOK Phase 0.
- No `pandoc` or LibreOffice. `python` with `python-docx` and `node` are available if a Word doc is ever needed — not the default, since standing decision 1 is Confluence pages only.
- Run JQL queries **sequentially, one at a time**. Batching them has previously returned byte-identical results for different queries, silently corrupting data. Verify each response's echoed `webUrl` matches the query intended.
- Do **not** use `getConfluencePage` to verify formatting after a create — its text extraction is lossy and will look broken even when the page is correct. Trust the create response.
- There is **no SharePoint/OneDrive write capability** in this environment and the Microsoft 365 integration is read-only. Uploading a report to SharePoint is a manual step for the user.
