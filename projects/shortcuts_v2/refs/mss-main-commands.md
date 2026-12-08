# MuseScore Studio commands

Registered commands in the current MuseScore Studio tree (`82fb81f8e7`) whose `availabilities` is `Availability::UI`, `Availability::All`, or not set. An unset flag uses the `CommandInfo` default, `Availability::All`. Commands marked `Availability::API` or `Availability::Internal` are omitted.

Source is the static `s_commandInfos` lists in the command registers. Each command is one row. Commands created at runtime from extension manifests are not included; only the static extension command is, and only when its availability matches. The same rows are in [mss-main-commands.csv](mss-main-commands.csv). Columns: `id`, `title`, `description`, `shortcut`, `module`.

## Fields

- **id** — command id, `command://...`. This is the id used by menus, the dispatcher, and `shortcuts.json`.
- **title** — English source text, with the mnemonic marker removed. In source, `&` marks the mnemonic character and `&&` is a literal `&`.
- **description** — English source text. Empty when the command does not set one.
- **shortcut** — default shortcut from `src/app/configs/data/shortcuts.json`. Several sequences are listed in file order and separated by `, `. Empty when the file has no sequences for the command. A few commands have a different sequence per scope; those cells name the scope: `NOTATION: 7, Num+7; NOTATION_TAB: &, Num+7`. `(none)` means that scope lists the command with an empty sequence.

`module` in the CSV is the registering module.

## Counts

512 commands. 258 have a default shortcut. 88 registered commands are omitted because their availability is not `UI`, `All`, or unset.

| module | commands | source |
| --- | ---: | --- |
| Application | 19 | `src/appshell/internal/appshellcommandsregister.cpp` |
| Project | 16 | `src/project/internal/projectcommandsregister.cpp` |
| Notation | 415 | `src/notation/internal/notationcommandsregister.cpp` |
| Playback | 26 | `src/playback/internal/playbackcommandsregister.cpp` |
| Palette | 11 | `src/palette/internal/palettecommandsregister.cpp` |
| Instruments | 2 | `src/instrumentsscene/internal/instrumentscommandsregister.cpp` |
| Navigation | 16 | `muse/framework/ui/internal/navigationcommandsregister.cpp` |
| Dock | 1 | `muse/framework/dockwindow/internal/dockcommandsregister.cpp` |
| Workspace | 2 | `muse/framework/workspace/internal/workspacecommandsregister.cpp` |
| Update | 1 | `muse/framework/update/internal/updatecommandsregister.cpp` |
| Muse Sampler | 2 | `muse/framework/musesampler/internal/musesamplercommandsregister.cpp` |
| Diagnostics | 1 | `muse/framework/diagnostics/internal/diagnosticscommandsregister.cpp` |

## Shortcuts without a command

These `command` values are in `shortcuts.json`, and none of them is a registered command id:

- `command://none` — Shift+Up, Shift+Down. The entry disables those keys.
- `command://playback/play-selection` — Shift+Space. The registered command is `command://playback/play/selection`.
- `command://playback/pause-and-select` — Ctrl+Space. The registered command is `command://playback/pause/select`.

## Commands

### Application

`src/appshell/internal/appshellcommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://app/quit` | Quit | Quit | Ctrl+Q |
| `command://app/restart` | Restart | Restart |  |
| `command://app/fullscreen` | Full screen | Full screen | F11 |
| `command://app/preferences` | Preferences… | Preferences | Ctrl+, |
| `command://app/extensions` | Manage extensions | Manage extensions |  |
| `command://app/dock/toggle-playback` | Playback controls | Show/hide playback controls |  |
| `command://app/dock/toggle-noteinput` | Note input | Show/hide note input toolbar |  |
| `command://app/dock/toggle-palettes` | Palettes | Show/hide palettes | F9 |
| `command://app/dock/toggle-instruments` | Layout | Show/hide layout panel | F7 |
| `command://app/dock/toggle-properties` | Properties | Show/hide properties | F8 |
| `command://app/dock/toggle-selection-filter` | Selection filter | Show/hide selection filter |  |
| `command://app/dock/toggle-undo-history` | History | Show/hide undo history |  |
| `command://app/dock/toggle-navigator` | Navigator | Show/hide navigator |  |
| `command://app/dock/toggle-braille` | Braille | Show/hide braille panel | Alt+F11 |
| `command://app/dock/toggle-timeline` | Timeline | Show/hide timeline | F12 |
| `command://app/dock/toggle-mixer` | Mixer | Show/hide mixer | F10 |
| `command://app/dock/toggle-piano-keyboard` | Piano keyboard | Show/hide piano keyboard | P |
| `command://app/dock/toggle-percussion` | Percussion | Show/hide percussion panel | O |
| `command://app/dock/toggle-statusbar` | Status bar | Show/hide status bar |  |

### Project

`src/project/internal/projectcommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://project/new` | New… | Create a new project | Ctrl+N |
| `command://project/open` | Open… | Open a project | Ctrl+O |
| `command://project/close` | Close | Close the project | Ctrl+W |
| `command://project/save` | Save | Save the project | Ctrl+S |
| `command://project/save/as` | Save as… | Save the project as | Ctrl+Shift+S |
| `command://project/save/copy` | Save a copy… | Save a copy of the project |  |
| `command://project/save/selection` | Save selection… | Save the selection of the project |  |
| `command://project/save/cloud` | Save to cloud… | Save the project to cloud |  |
| `command://project/publish` | Publish to MuseScore.com… | Publish the project to MuseScore.com |  |
| `command://project/share-audio` | Share on Audio.com… | Share the project on Audio.com |  |
| `command://project/export` | Export… | Export the project |  |
| `command://project/convert-to-score` | Convert file… | Convert a file to a score |  |
| `command://project/properties` | Project properties… | Project properties |  |
| `command://project/print` | Print… | Print the project | Ctrl+P |
| `command://project/clear-recent` | Clear list of recent files | Clear list of recent files |  |
| `command://project/continue-last-session` | Continue last session | Continue the last session |  |

### Notation

`src/notation/internal/notationcommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://notation/cancel` | Cancel | Cancel the current notation operation | Esc |
| `command://notation/undo` | Undo | Undo the last notation operation | Ctrl+Z, F14 |
| `command://notation/redo` | Redo | Redo the last notation operation | Ctrl+Shift+Z |
| `command://notation/copy` | Copy | Copy the current notation element | Ctrl+C |
| `command://notation/copy-paste-swap` | Swap with clipboard | Copy/paste: swap with clipboard | Ctrl+Shift+X |
| `command://notation/copy-lyrics` | Copy lyrics to clipboard | Copy lyrics |  |
| `command://notation/cut` | Cut | Cut the current notation element | Ctrl+X |
| `command://notation/paste/default` | Paste | Paste the current notation element | Ctrl+V |
| `command://notation/paste/half` | Paste half duration | Paste half duration | Ctrl+Shift+Q |
| `command://notation/paste/double` | Paste double duration | Paste double duration | Ctrl+Shift+W |
| `command://notation/paste/special` | Paste special | Paste special |  |
| `command://notation/delete` | Delete | Delete the current notation element | Del, Backspace |
| `command://notation/select/first-item` | First element | Go to first element in score | Ctrl+Home |
| `command://notation/select/last-item` | Last element | Go to last element in score | Ctrl+End |
| `command://notation/select/next-item` | Next element | Select next element in score | Alt+Right |
| `command://notation/select/prev-item` | Previous element | Select previous element in score | Alt+Left |
| `command://notation/select/next-segment` | Next segment element | Select next segment element | Ctrl+Alt+Shift+Right |
| `command://notation/select/prev-segment` | Previous segment element | Select previous segment element | Ctrl+Alt+Shift+Left |
| `command://notation/select/next-track` | Next staff or voice | Go to next staff or voice |  |
| `command://notation/select/prev-track` | Previous staff or voice | Go to previous staff or voice |  |
| `command://notation/select/next-frame` | Next frame | Go to next frame |  |
| `command://notation/select/prev-frame` | Previous frame | Go to previous frame |  |
| `command://notation/select/next-system` | Next system | Go to next system |  |
| `command://notation/select/prev-system` | Previous system | Go to previous system |  |
| `command://notation/select/up-note-in-chord` | Up note in chord | Select note/rest above | Alt+Up |
| `command://notation/select/down-note-in-chord` | Down note in chord | Select note/rest below | Alt+Down |
| `command://notation/select/top-note-in-chord` | Top note in chord | Select top note in chord | Ctrl+Alt+Up |
| `command://notation/select/bottom-note-in-chord` | Bottom note in chord | Select bottom note in chord | Ctrl+Alt+Down |
| `command://notation/select/top-staff` | Go to top staff | Go to top staff |  |
| `command://notation/select/empty-trailing-measure` | Go to first empty trailing measure | Go to first empty trailing measure |  |
| `command://notation/select/similar` | Similar | Select similar elements |  |
| `command://notation/select/similar-in-staff` | Similar on this staff | Select similar elements on the same staff |  |
| `command://notation/select/similar-in-range` | Similar in this range | Select similar elements in the selected range |  |
| `command://notation/select/notes-in-chord` | Notes in chord | Select notes in chord |  |
| `command://notation/select/all` | Select all | Select all | Ctrl+A |
| `command://notation/select/section` | Select section | Select section |  |
| `command://notation/add-to-selection/next-chord` | Add next chord to selection | Add to selection: next note/rest | Shift+Right |
| `command://notation/add-to-selection/prev-chord` | Add previous chord to selection | Add to selection: previous note/rest | Shift+Left |
| `command://notation/add-to-selection/next-measure` | Add next measure to selection | Add to selection: next measure | Ctrl+Shift+Right |
| `command://notation/add-to-selection/prev-measure` | Add previous measure to selection | Add to selection: previous measure | Ctrl+Shift+Left |
| `command://notation/add-to-selection/above-staff` | Add staff above to selection | Add to selection: staff above | Shift+Up |
| `command://notation/add-to-selection/below-staff` | Add staff below to selection | Add to selection: staff below | Shift+Down |
| `command://notation/add-to-selection/begin-system` | Select to beginning of system | Add to selection: beginning of system | Shift+Home |
| `command://notation/add-to-selection/end-system` | Select to end of system | Add to selection: end of system | Shift+End |
| `command://notation/add-to-selection/begin-score` | Select to beginning of score | Add to selection: beginning of score | Ctrl+Shift+Home |
| `command://notation/add-to-selection/end-score` | Select to end of score | Add to selection: end of score | Ctrl+Shift+End |
| `command://notation/open-selection-options` | Selection options | Open selection options |  |
| `command://notation/show-location` | Show location | Show current location in score | Shift+L |
| `command://notation/toggle-note-input/default` | Note input | Toggle note input mode |  |
| `command://notation/toggle-note-input/by-note-name` | Note input by note name | Toggle note input mode by note name | N |
| `command://notation/toggle-note-input/by-duration` | Note input by duration | Toggle note input mode by duration | M |
| `command://notation/toggle-note-input/rhythm` | Rhythm only (not pitch) | Toggle note input mode: rhythm only (not pitch) |  |
| `command://notation/toggle-note-input/repitch` | Re-pitch existing notes | Toggle note input mode: re-pitch existing notes | Ctrl+Shift+I |
| `command://notation/toggle-note-input/realtime-auto` | Real-time (metronome) | Toggle note input mode: real-time (metronome) |  |
| `command://notation/toggle-note-input/realtime-manual` | Real-time (foot pedal) | Toggle note input mode: real-time (foot pedal) |  |
| `command://notation/toggle-note-input/timewise` | Insert | Toggle note input mode: insert (increases measure duration) |  |
| `command://notation/toggle-note-input/toggle-insert-mode` | Insert/overwrite | Toggle note input mode: insert/overwrite | Ctrl+I |
| `command://notation/set-duration/longa` | Longa | Set duration: longa | NOTATION: 9, Num+9; NOTATION_TAB: Num+9 |
| `command://notation/set-duration/breve` | Breve | Set duration: breve | NOTATION: 8, Num+8; NOTATION_TAB: Num+8 |
| `command://notation/set-duration/whole` | Whole note | Set duration: whole note | NOTATION: 7, Num+7; NOTATION_TAB: &amp;, Num+7 |
| `command://notation/set-duration/half` | Half note | Set duration: half note | NOTATION: 6, Num+6; NOTATION_TAB: ^, Num+6 |
| `command://notation/set-duration/quarter` | Quarter note | Set duration: quarter note | NOTATION: 5, Num+5; NOTATION_TAB: %, Num+5 |
| `command://notation/set-duration/eighth` | Eighth note | Set duration: eighth note | NOTATION: 4, Num+4; NOTATION_TAB: $, Num+4 |
| `command://notation/set-duration/16th` | 16th note | Set duration: 16th note | NOTATION: 3, Num+3; NOTATION_TAB: #, Num+3 |
| `command://notation/set-duration/32nd` | 32nd note | Set duration: 32nd note | NOTATION: 2, Num+2; NOTATION_TAB: @, Num+2 |
| `command://notation/set-duration/64th` | 64th note | Set duration: 64th note | NOTATION: 1, Num+1; NOTATION_TAB: !, Num+1 |
| `command://notation/set-duration/128th` | 128th note | Set duration: 128th note | NOTATION: (none); NOTATION_TAB: ), Num+0 |
| `command://notation/set-duration/256th` | 256th note | Set duration: 256th note |  |
| `command://notation/set-duration/512th` | 512th note | Set duration: 512th note |  |
| `command://notation/set-duration/1024th` | 1024th note | Set duration: 1024th note |  |
| `command://notation/change-duration/double` | Double duration | Double selected duration | W |
| `command://notation/change-duration/halve` | Halve duration | Halve selected duration | Q |
| `command://notation/change-duration/double-dotted` | Double selected duration (dotted) | Double selected duration (includes dotted values) | Shift+W |
| `command://notation/change-duration/halve-dotted` | Halve selected duration (dotted) | Halve selected duration (includes dotted values) | Shift+Q |
| `command://notation/toggle-dots/1` | Augmentation dot | Toggle duration dot | ., Num+., Num+, |
| `command://notation/toggle-dots/2` | Double augmentation dot | Toggle duration dot: double |  |
| `command://notation/toggle-dots/3` | Triple augmentation dot | Toggle duration dot: triple |  |
| `command://notation/toggle-dots/4` | Quadruple augmentation dot | Toggle duration dot: quadruple |  |
| `command://notation/toggle-rest` | Rest | Toggle rest mode for the next note; outside note input, replace selected notes with rests |  |
| `command://notation/add-note/next-chord/c` | C | Enter note C | C |
| `command://notation/add-note/next-chord/d` | D | Enter note D | D |
| `command://notation/add-note/next-chord/e` | E | Enter note E | E |
| `command://notation/add-note/next-chord/f` | F | Enter note F | F |
| `command://notation/add-note/next-chord/g` | G | Enter note G | G |
| `command://notation/add-note/next-chord/a` | A | Enter note A | A |
| `command://notation/add-note/next-chord/b` | B | Enter note B | B, H |
| `command://notation/add-note/current-chord/c` | Add C to chord | Add note C to chord | Shift+C |
| `command://notation/add-note/current-chord/d` | Add D to chord | Add note D to chord | Shift+D |
| `command://notation/add-note/current-chord/e` | Add E to chord | Add note E to chord | Shift+E |
| `command://notation/add-note/current-chord/f` | Add F to chord | Add note F to chord | Shift+F |
| `command://notation/add-note/current-chord/g` | Add G to chord | Add note G to chord | Shift+G |
| `command://notation/add-note/current-chord/a` | Add A to chord | Add note A to chord | Shift+A |
| `command://notation/add-note/current-chord/b` | Add B to chord | Add note B to chord | Shift+B, Shift+H |
| `command://notation/add-note/insert-chord/c` | Insert C | Insert C | Ctrl+Shift+C |
| `command://notation/add-note/insert-chord/d` | Insert D | Insert D | Ctrl+Shift+D |
| `command://notation/add-note/insert-chord/e` | Insert E | Insert E | Ctrl+Shift+E |
| `command://notation/add-note/insert-chord/f` | Insert F | Insert F | Ctrl+Shift+F |
| `command://notation/add-note/insert-chord/g` | Insert G | Insert G | Ctrl+Shift+G |
| `command://notation/add-note/insert-chord/a` | Insert A | Insert A | Ctrl+Shift+A |
| `command://notation/add-note/insert-chord/b` | Insert B | Insert B | Ctrl+Shift+B, Ctrl+Shift+H |
| `command://notation/toggle-flat2` | Toggle double-flat | Toggle accidental: double-flat |  |
| `command://notation/toggle-flat` | Toggle flat | Toggle accidental: flat | -, Num+- |
| `command://notation/toggle-natural` | Toggle natural | Toggle accidental: natural | = |
| `command://notation/toggle-sharp` | Toggle sharp | Toggle accidental: sharp | +, Num++ |
| `command://notation/toggle-sharp2` | Toggle double-sharp | Toggle accidental: double-sharp |  |
| `command://notation/use-voice/1` | Voice 1 | Use voice 1 | Ctrl+Alt+1 |
| `command://notation/use-voice/2` | Voice 2 | Use voice 2 | Ctrl+Alt+2 |
| `command://notation/use-voice/3` | Voice 3 | Use voice 3 | Ctrl+Alt+3 |
| `command://notation/use-voice/4` | Voice 4 | Use voice 4 | Ctrl+Alt+4 |
| `command://notation/swap-voices/1-2` | Exchange voice 1-2 | Exchange voice 1-2 |  |
| `command://notation/swap-voices/1-3` | Exchange voice 1-3 | Exchange voice 1-3 |  |
| `command://notation/swap-voices/1-4` | Exchange voice 1-4 | Exchange voice 1-4 |  |
| `command://notation/swap-voices/2-3` | Exchange voice 2-3 | Exchange voice 2-3 |  |
| `command://notation/swap-voices/2-4` | Exchange voice 2-4 | Exchange voice 2-4 |  |
| `command://notation/swap-voices/3-4` | Exchange voice 3-4 | Exchange voice 3-4 |  |
| `command://notation/add-tuplet/duplet` | Duplet | Add duplet | Ctrl+2 |
| `command://notation/add-tuplet/triplet` | Triplet | Add triplet | Ctrl+3 |
| `command://notation/add-tuplet/quadruplet` | Quadruplet | Add quadruplet | Ctrl+4 |
| `command://notation/add-tuplet/quintuplet` | Quintuplet | Add quintuplet | Ctrl+5 |
| `command://notation/add-tuplet/sextuplet` | Sextuplet | Add sextuplet | Ctrl+6 |
| `command://notation/add-tuplet/septuplet` | Septuplet | Add septuplet | Ctrl+7 |
| `command://notation/add-tuplet/octuplet` | Octuplet | Add octuplet | Ctrl+8 |
| `command://notation/add-tuplet/nonuplet` | Nonuplet | Add nonuplet | Ctrl+9 |
| `command://notation/open-tuplet-configure` | Other… | Show tuplet configure |  |
| `command://notation/insert-hbox` | Insert horizontal frame | Insert horizontal frame |  |
| `command://notation/insert-vbox` | Insert vertical frame | Insert vertical frame |  |
| `command://notation/insert-textframe` | Insert text frame | Insert text frame |  |
| `command://notation/insert-fretframe` | Insert fretboard diagram legend | Insert fretboard diagram legend |  |
| `command://notation/append-hbox` | Horizontal frame | Insert horizontal frame at end of score |  |
| `command://notation/append-vbox` | Vertical frame | Insert vertical frame at end of score |  |
| `command://notation/append-textframe` | Text frame | Insert text frame at end of score |  |
| `command://notation/append-fretframe` | Fretboard diagram legend | Insert fretboard diagram legend at end of score |  |
| `command://notation/insert-measure` | Insert one measure before selection | Insert one measure before selection | Ins |
| `command://notation/append-measure` | Insert one measure at end of score | Insert one measure at end of score | Ctrl+B |
| `command://notation/insert-measures` | Insert before selection… | Insert measures before selection | Ctrl+Ins |
| `command://notation/insert-measures-after-selection` | Insert after selection… | Insert measures after selection |  |
| `command://notation/insert-measures-at-start-of-score` | Insert at start of score… | Insert measures at start of score |  |
| `command://notation/append-measures` | Insert at end of score… | Insert measures at end of score | Alt+Shift+B |
| `command://notation/add-grace-note/acciaccatura` | Acciaccatura | Add grace note: acciaccatura | /, Num+/ |
| `command://notation/add-grace-note/appoggiatura` | Appoggiatura | Add grace note: appoggiatura |  |
| `command://notation/add-grace-note/grace4` | Grace: quarter | Add grace note: quarter |  |
| `command://notation/add-grace-note/grace16` | Grace: 16th | Add grace note: 16th |  |
| `command://notation/add-grace-note/grace32` | Grace: 32nd | Add grace note: 32nd |  |
| `command://notation/add-grace-note/grace8-after` | Grace: 8th after | Add grace note: eighth after |  |
| `command://notation/add-grace-note/grace16-after` | Grace: 16th after | Add grace note: 16th after |  |
| `command://notation/add-grace-note/grace32-after` | Grace: 32nd after | Add grace note: 32nd after |  |
| `command://notation/add-interval/1` | Unison | Enter interval: unison | Alt+1 |
| `command://notation/add-interval/2` | Second above | Enter interval: second above | Alt+2 |
| `command://notation/add-interval/3` | Third above | Enter interval: third above | Alt+3 |
| `command://notation/add-interval/4` | Fourth above | Enter interval: fourth above | Alt+4 |
| `command://notation/add-interval/5` | Fifth above | Enter interval: fifth above | Alt+5 |
| `command://notation/add-interval/6` | Sixth above | Enter interval: sixth above | Alt+6 |
| `command://notation/add-interval/7` | Seventh above | Enter interval: seventh above | Alt+7 |
| `command://notation/add-interval/8` | Octave above | Enter interval: octave above | Alt+8 |
| `command://notation/add-interval/9` | Ninth above | Enter interval: ninth above | Alt+9 |
| `command://notation/add-interval/10` | Tenth above | Enter interval: tenth above | Alt+0 |
| `command://notation/add-interval/-2` | Second below | Enter interval: second below | Alt+Shift+2 |
| `command://notation/add-interval/-3` | Third below | Enter interval: third below | Alt+Shift+3 |
| `command://notation/add-interval/-4` | Fourth below | Enter interval: fourth below | Alt+Shift+4 |
| `command://notation/add-interval/-5` | Fifth below | Enter interval: fifth below | Alt+Shift+5 |
| `command://notation/add-interval/-6` | Sixth below | Enter interval: sixth below | Alt+Shift+6 |
| `command://notation/add-interval/-7` | Seventh below | Enter interval: seventh below | Alt+Shift+7 |
| `command://notation/add-interval/-8` | Octave below | Enter interval: octave below | Alt+Shift+8 |
| `command://notation/add-interval/-9` | Ninth below | Enter interval: ninth below | Alt+Shift+9 |
| `command://notation/add-interval/-10` | Tenth below | Enter interval: tenth below | Alt+Shift+0 |
| `command://notation/add-text/title` | Title | Add text: title |  |
| `command://notation/add-text/subtitle` | Subtitle | Add text: subtitle |  |
| `command://notation/add-text/composer` | Composer | Add text: composer |  |
| `command://notation/add-text/lyricist` | Lyricist | Add text: lyricist |  |
| `command://notation/add-text/part-name` | Part name | Add text: part name |  |
| `command://notation/add-text/frame` | Text | Add frame text |  |
| `command://notation/add-text/system` | System text | Add text: system text | Ctrl+Shift+T |
| `command://notation/add-text/staff` | Staff text | Add text: staff text | Ctrl+T |
| `command://notation/add-text/expression` | Expression text | Add text: expression text | Ctrl+E |
| `command://notation/add-rehearsalmark` | Rehearsal mark | Add text: rehearsal mark | Ctrl+M |
| `command://notation/add-instrument-change` | Instrument change | Add text: instrument change |  |
| `command://notation/add-fingering` | Fingering | Add text: fingering |  |
| `command://notation/add-sticking` | Sticking | Add text: sticking |  |
| `command://notation/add-chord-symbol` | Chord symbol | Add text: chord symbol | Ctrl+K |
| `command://notation/add-text/roman-numeral` | Roman numeral analysis | Add text: Roman numeral analysis |  |
| `command://notation/add-text/nashville-number` | Nashville number | Add text: Nashville number |  |
| `command://notation/add-lyrics` | Lyrics | Add text: lyrics | Ctrl+L |
| `command://notation/add-tempo` | Tempo marking | Add text: tempo marking | Alt+Shift+T |
| `command://notation/set-beam/auto` | Auto beam | Add beam: auto |  |
| `command://notation/set-beam/none` | No beam | Add beam: none |  |
| `command://notation/set-beam/begin` | Break beam left | Break beam left |  |
| `command://notation/set-beam/begin16` | Break inner beams (8th) | Break inner beams (eighth) |  |
| `command://notation/set-beam/begin32` | Break inner beams (16th) | Break inner beams (16th) |  |
| `command://notation/set-beam/mid` | Join beams | Join beams |  |
| `command://notation/add-ornament/turn` | Toggle turn | Add ornament: turn |  |
| `command://notation/add-ornament/turn-inverted` | Toggle inverted turn | Add ornament: inverted turn |  |
| `command://notation/add-ornament/turn-slash` | Toggle turn with slash | Add ornament: turn with slash |  |
| `command://notation/add-ornament/turn-up` | Toggle turn up | Add ornament: turn up |  |
| `command://notation/add-ornament/turn-inverted-up` | Toggle vertical inverted turn | Add ornament: vertical inverted turn |  |
| `command://notation/add-ornament/trill` | Toggle trill | Add ornament: trill |  |
| `command://notation/add-ornament/short-trill` | Toggle short trill | Add ornament: short trill |  |
| `command://notation/add-ornament/mordent` | Toggle mordent | Add ornament: mordent |  |
| `command://notation/add-ornament/haydn` | Toggle Haydn ornament | Add ornament: Haydn ornament |  |
| `command://notation/add-ornament/tremblement` | Toggle tremblement | Add ornament: tremblement |  |
| `command://notation/add-ornament/prall-mordent` | Toggle prall mordent | Add ornament: prall mordent |  |
| `command://notation/add-ornament/shake` | Toggle shake | Add ornament: shake |  |
| `command://notation/add-ornament/shake-muffat` | Toggle shake (Muffat) | Add ornament: shake (Muffat) |  |
| `command://notation/add-ornament/tremblement-couperin` | Toggle tremblement appuyé (Couperin) | Add ornament: tremblement appuyé (Couperin) |  |
| `command://notation/add-fret/0` | Fret 0 (TAB) | Enter TAB: fret 0 | 0, A |
| `command://notation/add-fret/1` | Fret 1 (TAB) | Enter TAB: fret 1 | 1, B |
| `command://notation/add-fret/2` | Fret 2 (TAB) | Enter TAB: fret 2 | 2, C |
| `command://notation/add-fret/3` | Fret 3 (TAB) | Enter TAB: fret 3 | 3, D |
| `command://notation/add-fret/4` | Fret 4 (TAB) | Enter TAB: fret 4 | 4, E |
| `command://notation/add-fret/5` | Fret 5 (TAB) | Enter TAB: fret 5 | 5, F |
| `command://notation/add-fret/6` | Fret 6 (TAB) | Enter TAB: fret 6 | 6, G |
| `command://notation/add-fret/7` | Fret 7 (TAB) | Enter TAB: fret 7 | 7, H |
| `command://notation/add-fret/8` | Fret 8 (TAB) | Enter TAB: fret 8 | 8, J |
| `command://notation/add-fret/9` | Fret 9 (TAB) | Enter TAB: fret 9 | 9, K |
| `command://notation/add-fret/10` | Fret 10 (TAB) | Enter TAB: fret 10 |  |
| `command://notation/add-fret/11` | Fret 11 (TAB) | Enter TAB: fret 11 |  |
| `command://notation/add-fret/12` | Fret 12 (TAB) | Enter TAB: fret 12 |  |
| `command://notation/add-fret/13` | Fret 13 (TAB) | Enter TAB: fret 13 |  |
| `command://notation/add-fret/14` | Fret 14 (TAB) | Enter TAB: fret 14 |  |
| `command://notation/edittext-advance/longa` | Advance cursor: longa (chord symbols/figured bass) | Advance cursor: longa (chord symbols/figured bass) | Ctrl+9 |
| `command://notation/edittext-advance/breve` | Advance cursor: breve (chord symbols/figured bass) | Advance cursor: breve (chord symbols/figured bass) | Ctrl+8 |
| `command://notation/edittext-advance/1` | Advance cursor: whole note (chord symbols/figured bass) | Advance cursor: whole note (chord symbols/figured bass) | Ctrl+7 |
| `command://notation/edittext-advance/2` | Advance cursor: half note (chord symbols/figured bass) | Advance cursor: half note (chord symbols/figured bass) | Ctrl+6 |
| `command://notation/edittext-advance/4` | Advance cursor: quarter note (chord symbols/figured bass) | Advance cursor: quarter note (chord symbols/figured bass) | Ctrl+5 |
| `command://notation/edittext-advance/8` | Advance cursor: eighth note (chord symbols/figured bass) | Advance cursor: eighth note (chord symbols/figured bass) | Ctrl+4 |
| `command://notation/edittext-advance/16` | Advance cursor: 16th note (chord symbols/figured bass) | Advance cursor: 16th note (chord symbols/figured bass) | Ctrl+3 |
| `command://notation/edittext-advance/32` | Advance cursor: 32nd note (chord symbols/figured bass) | Advance cursor: 32nd note (chord symbols/figured bass) | Ctrl+2 |
| `command://notation/edittext-advance/64` | Advance cursor: 64th note (chord symbols/figured bass) | Advance cursor: 64th note (chord symbols/figured bass) | Ctrl+1 |
| `command://notation/move-horizontal/right` | Move right | Go to next notation element | Right |
| `command://notation/move-horizontal/left` | Move left | Go to previous notation element | Left |
| `command://notation/move-horizontal/right-quick` | Move right quickly | Go to next notation element quickly | Ctrl+Right |
| `command://notation/move-horizontal/left-quick` | Move left quickly | Go to previous notation element quickly | Ctrl+Left |
| `command://notation/cross-staff-move/up` | Move to staff above | Move selected note/rest to staff above | Ctrl+Shift+Up |
| `command://notation/cross-staff-move/down` | Move to staff below | Move selected note/rest to staff below | Ctrl+Shift+Down |
| `command://notation/swap-chord-rest/left` | Move chord/rest left | Move chord/rest left | Shift+Left |
| `command://notation/swap-chord-rest/right` | Move chord/rest right | Move chord/rest right | Shift+Right |
| `command://notation/change-pitch/up` | Pitch up | Pitch up the current note | Up |
| `command://notation/change-pitch/down` | Pitch down | Pitch down the current note | Down |
| `command://notation/change-pitch/up-octave` | Pitch up octave | Pitch up the current note by an octave | Ctrl+Up |
| `command://notation/change-pitch/down-octave` | Pitch down octave | Pitch down the current note by an octave | Ctrl+Down |
| `command://notation/change-pitch/string-above` | String above (TAB) | Go to string above (TAB) |  |
| `command://notation/change-pitch/string-below` | String below (TAB) | Go to string below (TAB) |  |
| `command://notation/change-pitch/up-diatonic` | Diatonic pitch up | Move pitch up diatonically | Alt+Shift+Up |
| `command://notation/change-pitch/down-diatonic` | Diatonic pitch down | Move pitch down diatonically | Alt+Shift+Down |
| `command://notation/change-pitch/up-diatonic-keep-alterations` | Diatonic pitch up (keep degree alterations) | Move pitch up diatonically (keep degree alterations) |  |
| `command://notation/change-pitch/down-diatonic-keep-alterations` | Diatonic pitch down (keep degree alterations) | Move pitch down diatonically (keep degree alterations) |  |
| `command://notation/realtime-advance` | Real-time advance | Real-time advance | Enter |
| `command://notation/toggle-tie` | Tie | Add tied note | Alt++, T |
| `command://notation/add-slur` | Slur | Add slur | S |
| `command://notation/toggle-laissez-vibrer` | Laissez vibrer | Add laissez vibrer |  |
| `command://notation/toggle-articulation/marcato` | Marcato | Add articulation: marcato | Shift+O |
| `command://notation/toggle-articulation/sforzato` | Accent | Add articulation: accent | Shift+V |
| `command://notation/toggle-articulation/tenuto` | Tenuto | Add articulation: tenuto | Shift+N |
| `command://notation/toggle-articulation/staccato` | Staccato | Add articulation: staccato | Shift+S |
| `command://notation/voice-assignment/all-in-instrument` | All voices on instrument | Use all voices on instrument | Ctrl+Alt+5 |
| `command://notation/voice-assignment/all-in-staff` | All voices on staff | Use all voices on staff | Ctrl+Alt+6 |
| `command://notation/flip` | Flip direction | Flip direction | X |
| `command://notation/flip-horizontally` | Flip horizontally | Flip horizontally | Alt+X |
| `command://notation/enter-rest` | Enter rest | Enter a rest of the current duration and advance; in duration and rhythm input, toggle rest mode | 0, Num+0 |
| `command://notation/text-navigate/next-word` | Edit next word | Go to edit next notation word | Space |
| `command://notation/text-navigate/next-element` | Edit next text element | Go to edit next notation text element | Right |
| `command://notation/text-navigate/prev-element` | Edit previous text element | Go to edit previous notation text element | Left, Shift+Space, Backspace |
| `command://notation/text-navigate/next-beat` | Advance cursor: next beat (chord symbols) | Advance cursor: next beat (chord symbols) | ; |
| `command://notation/text-navigate/prev-beat` | Advance cursor: previous beat (chord symbols) | Advance cursor: previous beat (chord symbols) | : |
| `command://notation/lyrics-navigate/next-verse` | Next lyric verse | Move text/go to next lyric verse | Down |
| `command://notation/lyrics-navigate/prev-verse` | Previous lyric verse | Move text/go to previous lyric verse | Up |
| `command://notation/lyrics-navigate/next-syllable` | Next syllable | Lyrics: enter hyphen | -, Num+- |
| `command://notation/editlyrics-add-melisma` | Add extension line | Lyrics: enter extension line | _ |
| `command://notation/editlyrics-add-verse` | Add lyrics verse | Add lyrics verse | Return, Enter |
| `command://notation/toggle-visible` | Toggle visibility of elements | Toggle visibility of elements | V |
| `command://notation/toggle-snap-to/prev` | Snap to previous | Snap to previous |  |
| `command://notation/toggle-snap-to/next` | Snap to next | Snap to next |  |
| `command://notation/toggle-layout-break/system` | Add/remove system break | Add/remove system break | Return, Enter |
| `command://notation/toggle-layout-break/page` | Add/remove page break | Add/remove page break | Ctrl+Return, Ctrl+Enter |
| `command://notation/toggle-layout-break/section` | Add/remove section break | Add/remove section break |  |
| `command://notation/apply-system-lock` | Add/remove system lock | Add/remove system lock | Alt+Return, Alt+Enter |
| `command://notation/toggle-system-lock` | Lock/unlock selected system(s) | Lock/unlock selected system(s) | Alt+L |
| `command://notation/apply-page-lock` | Add/remove page lock | Add/remove page lock |  |
| `command://notation/toggle-page-lock` | Lock/unlock selected page(s) | Lock/unlock selected page(s) |  |
| `command://notation/toggle-score-lock` | Lock/unlock all systems | Lock/unlock all systems | Ctrl+Alt+L |
| `command://notation/make-into-system` | Create system from selection | Create system from selection | Alt+S |
| `command://notation/make-into-page` | Create page from selection | Create page from selection |  |
| `command://notation/move-measure-to-system/previous` | Move measure to previous system | Move measure to previous system | Alt+Up |
| `command://notation/move-measure-to-system/next` | Move measure to next system | Move measure to next system | Alt+Down |
| `command://notation/move-system-to-page/previous` | Move system to previous page | Move system to previous page |  |
| `command://notation/move-system-to-page/next` | Move system to next page | Move system to next page |  |
| `command://notation/split-measure` | Split measure before selected note/rest | Split measure before selected note/rest |  |
| `command://notation/join-measures` | Join selected measures | Join selected measures |  |
| `command://notation/open-edit-style` | Style… | Format style |  |
| `command://notation/open-page-settings` | Page settings… | Page settings |  |
| `command://notation/open-staff-properties` | Instrument / Staff properties… | Instrument / Staff properties |  |
| `command://notation/open-edit-strings` | Edit strings… | Edit strings |  |
| `command://notation/open-breaks` | Measures per system… | Measures per system |  |
| `command://notation/open-staff-text-properties` | Staff text properties… | Staff text properties |  |
| `command://notation/open-system-text-properties` | System text properties… | System text properties |  |
| `command://notation/open-measure-properties` | Measure properties… | Measure properties |  |
| `command://notation/open-transpose` | Transpose… | Transpose |  |
| `command://notation/open-parts` | Parts… | Parts |  |
| `command://notation/open-editgridsize` | Grid size… | Grid size |  |
| `command://notation/open-realizechordsymbols` | Realize chord symbols | Realize chord symbols |  |
| `command://notation/load-style` | Load style… | Load style |  |
| `command://notation/save-style` | Save style… | Save style |  |
| `command://notation/add-fretboard-diagram` | Add fretboard diagram | Add fretboard diagram |  |
| `command://notation/add-ottava/8va` | Ottava 8va alta | Add ottava 8va alta |  |
| `command://notation/add-ottava/8vb` | Ottava 8va bassa | Add ottava 8va bassa |  |
| `command://notation/add-dynamic` | Dynamic | Add dynamic | Ctrl+D |
| `command://notation/add-hairpin/crescendo` | Crescendo | Add hairpin: crescendo | &lt; |
| `command://notation/add-hairpin/diminuendo` | Diminuendo | Add hairpin: diminuendo | &gt; |
| `command://notation/change-dynamic/increase` | Increase dynamics | Increase selected dynamics | Alt+. |
| `command://notation/change-dynamic/decrease` | Decrease dynamics | Decrease selected dynamics | Alt+, |
| `command://notation/add-noteline` | Note-anchored line | Add note-anchored line |  |
| `command://notation/add-boxline` | Box (staff-attached) | Add box (staff-attached) |  |
| `command://notation/add-image` | Image | Add image |  |
| `command://notation/add-figured-bass` | Figured bass | Add text: figured bass | Ctrl+G |
| `command://notation/change-stretch/increase` | Increase layout stretch | Increase layout stretch | } |
| `command://notation/change-stretch/decrease` | Decrease layout stretch | Decrease layout stretch | { |
| `command://notation/stretch-reset` | Reset layout stretch | Reset layout stretch |  |
| `command://notation/reset-text-style-overrides` | Reset text style overrides | Reset all text style overrides to default |  |
| `command://notation/reset-beams` | Reset beams | Reset beams to default grouping |  |
| `command://notation/reset-shapes-and-positions` | Reset shapes and positions | Reset shapes and positions | Ctrl+R |
| `command://notation/reset-to-default-layout` | Reset entire score to default layout | Reset entire score to default layout |  |
| `command://notation/freeze-current-placement` | Freeze current placement | Turn off auto-place and freeze the selection’s current position | Ctrl+Alt+Shift+F |
| `command://notation/show/invisible` | Show invisible | Show/hide invisible elements |  |
| `command://notation/show/unprintable` | Show formatting | Show/hide formatting |  |
| `command://notation/show/frames` | Show frames | Show/hide frames |  |
| `command://notation/show/pageborders` | Show page margins | Show/hide page margins |  |
| `command://notation/show/soundflags` | Show sound flags | Show/hide sound flags |  |
| `command://notation/show/irregular` | Mark irregular measures | Mark irregular measures |  |
| `command://notation/toggle-concert-pitch` | Concert pitch | Toggle concert pitch |  |
| `command://notation/staff-implode-explode/explode` | Explode | Explode |  |
| `command://notation/staff-implode-explode/implode` | Implode | Implode |  |
| `command://notation/set-beam/selected-range` | Beam selected range | Beam selected range | Alt+= |
| `command://notation/add-accidental-brackets/brackets` | Add brackets to accidental | Add brackets to accidental |  |
| `command://notation/add-accidental-brackets/braces` | Add braces to element | Add braces to element |  |
| `command://notation/add-parentheses` | Add parentheses to element | Add parentheses to element | ( |
| `command://notation/edittext/fontstyle/bold` | Toggle bold | Toggle bold | Ctrl+B |
| `command://notation/edittext/fontstyle/italic` | Toggle italic | Toggle italic | Ctrl+I |
| `command://notation/edittext/fontstyle/underline` | Toggle underline | Toggle underline | Ctrl+U |
| `command://notation/edittext/fontstyle/strike` | Toggle strike | Toggle strike |  |
| `command://notation/edittext/valign/subscript` | Toggle subscript | Toggle subscript |  |
| `command://notation/edittext/valign/superscript` | Toggle superscript | Toggle superscript |  |
| `command://notation/extend-to-next-note` | Extend to next note | Extend to next note | Alt+W |
| `command://notation/remove-selected-range` | Remove selected range | Delete selected measures | Ctrl+Del, Ctrl+Backspace |
| `command://notation/remove-empty-trailing-measures` | Remove empty trailing measures | Remove empty trailing measures |  |
| `command://notation/slash-fill` | Fill with slashes | Fill with slashes |  |
| `command://notation/slash-rhythm` | Toggle rhythmic slash notation | Toggle rhythmic slash notation |  |
| `command://notation/pitch-spell` | Optimize enharmonic spelling | Optimize enharmonic spelling |  |
| `command://notation/respell-pitches/sharps` | Respell pitches with sharps | Respell pitches with sharps |  |
| `command://notation/respell-pitches/flats` | Respell pitches with flats | Respell pitches with flats |  |
| `command://notation/enharmonic-spell/both` | Change enharmonic spelling (concert and transposed pitch) | Change enharmonic spelling (concert and transposed pitch) | J |
| `command://notation/enharmonic-spell/current` | Change enharmonic spelling (current pitch mode only) | Change enharmonic spelling (current pitch mode only) | Ctrl+J |
| `command://notation/regroup-rhythms` | Regroup rhythms | Regroup rhythms |  |
| `command://notation/resequence-rehearsal-marks` | Resequence rehearsal marks | Resequence rehearsal marks |  |
| `command://notation/unroll-repeats` | Unroll repeats | Unroll repeats |  |
| `command://notation/repeat-selection` | Repeat selection | Repeat selection | R |
| `command://notation/toggle-bow/up` | Toggle up bow | Add bowing: up bow |  |
| `command://notation/toggle-bow/down` | Toggle down bow | Add bowing: down bow |  |
| `command://notation/transpose-semitone/up` | Transpose up | Transpose up a semitone |  |
| `command://notation/transpose-semitone/down` | Transpose down | Transpose down a semitone |  |
| `command://notation/toggle-mmrest` | Toggle multimeasure rests | Toggle multimeasure rests | Ctrl+Shift+M |
| `command://notation/toggle-hide-empty-staves` | Toggle empty staves | Show/hide empty staves |  |
| `command://notation/mirror-notehead` | Mirror notehead | Mirror notehead | Shift+X |
| `command://notation/add-clef/violin` | Add treble clef | Add clef: treble |  |
| `command://notation/add-clef/bass` | Add bass clef | Add clef: bass |  |
| `command://notation/set-visible/on` | Set visible | Make selected element(s) visible |  |
| `command://notation/set-visible/off` | Set invisible | Make selected element(s) invisible |  |
| `command://notation/toggle-autoplace/selection` | Toggle automatic placement for selected elements | Toggle automatic placement for selected elements |  |
| `command://notation/toggle-autoplace/all` | Toggle automatic placement for all | Toggle automatic placement for all |  |
| `command://notation/add-full-measure-rest` | Full measure rest | Insert full measure rest | Ctrl+Shift+Del, Ctrl+Shift+Backspace |
| `command://notation/enter-rest-tab` | Enter rest (TAB) | Enter a rest of the current duration and advance (TAB); in duration and rhythm input, toggle rest mode | ; |
| `command://notation/add-guitar-bend/bend` | Standard bend | Add standard bend | Alt+B |
| `command://notation/add-guitar-bend/pre-bend` | Pre-bend | Add pre-bend |  |
| `command://notation/add-guitar-bend/grace-note-bend` | Grace note bend | Add grace note bend | Ctrl+Alt+B |
| `command://notation/add-guitar-bend/slight-bend` | Slight bend | Add slight bend |  |
| `command://notation/add-guitar-bend/dive` | Dive | Add dive |  |
| `command://notation/add-guitar-bend/pre-dive` | Pre-dive | Add pre-dive |  |
| `command://notation/add-guitar-bend/dip` | Dip | Add dip |  |
| `command://notation/add-guitar-bend/scoop` | Scoop | Add scoop |  |
| `command://notation/add-hammer-on-pull-off` | Hammer-on/pull-off | Add hammer-on/pull-off | Alt+H |
| `command://notation/toggle-automation` | Automation | Toggle automation | Alt+A |
| `command://notation/select-automation-type` | Automation type | Select automation type |  |
| `command://notation/edit-element` | Edit element | Edit current element | F2, Alt+Shift+E |
| `command://notation/view/zoom-in` | Zoom in | Zoom in | Ctrl++, Ctrl+= |
| `command://notation/view/zoom-out` | Zoom out | Zoom out | Ctrl+-, Ctrl+Shift+- |
| `command://notation/view/zoom-to-100` | Zoom to 100% | Zoom to 100% | Ctrl+0 |
| `command://notation/view/zoom-to-page-width` | Zoom to page width | Zoom to page width |  |
| `command://notation/view/zoom-to-whole-page` | Zoom to whole page | Zoom to whole page |  |
| `command://notation/view/zoom-to-two-pages` | Zoom to two pages | Zoom to two pages |  |
| `command://notation/view/zoom-to-percent` | Zoom to percent | Zoom to percent |  |
| `command://notation/view/mode-page` | Page view | Display page view |  |
| `command://notation/view/mode-float` | Floating | Display floating view |  |
| `command://notation/view/mode-continuous` | Continuous view (horizontal) | Display continuous view (horizontal) |  |
| `command://notation/view/mode-single` | Continuous view (vertical) | Display continuous view (vertical) |  |
| `command://notation/view/next-screen` | Screen: Next | Jump to next screen | PgDown |
| `command://notation/view/prev-screen` | Screen: Previous | Jump to previous screen | PgUp |
| `command://notation/view/next-page` | Page: Next | Jump to next page | Ctrl+PgDown |
| `command://notation/view/prev-page` | Page: Previous | Jump to previous page | Ctrl+PgUp |
| `command://notation/view/top-of-first-page` | Page: Top of first | Jump to top of first page | Home |
| `command://notation/view/bottom-of-last-page` | Page: Bottom of last | Jump to bottom of last page | End |
| `command://notation/view/context-menu-of-selection` | Context menu of selection | Open context menu of selection | Shift+F10, Ctrl+Shift+F10 |
| `command://notation/view/show-search` | Show search | Show search | Ctrl+F |
| `command://notation/piano-keyboard/set-number-of-keys` | Piano keyboard: Set number of keys | Set number of keys for piano keyboard |  |
| `command://notation/diagnostic/view-redraw` | View redraw | Diagnostic: Redraw the view |  |
| `command://notation/diagnostic/show-element-bounding-rects` | Show element bounding rects | Diagnostic: Show element bounding rects |  |
| `command://notation/diagnostic/color-element-shapes` | Color element shapes | Diagnostic: Color element shapes |  |
| `command://notation/diagnostic/show-segment-shapes` | Show segment shapes | Diagnostic: Show segment shapes |  |
| `command://notation/diagnostic/color-segment-shapes` | Color segment shapes | Diagnostic: Color segment shapes |  |
| `command://notation/diagnostic/show-skylines` | Show Skylines | Diagnostic: Show Skylines |  |
| `command://notation/diagnostic/show-system-bounding-rects` | Show system bounding rects | Diagnostic: Show system bounding rects |  |
| `command://notation/diagnostic/show-element-masks` | Show element masks | Diagnostic: Show element masks |  |
| `command://notation/diagnostic/show-line-attach-points` | Show line attach points | Diagnostic: Show line attach points |  |
| `command://notation/diagnostic/mark-empty-staff` | Mark empty staff | Diagnostic: Mark empty staff |  |
| `command://notation/diagnostic/mark-corrupted-measures` | Mark corrupted measures | Diagnostic: Mark corrupted measures |  |
| `command://notation/diagnostic/show-gap-rests` | Show gap rests | Diagnostic: Show gap rests |  |
| `command://notation/diagnostic/show-origin-and-combined` | Show origin and combined | Diagnostic: Show origin and combined |  |
| `command://notation/diagnostic/check-for-score-corruptions` | Check for score corruptions | Diagnostic: Check for score corruptions |  |

### Playback

`src/playback/internal/playbackcommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://playback/toggle-play` | Play toggle | Toggle playback of current score | Space |
| `command://playback/play` | Play | Play the current score |  |
| `command://playback/play/selection` | Play from selection | Play from selection |  |
| `command://playback/pause` | Pause | Pause playback |  |
| `command://playback/pause/select` | Pause and select | Pause and select playback position |  |
| `command://playback/stop` | Stop | Stop playback |  |
| `command://playback/rewind` | Rewind | Rewind |  |
| `command://playback/toggle-loop` | Loop toggle | Toggle loop playback |  |
| `command://playback/set-loop/in` | Loop in | Set loop marker left |  |
| `command://playback/set-loop/out` | Loop out | Set loop marker right |  |
| `command://playback/toggle-metronome` | Metronome toggle | Toggle metronome playback |  |
| `command://playback/open-playback-setup` | Playback setup | Show playback setup |  |
| `command://playback/toggle-midi` | MIDI toggle | Toggle MIDI input |  |
| `command://playback/midi-input-pitch/written` | Written pitch | Input written pitch |  |
| `command://playback/midi-input-pitch/sounding` | Sounding pitch | Input sounding pitch |  |
| `command://playback/toggle-repeats` | Play repeats | Toggle play repeats |  |
| `command://playback/toggle-chordsymbols` | Play chord symbols | Toggle play chord symbols |  |
| `command://playback/toggle-hear-playback-when-editing` | Hear playback when editing | Toggle hear playback when editing |  |
| `command://playback/toggle-pan` | Pan score automatically | Toggle pan score automatically during playback |  |
| `command://playback/toggle-countin` | Count-in when playing | Toggle count-in when playing |  |
| `command://playback/clear-onlinesounds-cache` | Clear online sounds cache | Clear online sounds cache |  |
| `command://playback/process-onlinesounds` | Process online sounds | Process online sounds |  |
| `command://playback/reload-playback-cache` | Reload playback cache | Reload playback cache |  |
| `command://playback/toggle-mixer-section` | Toggle mixer section | Toggle mixer section |  |
| `command://playback/toggle-aux-send` | Toggle aux send | Toggle aux send |  |
| `command://playback/toggle-aux-channel` | Toggle aux channel | Toggle aux channel |  |

### Palette

`src/palette/internal/palettecommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://palette/toggle-master-palette` | Master palette… | Open master palette | Shift+F9 |
| `command://palette/toggle-special-characters` | Special characters… | Open special characters | Shift+F2 |
| `command://palette/open-time-signature-properties` | Time signature properties… | Open time signature properties |  |
| `command://palette/open-customize-kit` | Customize kit… | Open customize kit |  |
| `command://palette/search` | Palette search | Search palettes | Ctrl+F9 |
| `command://palette/apply-current-element` | Apply current palette element | Apply current palette element |  |
| `command://palette/toggle-single-click-to-open` | Single-click to open a palette | Toggle single click to open a palette |  |
| `command://palette/toggle-single-palette` | Open only one palette at a time | Toggle open only one palette at a time |  |
| `command://palette/toggle-drag-enabled` | Allow reordering palettes | Toggle allow reordering palettes by dragging |  |
| `command://palette/expand-all` | Expand all palettes | Expand all palettes |  |
| `command://palette/collapse-all` | Collapse all palettes | Collapse all palettes |  |

### Instruments

`src/instrumentsscene/internal/instrumentscommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://instruments/select` | Add/remove instruments… | Add/remove instruments | I |
| `command://instruments/change` | Select instrument… | Select instrument |  |

### Navigation

`muse/framework/ui/internal/navigationcommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://navigation/escape` | Escape | Navigate escape | Esc |
| `command://navigation/next-section` | Next section | Navigate next section | F6, &#96; |
| `command://navigation/prev-section` | Previous section | Navigate previous section | Shift+F6, ~ |
| `command://navigation/next-panel` | Next panel | Navigate next panel | Tab, Ctrl+Tab |
| `command://navigation/prev-panel` | Previous panel | Navigate previous panel | Shift+Tab, Ctrl+Shift+Tab |
| `command://navigation/next-tab` | Next tab | Navigate next tab |  |
| `command://navigation/prev-tab` | Previous tab | Navigate previous tab |  |
| `command://navigation/right` | Right | Navigate right | Right |
| `command://navigation/left` | Left | Navigate left | Left |
| `command://navigation/up` | Up | Navigate up | Up |
| `command://navigation/down` | Down | Navigate down | Down |
| `command://navigation/first-control` | First control | Navigate first control | Home |
| `command://navigation/last-control` | Last control | Navigate last control | End |
| `command://navigation/nextrow-control` | Next row control | Navigate next row control | PgDown |
| `command://navigation/prevrow-control` | Previous row control | Navigate previous row control | PgUp |
| `command://navigation/trigger-control` | Trigger control | Navigate trigger control | Return, Enter, Space |

### Dock

`muse/framework/dockwindow/internal/dockcommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://dock/restore-default-layout` | Restore default layout | Dock: Restore default layout |  |

### Workspace

`muse/framework/workspace/internal/workspacecommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://workspace/configure` | Edit workspaces… | Edit workspaces |  |
| `command://workspace/create` | Create new workspace | Create new workspace |  |

### Update

`muse/framework/update/internal/updatecommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://update/check` | Check for update | Check for update |  |

### Muse Sampler

`muse/framework/musesampler/internal/musesamplercommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://musesampler/check` | Check | Check MuseSampler |  |
| `command://musesampler/reload` | Reload | Reload MuseSampler |  |

### Diagnostics

`muse/framework/diagnostics/internal/diagnosticscommandsregister.cpp`

| id | title | description | shortcut |
| --- | --- | --- | --- |
| `command://diagnostics/save-files` | Save diagnostic files | Save diagnostic files |  |
