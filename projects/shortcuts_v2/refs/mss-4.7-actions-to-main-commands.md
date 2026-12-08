# MuseScore Studio 4.7 actions to current commands

Each row pairs one UI action from MuseScore Studio 4.7.8 with one command in the current tree (`82fb81f8e7`). The command set is the filtered catalog in [mss-main-commands.md](mss-main-commands.md): availability `UI`, `All`, or unset. The same rows are in [mss-4.7-actions-to-main-commands.csv](mss-4.7-actions-to-main-commands.csv).

## Fields

- **action_code** — 4.7 action code.
- **command_id** — current command id, `command://...`.
- **basis** — which of the three signals agreed: `title`, `description`, `call`.
- **call** — shared invocation signature. Empty when the pair was made from the title and the description only.

## How a pair is chosen

A pair is kept only when the signals agree. Title or description alone is not enough when the traced call points somewhere else. `pitch-up` is titled "Up", the same word as `command://navigation/up`, and it is paired with `command://notation/change-pitch/up` because that is the pitch change the action invokes.

**Call.** Notation actions are read from `NotationActionController::init` in 4.7 (`src/notationscene/internal/notationactioncontroller.cpp`) and from the current command `redirect` or the controller method it runs (`src/notation/internal/notationactioncontroller.cpp`, `src/notation/notationcommands.h`). The trace stops at `INotationInteraction` or `INotationNoteInput`: the method and the arguments that pick the operation (note name, duration, direction, accidental, interval, and so on). It does not continue into the body of `NotationInteraction`.

A renamed method is the same signature when both sides pass the same arguments into that boundary. `Pad::NOTE1` and `DurationType::V_WHOLE` both set a whole note. `move(Up, false)` and `ChangePitch(Up, Chromatic)` both change pitch up by a chromatic step. `getLocation` was renamed `showLocation`. `expandSelection(BeginSystem)` and `addToSelection(BeginSystem)` both extend the selection to the start of the system.

Playback, navigation, and notation-view actions never enter `NotationInteraction`. Their signature is the method on that controller: `togglePlay`, `navigateTo(NextSection)`, `zoomIn`, `showSearch`.

When several commands share one signature, the title and the description pick among them. `pitch-up` and `string-above` both move chromatically up; the titles separate `change-pitch/up` from `change-pitch/string-above`. `rest` and `rest-TAB` both call `putRestToSelection`; "(TAB)" separates `enter-rest` from `enter-rest-tab`.

**Title and description.** Compared after the catalogs' own normalization (mnemonic `&` removed), and after dropping an `Accessibility:` or `Diagnostic:` prefix and treating `Show/hide` as `Show`. An exact title whose description is a shorter form of the command description still counts, as in "Open" and "Open a project".

`action://copy`, `cut`, `paste`, `undo`, `redo`, `delete`, and `cancel` delegate to the notation action of the same name, so they receive that action's command.

The tablature duration actions `pad-note-*-TAB` are not paired. The staff actions `pad-note-*` keep `command://notation/set-duration/...`.

## Counts

489 of 548 actions are paired, with 482 of 512 commands. Some commands have two actions: the appshell alias and the notation action.

| basis | pairs |
| --- | ---: |
| title + description + call | 375 |
| title + description | 59 |
| title + call | 19 |
| description + call | 4 |
| call | 32 |

## Pairs whose titles do not agree

These 32 pairs are matched by the invocation. The 4.7 title is empty, or the English wording was rewritten. Navigation actions have no title or description; both versions call `navigateTo` with the same target. `nav-next-tab` and `nav-prev-tab` call the same target as the panel commands (`NextPanel` / `PrevPanel`); the current controller still has a separate tab command and forwards the old tab action to it.

| action | command | call |
| --- | --- | --- |
| `action://cancel`, `action://notation/cancel` | `command://notation/cancel` | `resetState` |
| `notation-move-right` | `command://notation/move-horizontal/right` | `move-h:Right:Element` |
| `notation-move-left` | `command://notation/move-horizontal/left` | `move-h:Left:Element` |
| `notation-move-right-quickly` | `command://notation/move-horizontal/right-quick` | `move-h:Right:Quick` |
| `notation-move-left-quickly` | `command://notation/move-horizontal/left-quick` | `move-h:Left:Quick` |
| `select-dialog` | `command://notation/open-selection-options` | `openSelectionMoreOptions` |
| `select-prev-measure` | `command://notation/add-to-selection/prev-measure` | `add-selection:PrevMeasure` |
| `select-next-measure` | `command://notation/add-to-selection/next-measure` | `add-selection:NextMeasure` |
| `find` | `command://notation/view/show-search` | `view:showSearch` |
| `notation-context-menu` | `command://notation/view/context-menu-of-selection` | `view:contextMenu` |
| `get-location` | `command://notation/show-location` | `showLocation` |
| `edit-strings` | `command://notation/open-edit-strings` | `openEditStringsDialog` |
| `note-breve` | `command://notation/set-duration/breve` | `duration:breve` |
| `text-b` | `command://notation/edittext/fontstyle/bold` | `text-style:Bold` |
| `text-s` | `command://notation/edittext/fontstyle/strike` | `text-style:Strike` |
| `nav-next-section` … `nav-prevrow-control` (16 actions) | `command://navigation/...` | `nav:<target>` |

`note-breve` is titled "Double whole note". The command is titled "Breve". Both set `DurationType::V_BREVE` (`Pad::NOTE0` in 4.7).

## Actions with no command

59 actions have no pair in the filtered command catalog.

The eleven tablature duration actions `pad-note-1-TAB`, `pad-note-2-TAB`, `pad-note-4-TAB`, `pad-note-8-TAB`, `pad-note-16-TAB`, `pad-note-32-TAB`, `pad-note-64-TAB`, `pad-note-128-TAB`, `pad-note-256-TAB`, `pad-note-512-TAB`, and `pad-note-1024-TAB` are removed. The staff actions of the same durations stay paired with `command://notation/set-duration/...`.

The current UI command does not implement that call:

- `sharp-post`, `sharp2-post`, `nat-post`, `flat-post`, `flat2-post` call `changeAccidental`. The UI accidental commands call `toggleAccidental` / `setAccidental` (`affectNoteInput` true). `sharp`, `flat`, `nat`, `sharp2`, and `flat2` are the pairs for those commands.
- `chord-tie` calls `addTiedNoteToChord`. The tie command calls `addTie`.
- `put-note` and `remove-note` are `command://notation/screen-put-note` and `command://notation/screen-remove-note`, both `Availability::Internal`, so they are outside this catalog.
- `beam-feathered-decelerate` and `beam-feathered-accelerate` are declared as actions and are not registered on the notation controller.
- `tuplet` has no tuplet count. The counted tuplets and `tuplet-dialog` are paired.
- `cross-staff-beaming`, `insert-staff-type-change`, `reset-style`, `notation-popup-menu`.

No matching command in the filtered catalog:

- Help and about: `about-musescore`, `about-qt`, `about-musicxml`, `online-handbook`, `ask-help`, `accessibility-statement`, `help`, `revert-factory`, `toggle-scorecmp-tool`. `about-musescore` is `Availability::Internal` on main.
- `select-workspace` (the select command is not in the filtered set), `manage-plugins`, `extensions-show-apidump`, `nav-dev-show-controls`.
- Dev tools: `vst-use-oldview`, `vst-use-newview`, `action://audio/dev/use-workermode`, `action://audio/dev/use-drivermode`, `action://audio/dev/use-workerrpcmode`, `multiwindows-dev-show-info`, `autobot-show-scripts`.
- Diagnostics: `diagnostic-show-paths`, `diagnostic-show-profiler`, `diagnostic-show-graphicsinfo`, `diagnostic-show-navigation-tree`, `diagnostic-show-accessible-tree`, `diagnostic-accessible-tree-dump`, `diagnostic-show-engraving-elements`, `diagnostic-show-engraving-undostack`, `diagnostic-show-engraving-style`, `diagnostic-show-actions`, `action://diagnostic/actions/query`, `action://diagnostic/actions/query_params1`, `action://diagnostic/actions/query_params2`.

## Commands with no 4.7 action

30 commands have no paired action. They are new, or the 4.7 Play action calls toggle-play rather than this play command (`command://playback/play`).

`command://app/extensions`, `command://project/continue-last-session`, `command://notation/select/notes-in-chord`, `command://notation/apply-page-lock`, `command://notation/toggle-page-lock`, `command://notation/make-into-page`, `command://notation/move-system-to-page/previous`, `command://notation/move-system-to-page/next`, `command://notation/open-editgridsize`, `command://notation/change-dynamic/increase`, `command://notation/change-dynamic/decrease`, `command://notation/add-boxline`, `command://notation/freeze-current-placement`, `command://notation/set-beam/selected-range`, `command://notation/toggle-automation`, `command://notation/select-automation-type`, `command://notation/view/zoom-to-percent`, `command://notation/piano-keyboard/set-number-of-keys`, `command://notation/diagnostic/view-redraw`, `command://notation/diagnostic/show-origin-and-combined`, `command://playback/play`, `command://playback/process-onlinesounds`, `command://playback/toggle-mixer-section`, `command://playback/toggle-aux-send`, `command://playback/toggle-aux-channel`, `command://palette/toggle-single-click-to-open`, `command://palette/toggle-single-palette`, `command://palette/toggle-drag-enabled`, `command://palette/expand-all`, `command://palette/collapse-all`.
