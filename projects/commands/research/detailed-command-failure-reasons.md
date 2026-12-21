# Detailed command failure reasons

Status: open. This note records a discussion. It is not an accepted decision.

Date: 21 December 2026

Related:

- [ADR 00005 Core Architecture: Interact workflow](../../../adr/00005-CoreArch-Interact-workflow.md)
- [ADR 00101 Commands: Replacing actions with commands](../../../adr/00101-Commands-Replacing-actions-with-commands.md)
- [ADR 00113 Commands: State over MCP](../../../adr/00113-Commands-State-over-MCP.md)

## Question

A command that cannot run currently fails with a bare code such as `NotAllowed` or `NotSupported`. MCP needs a description the model can act on: the project is not open, no element is selected, this clef cannot be inserted here.

Where should that description be produced, and how should `CommandDispatcher`, `CommandsState`, and command handlers share the work?

The same scheme should hold in every module. A simple module should not need an extra type that only a large module can fill.

## What ADR 00113 already requires

MCP does not receive state-change notifications at this stage. A call that cannot be completed returns a detailed description of why. A bare failure is not enough. Where that text is stored, on the declaration or only in the handler, was left open.

MCP already forwards `Ret` to the model:

```cpp
errText["text"] = toolResult.ret.toString();
```

`Ret` can already carry a code and a text. Handlers currently return the code alone:

```cpp
return muse::make_ret(Ret::Code::NotAllowed);
```

`Ret::toString()` then becomes `"[9] "` with an empty description.

## Current architecture

The command system was split on purpose.

- `CommandsRegister` holds static command info: title, description, schema, availability, redirect.
- `CommandDispatcher` routes a request to a handler and returns a `Response`. A command can always be sent.
- `CommandsState` reports `enabled` and `checked` for each command. UI controls and shortcut filtering use it. It was designed as a helper for those consumers.

`CommandDispatcher` and `CommandsState` do not depend on each other. Both are context services in `rcommand`.

`CommandState` is two flags:

```cpp
struct CommandState {
    bool enabled = false;
    bool checked = false;
};
```

`commandState(const Command&)` takes a command URI. It does not take parameters.

Each module already has a `*CommandsState`. That class knows the coarse conditions: whether a project is open, whether there is a selection, whether undo is possible, whether playback is allowed.

Handlers are uneven.

- Notation, playback, and notation scene ask `commandsState()->commandState(...).enabled` inside `registerCommand`, then return `NotAllowed` or `NotSupported`.
- Project, appshell, palette, and instruments call the handler directly. `ProjectActionsController::printScore` returns `InternalError` when there is no notation. It does not consult `CommandsState`.

Handlers also keep checks that `CommandsState` does not know:

- `AddClefCommand` is not handled as a special case in `NotationCommandsState`. `insertClef` then calls `canInsertClef(command.type)`.
- `PlayCommand` with `selection=true` is checked in `PlaybackCommandsController::play` against `PlaySelectionCommand` state.
- `changeStretch` requires a range selection.
- `changeLeadingSpace` can fail during the operation itself.

`NotationCommandsState` currently collapses distinct reasons into one flag. No project and the wrong view mode both become `CommandState(false, false)`.

## Original idea

Develop `CommandsState` so it returns a detailed error, using `Ret` in place of `bool enabled`. Give `CommandDispatcher` a dependency on `CommandsState`. The dispatcher checks state first. If the command cannot run, the handler is not called.

The doubt was the original split: a command can always be sent, and `CommandsState` was a UI helper.

## Variants considered

### Variant 1. State becomes the command-availability controller

- Add `Ret` to command state.
- Let state receive the full command, including parameters.
- Check state in the dispatcher.
- Treat `CommandsState` as the controller of command availability, not as UI state.

Conditions then live in one place. The cost is that state must understand parameters, and the dispatcher starts depending on state.

### Variant 2. Handlers ask state, then check details

- Add `Ret` to command state.
- Handlers call state first, as notation `registerCommand` already does.
- State checks coarse conditions.
- The handler then checks parameters and details.

The dispatcher stays independent. Conditions then live in two places: coarse in state, detailed in handlers. Every module must remember to call state. Project and appshell do not do that today.

### Variant 3. A separate condition resolver

- Add a new entity that checks conditions and builds the detailed error.
- Use it from `CommandsState` for UI and from handlers for execution.

Conditions live in one place. Every module gains another type. In `PaletteCommandsState` and `InstrumentsCommandsState` the current work is mostly "is a project open", so the resolver would be a thin copy of state.

## Findings that changed the recommendation

A first reading preferred keeping the dispatcher independent and putting the detailed error on the handler response. That still holds for execution failures. It does not give one scheme across modules, because handlers already disagree about whether they consult state.

Once the goal is a uniform scheme, and `CommandsState` is allowed to return `Ret`, variant 1 becomes the stronger fit: every module already has state, and the dispatcher can apply the same check for UI, shortcuts, MCP, and extensions.

A full variant 1, with parameters in state, keeps every precondition in one place. It also changes `commandState()` from a UI query into a request validator. UI state is cached and keyed by command URI. Dispatch needs a live answer for a concrete request.

The later proposal returns to variant 1 without parameters in state:

- State checks the command coarsely and returns `Ret`.
- The dispatcher rejects a coarse failure before the handler.
- The handler checks parameters and details, and also returns a detailed `Ret`.

That keeps `commandState(command)` as a query about the command itself. It also means conditions live in two layers, with an explicit boundary.

## The hybrid under discussion

`CommandsState` answers: can this command start now, and if not, why.

The handler answers: what happened during this request.

Coarse conditions are those that can be decided from the command URI and the application state: no project, no selection, busy, wrong view mode.

Details are those that depend on parameters or on the operation: `PlayCommand.selection`, `AddClefCommand.type`, `SaveCommand.kind`, a cancelled dialog, a failed write, `changeLeadingSpace` returning false.

If a coarse-looking condition depends on a parameter, it stays in the handler. Otherwise parameters have to enter state after all.

UI can keep `enabled` and `checked`. `enabled` is derived from `ret.success()`.

A simple module stays short:

```cpp
if (!isProjectOpened()) {
    return CommandState(make_ret(Ret::Code::NotAllowed, "no project is open"));
}
return CommandState(make_ok());
```

The dispatcher check makes the coarse reason the same for every trigger. Notation and playback can then drop the duplicated `if (!commandState.enabled)` in `registerCommand`.

This hybrid is enough for MCP only if both layers return a description. State can say that the project is not open. The handler still has to say that no element is selected, or that this clef cannot be inserted here.

## Redirects and aliases

The dispatcher currently redirects first, then dispatches the target command:

```cpp
if (maybeRedirect) {
    auto redirect = commandsRegister()->commandInfo(request.command).redirect;
    if (redirect) {
        Request redirectRequest = request;
        redirectRequest.command = redirect->first;
        redirectRequest.params = redirect->second;
        return dispatch(redirectRequest, false);
    }
}
```

An alias and its target already have different state.

| Command | Current coarse condition |
| --- | --- |
| `SaveSelectionCommand` | project open and a selection |
| `SaveCommand` | project open and the project needs save |
| `PlaySelectionCommand` | playback allowed and no element is being edited |
| `PlayCommand` | playback allowed |

If the dispatcher checks state after redirect, `SaveSelectionCommand` is judged by `SaveCommand` state, and the selection condition of the alias is lost.

The coarse check therefore belongs on the command that was requested, before redirect. After redirect, the target state should not be checked again. Alias-specific conditions then arrive as parameters, and the handler checks them.

MCP usually does not see the aliases. `SaveSelectionCommand`, `PlaySelectionCommand`, and `AddClefViolinCommand` are `Availability::UI`. The model calls `SaveCommand`, `PlayCommand`, or `AddClefCommand` with parameters. Coarse state of that target command lets the call through. The handler must then return the detailed reason, such as that there is no selection.

## Suggested dispatch order for the hybrid

1. Read the request as sent.
2. Ask state for the `Ret` of that command URI.
3. If the `Ret` failed, return it and do not call the handler.
4. Apply redirect.
5. Call the handler. The handler checks parameters and details and returns its own `Ret`.

## What this does not decide

- Whether `CommandState` stores `Ret` directly, or keeps `enabled` and adds a separate reason.
- Whether the failure text is a stable English string, a translated string, or both a machine code in `Ret.data` and a human `text`. MCP currently sends `ret.toString()`.
- Whether handlers remain defensive and repeat a coarse check, or trust the dispatcher.
- Whether UI cache may be used for the dispatcher check, or dispatch must recompute state live.
- Whether execution failures such as `Busy`, `BadArgs`, and `InternalError` also need a description in the same pass.
- Whether a later ADR should record the dispatcher-state dependency, which would change the split described in ADR 00005 and ADR 00101.

## Working conclusion

The hybrid is a practical candidate:

- `CommandsState` returns a detailed `Ret` for the command itself, without parameters.
- `CommandDispatcher` checks that state before the handler, on the original command, before redirect.
- The handler checks parameters and details and returns a detailed `Ret`.
- Every module follows the same split. Simple modules only fill coarse state.

The price is two layers of conditions. The boundary has to stay explicit: state knows the command, the handler knows the request.
