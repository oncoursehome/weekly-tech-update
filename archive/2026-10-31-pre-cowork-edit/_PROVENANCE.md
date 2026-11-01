# Archived spec files — pre-Cowork-edit (October 31, 2026)

Reference copies of the three project spec files as they stood **before** the October 31, 2026
edits. The live files in the project root and `.kiro/steering/` are the source of truth and are
unchanged by anything in this folder.

## Contents

| Archived file | Corresponds to live file |
|---|---|
| `weekly-tech-update.steering.previous.md` | `.kiro/steering/weekly-tech-update.md` |
| `RUNBOOK.previous.md` | `RUNBOOK.md` |
| `README.previous.md` | `README.md` |

## Why these exist

The Oct 31, 2026 edits made the pipeline runnable under Cowork. They were made **in place with no
prior backup** — the folder is not under version control and had no `.bak`, `.orig` or local-history
files, so the original bytes were not recoverable from disk. These files were reconstructed from the
complete file contents read at the start of that session, before any edit was made.

## Accuracy caveat — important

Faithful in **content**: every line of all three files had been read verbatim before any edit.
**Not guaranteed byte-identical**:

- Trailing whitespace may differ.
- Line endings are LF here; the originals may have been CRLF (Windows).
- A trailing final newline may have been added or dropped.

Treat as a content-accurate reference, not a forensic copy. For the true original bytes, try
**OneDrive version history** (right-click the file → Version history, if `Documents` is synced) or
**Windows Previous Versions** (right-click → Properties → Previous Versions).

## Steering frontmatter was deliberately changed

`weekly-tech-update.steering.previous.md` had `inclusion: always`. That is changed here to
`inclusion: manual` and an ARCHIVED banner added, so Kiro can never auto-load this copy alongside
the live steering file. This matters: the archived MCP section states the named Atlassian tools are
"no longer exposed" and to use `discover`/`executeRead`/`executeWrite`, which is the **opposite** of
what Cowork exposes. Loading both would give the pipeline contradictory instructions. This is the
only intentional deviation from the pre-edit content.

## What changed on Oct 31, 2026

1. **MCP section rewritten.** Documents both Atlassian tool families (named tools for Cowork,
   execute-family for Kiro) with a mapping table. Hard-stop (a) now fires only when *neither*
   family can cover a required step, instead of on a missing tool name.
2. **Host-aware date detection.** Phase 0 previously called `Get-Date` only; Cowork's shell is
   Linux (`date`).
3. **Off-Friday guard added** — standing decision 4a and hard-stop (d). The duplicate guard matched
   on exact date only, so a non-Friday run would have created a second dated set for the same week.
4. **Operational cautions promoted** into the steering file: run JQL sequentially, don't read pages
   back to verify formatting.
5. **README** documents the scheduled task.

Also replaced the stale `weekly-tech-updates` scheduled task, which pointed at a runbook path that
no longer exists and was still on the superseded 5-platform + Word-doc spec.

## Note

A duplicate of these reconstructions also exists at
`.backup/pre-cowork-edit-2026-10-31/` (hidden folder, original steering frontmatter intact). It is
redundant with this folder and can be deleted.
