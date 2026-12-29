# 00119 Global: Ret at methods and commands

Date: 2026-12-29
Tags: ret, errors, warnings, gui, api, mcp, commands
Maintainers: Igor Korsukov

## Status: Proposed

## Context

A `Ret` currently carries a `RetCode` and a `text`. ADR 00118 made the code a readable identity such as `playback/not-inited`, and kept the text as the description a user or a model can read. That text then travels with the result. `IInteractive::askToContinue` shows `ret.text()` in a warning dialog. Logs print `ret.toString()`. The JS API exposes `text`. MCP reads the same string.

The place that creates the result does not know who will consume it. `NotationNoteInput::canAddNote` and `NotationInteraction::canAddFret` return `NoteInputRemovesMeasureRepeat` when note input would delete a measure repeat. The GUI command handler then asks whether to continue. Braille calls the same check and has no one to ask, so it refuses. An API or MCP caller needs a different instruction: what happened, and how to retry.

Those consumers need different messages. The GUI asks whether to continue and delete the measure repeat. An API command can say which argument to set on the next call. A programmatic method has no such argument. A log needs the code. One string cannot serve all of those.

Because the text travels with the `Ret`, the shortest path is to show it as it is. `askToContinue(ret)` already does that. `make_ret` for the measure-repeat warnings already stores the GUI question in the result. The command handler then opens the dialog itself and currently returns `Ok` while the question is still open.

A retry with a confirmation argument works for a command, because the command has a schema and the argument is known. A method of the programmatic interface has no command schema. Its caller receives the result of that method and decides what to do next.

A result can also carry facts that belong to one occurrence: a file path, a parser message, a list of sanity-check problems. Those facts are data of the result.

## Decision

Methods of the programmatic interface return a `RetCode`. They do not return a message. When a method must also return facts of this occurrence, those facts go in `Ret::data`, and the result still carries no text.

The command controller turns that code into a `Ret` with text written for API commands. The text names the condition and, when the command can continue after confirmation, the argument to set on the next call. The controller does not call `interactive()` and does not ask the user.

API and MCP call the command and read that `Ret`. GUI also calls the command, and forms its own text for the user from the code. GUI does not show the API command text as the dialog. When the user agrees, GUI calls the same command again with the confirmation argument.

A caller of a method uses the code. Confirmation at that level is the caller's own decision, followed by the call of the action method. Palette apply and drop currently call methods such as `canApplyPaletteElement` and `canDropSingle`. Those GUI callers form the user text themselves.

A constant method result is a constant code. Occurrence facts stay in `Ret::data`.

This replaces the part of ADR 00118 that kept a `TranslatableString` on every `Ret` as the description a user or a model can read. The `RetCode` decision in ADR 00118 stays. For a confirmation warning, the command handler no longer waits for a dialog, which changes that case of ADR 00117.

## Consequences

* A method result can travel to braille, GUI, or another programmatic caller as a code.
* A command result gives API and MCP a readable reason and the way to retry.
* The command controller stays free of dialogs. GUI is the place that asks the user.
* GUI has to form user text. The API command text is the wrong sentence for that dialog.
* A confirmation warning is a failed first command call. The action runs on the later call with the confirmation argument.
* The handler checks the condition again on that later call.
* Direct GUI callers of methods, such as palette and drop, form user text from the method code.
* Facts that used to be interpolated into method text, such as a file path, move to `Ret::data`.
* Logs of a method result can use the readable `RetCode`. Logs of a command result can also use the API text.
* Existing call sites that put GUI text on a method `Ret`, or that ask the user from the command controller, have to be migrated.

## Alternatives

Remove `Ret::text` from every result, including command results. Not taken. A command knows its schema and can return the API instruction. API and MCP then read that instruction from the command `Ret`.

Keep one text on the method result and pass it through to every consumer. Not taken. The method does not know the consumer, and the GUI question is a different sentence from the API command instruction.

Ask the user in the command controller, then continue the same call. Not taken. The controller would again own a GUI dialog, and API or MCP would wait for a question they cannot answer.

Return API command text from the method as well. Not taken. The method has no command argument to name. The retry instruction belongs to the command.

Pass the caller identity into the method, so the method can choose the text. Not taken. The method returns a code. The command controller and the GUI each write the text of their own layer.

## Implementation

A confirmation condition is a named constant:

```cpp
inline constexpr RetCode NoteInputRemovesMeasureRepeatCode("notation", "note-input-removes-measure-repeat");
```

The method returns that constant:

```cpp
RetCode NotationInteraction::canAddFret() const
{
    if (NoteInput::addFretRemovesMeasureRepeat(score())) {
        return NoteInputRemovesMeasureRepeatCode;
    }

    return OkCode;
}
```

The command controller asks to confirm only when the code is that confirmation condition. Any other failure is returned as that failure. The controller does not open a dialog:

```cpp
RetCode code = interaction->canAddFret();
if (code == NoteInputRemovesMeasureRepeatCode && !command.confirm) {
    return Ret(code, "Note input will remove a measure repeat. Call the command again with confirm=true to continue.");
}
if (!code.isSuccess()) {
    return Ret(code);
}

interaction->addFret(command.num);
return make_ok();
```

The argument name `confirm` is an example. The controller uses the argument of that command.

GUI reads the command code. When the code is the confirmation condition, GUI writes the user question, and on agreement calls the command again with the confirmation argument.
