# State over MCP

Status: partly decided. For MCP, state is returned by an ordinary command call, under `command://`. At this stage MCP is not sent a notification or an event that state has changed. See [decisions](../refs/decisions.md). The rest of this note is the discussion. It is not a decision.

Date: 14 December 2026

Participants: Igor Korsukov, Pavel Nurminskiy. 

Related: [Resources and getters](resources-and-getters.md), [Events and notifications](events-and-notifications.md), [Command preconditions](command-preconditions.md).

The 2 December notes left a snapshot as a resource candidate and a state change as an event. This thread adds a constraint those notes did not have: the same choice has to work in our own host and in a third-party MCP client.

## Question

For a model to handle a request through MCP it needs three kinds of state:

- Application state, such as whether a project is open.
- Workflow state, such as whether note input is on.
- Notation context: staves, instruments, clefs, measures, and the chords in those measures.

How does that state reach the model?

## Options

Igor listed two, then a split inside the first.

**Tools that return data.** A tool such as `request-noteinput-state`. One tool per fact adds a large set on top of the tools that already do work.

**Resources.** As Igor reads them, the host decides what to read and what to put in the model's context. The host can also read nothing.

Inside the tool option:

- One tool per property, in the shape of a get.
- Fewer tools, each returning an aggregated structure. A project session was the example.

## Pavel's answer

Use tools as the primary mechanism. That keeps the server independent of how a third-party MCP client implements resources. Keep resources as an additional optimization.

Do not make a tool per property. Group the data by scenario. Three things have to stay small together: the number of tools, the number of calls, and the amount of context passed to the model.

Start from a few typical flows. Write down what the user or the model does, in what order, and why. The flows show which tools are needed, what context each action needs, and how to group that context.

The application state can change between calls while the model is still working on the request.

## Does the model hear that the state changed?

Igor took that last point as the next question. A tool returns a state. A later command, or the user, can change it before the model calls again. How is the model told, and does it need to be told?

The example from the thread:

1. The model requests the note-input state. Note input is off.
2. The model turns note input on and enters notes.
3. The user turns note input off.

The model's picture is then wrong. Should it be notified?

Pavel: MCP resource subscriptions can carry a change. A subscription notifies the client, not the model. Whether the new state reaches the model depends on that client. Timestamps and a TTL are the usual companions of such a subscription. The page he cited is the TypeScript SDK guide to notifications: <https://ts.sdk.modelcontextprotocol.io/v2/servers/notifications>. That page was not re-checked for this note.

Igor asked whether MCP events are what reaches the model. Pavel: events also go to the client. That is the right destination. The server should not depend on who is using the MCP.

Igor's conclusion: each tool call has to tell the model what went wrong, in words it can act on. A bare "error" or "not allowed" does not. The shape he gave was that the call could not be completed because note input is disabled. He expects that wording, across commands, to be a large piece of work, and he ranks it as high priority.

Pavel: meaningful errors are needed anyway, whatever is decided about pushing state updates.

## Decision

This decision is about MCP.

State is returned by a tool call. A tool call is an ordinary command call.

A request for state uses `command://`. No new URI scheme is added for it. Many commands can return state in the response to an action, so a read is not a different kind of URI from that action. The state comes back on the command that was called.

At this stage, MCP is not sent any notification or event that state has changed. A call that cannot be completed returns a detailed description of why, such as that the project is not open or that no element is selected. Some commands may return the new state in the response to an action.

## Where the thread left it

The return path, the absence of state-change notifications, and the detailed refusal are the decisions. The other points are not.

- A third-party client that attaches no resources can still read state, because the read is a command. Resources were left as an optimization for a host that will use them. That optimization is not part of the decision.
- Group by scenario, from a few typical flows. A project session was the example of an aggregate. One tool per property was set aside.
- Keep the tool count, the call count, and the context small together.
- A push — a resource subscription, a notification, or an event — would update the client, and the model would hear it only when that client forwarded it. At this stage MCP is not sent that push. See [decisions](../refs/decisions.md).
- A refused call says why, in words the model can use. That detailed description is now required. The examples in the decision are a project that is not open and an element that is not selected. Where the text is kept is still [Command preconditions](command-preconditions.md).

## How this sits with the earlier notes

[Resources and getters](resources-and-getters.md) left a plain snapshot (selection, note input, score info) as a resource, so `request_*_state` would stop filling `tools/list`. For MCP, the decision keeps those reads as commands under `command://`. A resource, if one is added later, is not a second scheme for the same request.

[Events and notifications](events-and-notifications.md) left state changes as events inside the system. For MCP, at this stage, those events are not sent. The scheme inside the system stays open.

[Command preconditions](command-preconditions.md) already wants a specific reason instead of bare `NotAllowed`. The decision now requires that description on a failed MCP call. Where the text is declared, and what the error carries besides the description, stay open there.

## Still open

- Which flows to write down first, and which aggregated reads they imply. The fields of something like a project session were not listed.
- Which of those reads are also published as resources, for a host that will attach them.
- Where the refusal text is kept, and what the error carries besides the description. The description itself is required. See [Command preconditions](command-preconditions.md).
