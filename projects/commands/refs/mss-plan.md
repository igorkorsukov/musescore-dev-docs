# Plan for MuseScore Studio

How MSS reaches the accepted decisions and the still-open direction: commands as the shared API for MCP, extensions, and other clients.

This is a plan, not a decision. Steps in section 2 wait until the open question is written down as a decision. Tree the status was read from: MSS `c768ccf29e`, framework `b2bbc9f27f`. Counts are in the [2 December 2026 command census](../snapshots/2026-12-02-mss-commands-by-availability.md). The compliance reading is the [2 December 2026 snapshot](../snapshots/2026-12-02-mss-decisions-compliance.html).

## Already done

The command system exists and notation is the module that uses it as designed.

- **Registry, state, and dispatch.** `rcommand` has a global registry, a separate state service (`enabled`, `checked`), and a dispatcher. `dispatch` returns `async::Promise<Response>`. `Response` carries a `Ret` and optional data. Each MSS module that registers commands also has a state controller.
- **Identity.** Commands are `command://` URIs. Info and state are keyed by the command, not by a query. [ADR-00104](../../../muse_framework/docs/adr/00104-Commands-Command-first.md).
- **Typed commands.** The mechanism is in place: one struct for the URI, title, description, input, output, availability, and redirect; `makeCommandInfo` fills the registry; send and receive use the same struct; serialization is automatic. [ADR-00109](../../../muse_framework/docs/adr/00109-Commands-Typed-commands.md). Notation has 401 typed commands. One of them, `RequestNoteInputStateCommand`, returns data.
- **Aliases.** The dispatcher follows `redirect` once. Notation declares 280 aliases, and the app menu uses them for paste and the other fixed cases. [ADR-00111](../../../muse_framework/docs/adr/00111-Commands-Aliases.md).
- **Mnemonics.** `&` and `…` live in the title. Menus, toolbars, and shortcut lists read them through `MnemonicString`. [ADR-00106](../../../muse_framework/docs/adr/00106-Commands-Mnemonics-in-command-titles.md).
- **Availability flag.** The flag exists, and the MCP controller hides a command that does not include `MCP`. 475 of 603 static commands set it. All 286 `UI` commands and all 45 `API` commands are typed notation commands. [ADR-00107](../../../muse_framework/docs/adr/00107-Commands-Availability.md).
- **Extensions as commands.** An extension action becomes `command://extension/…/action`, one command per action, with its own title. That is the command-first shape.
- **Application call path.** Notation, project, palette, instruments, appshell, and playback dispatch commands. Their old “actions controller” names are leftovers; they are command handlers.

## 1. Finish the accepted decisions

No new concept. This is the rest of [ADR-00101](../../../muse_framework/docs/adr/00101-Commands-Replacing-actions-with-commands.md), [ADR-00104](../../../muse_framework/docs/adr/00104-Commands-Command-first.md), [ADR-00107](../../../muse_framework/docs/adr/00107-Commands-Availability.md), and [ADR-00109](../../../muse_framework/docs/adr/00109-Commands-Typed-commands.md).

### 1.1 One implementation

**In progress.** The app still loads `ActionsModule` beside `RCommandModule`. Six framework modules still bridge an action code to a command: dock window, MuseSampler, test flow, update, VST, and workspace. Navigation, update, and workspace still implement `IUiActionsModule`. Shortcuts still resolve an `ActionCode`; `shortcuts_v2` already reads command titles.

- Move those bridges and UI-action modules onto commands.
- Point shortcuts at commands.
- Stop loading `ActionsModule` when nothing in the MSS app dispatches an action.

### 1.2 Type the remaining commands

**In progress.** 202 of 603 static commands are still a `Command` constant plus a hand-written `CommandInfo`. The URI and the parameters live in different places.

Order:

1. The 73 untyped commands still in `notationcommands.h`, so notation is one style.
2. Playback (26), project (17), palette (11), appshell (26), instruments (2).
3. The framework modules MSS ships (47): navigation, diagnostics, dock window, VST, workspace, and the smaller ones.

Each struct declares id, title, description, input, output when the command returns data, availability, and redirect when it is an alias. Register it with `makeCommandInfo`. Drop the parallel constant and the hand-written `CommandInfo`.

### 1.3 Set availability explicitly, then change the default

**In progress.** The default is `All`, so a missing flag publishes the command to MCP. 128 commands omit the flag: the 73 untyped notation commands, playback (26), project (17), palette (11), and `FlipCommand`. Extension actions generated at runtime omit it too. 240 commands are `All`, and 285 commands are visible to MCP.

- Set the flag on those 128, and on generated extension commands, before changing the default.
- Review the 112 commands that say `All` on purpose. A menu command is `UI`. A tool for extensions or MCP is `API`. `All` is the exception.
- Then change the `CommandInfo` default from `All` to `Disabled`, as [ADR-00107](../../../muse_framework/docs/adr/00107-Commands-Availability.md) requires.

### 1.4 Command-first leftovers

**In progress.** Notation aliases and extension commands match the decision. Workspace does not: every workspace copies `command://workspace/select` and then sets its own title and checked state. Recent files, mixer sections, and the automation-type menu do the same kind of thing.

- For an item that needs its own title, state, or shortcut, add a command (an alias or a dynamic command), not a query.
- Leave a query in place only when it passes data and the menu item does not invent a second identity.

### 1.5 Return data, and say why a call failed

**Barely started.** One command declares an output. Handlers often return bare `NotAllowed`, which an MCP client cannot explain.

- Add an output to the commands that are real reads (the note-input state command is the pattern).
- Do not send `tools/list_changed` when the selection changes. Leave the tool in the list.
- A failed MCP call returns a detailed description of why (“project is not open”, “no element selected”) instead of `NotAllowed`. That description is required. See [decisions](decisions.md). Section 2.1 still chooses where the text is kept.

### 1.6 Titles

**Done for the mechanism.** While typing a command, write the title as a `MnemonicString` and keep `&` and `…` in that string when the menu needs them.

## 2. Decide, then build

These are [open questions](open-questions.md). The threads already lean a certain way; that lean is not a decision. Talk them through before writing the code. Record each result in [decisions](decisions.md) and, when it is accepted, as an ADR.

### 2.1 Preconditions

Choose one: common preconditions on the declaration, with text, so `enabled` and the MCP error come from one place; or leave the rules in the state controller and only require a precise `Ret` from the handler. If they go on the declaration, keep them coarse (“element selected”, “text selected”), and decide whether they replace the state controller or only supply the error text.

Section 1.5 can ship the precise `Ret` either way.

### 2.2 Events

The thread’s lean, for events inside the system: state changes are events, not commands; scheme `event://`; `eventDispatcher` beside `commandDispatcher`; one handler for a command and many for an event; the service tells the controller, and the controller tells the other clients. Do not fire them from the place the fact happens.

For MCP, at this stage, that push is not sent. A call that cannot be completed returns a detailed description of why. Some commands may return the new state in the response to an action. See [decisions](decisions.md).

Still to settle, for events inside the system: `event://` or `notification://`; raw events or wrappers for extensions.

### 2.3 Returning state

Decided, for MCP. State is returned by a tool call, which is an ordinary command call. The scheme stays `command://`. No new URI scheme is added for a state request, because many commands can return state in the response to an action. See [decisions](decisions.md).

The 2 December thread had leaned toward a resource for a snapshot, so `request_*_state` would leave `tools/list`. That lean is not the decision. Still open: whether a host also attaches some of these commands as MCP resources, and whether the system has a `resourceDispatcher` or only a mark at the MCP boundary. Grouping the reads is still open. See [State over MCP](../research/state-over-mcp.md).

### 2.4 The boundary

The thread’s lean: inside the engine, call the service. Across layers (UI, MCP, extensions, XTZ), go through the controller. One controller per module, split when it grows, as notation already needs. Not one controller for the whole engine. Dispatchers are the seam, not the way two engine modules talk.

Still to settle: the name (gateway, port, facade, API, or a command/query/event bus) before any file is renamed, and where a call between two engine modules stops being an internal call.

## 3. After those decisions

Build only what section 2 records.

- Add `eventDispatcher` and the chosen scheme. Subscribe with `onEvent`. Publish from the module controller, not from arbitrary `Notification` sites that cross a layer.
- For MCP, return state on the command that was called, under `command://`, including when the command’s main work is an action. Declare that output. Do not add a scheme for reads, and do not move `request_*_state` off commands.
- Keep the public methods and the `Notification` / `Channel` signals on the engine side of the boundary. Replace them only at the boundary.
- When one client changes state, the other connected clients hear it through events, except MCP at this stage. MCP is not sent a state-change notification. A failed MCP call returns a detailed description of why, and some commands may return the new state in the response. Building the other UIs is out of scope.

## Done when

- MSS loads one command implementation. Action codes and `Audacity`-style leftovers are not part of this app; the actions module is gone from the MSS process.
- Every static command is a typed declaration with an explicit availability flag. The default is `Disabled`.
- A menu item that fixes a parameter is an alias or its own command.
- A command that returns data declares that output. A command that cannot run returns a reason a client can show.
- For MCP, a command that returns state uses `command://` and declares that output. A failed MCP call returns a detailed description of why. MCP is not sent a state-change notification. Events inside the system, and the boundary name, match written decisions, and engine code does not go through those dispatchers to talk to itself.
