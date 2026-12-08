# MuseScore Studio 4.7 actions

Registered UI actions in MuseScore Studio 4.7.8 (`f40e076428`, tag `v4.7.8`).

Source is the static `UiAction` lists under `src/` of `../../../4.7/MuseScore`. Each action is one row. Plugin actions built at runtime from extension manifests are not included; only the two static extension actions are. `src/web/appshell/internal/applicationuiactions.cpp` repeats a subset of the desktop application actions for the web build and is not a second catalog.

The same rows are in [mss-4.7-actions.csv](mss-4.7-actions.csv). Column order there is `code`, `title`, `description`, `ui_context`, `sc_context`, `shortcut`, `module`.

## Fields

- **code** — `actions::ActionCode`. This is the id used by menus, toolbars, the dispatcher, and shortcut `<key>` entries.
- **title** — English source text of the action title, with the mnemonic marker removed. In source, `&` marks the mnemonic character and `&&` is a literal `&`. The value here is what `MnemonicString::qTranslatedWithoutMnemonic()` produces for the untranslated string.
- **description** — English source text of `UiAction::description`. Empty when the registration does not set one. Descriptions are not mnemonic-processed.
- **ui context** — `UiAction::uiCtx`, the `UiContext` string. It decides whether the action is available for the current page or panel. Matching is implemented in `src/context/internal/uicontextresolver.cpp`.
- **sc context** — `UiAction::scCtx`, the shortcut-context string (not the C++ constant name). It decides whether a key assigned to this action is active. `CTX_NOTATION_OPENED` and `CTX_PROJECT_OPENED` are the same string, `project-opened`. The notation-focused names alias the project-focused strings the same way.
- **shortcut** — default shortcut from `src/app/configs/data/shortcuts.xml`. Several `<seq>` values are listed in file order and separated by `, `. Six actions store a Qt standard key in `<std>` instead of a sequence; those cells use the standard-key name: `Open`, `Close`, `Save`, `Undo`, `Redo`, `Find`. The application resolves that name to the platform key binding when it loads the file. Empty when `shortcuts.xml` has no entry for the action.

`module` in the CSV is the registering module. The source file for each module is listed below.

## UI contexts

| ui context | When it is current |
| --- | --- |
| `UiCtxAny` | The action is available in every UI context. |
| `UiCtxHomeOpened` | Home page is open. |
| `UiCtxProjectOpened` | A score is open. Also matches when the score panel or Braille panel is focused, and when the context is unknown while a score is loaded. |
| `UiCtxProjectFocused` | The notation navigation panel is active. Braille focus is treated as this context when matching actions. |
| `UiCtxBrailleFocused` | The Braille panel is active. Declared, but current resolution reports `UiCtxProjectFocused` for that panel. No action in this catalog uses it. |
| `UiCtxPublishOpened` | Publish page is open. |
| `UiCtxDevToolsOpened` | DevTools page is open. |
| `UiCtxDialogOpened` | A dialog is current, except the extensions dialog. |
| `UiCtxUnknown` | Fallback when none of the pages above match. |

Actions in this catalog use only `UiCtxAny` (92), `UiCtxProjectOpened` (431), `UiCtxProjectFocused` (25). The other contexts exist in the resolver and are not set on any registered action.

## Shortcut contexts

Priority, low to high, from `ShortcutContextPriority`: `any`, `project-opened`, `not-project-focused`, `project-focused`, `notation-not-note-input-staff-tab`, `notation-note-input-staff-tab`, `notation-text-editing`. `notation-list-selection` is not in that priority list.

| sc context | C++ constants | Active when |
| --- | --- | --- |
| `any` | `CTX_ANY` | Always allowed. |
| `disabled` | `CTX_DISABLED` | Never dispatched from a shortcut. The action can still be invoked from UI. |
| `project-opened` | `CTX_PROJECT_OPENED`, `CTX_NOTATION_OPENED` | A score is open (`UiCtxProjectOpened` matches). |
| `project-focused` | `CTX_PROJECT_FOCUSED`, `CTX_NOTATION_FOCUSED` | The score surface is focused. |
| `not-project-focused` | `CTX_NOT_PROJECT_FOCUSED`, `CTX_NOT_NOTATION_FOCUSED` | The score surface is not focused. Navigation arrows use this because the score has its own navigation. The default build sets `MUSE_MODULE_UI_NAVIGATION_EXCLUDEPROJECT=ON`. |
| `notation-not-note-input-staff-tab` | `CTX_NOTATION_NOT_NOTE_INPUT_STAFF_TAB` | Score is focused, and note input is off or the staff is not a tablature staff. |
| `notation-note-input-staff-tab` | `CTX_NOTATION_NOTE_INPUT_STAFF_TAB` | Score is focused, note input is on, and the staff is tablature. |
| `notation-text-editing` | `CTX_NOTATION_TEXT_EDITING` | Score is focused and text editing has started. |
| `notation-list-selection` | `CTX_NOTATION_LIST_SELECTION` | Score is focused and the selection is not a range selection. |

## Counts

548 actions.

| module | actions | source |
| --- | ---: | --- |
| Application | 34 | `src/appshell/internal/applicationuiactions.cpp` |
| Project | 15 | `src/project/internal/projectuiactions.cpp` |
| Notation | 424 | `src/notationscene/internal/notationuiactions.cpp` |
| Playback | 21 | `src/playback/internal/playbackuiactions.cpp` |
| Palette | 6 | `src/palette/internal/paletteuiactions.cpp` |
| Instruments | 2 | `src/instrumentsscene/internal/instrumentsuiactions.cpp` |
| Navigation | 17 | `src/framework/ui/internal/navigationuiactions.cpp` |
| Workspace | 3 | `src/framework/workspace/internal/workspaceuiactions.cpp` |
| Extensions | 2 | `src/framework/extensions/internal/extensionsuiactions.cpp` |
| Update | 1 | `src/framework/update/internal/updateuiactions.cpp` |
| Muse Sampler | 2 | `src/framework/musesampler/internal/musesampleruiactions.cpp` |
| VST | 2 | `src/framework/vst/internal/vstuiactions.cpp` |
| Audio | 3 | `src/framework/audio/main/internal/audiouiactions.cpp` |
| Multi-windows | 1 | `src/framework/multiwindows/internal/multiwindowsuiactions.cpp` |
| Diagnostics | 14 | `src/framework/diagnostics/internal/diagnosticsactions.cpp` |
| Autobot | 1 | `src/framework/autobot/internal/autobotactions.cpp` |

## Aliases

Application registers generic edit actions whose `children` list delegates to the notation action with the same verb. Both codes are real actions with their own contexts.

| code | delegates to |
| --- | --- |
| `action://copy` | `action://notation/copy` |
| `action://cut` | `action://notation/cut` |
| `action://paste` | `action://notation/paste` |
| `action://undo` | `action://notation/undo` |
| `action://redo` | `action://notation/redo` |
| `action://delete` | `action://notation/delete` |
| `action://cancel` | `action://notation/cancel` |

## Actions

### Application

`src/appshell/internal/applicationuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `quit` | Quit | Quit | `UiCtxAny` | `any` | Ctrl+Q |
| `restart` | Restart |  | `UiCtxAny` | `any` |  |
| `fullscreen` | Full screen | Full screen | `UiCtxAny` | `any` | F11 |
| `about-musescore` | About MuseScore Studio… |  | `UiCtxAny` | `any` |  |
| `about-qt` | About Qt… |  | `UiCtxAny` | `any` |  |
| `about-musicxml` | About MusicXML… |  | `UiCtxAny` | `any` |  |
| `online-handbook` | Online handbook | Open online handbook | `UiCtxAny` | `any` |  |
| `ask-help` | Ask for help |  | `UiCtxAny` | `any` |  |
| `accessibility-statement` | Accessibility statement |  | `UiCtxAny` | `any` |  |
| `revert-factory` | Revert to factory settings | Revert to factory settings | `UiCtxAny` | `any` |  |
| `dock-restore-default-layout` | Restore the default layout | Restore the default layout | `UiCtxAny` | `any` |  |
| `toggle-transport` | Playback controls | Show/hide playback controls | `UiCtxProjectOpened` | `project-opened` |  |
| `toggle-noteinput` | Note input | Show/hide note input toolbar | `UiCtxProjectOpened` | `any` |  |
| `toggle-palettes` | Palettes | Show/hide palettes | `UiCtxProjectOpened` | `any` | F9 |
| `toggle-instruments` | Layout | Show/hide layout panel | `UiCtxProjectOpened` | `any` | F7 |
| `inspector` | Properties | Show/hide properties | `UiCtxProjectOpened` | `any` | F8 |
| `toggle-selection-filter` | Selection filter | Show/hide selection filter | `UiCtxProjectOpened` | `project-opened` |  |
| `toggle-undo-history-panel` | History | Show/hide undo history | `UiCtxProjectOpened` | `project-opened` |  |
| `toggle-navigator` | Navigator | Show/hide navigator | `UiCtxProjectOpened` | `any` |  |
| `toggle-braille-panel` | Braille | Show/hide braille panel | `UiCtxProjectOpened` | `any` | Alt+F11 |
| `toggle-timeline` | Timeline | Show/hide timeline | `UiCtxProjectOpened` | `any` | F12 |
| `toggle-mixer` | Mixer | Show/hide mixer | `UiCtxProjectOpened` | `any` | F10 |
| `toggle-piano-keyboard` | Piano keyboard | Show/hide piano keyboard | `UiCtxProjectOpened` | `any` | P |
| `toggle-percussion-panel` | Percussion | Show/hide percussion panel | `UiCtxProjectOpened` | `project-opened` | O |
| `toggle-scorecmp-tool` | Score comparison tool |  | `UiCtxProjectOpened` | `project-opened` |  |
| `toggle-statusbar` | Status bar | Show/hide status bar | `UiCtxProjectOpened` | `project-opened` |  |
| `preference-dialog` | Preferences… | Preferences | `UiCtxAny` | `any` |  |
| `action://copy` | Copy | Copy | `UiCtxAny` | `any` | Ctrl+C |
| `action://cut` | Cut | Cut | `UiCtxAny` | `any` | Ctrl+X |
| `action://paste` | Paste | Paste | `UiCtxAny` | `any` | Ctrl+V |
| `action://undo` | Undo | Undo | `UiCtxAny` | `any` | Undo |
| `action://redo` | Redo | Redo | `UiCtxAny` | `any` | Redo |
| `action://delete` | Delete | Delete | `UiCtxAny` | `any` | Del, Backspace |
| `action://cancel` |  |  | `UiCtxAny` | `any` | Esc |

### Project

`src/project/internal/projectuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `file-open` | Open… | Open | `UiCtxAny` | `any` | Open |
| `file-new` | New… | New | `UiCtxAny` | `any` | Ctrl+N |
| `file-close` | Close | Close | `UiCtxAny` | `any` | Close |
| `file-save` | Save | Save | `UiCtxAny` | `any` | Save |
| `file-save-as` | Save as… | Save as | `UiCtxAny` | `any` | Ctrl+Shift+S |
| `file-save-a-copy` | Save a copy… | Save a copy | `UiCtxAny` | `any` |  |
| `file-save-selection` | Save selection… | Save selection | `UiCtxAny` | `any` |  |
| `file-save-to-cloud` | Save to cloud… | Save to cloud | `UiCtxAny` | `any` |  |
| `file-publish` | Publish to MuseScore.com… | Publish to MuseScore.com | `UiCtxAny` | `any` |  |
| `file-share-audio` | Share on Audio.com… | Share on Audio.com | `UiCtxAny` | `any` |  |
| `file-export` | Export… | Export | `UiCtxAny` | `any` |  |
| `file-convert-to-score` | Convert file… | Convert file | `UiCtxAny` | `any` |  |
| `project-properties` | Project properties… | Project properties | `UiCtxAny` | `any` |  |
| `print` | Print… | Print | `UiCtxAny` | `any` | Ctrl+P |
| `clear-recent` | Clear list of recent files | Clear list of recent files | `UiCtxAny` | `any` |  |

### Notation

`src/notationscene/internal/notationuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `action://notation/copy` | Copy | Copy | `UiCtxProjectOpened` | `disabled` |  |
| `action://notation/cut` | Cut | Cut | `UiCtxProjectOpened` | `disabled` |  |
| `action://notation/paste` | Paste | Paste | `UiCtxProjectOpened` | `disabled` |  |
| `action://notation/delete` | Delete | Delete | `UiCtxProjectOpened` | `disabled` |  |
| `action://notation/cancel` |  |  | `UiCtxProjectOpened` | `disabled` |  |
| `put-note` | Put note |  | `UiCtxProjectOpened` | `project-opened` |  |
| `remove-note` | Remove note |  | `UiCtxProjectOpened` | `project-opened` |  |
| `next-element` | Next element | Select next element in score | `UiCtxProjectOpened` | `project-focused` | Alt+Right |
| `prev-element` | Previous element | Select previous element in score | `UiCtxProjectOpened` | `project-focused` | Alt+Left |
| `notation-move-right` | Next chord / Shift text right | Select next chord / move text right | `UiCtxProjectOpened` | `project-focused` | Right |
| `notation-move-left` | Previous chord / Shift text left | Select previous chord / move text left | `UiCtxProjectOpened` | `project-focused` | Left |
| `notation-move-right-quickly` | Next measure / Shift text right quickly | Go to next measure / move text right quickly | `UiCtxProjectOpened` | `project-focused` | Ctrl+Right |
| `notation-move-left-quickly` | Previous measure / Shift text left quickly | Go to previous measure / move text left quickly | `UiCtxProjectOpened` | `project-focused` | Ctrl+Left |
| `up-chord` | Up note in chord | Select note/rest above | `UiCtxProjectOpened` | `notation-list-selection` | Alt+Up |
| `down-chord` | Down note in chord | Select note/rest below | `UiCtxProjectOpened` | `notation-list-selection` | Alt+Down |
| `top-chord` | Top note in chord | Select top note in chord | `UiCtxProjectOpened` | `project-focused` | Ctrl+Alt+Up |
| `bottom-chord` | Bottom note in chord | Select bottom note in chord | `UiCtxProjectOpened` | `project-focused` | Ctrl+Alt+Down |
| `first-element` | First element | Go to first element in score | `UiCtxProjectOpened` | `project-focused` | Ctrl+Home |
| `last-element` | Last element | Go to last element in score | `UiCtxProjectOpened` | `project-focused` | Ctrl+End |
| `move-up` | Move to staff above | Move selected note/rest to staff above | `UiCtxProjectOpened` | `project-focused` | Ctrl+Shift+Up |
| `move-down` | Move to staff below | Move selected note/rest to staff below | `UiCtxProjectOpened` | `project-focused` | Ctrl+Shift+Down |
| `next-track` | Next staff or voice | Go to next staff or voice | `UiCtxProjectOpened` | `project-focused` |  |
| `prev-track` | Previous staff or voice | Go to previous staff or voice | `UiCtxProjectOpened` | `project-focused` |  |
| `next-frame` | Next frame | Go to next frame | `UiCtxProjectOpened` | `project-focused` |  |
| `prev-frame` | Previous frame | Go to previous frame | `UiCtxProjectOpened` | `project-focused` |  |
| `next-system` | Next system | Go to next system | `UiCtxProjectOpened` | `project-focused` |  |
| `prev-system` | Previous system | Go to previous system | `UiCtxProjectOpened` | `project-focused` |  |
| `select-next-chord` | Add next chord to selection | Add to selection: next note/rest | `UiCtxProjectOpened` | `project-opened` | Shift+Right |
| `select-prev-chord` | Add previous chord to selection | Add to selection: previous note/rest | `UiCtxProjectOpened` | `project-opened` | Shift+Left |
| `move-left` | Move chord/rest left | Move chord/rest left | `UiCtxProjectOpened` | `project-focused` | Shift+Left |
| `move-right` | Move chord/rest right | Move chord/rest right | `UiCtxProjectOpened` | `project-focused` | Shift+Right |
| `toggle-snap-to-previous` | Snap to previous | Snap to previous | `UiCtxProjectOpened` | `project-opened` |  |
| `toggle-snap-to-next` | Snap to next | Snap to next | `UiCtxProjectOpened` | `project-opened` |  |
| `pitch-up` | Up | Move pitch/selection up | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | Up |
| `pitch-down` | Down | Move pitch/selection down | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | Down |
| `pitch-down-octave` | Down octave | Move pitch down an octave | `UiCtxProjectOpened` | `project-focused` | Ctrl+Down |
| `pitch-up-octave` | Up octave | Move pitch up an octave | `UiCtxProjectOpened` | `project-focused` | Ctrl+Up |
| `double-duration` | Double duration | Double selected duration | `UiCtxProjectOpened` | `project-opened` | W |
| `half-duration` | Halve duration | Halve selected duration | `UiCtxProjectOpened` | `project-opened` | Q |
| `inc-duration-dotted` | Double selected duration (dotted) | Double selected duration (includes dotted values) | `UiCtxProjectOpened` | `project-opened` | Shift+W |
| `dec-duration-dotted` | Halve selected duration (dotted) | Halve selected duration (includes dotted values) | `UiCtxProjectOpened` | `project-opened` | Shift+Q |
| `notation-paste-half` | Paste half duration | Paste half duration | `UiCtxProjectOpened` | `project-focused` | Ctrl+Shift+Q |
| `notation-paste-double` | Paste double duration | Paste double duration | `UiCtxProjectOpened` | `project-focused` | Ctrl+Shift+W |
| `notation-paste-special` | Paste special | Paste special | `UiCtxProjectOpened` | `project-opened` |  |
| `notation-swap` | Swap with clipboard | Copy/paste: swap with clipboard | `UiCtxProjectOpened` | `project-focused` | Ctrl+Shift+X |
| `toggle-visible` | Toggle visibility of elements | Toggle visibility of elements | `UiCtxProjectOpened` | `project-opened` | V |
| `notation-select-all` | Select all | Select all | `UiCtxProjectOpened` | `project-opened` | Ctrl+A |
| `notation-select-section` | Select section | Select section | `UiCtxProjectOpened` | `project-opened` |  |
| `select-similar` | Similar | Select similar elements | `UiCtxProjectOpened` | `project-opened` |  |
| `select-similar-staff` | Similar on this staff | Select similar elements on the same staff | `UiCtxProjectOpened` | `project-opened` |  |
| `select-similar-range` | Similar in this range | Select similar elements in the selected range | `UiCtxProjectOpened` | `project-opened` |  |
| `select-dialog` | More… | Select similar elements with more options | `UiCtxProjectOpened` | `project-opened` |  |
| `edit-style` | Style… | Format style | `UiCtxProjectOpened` | `project-opened` |  |
| `page-settings` | Page settings… | Page settings | `UiCtxProjectOpened` | `project-opened` |  |
| `load-style` | Load style… | Load style | `UiCtxProjectOpened` | `project-opened` |  |
| `save-style` | Save style… | Save style | `UiCtxProjectOpened` | `project-opened` |  |
| `transpose` | Transpose… | Transpose | `UiCtxProjectOpened` | `project-opened` |  |
| `explode` | Explode | Explode | `UiCtxProjectOpened` | `project-opened` |  |
| `implode` | Implode | Implode | `UiCtxProjectOpened` | `project-opened` |  |
| `add-fretboard-diagram` | Add fretboard diagram | Add fretboard diagram | `UiCtxProjectOpened` | `project-focused` |  |
| `realize-chord-symbols` | Realize chord symbols | Realize chord symbols | `UiCtxProjectOpened` | `project-opened` |  |
| `extend-to-next-note` | Extend to next note | Extend to next note | `UiCtxProjectOpened` | `project-opened` | Alt+W |
| `time-delete` | Remove selected range | Delete selected measures | `UiCtxProjectOpened` | `project-opened` | Ctrl+Del, Ctrl+Backspace |
| `slash-fill` | Fill with slashes | Fill with slashes | `UiCtxProjectOpened` | `project-opened` |  |
| `slash-rhythm` | Toggle rhythmic slash notation | Toggle rhythmic slash notation | `UiCtxProjectOpened` | `project-opened` |  |
| `pitch-spell` | Optimize enharmonic spelling | Optimize enharmonic spelling | `UiCtxProjectOpened` | `project-opened` |  |
| `pitch-spell-sharps` | Respell pitches with sharps | Respell pitches with sharps | `UiCtxProjectOpened` | `project-opened` |  |
| `pitch-spell-flats` | Respell pitches with flats | Respell pitches with flats | `UiCtxProjectOpened` | `project-opened` |  |
| `reset-groupings` | Regroup rhythms | Regroup rhythms | `UiCtxProjectOpened` | `project-opened` |  |
| `resequence-rehearsal-marks` | Resequence rehearsal marks | Resequence rehearsal marks | `UiCtxProjectOpened` | `project-opened` |  |
| `unroll-repeats` | Unroll repeats | Unroll repeats | `UiCtxProjectOpened` | `project-opened` |  |
| `copy-lyrics-to-clipboard` | Copy lyrics to clipboard | Copy lyrics | `UiCtxProjectOpened` | `project-opened` |  |
| `del-empty-measures` | Remove empty trailing measures | Remove empty trailing measures | `UiCtxProjectOpened` | `project-opened` |  |
| `parts` | Parts | Manage parts | `UiCtxProjectOpened` | `project-opened` |  |
| `view-mode-page` | Page view | Display page view | `UiCtxProjectOpened` | `project-opened` |  |
| `view-mode-float` | Floating | Floating | `UiCtxProjectOpened` | `project-opened` |  |
| `view-mode-continuous` | Continuous view (horizontal) | Display continuous view (horizontal) | `UiCtxProjectOpened` | `project-opened` |  |
| `view-mode-single` | Continuous view (vertical) | Display continuous view (vertical) | `UiCtxProjectOpened` | `project-opened` |  |
| `find` | Find / Go to | Find / Go to | `UiCtxProjectOpened` | `project-opened` | Find |
| `staff-properties` | Staff/Part properties… | Staff/Part properties | `UiCtxProjectOpened` | `project-opened` |  |
| `staff-text-properties` | Staff text properties… | Staff text properties | `UiCtxProjectOpened` | `project-opened` |  |
| `system-text-properties` | System text properties… | System text properties | `UiCtxProjectOpened` | `project-opened` |  |
| `measure-properties` | Measure properties… | Measure properties | `UiCtxProjectOpened` | `project-opened` |  |
| `measures-per-system` | Measures per system… | Measures per system | `UiCtxProjectOpened` | `project-opened` |  |
| `voice-x12` | Exchange voice 1-2 | Exchange voice 1-2 | `UiCtxProjectOpened` | `project-opened` |  |
| `voice-x13` | Exchange voice 1-3 | Exchange voice 1-3 | `UiCtxProjectOpened` | `project-opened` |  |
| `voice-x14` | Exchange voice 1-4 | Exchange voice 1-4 | `UiCtxProjectOpened` | `project-opened` |  |
| `voice-x23` | Exchange voice 2-3 | Exchange voice 2-3 | `UiCtxProjectOpened` | `project-opened` |  |
| `voice-x24` | Exchange voice 2-4 | Exchange voice 2-4 | `UiCtxProjectOpened` | `project-opened` |  |
| `voice-x34` | Exchange voice 3-4 | Exchange voice 3-4 | `UiCtxProjectOpened` | `project-opened` |  |
| `system-break` | Add/remove system break | Add/remove system break | `UiCtxProjectOpened` | `project-focused` | Return, Enter |
| `page-break` | Add/remove page break | Add/remove page break | `UiCtxProjectOpened` | `project-opened` | Ctrl+Return, Ctrl+Enter |
| `apply-system-lock` | Add/remove system lock | Add/remove system lock | `UiCtxProjectOpened` | `project-focused` | Alt+Return, Alt+Enter |
| `move-measure-to-prev-system` | Move measure to previous system | Move measure to previous system | `UiCtxProjectOpened` | `project-focused` | Alt+Up |
| `move-measure-to-next-system` | Move measure to next system | Move measure to next system | `UiCtxProjectOpened` | `project-focused` | Alt+Down |
| `make-into-system` | Create system from selection | Create system from selection | `UiCtxProjectOpened` | `project-focused` | Alt+S |
| `section-break` | Add/remove section break | Add/remove section break | `UiCtxProjectOpened` | `project-opened` |  |
| `split-measure` | Split measure before selected note/rest | Split measure before selected note/rest | `UiCtxProjectOpened` | `project-opened` |  |
| `join-measures` | Join selected measures | Join selected measures | `UiCtxProjectOpened` | `project-opened` |  |
| `insert-measure` | Insert one measure before selection | Insert one measure before selection | `UiCtxProjectOpened` | `project-opened` | Ins |
| `insert-measures` | Insert before selection… | Insert measures before selection | `UiCtxProjectOpened` | `project-opened` | Ctrl+Ins |
| `insert-measures-after-selection` | Insert after selection… | Insert measures after selection | `UiCtxProjectOpened` | `project-opened` |  |
| `insert-measures-at-start-of-score` | Insert at start of score… | Insert measures at start of score | `UiCtxProjectOpened` | `project-opened` |  |
| `append-measure` | Insert one measure at end of score | Insert one measure at end of score | `UiCtxProjectOpened` | `project-opened` | Ctrl+B |
| `append-measures` | Insert at end of score… | Insert measures at end of score | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+B |
| `insert-hbox` | Insert horizontal frame | Insert horizontal frame | `UiCtxProjectOpened` | `project-opened` |  |
| `insert-vbox` | Insert vertical frame | Insert vertical frame | `UiCtxProjectOpened` | `project-opened` |  |
| `insert-textframe` | Insert text frame | Insert text frame | `UiCtxProjectOpened` | `project-opened` |  |
| `insert-fretframe` | Insert fretboard diagram legend | Insert fretboard diagram legend | `UiCtxProjectOpened` | `project-opened` |  |
| `append-hbox` | Horizontal frame | Insert horizontal frame at end of score | `UiCtxProjectOpened` | `project-opened` |  |
| `append-vbox` | Vertical frame | Insert vertical frame at end of score | `UiCtxProjectOpened` | `project-opened` |  |
| `append-textframe` | Text frame | Insert text frame at end of score | `UiCtxProjectOpened` | `project-opened` |  |
| `append-fretframe` | Fretboard diagram legend | Insert fretboard diagram legend at end of score | `UiCtxProjectOpened` | `project-opened` |  |
| `acciaccatura` | Acciaccatura | Add grace note: acciaccatura | `UiCtxProjectOpened` | `project-opened` | /, Num+/ |
| `appoggiatura` | Appoggiatura | Add grace note: appoggiatura | `UiCtxProjectOpened` | `project-opened` |  |
| `grace4` | Grace: quarter | Add grace note: quarter | `UiCtxProjectOpened` | `project-opened` |  |
| `grace16` | Grace: 16th | Add grace note: 16th | `UiCtxProjectOpened` | `project-opened` |  |
| `grace32` | Grace: 32nd | Add grace note: 32nd | `UiCtxProjectOpened` | `project-opened` |  |
| `grace8after` | Grace: 8th after | Add grace note: eighth after | `UiCtxProjectOpened` | `project-opened` |  |
| `grace16after` | Grace: 16th after | Add grace note: 16th after | `UiCtxProjectOpened` | `project-opened` |  |
| `grace32after` | Grace: 32nd after | Add grace note: 32nd after | `UiCtxProjectOpened` | `project-opened` |  |
| `beam-auto` | Auto beam | Auto beam | `UiCtxProjectOpened` | `project-opened` |  |
| `beam-none` | No beam | No beam | `UiCtxProjectOpened` | `project-opened` |  |
| `beam-break-left` | Break beam left | Break beam left | `UiCtxProjectOpened` | `project-opened` |  |
| `beam-break-inner-8th` | Break inner beams (8th) | Break inner beams (eighth) | `UiCtxProjectOpened` | `project-opened` |  |
| `beam-break-inner-16th` | Break inner beams (16th) | Break inner beams (16th) | `UiCtxProjectOpened` | `project-opened` |  |
| `beam-join` | Join beams | Join beams | `UiCtxProjectOpened` | `project-opened` |  |
| `beam-feathered-decelerate` | Feathered beam, decelerate | Add feathered beam: decelerate | `UiCtxProjectOpened` | `project-opened` |  |
| `beam-feathered-accelerate` | Feathered beam, accelerate | Add feathered beam: accelerate | `UiCtxProjectOpened` | `project-opened` |  |
| `add-brackets` | Add brackets to accidental | Add brackets to accidental | `UiCtxProjectOpened` | `project-opened` |  |
| `add-braces` | Add braces to element | Add braces to element | `UiCtxProjectOpened` | `project-opened` |  |
| `add-parentheses` | Add parentheses to element | Add parentheses to element | `UiCtxProjectOpened` | `project-opened` | Shift+9 |
| `interval1` | Unison | Enter interval: unison | `UiCtxProjectOpened` | `project-opened` | Alt+1 |
| `interval2` | Second above | Enter interval: second above | `UiCtxProjectOpened` | `project-opened` | Alt+2 |
| `interval3` | Third above | Enter interval: third above | `UiCtxProjectOpened` | `project-opened` | Alt+3 |
| `interval4` | Fourth above | Enter interval: fourth above | `UiCtxProjectOpened` | `project-opened` | Alt+4 |
| `interval5` | Fifth above | Enter interval: fifth above | `UiCtxProjectOpened` | `project-opened` | Alt+5 |
| `interval6` | Sixth above | Enter interval: sixth above | `UiCtxProjectOpened` | `project-opened` | Alt+6 |
| `interval7` | Seventh above | Enter interval: seventh above | `UiCtxProjectOpened` | `project-opened` | Alt+7 |
| `interval8` | Octave above | Enter interval: octave above | `UiCtxProjectOpened` | `project-opened` | Alt+8 |
| `interval9` | Ninth above | Enter interval: ninth above | `UiCtxProjectOpened` | `project-opened` | Alt+9 |
| `interval10` | Tenth above | Enter interval: tenth above | `UiCtxProjectOpened` | `project-opened` | Alt+0 |
| `interval-2` | Second below | Enter interval: second below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+2 |
| `interval-3` | Third below | Enter interval: third below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+3 |
| `interval-4` | Fourth below | Enter interval: fourth below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+4 |
| `interval-5` | Fifth below | Enter interval: fifth below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+5 |
| `interval-6` | Sixth below | Enter interval: sixth below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+6 |
| `interval-7` | Seventh below | Enter interval: seventh below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+7 |
| `interval-8` | Octave below | Enter interval: octave below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+8 |
| `interval-9` | Ninth below | Enter interval: ninth below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+9 |
| `interval-10` | Tenth below | Enter interval: tenth below | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+0 |
| `note-c` | C | Enter note C | `UiCtxProjectOpened` | `project-opened` | C |
| `note-d` | D | Enter note D | `UiCtxProjectOpened` | `project-opened` | D |
| `note-e` | E | Enter note E | `UiCtxProjectOpened` | `project-opened` | E |
| `note-f` | F | Enter note F | `UiCtxProjectOpened` | `project-opened` | F |
| `note-g` | G | Enter note G | `UiCtxProjectOpened` | `project-opened` | G |
| `note-a` | A | Enter note A | `UiCtxProjectOpened` | `project-opened` | A |
| `note-b` | B | Enter note B | `UiCtxProjectOpened` | `project-opened` | B, H |
| `chord-c` | Add C to chord | Add note C to chord | `UiCtxProjectOpened` | `project-opened` | Shift+C |
| `chord-d` | Add D to chord | Add note D to chord | `UiCtxProjectOpened` | `project-opened` | Shift+D |
| `chord-e` | Add E to chord | Add note E to chord | `UiCtxProjectOpened` | `project-opened` | Shift+E |
| `chord-f` | Add F to chord | Add note F to chord | `UiCtxProjectOpened` | `project-opened` | Shift+F |
| `chord-g` | Add G to chord | Add note G to chord | `UiCtxProjectOpened` | `project-opened` | Shift+G |
| `chord-a` | Add A to chord | Add note A to chord | `UiCtxProjectOpened` | `project-opened` | Shift+A |
| `chord-b` | Add B to chord | Add note B to chord | `UiCtxProjectOpened` | `project-opened` | Shift+B, Shift+H |
| `insert-c` | Insert C |  | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+C |
| `insert-d` | Insert D |  | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+D |
| `insert-e` | Insert E |  | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+E |
| `insert-f` | Insert F |  | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+F |
| `insert-g` | Insert G |  | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+G |
| `insert-a` | Insert A |  | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+A |
| `insert-b` | Insert B |  | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+B, Ctrl+Shift+H |
| `rest` | Rest | Enter rest | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 0, Num+0 |
| `rest-TAB` | Rest (TAB) | Enter rest (TAB) | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | ; |
| `fret-0` | Fret 0 (TAB) | Enter TAB: fret 0 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 0, A |
| `fret-1` | Fret 1 (TAB) | Enter TAB: fret 1 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 1, B |
| `fret-2` | Fret 2 (TAB) | Enter TAB: fret 2 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 2, C |
| `fret-3` | Fret 3 (TAB) | Enter TAB: fret 3 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 3, D |
| `fret-4` | Fret 4 (TAB) | Enter TAB: fret 4 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 4, E |
| `fret-5` | Fret 5 (TAB) | Enter TAB: fret 5 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 5, F |
| `fret-6` | Fret 6 (TAB) | Enter TAB: fret 6 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 6, G |
| `fret-7` | Fret 7 (TAB) | Enter TAB: fret 7 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 7, H |
| `fret-8` | Fret 8 (TAB) | Enter TAB: fret 8 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 8, J |
| `fret-9` | Fret 9 (TAB) | Enter TAB: fret 9 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | 9, K |
| `fret-10` | Fret 10 (TAB) | Enter TAB: fret 10 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` |  |
| `fret-11` | Fret 11 (TAB) | Enter TAB: fret 11 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` |  |
| `fret-12` | Fret 12 (TAB) | Enter TAB: fret 12 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` |  |
| `fret-13` | Fret 13 (TAB) | Enter TAB: fret 13 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` |  |
| `fret-14` | Fret 14 (TAB) | Enter TAB: fret 14 | `UiCtxProjectOpened` | `notation-note-input-staff-tab` |  |
| `add-8va` | Ottava 8va alta | Add ottava 8va alta | `UiCtxProjectOpened` | `project-opened` |  |
| `add-8vb` | Ottava 8va bassa | Add ottava 8va bassa | `UiCtxProjectOpened` | `project-opened` |  |
| `add-dynamic` | Dynamic | Add dynamic | `UiCtxProjectOpened` | `project-opened` | Ctrl+D |
| `add-hairpin` | Crescendo | Add hairpin: crescendo | `UiCtxProjectOpened` | `project-opened` | Shift+, |
| `add-hairpin-reverse` | Diminuendo | Add hairpin: diminuendo | `UiCtxProjectOpened` | `project-opened` | Shift+. |
| `add-noteline` | Note-anchored line | Add note-anchored line | `UiCtxProjectOpened` | `project-opened` |  |
| `chord-tie` | Add tied note to chord |  | `UiCtxProjectOpened` | `project-opened` | Alt++ |
| `add-image` | Image |  | `UiCtxProjectOpened` | `project-focused` |  |
| `title-text` | Title | Add text: title | `UiCtxProjectOpened` | `project-opened` |  |
| `subtitle-text` | Subtitle | Add text: subtitle | `UiCtxProjectOpened` | `project-opened` |  |
| `composer-text` | Composer | Add text: composer | `UiCtxProjectOpened` | `project-opened` |  |
| `poet-text` | Lyricist | Add text: lyricist | `UiCtxProjectOpened` | `project-opened` |  |
| `part-text` | Part name | Add text: part name | `UiCtxProjectOpened` | `project-opened` |  |
| `frame-text` | Text | Add frame text | `UiCtxProjectOpened` | `project-opened` |  |
| `system-text` | System text | Add text: system text | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+T |
| `staff-text` | Staff text | Add text: staff text | `UiCtxProjectOpened` | `project-opened` | Ctrl+T |
| `expression-text` | Expression text | Add text: expression text | `UiCtxProjectOpened` | `project-opened` | Ctrl+E |
| `rehearsalmark-text` | Rehearsal mark | Add text: rehearsal mark | `UiCtxProjectOpened` | `project-opened` | Ctrl+M |
| `instrument-change-text` | Instrument change | Add text: instrument change | `UiCtxProjectOpened` | `project-opened` |  |
| `fingering-text` | Fingering | Add text: fingering | `UiCtxProjectOpened` | `project-opened` |  |
| `sticking-text` | Sticking | Add text: sticking | `UiCtxProjectOpened` | `project-opened` |  |
| `chord-text` | Chord symbol | Add text: chord symbol | `UiCtxProjectOpened` | `project-opened` | Ctrl+K |
| `roman-numeral-text` | Roman numeral analysis | Add text: Roman numeral analysis | `UiCtxProjectOpened` | `project-opened` |  |
| `nashville-number-text` | Nashville number | Add text: Nashville number | `UiCtxProjectOpened` | `project-opened` |  |
| `lyrics` | Lyrics | Add text: lyrics | `UiCtxProjectOpened` | `project-opened` | Ctrl+L |
| `figured-bass` | Figured bass | Add text: figured bass | `UiCtxProjectOpened` | `project-opened` | Ctrl+G |
| `tempo` | Tempo marking | Add text: tempo marking | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+T |
| `duplet` | Duplet | Enter tuplet: duplet | `UiCtxProjectOpened` | `project-focused` | Ctrl+2 |
| `triplet` | Triplet | Enter tuplet: triplet | `UiCtxProjectOpened` | `project-focused` | Ctrl+3 |
| `quadruplet` | Quadruplet | Enter tuplet: quadruplet | `UiCtxProjectOpened` | `project-focused` | Ctrl+4 |
| `quintuplet` | Quintuplet | Enter tuplet: quintuplet | `UiCtxProjectOpened` | `project-focused` | Ctrl+5 |
| `sextuplet` | Sextuplet | Enter tuplet: sextuplet | `UiCtxProjectOpened` | `project-focused` | Ctrl+6 |
| `septuplet` | Septuplet | Enter tuplet: septuplet | `UiCtxProjectOpened` | `project-focused` | Ctrl+7 |
| `octuplet` | Octuplet | Enter tuplet: octuplet | `UiCtxProjectOpened` | `project-focused` | Ctrl+8 |
| `nonuplet` | Nonuplet | Enter tuplet: nonuplet | `UiCtxProjectOpened` | `project-focused` | Ctrl+9 |
| `tuplet-dialog` | Other… | Enter tuplet: other | `UiCtxProjectOpened` | `project-focused` |  |
| `stretch-` | Decrease layout stretch | Decrease layout stretch | `UiCtxProjectOpened` | `project-opened` | { |
| `stretch+` | Increase layout stretch | Increase layout stretch | `UiCtxProjectOpened` | `project-opened` | } |
| `reset-stretch` | Reset layout stretch | Reset layout stretch | `UiCtxProjectOpened` | `project-opened` |  |
| `reset-text-style-overrides` | Reset text style overrides | Reset all text style overrides to default | `UiCtxProjectOpened` | `project-opened` |  |
| `reset-beammode` | Reset beams | Reset beams to default grouping | `UiCtxProjectOpened` | `project-opened` |  |
| `reset` | Reset shapes and positions | Reset shapes and positions | `UiCtxProjectOpened` | `project-opened` | Ctrl+R |
| `reset-to-default-layout` | Reset entire score to default layout | Reset entire score to default layout | `UiCtxProjectOpened` | `project-opened` |  |
| `zoomin` | Zoom in | Zoom in | `UiCtxProjectOpened` | `project-opened` | Ctrl++, Ctrl+= |
| `zoomout` | Zoom out | Zoom out | `UiCtxProjectOpened` | `project-opened` | Ctrl+-, Ctrl+Shift+- |
| `zoom100` | Zoom to 100% | Zoom to 100% | `UiCtxProjectOpened` | `project-opened` | Ctrl+0 |
| `zoom-page-width` | Zoom to page width | Zoom to page width | `UiCtxProjectOpened` | `project-opened` |  |
| `zoom-whole-page` | Zoom to whole page | Zoom to whole page | `UiCtxProjectOpened` | `project-opened` |  |
| `zoom-two-pages` | Zoom to two pages | Zoom to two pages | `UiCtxProjectOpened` | `project-opened` |  |
| `get-location` | Accessibility: Get location | Accessibility: get location | `UiCtxProjectOpened` | `project-opened` | Shift+L |
| `edit-element` | Edit element | Edit element | `UiCtxProjectOpened` | `project-opened` | F2, Alt+Shift+E |
| `select-prev-measure` | Select to beginning of measure | Select to beginning of measure | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+Left |
| `select-next-measure` | Select to end of measure | Select to end of measure | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+Right |
| `select-begin-line` | Select to beginning of line | Select to beginning of line | `UiCtxProjectOpened` | `project-opened` | Shift+Home |
| `select-end-line` | Select to end of line | Select to end of line | `UiCtxProjectOpened` | `project-opened` | Shift+End |
| `select-begin-score` | Select to beginning of score | Select to beginning of score | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+Home |
| `select-end-score` | Select to end of score | Select to end of score | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+End |
| `select-staff-above` | Add staff above to selection | Add to selection: staff above | `UiCtxProjectOpened` | `project-opened` | Shift+Up |
| `select-staff-below` | Add staff below to selection | Add to selection: staff below | `UiCtxProjectOpened` | `project-opened` | Shift+Down |
| `scr-prev` | Screen: Previous | Jump to previous screen | `UiCtxProjectOpened` | `project-opened` | PgUp |
| `scr-next` | Screen: Next | Jump to next screen | `UiCtxProjectOpened` | `project-opened` | PgDown |
| `page-prev` | Page: Previous | Jump to previous page | `UiCtxProjectOpened` | `project-opened` | Ctrl+PgUp |
| `page-next` | Page: Next | Jump to next page | `UiCtxProjectOpened` | `project-opened` | Ctrl+PgDown |
| `page-top` | Page: Top of first | Jump to top of first page | `UiCtxProjectOpened` | `project-opened` | Home |
| `page-end` | Page: Bottom of last | Jump to bottom of last page | `UiCtxProjectOpened` | `project-opened` | End |
| `help` | Context sensitive help |  | `UiCtxProjectOpened` | `project-opened` | F1 |
| `repeat-sel` | Repeat selection | Repeat selection | `UiCtxProjectOpened` | `project-opened` | R |
| `toggle-score-lock` | Lock/unlock all systems | Lock/unlock all systems | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+L |
| `toggle-system-lock` | Lock/unlock selected system(s) | Lock/unlock selected system(s) | `UiCtxProjectOpened` | `project-opened` | Alt+L |
| `enh-both` | Change enharmonic spelling (concert and transposed pitch) | Change enharmonic spelling (concert and transposed pitch) | `UiCtxProjectOpened` | `project-opened` | J |
| `enh-current` | Change enharmonic spelling (current pitch mode only) | Change enharmonic spelling (current pitch mode only) | `UiCtxProjectOpened` | `project-opened` | Ctrl+J |
| `flip` | Flip direction | Flip direction | `UiCtxProjectOpened` | `project-opened` | X |
| `flip-horizontally` | Flip horizontally | Flip horizontally | `UiCtxProjectOpened` | `project-opened` | Alt+X |
| `concert-pitch` | Concert pitch | Toggle concert pitch | `UiCtxProjectOpened` | `project-opened` |  |
| `next-word` | Next word | Go to next word | `UiCtxProjectFocused` | `notation-text-editing` | Space |
| `next-text-element` | Next text element | Go to next text element | `UiCtxProjectFocused` | `notation-text-editing` | Right |
| `prev-text-element` | Previous text element | Go to previous text element | `UiCtxProjectFocused` | `notation-text-editing` | Shift+Space, Left, Backspace |
| `next-beat-TEXT` | Advance cursor: next beat (chord symbols) | Advance cursor: next beat (chord symbols) | `UiCtxProjectFocused` | `project-opened` | ; |
| `prev-beat-TEXT` | Advance cursor: previous beat (chord symbols) | Advance cursor: previous beat (chord symbols) | `UiCtxProjectFocused` | `project-opened` | Shift+; |
| `advance-longa` | Advance cursor: longa (chord symbols/figured bass) | Advance cursor: longa (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+9 |
| `advance-breve` | Advance cursor: breve (chord symbols/figured bass) | Advance cursor: breve (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+8 |
| `advance-1` | Advance cursor: whole note (chord symbols/figured bass) | Advance cursor: whole note (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+7 |
| `advance-2` | Advance cursor: half note (chord symbols/figured bass) | Advance cursor: half note (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+6 |
| `advance-4` | Advance cursor: quarter note (chord symbols/figured bass) | Advance cursor: quarter note (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+5 |
| `advance-8` | Advance cursor: eighth note (chord symbols/figured bass) | Advance cursor: eighth note (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+4 |
| `advance-16` | Advance cursor: 16th note (chord symbols/figured bass) | Advance cursor: 16th note (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+3 |
| `advance-32` | Advance cursor: 32nd note (chord symbols/figured bass) | Advance cursor: 32nd note (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+2 |
| `advance-64` | Advance cursor: 64th note (chord symbols/figured bass) | Advance cursor: 64th note (chord symbols/figured bass) | `UiCtxProjectFocused` | `project-opened` | Ctrl+1 |
| `next-lyric-verse` | Next lyric verse | Move text/go to next lyric verse | `UiCtxProjectOpened` | `notation-text-editing` | Down |
| `prev-lyric-verse` | Previous lyric verse | Move text/go to previous lyric verse | `UiCtxProjectOpened` | `notation-text-editing` | Up |
| `next-syllable` | Next syllable | Lyrics: enter hyphen | `UiCtxProjectOpened` | `notation-text-editing` | -, Num+- |
| `add-melisma` | Add extension line | Lyrics: enter extension line | `UiCtxProjectOpened` | `notation-text-editing` | Shift+- |
| `add-lyric-verse` | Add lyrics verse | Add lyrics verse | `UiCtxProjectOpened` | `project-opened` | Return, Enter |
| `text-b` | Bold face | Format text: bold | `UiCtxProjectOpened` | `notation-text-editing` | Ctrl+B |
| `text-i` | Italic | Format text: italic | `UiCtxProjectOpened` | `notation-text-editing` | Ctrl+I |
| `text-u` | Underline | Format text: underline | `UiCtxProjectOpened` | `notation-text-editing` | Ctrl+U |
| `text-s` | Strikethrough | Format text: strikethrough | `UiCtxProjectOpened` | `notation-text-editing` |  |
| `text-sub` | Subscript | Format text: subscript | `UiCtxProjectOpened` | `notation-text-editing` |  |
| `text-sup` | Superscript | Format text: superscript | `UiCtxProjectOpened` | `notation-text-editing` |  |
| `pitch-up-diatonic` | Diatonic pitch up | Move pitch up diatonically | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+Up |
| `pitch-down-diatonic` | Diatonic pitch down | Move pitch down diatonically | `UiCtxProjectOpened` | `project-opened` | Alt+Shift+Down |
| `top-staff` | Go to top staff | Go to top staff | `UiCtxProjectOpened` | `project-focused` |  |
| `empty-trailing-measure` | Go to first empty trailing measure | Go to first empty trailing measure | `UiCtxProjectOpened` | `project-opened` |  |
| `mirror-note` | Mirror notehead | Mirror notehead | `UiCtxProjectOpened` | `project-opened` | Shift+X |
| `add-turn` | Toggle turn | Add ornament: turn | `UiCtxProjectOpened` | `project-opened` |  |
| `add-turn-inverted` | Toggle inverted turn | Add ornament: inverted turn | `UiCtxProjectOpened` | `project-opened` |  |
| `add-turn-slash` | Toggle turn with slash | Add ornament: turn with slash | `UiCtxProjectOpened` | `project-opened` |  |
| `add-turn-up` | Toggle vertical turn | Add ornament: vertical turn | `UiCtxProjectOpened` | `project-opened` |  |
| `add-turn-inverted-up` | Toggle vertical inverted turn | Add ornament: vertical inverted turn | `UiCtxProjectOpened` | `project-opened` |  |
| `add-trill` | Toggle trill | Add ornament: trill | `UiCtxProjectOpened` | `project-opened` |  |
| `add-short-trill` | Toggle short trill | Add ornament: short trill | `UiCtxProjectOpened` | `project-opened` |  |
| `add-mordent` | Toggle mordent | Add ornament: mordent | `UiCtxProjectOpened` | `project-opened` |  |
| `add-haydn` | Toggle Haydn ornament | Add ornament: Haydn ornament | `UiCtxProjectOpened` | `project-opened` |  |
| `add-tremblement` | Toggle tremblement | Add ornament: tremblement | `UiCtxProjectOpened` | `project-opened` |  |
| `add-prall-mordent` | Toggle prall mordent | Add ornament: prall mordent | `UiCtxProjectOpened` | `project-opened` |  |
| `add-shake` | Toggle shake | Add ornament: shake | `UiCtxProjectOpened` | `project-opened` |  |
| `add-shake-muffat` | Toggle shake (Muffat) | Add ornament: shake (Muffat) | `UiCtxProjectOpened` | `project-opened` |  |
| `add-tremblement-couperin` | Toggle tremblement appuyé (Couperin) | Add ornament: tremblement appuyé (Couperin) | `UiCtxProjectOpened` | `project-opened` |  |
| `add-up-bow` | Toggle up bow | Add bowing: up bow | `UiCtxProjectOpened` | `project-opened` |  |
| `add-down-bow` | Toggle down bow | Add bowing: down bow | `UiCtxProjectOpened` | `project-opened` |  |
| `reset-style` | Reset style | Reset all style values to default | `UiCtxProjectOpened` | `project-opened` |  |
| `clef-violin` | Add treble clef | Add clef: treble | `UiCtxProjectOpened` | `project-opened` |  |
| `clef-bass` | Add bass clef | Add clef: bass | `UiCtxProjectOpened` | `project-opened` |  |
| `sharp2-post` | Add double-sharp | Add accidental: double-sharp | `UiCtxProjectOpened` | `project-opened` |  |
| `sharp-post` | Add sharp | Add accidental: sharp | `UiCtxProjectOpened` | `project-opened` |  |
| `nat-post` | Add natural | Add accidental: natural | `UiCtxProjectOpened` | `project-opened` |  |
| `flat-post` | Add flat | Add accidental: flat | `UiCtxProjectOpened` | `project-opened` |  |
| `flat2-post` | Add double-flat | Add accidental: double-flat | `UiCtxProjectOpened` | `project-opened` |  |
| `transpose-up` | Transpose up | Transpose up a semitone | `UiCtxProjectOpened` | `project-opened` |  |
| `transpose-down` | Transpose down | Transpose down a semitone | `UiCtxProjectOpened` | `project-opened` |  |
| `pitch-up-diatonic-alterations` | Diatonic pitch up (keep degree alterations) | Move pitch up diatonically (keep degree alterations) | `UiCtxProjectOpened` | `project-opened` |  |
| `pitch-down-diatonic-alterations` | Diatonic pitch down (keep degree alterations) | Move pitch down diatonically (keep degree alterations) | `UiCtxProjectOpened` | `project-opened` |  |
| `full-measure-rest` | Full measure rest | Insert full measure rest | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+Del, Ctrl+Shift+Backspace |
| `toggle-mmrest` | Toggle multimeasure rests | Toggle multimeasure rests | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+M |
| `toggle-hide-empty` | Toggle empty staves | Show/hide empty staves | `UiCtxProjectOpened` | `project-opened` |  |
| `set-visible` | Set visible | Make selected element(s) visible | `UiCtxProjectOpened` | `project-opened` |  |
| `unset-visible` | Set invisible | Make selected element(s) invisible | `UiCtxProjectOpened` | `project-opened` |  |
| `toggle-autoplace` | Toggle automatic placement for selected elements | Toggle automatic placement for selected elements | `UiCtxProjectOpened` | `project-opened` |  |
| `autoplace-enabled` | Toggle automatic placement for entire score | Toggle automatic placement for entire score | `UiCtxProjectOpened` | `project-opened` |  |
| `string-above` | String above (TAB) | Go to string above (TAB) | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | Up |
| `string-below` | String below (TAB) | Go to string below (TAB) | `UiCtxProjectOpened` | `notation-note-input-staff-tab` | Down |
| `note-input` | Note input | Toggle note input mode | `UiCtxProjectOpened` | `project-opened` |  |
| `toggle-insert-mode` | Insert/overwrite | Toggle note input mode: insert/overwrite | `UiCtxProjectOpened` | `project-opened` | Ctrl+I |
| `note-input-by-note-name` | Input by note name | Toggle note input mode: input by note name | `UiCtxProjectOpened` | `project-opened` | N |
| `note-input-by-duration` | Input by duration | Toggle note input mode: input by duration | `UiCtxProjectOpened` | `project-opened` | M |
| `note-input-rhythm` | Rhythm only (not pitch) | Toggle note input mode: rhythm only (not pitch) | `UiCtxProjectOpened` | `project-opened` |  |
| `note-input-repitch` | Re-pitch existing notes | Toggle note input mode: re-pitch existing notes | `UiCtxProjectOpened` | `project-opened` | Ctrl+Shift+I |
| `note-input-realtime-auto` | Real-time (metronome) | Toggle note input mode: real-time (metronome) | `UiCtxProjectOpened` | `project-opened` |  |
| `note-input-realtime-manual` | Real-time (foot pedal) | Toggle note input mode: real-time (foot pedal) | `UiCtxProjectOpened` | `project-opened` |  |
| `note-input-timewise` | Insert | Toggle note input mode: insert (increases measure duration) | `UiCtxProjectOpened` | `project-opened` |  |
| `realtime-advance` | Real-time advance | Real-time advance | `UiCtxProjectOpened` | `project-opened` | Enter |
| `note-longa` | Longa | Set duration: longa | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 9, Num+9 |
| `note-breve` | Double whole note | Set duration: double whole note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 8, Num+8 |
| `pad-note-1` | Whole note | Set duration: whole note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 7, Num+7 |
| `pad-note-2` | Half note | Set duration: half note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 6, Num+6 |
| `pad-note-4` | Quarter note | Set duration: quarter note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 5, Num+5 |
| `pad-note-8` | Eighth note | Set duration: eighth note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 4, Num+4 |
| `pad-note-16` | 16th note | Set duration: 16th note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 3, Num+3 |
| `pad-note-32` | 32nd note | Set duration: 32nd note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 2, Num+2 |
| `pad-note-64` | 64th note | Set duration: 64th note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` | 1, Num+1 |
| `pad-note-128` | 128th note | Set duration: 128th note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` |  |
| `pad-note-256` | 256th note | Set duration: 256th note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` |  |
| `pad-note-512` | 512th note | Set duration: 512th note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` |  |
| `pad-note-1024` | 1024th note | Set duration: 1024th note | `UiCtxProjectOpened` | `notation-not-note-input-staff-tab` |  |
| `pad-note-1-TAB` | Whole note (TAB) | Set duration: whole note (TAB) | `UiCtxProjectOpened` | `project-opened` | Shift+7, Num+7 |
| `pad-note-2-TAB` | Half note (TAB) | Set duration: half note (TAB) | `UiCtxProjectOpened` | `project-opened` | Shift+6, Num+6 |
| `pad-note-4-TAB` | Quarter note (TAB) | Set duration: quarter note (TAB) | `UiCtxProjectOpened` | `project-opened` | Shift+5, Num+5 |
| `pad-note-8-TAB` | Eighth note (TAB) | Set duration: eighth note (TAB) | `UiCtxProjectOpened` | `project-opened` | Shift+4, Num+4 |
| `pad-note-16-TAB` | 16th note (TAB) | Set duration: 16th note (TAB) | `UiCtxProjectOpened` | `project-opened` | Shift+3, Num+3 |
| `pad-note-32-TAB` | 32nd note (TAB) | Set duration: 32nd note (TAB) | `UiCtxProjectOpened` | `project-opened` | Shift+2, Num+2 |
| `pad-note-64-TAB` | 64th note (TAB) | Set duration: 64th note (TAB) | `UiCtxProjectOpened` | `project-opened` | Shift+1, Num+1 |
| `pad-note-128-TAB` | 128th note (TAB) | Set duration: 128th note (TAB) | `UiCtxProjectOpened` | `project-opened` | Shift+0, Num+0 |
| `pad-note-256-TAB` | 256th note (TAB) | Set duration: 256th note (TAB) | `UiCtxProjectOpened` | `project-opened` |  |
| `pad-note-512-TAB` | 512th note (TAB) | Set duration: 512th note (TAB) | `UiCtxProjectOpened` | `project-opened` |  |
| `pad-note-1024-TAB` | 1024th note (TAB) | Set duration: 1024th note (TAB) | `UiCtxProjectOpened` | `project-opened` |  |
| `pad-dot` | Augmentation dot | Toggle duration dot | `UiCtxProjectOpened` | `project-opened` | ., Num+., Num+, |
| `pad-dot2` | Double augmentation dot | Toggle duration dot: double | `UiCtxProjectOpened` | `project-opened` |  |
| `pad-dot3` | Triple augmentation dot | Toggle duration dot: triple | `UiCtxProjectOpened` | `project-opened` |  |
| `pad-dot4` | Quadruple augmentation dot | Toggle duration dot: quadruple | `UiCtxProjectOpened` | `project-opened` |  |
| `pad-rest` | Rest | Toggle rest | `UiCtxProjectOpened` | `project-opened` |  |
| `next-segment-element` | Accessibility: Next segment element | Select next in-staff element | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+Shift+Right |
| `prev-segment-element` | Accessibility: Previous segment element | Select previous in-staff element | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+Shift+Left |
| `flat` | Toggle flat | Toggle accidental: flat | `UiCtxProjectOpened` | `project-opened` | -, Num+- |
| `flat2` | Toggle double-flat | Toggle accidental: double-flat | `UiCtxProjectOpened` | `project-opened` |  |
| `nat` | Toggle natural | Toggle accidental: natural | `UiCtxProjectOpened` | `project-opened` | = |
| `sharp` | Toggle sharp | Toggle accidental: sharp | `UiCtxProjectOpened` | `project-opened` | +, Num++ |
| `sharp2` | Toggle double-sharp | Toggle accidental: double-sharp | `UiCtxProjectOpened` | `project-opened` |  |
| `tie` | Tie | Add tied note | `UiCtxProjectOpened` | `project-opened` | T |
| `lv` | Laissez vibrer | Add laissez vibrer | `UiCtxProjectOpened` | `project-opened` |  |
| `add-slur` | Slur | Add slur | `UiCtxProjectOpened` | `project-opened` | S |
| `add-marcato` | Marcato | Add articulation: marcato | `UiCtxProjectOpened` | `project-opened` | Shift+O |
| `add-sforzato` | Accent | Add articulation: accent | `UiCtxProjectOpened` | `project-opened` | Shift+V |
| `add-tenuto` | Tenuto | Add articulation: tenuto | `UiCtxProjectOpened` | `project-opened` | Shift+N |
| `add-staccato` | Staccato | Add articulation: staccato | `UiCtxProjectOpened` | `project-opened` | Shift+S |
| `cross-staff-beaming` | Cross-staff beaming |  | `UiCtxProjectOpened` | `project-opened` |  |
| `tuplet` | Tuplet |  | `UiCtxProjectOpened` | `project-opened` |  |
| `voice-1` | Voice 1 | Use voice 1 | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+1 |
| `voice-2` | Voice 2 | Use voice 2 | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+2 |
| `voice-3` | Voice 3 | Use voice 3 | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+3 |
| `voice-4` | Voice 4 | Use voice 4 | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+4 |
| `voice-assignment-all-in-instrument` | All voices on instrument | Use all voices on instrument | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+0 |
| `voice-assignment-all-in-staff` | All voices on staff | Use all voices on staff | `UiCtxProjectOpened` | `project-opened` | Ctrl+Alt+- |
| `notation-context-menu` |  |  | `UiCtxProjectFocused` | `project-focused` | Shift+F10, Ctrl+Shift+F10 |
| `insert-staff-type-change` | Staff type change | Insert staff type change | `UiCtxProjectOpened` | `project-opened` |  |
| `notation-popup-menu` |  |  | `UiCtxProjectFocused` | `project-focused` |  |
| `standard-bend` | Standard bend | Standard bend | `UiCtxProjectFocused` | `project-opened` | Alt+B |
| `pre-bend` | Pre-bend | Pre-bend | `UiCtxProjectFocused` | `project-opened` |  |
| `grace-note-bend` | Grace note bend | Grace note bend | `UiCtxProjectFocused` | `project-opened` | Ctrl+Alt+B |
| `slight-bend` | Slight bend | Slight bend | `UiCtxProjectFocused` | `project-opened` |  |
| `dive` | Dive | Dive | `UiCtxProjectFocused` | `project-opened` |  |
| `pre-dive` | Pre-dive | Pre-dive | `UiCtxProjectFocused` | `project-opened` |  |
| `dip` | Dip | Dip | `UiCtxProjectFocused` | `project-opened` |  |
| `scoop` | Scoop | Scoop | `UiCtxProjectFocused` | `project-opened` |  |
| `hammer-on-pull-off` | Hammer-on/pull-off | Add hammer-on/pull-off | `UiCtxProjectFocused` | `project-opened` | Alt+H |
| `show-invisible` | Show invisible | Show/hide invisible elements | `UiCtxProjectOpened` | `project-opened` |  |
| `show-unprintable` | Show formatting | Show/hide formatting | `UiCtxProjectOpened` | `project-opened` |  |
| `show-frames` | Show frames | Show/hide frames | `UiCtxProjectOpened` | `project-opened` |  |
| `show-pageborders` | Show page margins | Show/hide page margins | `UiCtxProjectOpened` | `project-opened` |  |
| `show-soundflags` | Show sound flags | Show/hide sound flags | `UiCtxProjectOpened` | `project-opened` |  |
| `show-irregular` | Mark irregular measures | Mark irregular measures | `UiCtxProjectOpened` | `project-opened` |  |
| `action://notation/undo` | Undo | Undo | `UiCtxProjectOpened` | `disabled` |  |
| `action://notation/redo` | Redo | Redo | `UiCtxProjectOpened` | `disabled` |  |
| `show-element-bounding-rects` | Show element bounding rectangles | Show/hide element bounding rectangles | `UiCtxProjectOpened` | `project-opened` |  |
| `color-element-shapes` | Color element shapes |  | `UiCtxProjectOpened` | `project-opened` |  |
| `show-segment-shapes` | Show segment shapes | Show/hide segment shapes | `UiCtxProjectOpened` | `project-opened` |  |
| `color-segment-shapes` | Color segment shapes |  | `UiCtxProjectOpened` | `project-opened` |  |
| `show-skylines` | Show skylines | Show/hide skylines | `UiCtxProjectOpened` | `project-opened` |  |
| `show-system-bounding-rects` | Show system bounding rectangles | Show/hide system bounding rectangles | `UiCtxProjectOpened` | `project-opened` |  |
| `show-element-masks` | Show element masks | Show/hide element masks | `UiCtxProjectOpened` | `project-opened` |  |
| `show-line-attach-points` | Show line-attach points | Show/hide line-attach points | `UiCtxProjectOpened` | `project-opened` |  |
| `mark-empty-staff-visibility-overrides` | Mark empty staff visibility overrides | Mark empty staff visibility overrides | `UiCtxProjectOpened` | `project-opened` |  |
| `mark-corrupted-measures` | Mark corrupted measures | Mark corrupted measures | `UiCtxProjectOpened` | `project-opened` |  |
| `show-gap-rests` | Show gap rests | Show gap rests | `UiCtxProjectOpened` | `project-opened` |  |
| `check-for-score-corruptions` | Check for score corruptions |  | `UiCtxProjectOpened` | `project-opened` |  |
| `edit-strings` |  |  | `UiCtxProjectOpened` | `project-opened` |  |

### Playback

`src/playback/internal/playbackuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `play` | Play | Play | `UiCtxProjectOpened` | `project-focused` | Space |
| `play-from-selection` | Play from selection | Play from selection | `UiCtxProjectOpened` | `project-opened` | Shift+Space |
| `pause` | Pause | Pause playback | `UiCtxProjectOpened` | `project-focused` |  |
| `pause-and-select` | Pause and select | Pause and select playback position | `UiCtxProjectOpened` | `project-opened` | Ctrl+Space |
| `stop` | Stop | Stop playback | `UiCtxProjectOpened` | `project-opened` |  |
| `rewind` | Rewind | Rewind | `UiCtxProjectOpened` | `project-focused` |  |
| `loop` | Loop playback | Toggle ‘Loop playback’ | `UiCtxProjectOpened` | `project-focused` |  |
| `metronome` | Metronome | Toggle metronome playback | `UiCtxProjectOpened` | `project-focused` |  |
| `playback-setup` | Playback setup | Open playback setup dialog | `UiCtxProjectOpened` | `project-focused` |  |
| `midi-on` | Enable MIDI input | Toggle MIDI input | `UiCtxAny` | `any` |  |
| `midi-input-written-pitch` | Written pitch | Input written pitch | `UiCtxAny` | `any` |  |
| `midi-input-sounding-pitch` | Sounding pitch | Input sounding pitch | `UiCtxAny` | `any` |  |
| `repeat` | Play repeats | Play repeats | `UiCtxAny` | `project-focused` |  |
| `play-chord-symbols` | Play chord symbols | Play chord symbols | `UiCtxAny` | `project-focused` |  |
| `toggle-hear-playback-when-editing` | Hear playback when editing | Toggle hear playback when editing | `UiCtxAny` | `any` |  |
| `pan` | Pan score automatically | Pan score automatically during playback | `UiCtxAny` | `any` |  |
| `countin` | Enable count-in when playing | Enable count-in when playing | `UiCtxAny` | `any` |  |
| `loop-in` | Set loop marker left | Set loop marker left | `UiCtxAny` | `project-focused` |  |
| `loop-out` | Set loop marker right | Set loop marker right | `UiCtxAny` | `project-focused` |  |
| `playback-reload-cache` | Reload playback cache |  | `UiCtxAny` | `any` |  |
| `clear-online-sounds-cache` | Clear online sounds cache for this score |  | `UiCtxAny` | `any` |  |

### Palette

`src/palette/internal/paletteuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `masterpalette` | Master palette… | Open master palette | `UiCtxProjectOpened` | `any` | Shift+F9 |
| `palette-search` | Palette search | Search palettes | `UiCtxProjectOpened` | `any` | Ctrl+F9 |
| `time-signature-properties` | Time signature properties… | Time signature properties | `UiCtxProjectOpened` | `project-opened` |  |
| `customize-kit` | Customize kit… | Customize kit | `UiCtxProjectOpened` | `project-opened` |  |
| `apply-current-palette-element` | Apply current palette element | Apply current palette element | `UiCtxProjectOpened` | `project-opened` |  |
| `show-keys` | Insert special characters… | Insert special characters | `UiCtxProjectOpened` | `notation-text-editing` | Shift+F2 |

### Instruments

`src/instrumentsscene/internal/instrumentsuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `instruments` | Add/remove instruments… | Add/remove instruments | `UiCtxProjectOpened` | `any` | I |
| `change-instrument` | Select instrument… | Select instrument | `UiCtxProjectOpened` | `project-opened` |  |

### Navigation

`src/framework/ui/internal/navigationuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `nav-dev-show-controls` |  |  | `UiCtxAny` | `any` | Ctrl+F1 |
| `nav-next-section` |  |  | `UiCtxAny` | `any` | F6, &#96; |
| `nav-prev-section` |  |  | `UiCtxAny` | `any` | Shift+F6, Shift+&#96; |
| `nav-next-panel` |  |  | `UiCtxAny` | `any` | Tab |
| `nav-prev-panel` |  |  | `UiCtxAny` | `any` | Shift+Tab |
| `nav-next-tab` |  |  | `UiCtxAny` | `any` | Ctrl+Tab |
| `nav-prev-tab` |  |  | `UiCtxAny` | `any` | Ctrl+Shift+Tab |
| `nav-right` |  |  | `UiCtxAny` | `not-project-focused` | Right |
| `nav-left` |  |  | `UiCtxAny` | `not-project-focused` | Left |
| `nav-up` |  |  | `UiCtxAny` | `not-project-focused` | Up |
| `nav-down` |  |  | `UiCtxAny` | `not-project-focused` | Down |
| `nav-escape` |  |  | `UiCtxAny` | `disabled` |  |
| `nav-trigger-control` |  |  | `UiCtxAny` | `not-project-focused` | Return, Enter, Space |
| `nav-first-control` |  |  | `UiCtxAny` | `not-project-focused` | Home |
| `nav-last-control` |  |  | `UiCtxAny` | `not-project-focused` | End |
| `nav-nextrow-control` |  |  | `UiCtxAny` | `not-project-focused` | PgDown |
| `nav-prevrow-control` |  |  | `UiCtxAny` | `not-project-focused` | PgUp |

### Workspace

`src/framework/workspace/internal/workspaceuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `select-workspace` | Select workspace |  | `UiCtxAny` | `any` |  |
| `configure-workspaces` | Edit workspaces… | Edit workspaces | `UiCtxAny` | `any` |  |
| `create-workspace` | Create new workspace |  | `UiCtxAny` | `any` |  |

### Extensions

`src/framework/extensions/internal/extensionsuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `manage-plugins` | Manage plugins… | Manage plugins… | `UiCtxAny` | `any` |  |
| `extensions-show-apidump` | Show API dump |  | `UiCtxAny` | `disabled` |  |

### Update

`src/framework/update/internal/updateuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `check-update` | Check for update |  | `UiCtxAny` | `any` |  |

### Muse Sampler

`src/framework/musesampler/internal/musesampleruiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `musesampler-check` | Check MuseSampler |  | `UiCtxAny` | `any` |  |
| `musesampler-reload` | Reload MuseSampler |  | `UiCtxAny` | `any` |  |

### VST

`src/framework/vst/internal/vstuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `vst-use-oldview` | Use old view |  | `UiCtxAny` | `disabled` |  |
| `vst-use-newview` | Use new view |  | `UiCtxAny` | `disabled` |  |

### Audio

`src/framework/audio/main/internal/audiouiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `action://audio/dev/use-workermode` | Worker mode |  | `UiCtxAny` | `disabled` |  |
| `action://audio/dev/use-drivermode` | Driver mode |  | `UiCtxAny` | `disabled` |  |
| `action://audio/dev/use-workerrpcmode` | Worker RPC mode |  | `UiCtxAny` | `disabled` |  |

### Multi-windows

`src/framework/multiwindows/internal/multiwindowsuiactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `multiwindows-dev-show-info` | Multiinstances |  | `UiCtxAny` | `any` | Ctrl+F3 |

### Diagnostics

`src/framework/diagnostics/internal/diagnosticsactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `diagnostic-save-diagnostic-files` | Save diagnostic files |  | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-paths` | Show paths… | Show paths | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-profiler` | Show profiler… | Show profiler | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-graphicsinfo` | Show graphics info… | Show graphics info | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-navigation-tree` | Show navigation tree… | Show navigation tree | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-accessible-tree` | Show accessibility tree… | Show accessibility tree | `UiCtxAny` | `disabled` | Ctrl+F2 |
| `diagnostic-accessible-tree-dump` | Dump accessibility tree to console | Dump accessibility tree to console | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-engraving-elements` | Show engraving elements | Show engraving elements | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-engraving-undostack` | Show engraving undo stack | Show engraving undo stack | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-engraving-style` | Show engraving style options list | Show engraving style options list | `UiCtxAny` | `disabled` |  |
| `diagnostic-show-actions` | Show actions list | Show actions list | `UiCtxAny` | `disabled` |  |
| `action://diagnostic/actions/query` | Test query action |  | `UiCtxAny` | `disabled` |  |
| `action://diagnostic/actions/query_params1` | Test query action with params 1 |  | `UiCtxAny` | `disabled` |  |
| `action://diagnostic/actions/query_params2` | Test query action with params 2 |  | `UiCtxAny` | `disabled` |  |

### Autobot

`src/framework/autobot/internal/autobotactions.cpp`

| code | title | description | ui context | sc context | shortcut |
| --- | --- | --- | --- | --- | --- |
| `autobot-show-scripts` | Show scripts… | Show scripts | `UiCtxAny` | `disabled` |  |
