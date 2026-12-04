# Open questions

Unresolved questions from the references and the research notes. Accepted decisions are not listed. When a question is settled, remove it here and record the outcome in [decisions](decisions.md) or in the research note it came from.

Ideas that later became decisions (replacing actions, typed commands, availability, aliases, return values) are not repeated. One idea is still open as a direction: commands are the main shared API for MCP, extensions, and other projects. See [ideas](ideas.md). The questions below are the unresolved parts of that direction.

## Events

From [Events and notifications](../research/events-and-notifications.md).

- Is the scheme `event://` or `notification://`? The thread preferred `event://`. The hook sketch used `notification://`.
- Do extensions see events as they are, or only through wrappers?
- For MCP, are state changes notifications or SEP-3415 events? SEP-3415 was mentioned from an AI conversation and was not checked against the spec.
- Is "one handler for a command, many for an event" the rule, or only a working distinction?

The same thread left getters as commands. A later thread questions that for read-only state. Those questions are under Resources.

## Resources and getters

From [Resources and getters](../research/resources-and-getters.md).

- Which reads are resources, and which stay tools? A plain snapshot (selection, note input, score info) is the resource case. Analytics with arguments, such as `get_rms(track, from, to)`, may still be a tool. A resource is probably allowed to be computed.
- Is a resource a concept in the system, with a `resourceDispatcher`, or only a mark applied when a command is exposed through MCP?
- Once the engine boundary is drawn, how much of today's `Notification` and `Channel` surface becomes events, and how much of today's service API becomes commands?

## Engine boundary

From [Engine boundary](../research/engine-boundary.md).

- What is this surface called: gateway, port, facade, API, or a command/query/event bus? Gateway matches "the outside of the engine", including a possible process boundary, and it is the easiest name to misread. Port and facade are the familiar alternatives. API collides with the plugin and extension APIs.
- Does each module own this surface, or is it a separate module? One controller for the whole engine was rejected. A gateway module per side (engine, UI, MCP, extensions, XTZ), connected to the others, is still open.
- How far does "inside the engine, call the service" reach when two engine modules talk, and when is that call actually a cross-layer call?

## Preconditions

From [Command preconditions](../research/command-preconditions.md). This is not the `Availability` flag. That flag says who may see a command. These questions are about whether a visible command is allowed for the current selection.

- Do common preconditions go on the command declaration, with text, so one place can build the MCP error and derive `enabled`? Or does the declaration stay as it is, and every handler must return a specific reason instead of bare `NotAllowed`?
- If preconditions are declared, how coarse are they? "Element selected" and "text selected" are in scope. The full rules now in `SomeModuleCommandState` may stay out.
- Does a declared precondition replace the state controller for `enabled`, or only supply the error text when a handler rejects the call?
- Besides the prose, what does the error carry: a stable code, a precondition id, or both?
