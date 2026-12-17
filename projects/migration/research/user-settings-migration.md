# User settings migration

Status: open. This note records a discussion. It is not an accepted decision. Working agreements for the current shortcut and MIDI work are collected at the end.

Date: 17 December 2026

Participants: Roman Pudashkin, Igor Korsukov, Elnur Ismailzada

Related:

- Draft pull request: [musescore/muse_framework#526](https://github.com/musescore/muse_framework/pull/526), "Add legacy shortcuts migrator" (draft, opened the same day).
- Action-to-command pairs for the shortcut migration: [shortcuts v2 references](https://github.com/musescore/dev-docs/tree/main/projects/shortcuts_v2), in this tree at [../../shortcuts_v2/refs/README.md](../../shortcuts_v2/refs/README.md). The pair table is [mss-4.7-actions-to-main-commands.md](../../shortcuts_v2/refs/mss-4.7-actions-to-main-commands.md).

## Question

4.8 stores commands (`command://…`) where 4.7 stored action codes. The same user-data files are shared by both versions. A file 4.8 rewrites can break 4.7 on rollback, and a file 4.7 wrote can be dropped or misread by 4.8 on upgrade.

How should that move happen so that:

- the services that use the settings stay unaware of the old format,
- the previous version can still open its own files,
- the migration code can be turned off, and later removed, without editing those services?

Shortcut migration is the case already in the draft pull request. MIDI remote, the audio-plugin cache, extension config, and the note-input toolbar have the same shape of problem.

## What breaks between 4.7 and 4.8

Elnur brought a note he had received the day before. It lists user-visible breakage in descending order of importance. Shortcuts are the extra case Roman was already migrating; they are not in that list.

| | File | What changed | Upgrade 4.7 → 4.8 | Rollback to 4.7 | Proposed fix in the note |
| --- | --- | --- | --- | --- | --- |
| 1 | `known_audio_plugins.json` | 4.8 writes an object `{version, plugins}`. 4.7 reads the file as an array and does not check the type. In a release build that is undefined behaviour. | 4.8 has its own reader for the new object. | On macOS, a test build showed 4.7 seeing an empty list and validating every plugin again. On Windows a crash or a hang at startup is possible. That conclusion comes from the layout of the structures; it was not checked on Windows. | 4.8 writes a new file, for example `known_audio_plugins_v2.json`, and only imports the old file. |
| 2 | `extensions/config.json` | Records became `{uri, enabled}`. URIs were renamed. | Plugins that were enabled in 4.7 come up disabled in 4.8. | If 4.8 toggled at least one plugin, it rewrites the file, and 4.7 then treats every plugin as disabled. | A new file, and a migration from the old one. |
| 3 | `midi_mappings.xml` | Action codes were replaced with `command://…`. | 4.8 does not understand 4.7 mappings, so they disappear. | 4.7 silently ignores mappings it does not understand. | A new file, and a translation of the old codes into URIs. |
| 4 | Note-input toolbar, stored in the workspace | Identifiers became `command://…`. | Switching versions resets the user's toolbar to the defaults, and that reset is saved. The same happens in the other direction. | Same, in the other direction. | A new key in the workspace. Leave the old key untouched. |

The shared failure is one file with two meanings. Whichever version writes last leaves a file the other version misreads, and several of those misreads are then saved back.

Roman's reason for translating MIDI codes while reading is the same fact: there is one MIDI-remote file. Rewriting it in place leaves the older version with a file it cannot use. A second file avoids that, and brings its own questions (which name, which version it belongs to, what reads it).

## Two ways to migrate

### Convert once, write a new file

Igor's model, which Elnur had also been considering:

- One class reads the old file and writes a new file.
- It runs before the new file is loaded, or it asks the service to reload after it has written.
- The class owns the whole conversion.
- The classes that run the feature do not change.
- The migration can be switched off, including by leaving it out of the build.

For shortcuts this is already the shape of `LegacyShortcutsMigrator` in the draft pull request. `ShortcutsModule::onInit` runs it, under `MUSE_MODULE_SHORTCUTS_LEGACY_MIGRATION`, before `CommandShortcutsRegister::init`. If the new user file is already there, it returns. Otherwise it reads `shortcuts.xml`, keeps bindings that differ from the legacy defaults, maps action codes to commands, and writes the new JSON. The old file stays where it is.

Igor asked for the legacy path helpers to leave `ShortcutsConfiguration` and live on the migrator. After Roman's update they do: `legacyShortcutsUserPath()` is private on `LegacyShortcutsMigrator`, and the configuration class no longer exposes legacy methods. The shortcut register no longer depends on the migrator.

### Translate while reading

Roman's first approach, still present for MIDI in the draft:

- The application supplies a legacy-action → command mapping.
- Shortcuts, MIDI remote, and similar readers open the file they already use and map an action code to a command when the value is not already a command.

In the draft this is `MidiRemote::readMidiMapping`. A value with the command scheme is kept. Any other value is looked up through `ICompatActionsMapping`, and the in-memory mapping stores the command. The file on disk is unchanged until some later write.

Igor pointed at that read path ([`midiremote.cpp`](https://github.com/musescore/muse_framework/pull/526/changes#diff-dd81c30f8f8ac00e2f4e7477bd45db5e1ccc93ebe53269b71c069c9426c4e223R192)) as the pattern to leave behind. Translating during use makes the service know about the old format. The next version adds another branch, and the combinations grow. He stated the concept as two different jobs:

1. A migrator converts old settings into new settings.
2. A migrator reads old settings at runtime.

The first is the one he wants. Services should not know that an old action code, or an old file, exists. A migrator writes a new file in the new format, and the service reads only that.

Elnur's variant of the same split: do the translation when the file is read by a migrator, so only migrators know the mappings. He suggested a MIDI migrator that calls the shortcut migrator, because the shortcut migrator is the place that knows actions and commands. Roman answered that MIDI remote, `PluginAPI::cmd`, and the workspace tool config are separate from shortcuts. Igor added that the action set in one place is not the action set in another, so one shortcut migrator cannot serve the others. Elnur then said he had mixed MIDI up with `PluginAPI::cmd`. The file-level idea stands; routing everything through the shortcut migrator does not.

## Where the code lives

Three placements were on the table.

**A migration module in MuseScore Studio.** Igor's first proposal for the practical step: one module in the application, one migrator per subsystem, and one migrator that calls them in order. Easier to see, to change, and to delete. Elnur's alternative was a migrations folder inside each module, with the migrators registered. Igor accepted that form: a registry of migrators, each with a single `exec`.

**Per-version settings folders.** Elnur: if each release had its own settings folder, the new version would check that its folder is empty and call the previous release's migration class on the old file. Igor remembered MT doing something of this kind, a global migrator from version to version. He also recalled that a separate application folder, without these user files, was the plan for 5.0, and floated a `MuseScore4.8` folder as a way to get the same split now.

Roman rejected a new folder for a minor update. Users would lose their settings. The migrators written for 4.8 can be deleted in 5.0, when that separate folder arrives. Elnur noted that shortcuts had been left without a migrator because the break was expected to land in 5.0, together with the new folder.

**A migration module in the framework.** Roman asked whether Audacity needs the shortcut migration. Igor said it does, and that Audacity would copy the code if it were left only in MuseScore Studio. Shortcut migration therefore stays in the framework.

Igor then widened that into the system he wants:

- A migrator module in the framework.
- Infrastructure that knows the version it is coming from and the version it is going to, and calls the migrators.
- The migrators themselves live in the modules that own the data, and they register.
- A jump across several versions is a pipeline, v1 → v2 → v3, so each migrator only knows one step.

He called that a project of its own, to be handed to Bamber. Elnur asked for an ADR.

Precedents already in the tree, which Elnur named: score migration (`ProjectMigrator` in the project module) and palette migration (the workspace palette is rewritten when its score version is behind the current one). Roman is covering the user files that do not have a migrator yet. The audio-plugin module also has an in-memory register, `KnownAudioPluginsMigrationRegister`, which steps a plugin list from one version number to the next. That register does not give 4.7 a separate file, which is the failure in the table above.

## Naming the new file

Igor suggested `midiremote_480.xml`: the number is the application version in which the new format starts, and a reader can see that. Roman suggested `midiremote_2.xml`. Igor also offered `2612` as a token.

Roman's objection to `480` is that MIDI remote lives in the framework, and an application version means nothing there. Igor agreed that the token has to be a framework version or a module version. For now the name is `midiremote_2`. Which kind of version a framework file should carry is left to the larger migration system.

The audio-plugin note uses the same kind of name: `known_audio_plugins_v2.json`.

## Who knows the action-to-command mapping

The draft adds `ICompatActionsMapping` in `rcommand`: `compatAction(actionCode)` returns a command and a scope. The implementation reads the mapping. Both the shortcut migrator and `MidiRemote` take it as a dependency.

Igor did not want the interface. He wanted the migrator to read the mapping file itself. His concern is lifetime. Once `ICompatActionsMapping` exists, action codes stay part of the framework API. A developer outside the framework, or inside it (Audacity was the example), can keep calling it instead of moving to commands.

Roman listed three callers that need the mapping today:

- MIDI remote, the MIDI analogue of shortcuts.
- `PluginAPI::cmd(const QString&)` on the Studio side. Old plugins still send action codes, and those are remapped to commands.
- Workspace tool config, used by the note-input bar. Users add their own buttons. Old configs store action codes and stop working when the bar expects commands.

Igor accepted the interface on that basis. He then narrowed it again: the services themselves should stay ignorant of old actions. `PluginAPI::cmd` can keep the small local mapping it already has, and he would leave that call site alone. The mapping data for shortcuts is the shortcuts v2 reference set linked above.

So the interface is in the draft because MIDI still translates at read time. Under the "convert once" model, the only reader of the mapping is a migrator, and the interface is optional.

## Shared read/write, or a copy inside the migrator

Roman pointed at `readLegacyShortcuts` ([`legacyshortcutsmigrator.cpp`](https://github.com/musescore/muse_framework/pull/526/changes#diff-a87f125b6e558bca076b67733138f9c4ea7841ed842272de663b9d7ad55b77ceR183)) when Igor said the migrator should write a new file rather than keep reading old ones. The reader is there so the migrator does not have to share code with the old shortcuts path. Roman's alternative was to pull read and write out into their own class and use it from both sides.

For MIDI the cost is higher. The new file has the same shape as the current file, so a migrator that writes `midiremote_2` repeats the whole reader and writer. Roman listed three options:

- a `MidiRemoteRW` used by `MidiRemote` and by the migrator,
- a copy of the read and write code inside the migrator,
- leave the runtime translation in place.

The shortcut case is smaller: one function of about twenty lines. Roman's preference there is to copy it and take no dependency on the live reader.

Igor chose the copy, for MIDI as well as for shortcuts. A shared reader pulls the migration back into the working classes. He left the shared-reader idea as an open question and accepted going on through an update of the register.

## Working agreements from this thread

These are agreements about the work in front of them, not a design for the migration system.

- Shortcut migration stays a separate class in the framework, compiled in behind `MUSE_MODULE_SHORTCUTS_LEGACY_MIGRATION`, and the shortcut register does not depend on it.
- Legacy path helpers live on the migrator.
- MIDI remote gets a new file, `midiremote_2`, written by a migrator. The read and write code is copied into that migrator. Runtime translation of action codes inside `MidiRemote` is the behaviour to leave.
- `ICompatActionsMapping` stays for now, because more than shortcuts need the action-to-command pairs. Services should still end up unaware of old actions. `PluginAPI::cmd` keeps its own small mapping.
- A `MuseScore4.8` settings folder is not the fix for this minor update. The 4.8 migrators are expected to be removable in 5.0.
- The versioned pipeline, the registry, and where a framework file gets its version number are a separate project. An ADR was asked for and has not been written.

## Open questions

The running list is [Open questions](../refs/open-questions.md). This section is the account from the thread.

- **Concept.** A migrator converts old settings into new ones, or a migrator reads old settings at runtime. Igor named this as the concept, ahead of any implementation choice. The agreements below follow conversion. The draft still reads old MIDI codes at runtime.
- **Registry shape.** One migration module that calls subsystem migrators, or a migrations folder in each module plus a registry whose entries expose `exec`. Both were accepted as the same idea. Neither is specified: order, failure, idempotence, or how a migrator declares the step it implements.
- **Version token on a framework file.** Application version (`480`), a serial (`_2`), a framework version, or a module version. `midiremote_2` is a placeholder.
- **Pipeline.** A user who skips a version has to walk v1 → v2 → v3. What a step does when its input is missing, already migrated, or only partly valid is unset.
- **Shared reader.** Copying read and write keeps the service clean and duplicates the format. A shared `MidiRemoteRW` (and the same for shortcuts) keeps one format implementation and couples the migrator to the service. Igor left this open after choosing the copy for now.
- **Lifetime of `ICompatActionsMapping`.** It is the shared way to turn an action code into a command. It is also the API Igor does not want to keep, because it preserves action codes as a supported surface. If every consumer becomes a one-shot migrator, the interface can go away with them.
- **Workspace tool config.** The note's fix is a new key, with the old key left untouched. Nobody has said which key, or which module owns that migrator. It is one of the three reasons the mapping interface exists.
- **Audacity.** Shortcut migration stays in the framework so Audacity can use it. Audacity has not asked for it. The same question applies to MIDI remote and to any other framework file in the table.
- **Rollback testing.** The Windows failure for `known_audio_plugins.json` is inferred, not observed. The macOS result is an empty plugin list and a full revalidation.

## State of the draft pull request

[muse_framework#526](https://github.com/musescore/muse_framework/pull/526) is the shortcut half of the agreements, plus the MIDI behaviour the thread decided to replace.

- `LegacyShortcutsMigrator` reads the legacy user file and the legacy defaults, maps changed bindings through `ICompatActionsMapping`, and writes the new shortcuts file only when that file is absent.
- The build option `MUSE_MODULE_SHORTCUTS_LEGACY_MIGRATION` defaults to on. The call site is `ShortcutsModule::onInit`, before the register is initialised.
- `ICompatActionsMapping` is a global interface on `rcommand`.
- `MidiRemote::readMidiMapping` still translates a non-command code at read time. It does not write `midiremote_2`.
