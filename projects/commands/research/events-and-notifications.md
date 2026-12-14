# Events and notifications

Status: open. This note records a discussion. It is not an accepted decision.

Date: 2 December 2026

Participants: Igor Korsukov, Dmitry Makarenko, Elnur Ismailzada

## Question

The command infrastructure has no notifications, such as playback status changed (`play_status_changed`). Adding them raises two doubts:

- A command URI such as `command://playback/status-changed` feels wrong for this.
- Notifications may turn the command system into something else.

The same gap includes where to put **get state** and **state changed**.

## Why this came up

Commands are meant to become the main API for external parties: extensions, the embedded engine (XTZ), MCP (AI), and others. Public methods should stop being that API. Extensions may still expose methods, but those methods would be wrappers over commands.

The system has to be put in order for MCP anyway. Duplicating the same capability as both a public method and a command is not worth it unless there is a strong reason.

This matches the working idea that commands are the shared API for MCP, extensions, and other projects. See [ideas](../refs/ideas.md).

## Proposals

### Call them events

Use a separate scheme, `event://playback/status-changed`, instead of a command URI.

`notification://` also came up, in a hook sketch. By the end of the thread the preferred scheme name was `event`.

### Getters stay commands

Getters stay commands. That is the ordinary tool shape: a call with an input, a `Ret`, and optional output data. The example from the thread is the existing typed command:

```cpp
struct RequestNoteInputStateCommand {
    cprop_decl id = Command("command://notation/request-noteinput-state");
    cprop_decl title = MnemonicString("action", "Get note input state");
    cprop_decl description = TranslatableString("action", "Get note input state");
    cprop_decl availabilities = muse::rcommand::Availability::API;
    cprop_decl annotations = muse::rcommand::Annotation::ReadOnly;

    struct Output {
        bool enabled = false;
        NoteInputMethod method = NoteInputMethod::BY_NOTE_NAME;
    };

    using O = RequestNoteInputStateCommand::Output;
    cprop_decl output = std::tuple {
        Field{ "enabled", &O::enabled, "Flag indicating whether the note input mode is enabled" },
        Field{ "method", &O::method, "The method used to input the note" },
    };
};
```

Prefer the verb **request** over **get**. `get` usually means a synchronous call. Commands are asynchronous.

Typed commands are already an accepted decision. See [decisions](../refs/decisions.md).

A later discussion questions this for read-only state and suggests MCP resources instead of `request_*_state` tools. See [Resources and getters](resources-and-getters.md).

### MCP needs both

- Elnur found only **notifications** in MCP terminology.
- Igor, after asking an AI: MCP notifications describe system state, such as the instrument count changing. Something like `play_status_changed` fits an **event** better. The AI pointed at the Events extension, SEP-3415. That citation was not checked against the MCP spec in this discussion.
- Dmitry: MCP needs both notifications and getters. Getters were then left as commands.

### Same machinery, different semantics

Dmitry sketched a hook system, like channels, usable from anywhere in C++ and from extensions:

```cpp
notificationManager()->connect("notification://playback/status", [](auto& args) {
    LOG() << "playback status changed";
});
```

Igor: that is the same technical shape as today's command handlers. The subscription API would be `onEvent(id, callback)` or `onEvents(events)`.

Technically, a command and an event are the same. Semantically they are not, so the surface should differ:

| | Command | Event |
| --- | --- | --- |
| Scheme | `command://` | `event://` |
| Subscribe | `onRequest` | `onEvent` |
| Handlers | One, by design | Many |

Elnur: seeing a command means "this will do something", not "subscribe to a change", even when the name says request. Igor agreed that this is a semantic difference, and that the implementation can still be shared.

A subscriber can live in an extension. Extensions can receive commands and events as they are, or through wrappers:

```cpp
onPlaybackStatusChanged(callback)
{
    onEvent(PlaybackStatusChanged::id, callback);
}
```

### Separate dispatchers

Igor is uneasy about folding events into the command infrastructure. It starts to look like a different system.

The alternative discussed: do not add events to `commandDispatcher`. Keep two services side by side. The module can stay `rcommand`; the module name matters less than the split.

Dmitry: keep them next to each other, in different dispatchers.

Names that closed the thread:

- `commandDispatcher` for commands
- `eventDispatcher` for events

`eventsDispatcher` was suggested and dropped. Dmitry asked for the singular form, `eventDispatcher`.

## Where the thread left it

Not adopted as a decision. The last point everyone was on is:

- Getters stay commands (`request`, not `get`). A later decision, about MCP, confirms the scheme: state is returned by a command call under `command://`, because an action can return state in its response. There is no separate URI scheme for a state request. See [decisions](../refs/decisions.md).
- State changes are events, not commands.
- Events are not registered on `commandDispatcher`.
- The two dispatchers sit side by side: `commandDispatcher` and `eventDispatcher`.
- The module may remain `rcommand`. A later discussion questions that name, because the same boundary also carries notifications and state. See [Engine boundary](engine-boundary.md).
- The implementation can be shared. The scheme, the method names, and the handler cardinality stay different so a command still means "do something".

## Still open

- `event://` was preferred by the end, but the hook sketch used `notification://`. The scheme is not fixed.
- Whether extensions see raw events or only wrappers.
- How state changes map onto MCP was settled for this stage: MCP is not sent a notification or an event that state has changed. A failed call returns a detailed description of why, and some commands may return the new state in the response to an action. See [decisions](../refs/decisions.md). SEP-3415 was mentioned from an AI conversation and was not verified here. The scheme questions above stay open for events inside the system.
- Whether "one handler for a command, many for an event" is the rule, or only the working distinction.
