# Resources and getters

Status: open. This note records a discussion. It is not an accepted decision.

Date: 2 December 2026

Participants: Igor Korsukov, Dmitry Makarenko, Elnur Ismailzada

Follow-up to [Events and notifications](events-and-notifications.md), on the getter side. That thread left getters as commands. This one asks whether read-only state should be a resource instead.

## Question

Read-only state is currently shaped as a command, for example `request_noteinput_state`. An AI pass over the MCP model says that is the wrong primitive for a snapshot of state.

## What the model suggested

Do not keep adding `request_noteinput_state`, `request_selection`, and similar tools. That state is read-only context, and MCP already has resources for it.

`request_*_state` works as a tool, but it has three costs:

- It clutters `tools/list`.
- It mixes data and commands.
- The model calls several tools instead of reading the context once.

Suggested split:

| Primitive | When | Examples |
| --- | --- | --- |
| Resource | A snapshot of state | selection, note input, score info |
| Tool | An action | insert note, set mode, transpose |
| Event, optional | A push when something changes | selection changed, playback started |

## Computed state

Dmitry asked how analytics fits. The first example was `get_rms(track, from, to)`. Can a resource be computed? Probably yes.

Igor had treated MCP resources as something else and only just looked at what they are. Some reads may be resources, and some may still be tools. That split is not made yet.

## What this means for the system

Two ways to do it:

- Introduce a resource, and a `resourceDispatcher`, as its own concept next to commands and events.
- Keep one command model, and only at the MCP boundary mark which command is a tool and which is a resource.

Igor dislikes MCP vocabulary leaking deep into the system. He also thinks the separation itself is useful: data, actions, and pushes are different things. Both reactions stand. Neither option was chosen.

## Where the calls move

Elnur asked whether the direction is to leave service signals such as:

```cpp
muse::async::Notification blablaChanged() const override;
muse::async::Channel<blabla> blablaChanged() const override;
```

and send resources and events instead. Igor: yes, that is the direction.

Elnur then asked whether explicit service method calls between modules also become command calls. The same hope was once held for the dispatcher. Igor: yes, for the API, and only at the boundary between the engine and the outside:

- UI and the engine
- XTZ and the engine
- MCP and the engine
- Extensions and the engine

Inside the engine, calls stay methods, for the most part.

## Where the thread left it

Not adopted as a decision.

- Read-only snapshots are candidates for resources, not for a growing list of `request_*_state` tools.
- Actions stay tools.
- Pushes stay events. See [Events and notifications](events-and-notifications.md).
- A resource may be computed, as in `get_rms(track, from, to)`. Which reads stay tools is open.
- The API at the engine boundary replaces public methods and change signals. Inside the engine, methods remain. A later discussion puts a controller on that boundary and says engine code should call the service directly, not the dispatchers. See [Engine boundary](engine-boundary.md).
- Still open: a `resourceDispatcher` in the system, or a tool-versus-resource mark applied only when exposing MCP.

## Still open

- Which reads are resources and which stay tools. The return path for MCP is no longer open: state comes back on a command under `command://`, including as the response to an action. See [decisions](../refs/decisions.md). What remains is whether any of those commands are also exposed as resources. Analytics with arguments, such as RMS over a range, is the example that does not look like a plain snapshot.
- Whether "resource" is a system concept or only an MCP presentation of a command.
- How much of today's `Notification` and `Channel` surface moves to events, and how much of today's service API moves to commands, once the boundary is drawn.
- Selection-driven availability is a different problem from the tool list. A later note says not to push `tools/list_changed` on every selection change. See [Command preconditions](command-preconditions.md).
- A later thread keeps resources as an optimization and makes a tool the read that works when a third-party host attaches nothing. See [State over MCP](state-over-mcp.md).
