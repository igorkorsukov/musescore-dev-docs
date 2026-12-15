# Command preconditions

Status: open. This note records a proposal. It is not an accepted decision.

Date: 2 December 2026

Related: [Resources and getters](resources-and-getters.md), [Engine boundary](engine-boundary.md). The `Availability` flag in [decisions](../refs/decisions.md) is a different thing: it says which areas may see a command (UI, shortcuts, extensions, MCP). This note is about whether a command the caller can already see is allowed for the current selection.

## Problem

Command availability changes on almost every click. Select a note, a track, or a clip, and one set of commands is enabled. Clear the selection, or select several elements, and a different set is enabled.

MCP can announce that the tool list changed (`notifications/tools/list_changed`). An AI pass over this said not to use that notification for selection changes. It is meant for rare changes. Sending it reloads the tool list, drops the cache, and bloats the context. The user pays for those tokens.

The suggested MCP behavior is to leave the tool in the list and return an error with a specific reason, in the shape of "Cannot toggle bold: no text selected."

## Preconditions are not in the declaration

Most commands have an obvious precondition: an element is selected, text is selected, several elements are selected, and so on. The declaration does not say so. That knowledge lives in `SomeModuleCommandState`.

The wish is to put the basic preconditions on the declaration. Not every fine condition. The common ones. The state controller would then not have to encode them, and the enabled or disabled behavior could be derived.

One choice then covers both problems:

1. Put preconditions on the command declaration, and give each precondition a text. Most of the MCP error, when the command cannot run, can be built in one place.
2. Leave the declaration as it is. Require every command handler to return a detailed error that says why the command cannot run.

Today a handler often returns a bare code. `NotAllowed` does not say which precondition failed:

```cpp
muse::Ret NotationActionController::addOttava(const AddOttavaCommand& command)
{
    auto interaction = currentNotationInteraction();
    if (!interaction) {
        return muse::make_ret(muse::Ret::Code::InternalError);
    }

    if (interaction->selection()->isNone()) {
        return muse::make_ret(muse::Ret::Code::NotAllowed); // should say "no element selected"
    }

    interaction->addOttavaToSelection(command.type);
    return muse::make_ok();
}
```

## Where this left off

Not chosen.

- Do not push a tool-list change on every selection change. Keep the tool and return an error the model can read.
- Either declare the common preconditions, with text, and build that error in one place, or keep the rules in the state controller and the handlers and require the handlers to return a specific reason instead of `NotAllowed`.
- The detailed description is now required for MCP. A call that cannot be completed says why, such as that the project is not open or that no element is selected. At this stage MCP is not sent a state-change notification. Some commands may return the new state in the response to an action. See [decisions](../refs/decisions.md). What remains here is where that text is kept.

## Still open

- How coarse a declared precondition should be. "Element selected" and "text selected" are in scope. The full rules now in `SomeModuleCommandState` may not be.
- Whether a declared precondition replaces the state controller for `enabled`, or only supplies the error text when a handler rejects the call.
- What the error carries besides prose: a stable code, the precondition id, or both. `NotAllowed` alone is what this proposal wants to stop returning for a failed precondition.
