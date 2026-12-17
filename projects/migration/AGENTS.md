# Migration

This project is about migrating settings and configuration files when upgrading to a new version.

## Project structure

- `reports` — HTML reports. Each investigation gets its own report.
- `refs` — reference data in formats that are easy for an AI to use, such as `.md`, `.csv`, and other suitable formats. The index is [refs/README.md](refs/README.md). Start any work with the references there. When a reference is added, renamed, or removed, update the index.
- `research` — research on various topics; `.md` files are used.
- `snapshots` — state snapshots.
- `tmp` — temporary and intermediate data. This folder can be deleted at any time, so keep nothing in it that must be preserved.
