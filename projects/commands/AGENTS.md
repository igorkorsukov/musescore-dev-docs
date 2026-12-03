# Commands

Project language is English. Write code, comments, commits, and documentation in English.

This project develops a command system as the next stage of actions. The focus is the command system itself: grow it so it can serve an MCP server and other tasks that need a clear, callable command.

## Where this comes from

It started with an MCP server, a protocol that lets AI models call tools. Actions are the right base for that server. The command system extends them with what MCP and later tasks require.

### What commands need to add

- **Return data.** A command can return a value, such as the number of instruments.
- **An input schema.** Each parameter has a name, a type, and bounds such as min and max.
- **A result.** Every request gets a response, including a success result. Actions omit a result on purpose; commands add one because the protocol requires it.

## Focus

Keep developing the command system. MCP is the first consumer, and further tasks will use the same commands. Shape each change so a caller can declare inputs, receive data, and get a result, and so availability and global commands stay understandable.

## Team

- **Igor Korsukov** — visionary and project lead
- **Paul Martin** — visionary
- **Dmitry Makarenko** — tech lead of Audacity
- **Gabriel Sartori** — Audacity developer
- **Elnur Ismailzada** — the person to share ideas with

## Repositories

Paths are relative to this project's root.

- **MF** (Muse Framework) — `../../../muse_framework`
- **MSS** (MuseScore Studio) — `../../../MuseScore`
- **AU** (Audacity) — `../../../audacity`

## ADR

Accepted architectural decisions are recorded as ADRs.

- ADRs for this project live in `../../../muse_framework/docs/adr`

## Project structure

- `reports` — HTML reports. Each investigation gets its own report.
- `refs` — reference data in formats that are easy for an AI to use, such as `.md`, `.csv`, and other suitable formats. The index is [refs/README.md](refs/README.md). Start any work with the references there. When a reference is added, renamed, or removed, update the index.
- `research` — кesearch on various topics; `.md` files are used.
- `snapshots` — state snapshots.
- `tmp` — temporary and intermediate data. This folder can be deleted at any time, so keep nothing in it that must be preserved.
