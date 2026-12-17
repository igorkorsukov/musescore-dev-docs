# Open questions

Unresolved questions from the research notes. Working agreements from the 17 December 2026 thread are not listed; they stay in [User settings migration](../research/user-settings-migration.md). When a question is settled, remove it here and record the outcome in the note it came from.

## Concept

From [User settings migration](../research/user-settings-migration.md). Igor called this a question of concept, not of implementation.

> **A migrator converts old settings into new ones.**
>
> **A migrator reads old settings at runtime.**

The current shortcut and MIDI agreements follow the first. The draft pull request still does the second for MIDI remote: `MidiRemote::readMidiMapping` translates an action code while reading the same file.

## Registry and pipeline

From [User settings migration](../research/user-settings-migration.md).

- One migration module that calls the subsystem migrators, or a migrations folder in each module plus a registry whose entries expose `exec`? Both were treated as the same idea. Still unspecified: call order, what a failed step does, how a migrator stays idempotent, and how it declares the version step it implements.
- A jump across versions is a pipeline, v1 → v2 → v3, so each migrator knows one step. What does a step do when its input file is missing, already migrated, or only partly valid?

## Version in the file name

From [User settings migration](../research/user-settings-migration.md).

- What token does a framework file carry: the application version (`midiremote_480.xml`), a serial (`midiremote_2.xml`), a framework version, or a module version? `midiremote_2` is the placeholder for the current MIDI work. An application version was set aside for a framework file, because it means nothing there. `2612` was also offered, with no meaning attached.

## Who reads the old format

From [User settings migration](../research/user-settings-migration.md).

- Does read and write stay copied inside the migrator, or move to a shared reader such as `MidiRemoteRW`, used by the service and the migrator? The copy is the choice for the current MIDI and shortcut work, so the service stays unaware of the old file. The shared reader was left open. For shortcuts the copy is about twenty lines. For MIDI the new file has the same shape as the current one, so the copy is the whole reader and writer.

## Action-to-command mapping

From [User settings migration](../research/user-settings-migration.md).

- Does `ICompatActionsMapping` remain after each consumer has a one-shot migrator, or does it go away with them? It is in the draft pull request because MIDI remote still translates action codes while reading, and because `PluginAPI::cmd` and the workspace tool config also need those codes turned into commands. Igor does not want it as a lasting API: it keeps action codes as a supported surface. `PluginAPI::cmd` keeps its own small local mapping either way.

## Workspace tool config

From [User settings migration](../research/user-settings-migration.md).

- Which new key stores the note-input toolbar, and which module owns that migrator? The fix in the breakage note is a new key in the workspace, with the old key left untouched. Each version switch currently resets the user's toolbar to the defaults and saves that reset. This config is one of the three reasons the mapping interface exists.

## Audacity

From [User settings migration](../research/user-settings-migration.md).

- Which of these migrations does Audacity take from the framework? Shortcut migration stays in the framework so Audacity can use it. Audacity has not asked. The same applies to MIDI remote and to any other framework file in the breakage list (the audio-plugin cache and the extension config live with the framework as well).

## Rollback evidence

From [User settings migration](../research/user-settings-migration.md).

- Does 4.7 crash or hang on Windows when it reads the 4.8 `known_audio_plugins.json`? 4.8 writes an object `{version, plugins}`; 4.7 reads the file as an array and does not check the type. In a release build that is undefined behaviour. The Windows risk is inferred from the layout of the structures. On macOS a test build saw an empty plugin list and a full revalidation.
