# Shortcuts v2

This is a project about a new implementation of shortcuts.
Project language is English. Write code, comments, commits, and documentation in English.

## Context

In the current version, we have replaced the `actions system` with a `commands system` (for a number of reasons). Previously, a "shortcut context" was specified for actions, but commands contain no information about shortcuts. The old shortcut system also had a number of issues, including a complex and convoluted mechanism for resolving conflicts. For these reasons, it was decided to overhaul the shortcut system, introduce the concept of `scope`, and modify the logic used to resolve conflicts.  
See details in the ADR: `../../../MuseScore/muse/docs/adr/00108-Shortcuts-Replacing-context-with-scope.md`

## Team

- **Igor Korsukov** — visionary and project lead
- **Elnur Ismailzada** — implementation developer

## Repositories

Paths are relative to this project's root.

- **MSS** (MuseScore Studio) — `../../../MuseScore` (current, with commands and a new implementation of shortcuts)
- **MF** (Muse Framework) — `../../../MuseScore/muse` (current implementation of shortcuts)
- **MSS 4.7** (MuseScore Studio 4.7) — `../../../4.7/MuseScore` (latest release, actions, and prev implementation of shortcuts)

## ADR

Accepted architectural decisions are recorded as ADRs.

- ADRs for this project live in `../../../MuseScore/muse/docs/adr/`

## Project structure

- `source` — the source data, never change it.
- `refs` — reference data in formats that are easy for an AI to use, such as `.md`, `.csv`, and other suitable formats. The index is [refs/README.md](refs/README.md). Start any work with the references there. When a reference is added, renamed, or removed, update the index.
- `reports` — HTML reports. Each investigation gets its own report.
- `research` — кesearch on various topics; `.md` files are used.
- `snapshots` — state snapshots.
- `tmp` — temporary and intermediate data. This folder can be deleted at any time, so keep nothing in it that must be preserved.
