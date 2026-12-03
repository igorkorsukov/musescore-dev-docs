# Projects

A project is a long-running body of work with its own context and knowledge base. These projects are meant to be run with AI.

## How AI uses a project

- A short core context goes with every prompt (AGENTS.md).
- Individual documents contain various types of data in a format suitable for AI. (.md, .csv)
- Reports and snapshots are formatted for human to read, for example as HTML.
- For each request, the agent reads from the knowledge base only the material it needs to understand the task.
- A new session has the core context and the knowledge base, so it can check the original objectives and continue the work.

## Lifetime

A project is either open-ended or time-bounded.

- An open-ended project has no finish date. It stays active while the topic needs ongoing context. `CI project` is an example.
- A time-bounded project lives while work on it is in progress.

When a project is finished, its project moves to `archive/`.

Some artifacts outlive the project. Architecture decision records (ADRs) are one example: they remain in the shared documentation after the project is archived.

## Purpose

Projects help developers document knowledge they have accumulated, reach a shared understanding, agree on decisions, track the work that remains, and automate routine data gathering.

AI does most of the routine. A developer states what needs to be done, or shares a Slack conversation. The agent organizes the material, reads the code in the repository, and keeps the project files up to date. An ADR is produced the same way, from the material already in the project, when someone asks for an ADR about a decision.

## What a project holds

Typical contents:

- `AGENTS.md` — long-term context for an AI. People supply the lasting context and ask the agent to add or remove details.
- `refs/` — stable reference data.
- `reports/` — HTML reports the agent writes for topics as the work proceeds.
- Skills for recurring tasks, such as assessing progress or checking deviations from the plan.
- A log of changes and snapshots of the current data.
- Decisions, research, open questions...

Together these files are the project database.


