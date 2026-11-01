# Backup provenance — READ THIS BEFORE RESTORING

**Date:** October 31, 2026
**Created by:** Claude (Cowork session), *after* the edits, not before.

## What happened

On Oct 31, 2026 the three project spec files were edited in place to make the pipeline runnable
under Cowork (dual Atlassian tool-family mapping, host-aware date detection, an off-Friday
duplicate guard, and a rewritten scheduled task). **No backup was taken before those edits.** The
folder is not under version control and had no `.bak`/`.orig`/local-history files, so the original
bytes were not recoverable from disk.

## What these files are

Reconstructions of the pre-edit content, written out from the full file contents read at the start
of that session. They are faithful in **content** — every line of all three files had been read
verbatim before any edit — but they are **not guaranteed byte-identical** to the originals:

- Trailing whitespace may differ.
- Line endings were written as LF; the originals may have been CRLF (Windows).
- A trailing final newline may have been added or dropped.

Treat these as a content-accurate reference, not a forensic copy.

## Authoritative recovery, if you need the true originals

1. **OneDrive version history** — if `C:\Users\PARUCHPH\Documents` is OneDrive-synced, right-click
   each file → *Version history*. This is the most reliable route.
2. **Windows Previous Versions** — right-click the file or the `weekly-tech-update` folder →
   *Properties* → *Previous Versions* (requires File History or a restore point covering Oct 31).

Both will have the genuine pre-edit bytes if either was active.

## Files here

| File | Restore to |
|---|---|
| `weekly-tech-update.md` | `.kiro/steering/weekly-tech-update.md` |
| `RUNBOOK.md` | `RUNBOOK.md` (project root) |
| `README.md` | `README.md` (project root) |

## Going forward

Copy the three spec files into `.backup/pre-edit-<YYYY-MM-DD>/` **before** editing them, or put this
folder under git (`git init` + an initial commit) so future changes are diffable and revertible.
Git is the better fix — it makes this whole class of problem go away.
