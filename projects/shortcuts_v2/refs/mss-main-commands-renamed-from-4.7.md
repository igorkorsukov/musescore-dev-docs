# Commands whose title differs from the 4.7 action

Commands in the current tree whose display title is not the same string as the title of the paired MuseScore Studio 4.7 action. Pairs come from [mss-4.7-actions-to-main-commands.md](mss-4.7-actions-to-main-commands.md). The same rows are in [mss-main-commands-renamed-from-4.7.csv](mss-main-commands-renamed-from-4.7.csv).

A command is listed when `show(command title)` differs from `show(action title)`. `show` only collapses whitespace and treats `…` and `...` as the same character. Letter case is kept, so `Show skylines` / `Show Skylines` is included. An empty action title counts as a difference: the command now has a title the action did not.

82 commands, 83 rows. `command://notation/cancel` is two rows because both `action://cancel` and `action://notation/cancel` have no title.

11 duration rows are the tablature action only. The staff action keeps the command title (`Whole note`, `Half note`, and so on). Both actions share that one command, and the tablature title drops `(TAB)`.

20 rows had no action title: both cancel actions, the notation context menu, Edit strings, and the 16 navigation actions.

## Fields

- **command_id** — current command id.
- **command_title** — current English title, mnemonic marker already removed.
- **action_code** — paired 4.7 action.
- **action_title** — 4.7 English title. Empty in the CSV when the action sets none. The table below shows that empty title as —.

| command_id | command_title | action_code | action_title |
| --- | --- | --- | --- |
| `command://dock/restore-default-layout` | Restore default layout | `dock-restore-default-layout` | Restore the default layout |
| `command://notation/cancel` | Cancel | `action://cancel` | — |
| `command://notation/cancel` | Cancel | `action://notation/cancel` | — |
| `command://notation/move-horizontal/right` | Move right | `notation-move-right` | Next chord / Shift text right |
| `command://notation/move-horizontal/left` | Move left | `notation-move-left` | Previous chord / Shift text left |
| `command://notation/move-horizontal/right-quick` | Move right quickly | `notation-move-right-quickly` | Next measure / Shift text right quickly |
| `command://notation/move-horizontal/left-quick` | Move left quickly | `notation-move-left-quickly` | Previous measure / Shift text left quickly |
| `command://notation/change-pitch/up` | Pitch up | `pitch-up` | Up |
| `command://notation/change-pitch/down` | Pitch down | `pitch-down` | Down |
| `command://notation/change-pitch/down-octave` | Pitch down octave | `pitch-down-octave` | Down octave |
| `command://notation/change-pitch/up-octave` | Pitch up octave | `pitch-up-octave` | Up octave |
| `command://notation/open-selection-options` | Selection options | `select-dialog` | More… |
| `command://notation/open-parts` | Parts… | `parts` | Parts |
| `command://notation/view/show-search` | Show search | `find` | Find / Go to |
| `command://notation/open-staff-properties` | Instrument / Staff properties… | `staff-properties` | Staff/Part properties… |
| `command://notation/enter-rest` | Enter rest | `rest` | Rest |
| `command://notation/enter-rest-tab` | Enter rest (TAB) | `rest-TAB` | Rest (TAB) |
| `command://notation/show-location` | Show location | `get-location` | Accessibility: Get location |
| `command://notation/add-to-selection/prev-measure` | Add previous measure to selection | `select-prev-measure` | Select to beginning of measure |
| `command://notation/add-to-selection/next-measure` | Add next measure to selection | `select-next-measure` | Select to end of measure |
| `command://notation/add-to-selection/begin-system` | Select to beginning of system | `select-begin-line` | Select to beginning of line |
| `command://notation/add-to-selection/end-system` | Select to end of system | `select-end-line` | Select to end of line |
| `command://notation/text-navigate/next-word` | Edit next word | `next-word` | Next word |
| `command://notation/text-navigate/next-element` | Edit next text element | `next-text-element` | Next text element |
| `command://notation/text-navigate/prev-element` | Edit previous text element | `prev-text-element` | Previous text element |
| `command://notation/edittext/fontstyle/bold` | Toggle bold | `text-b` | Bold face |
| `command://notation/edittext/fontstyle/italic` | Toggle italic | `text-i` | Italic |
| `command://notation/edittext/fontstyle/underline` | Toggle underline | `text-u` | Underline |
| `command://notation/edittext/fontstyle/strike` | Toggle strike | `text-s` | Strikethrough |
| `command://notation/edittext/valign/subscript` | Toggle subscript | `text-sub` | Subscript |
| `command://notation/edittext/valign/superscript` | Toggle superscript | `text-sup` | Superscript |
| `command://notation/add-ornament/turn-up` | Toggle turn up | `add-turn-up` | Toggle vertical turn |
| `command://notation/toggle-autoplace/all` | Toggle automatic placement for all | `autoplace-enabled` | Toggle automatic placement for entire score |
| `command://notation/toggle-note-input/by-note-name` | Note input by note name | `note-input-by-note-name` | Input by note name |
| `command://notation/toggle-note-input/by-duration` | Note input by duration | `note-input-by-duration` | Input by duration |
| `command://notation/set-duration/breve` | Breve | `note-breve` | Double whole note |
| `command://notation/set-duration/whole` | Whole note | `pad-note-1-TAB` | Whole note (TAB) |
| `command://notation/set-duration/half` | Half note | `pad-note-2-TAB` | Half note (TAB) |
| `command://notation/set-duration/quarter` | Quarter note | `pad-note-4-TAB` | Quarter note (TAB) |
| `command://notation/set-duration/eighth` | Eighth note | `pad-note-8-TAB` | Eighth note (TAB) |
| `command://notation/set-duration/16th` | 16th note | `pad-note-16-TAB` | 16th note (TAB) |
| `command://notation/set-duration/32nd` | 32nd note | `pad-note-32-TAB` | 32nd note (TAB) |
| `command://notation/set-duration/64th` | 64th note | `pad-note-64-TAB` | 64th note (TAB) |
| `command://notation/set-duration/128th` | 128th note | `pad-note-128-TAB` | 128th note (TAB) |
| `command://notation/set-duration/256th` | 256th note | `pad-note-256-TAB` | 256th note (TAB) |
| `command://notation/set-duration/512th` | 512th note | `pad-note-512-TAB` | 512th note (TAB) |
| `command://notation/set-duration/1024th` | 1024th note | `pad-note-1024-TAB` | 1024th note (TAB) |
| `command://notation/select/next-segment` | Next segment element | `next-segment-element` | Accessibility: Next segment element |
| `command://notation/select/prev-segment` | Previous segment element | `prev-segment-element` | Accessibility: Previous segment element |
| `command://notation/view/context-menu-of-selection` | Context menu of selection | `notation-context-menu` | — |
| `command://notation/diagnostic/show-element-bounding-rects` | Show element bounding rects | `show-element-bounding-rects` | Show element bounding rectangles |
| `command://notation/diagnostic/show-skylines` | Show Skylines | `show-skylines` | Show skylines |
| `command://notation/diagnostic/show-system-bounding-rects` | Show system bounding rects | `show-system-bounding-rects` | Show system bounding rectangles |
| `command://notation/diagnostic/show-line-attach-points` | Show line attach points | `show-line-attach-points` | Show line-attach points |
| `command://notation/diagnostic/mark-empty-staff` | Mark empty staff | `mark-empty-staff-visibility-overrides` | Mark empty staff visibility overrides |
| `command://notation/open-edit-strings` | Edit strings… | `edit-strings` | — |
| `command://playback/toggle-play` | Play toggle | `play` | Play |
| `command://playback/toggle-loop` | Loop toggle | `loop` | Loop playback |
| `command://playback/toggle-metronome` | Metronome toggle | `metronome` | Metronome |
| `command://playback/toggle-midi` | MIDI toggle | `midi-on` | Enable MIDI input |
| `command://playback/toggle-countin` | Count-in when playing | `countin` | Enable count-in when playing |
| `command://playback/set-loop/in` | Loop in | `loop-in` | Set loop marker left |
| `command://playback/set-loop/out` | Loop out | `loop-out` | Set loop marker right |
| `command://playback/clear-onlinesounds-cache` | Clear online sounds cache | `clear-online-sounds-cache` | Clear online sounds cache for this score |
| `command://palette/toggle-special-characters` | Special characters… | `show-keys` | Insert special characters… |
| `command://navigation/next-section` | Next section | `nav-next-section` | — |
| `command://navigation/prev-section` | Previous section | `nav-prev-section` | — |
| `command://navigation/next-panel` | Next panel | `nav-next-panel` | — |
| `command://navigation/prev-panel` | Previous panel | `nav-prev-panel` | — |
| `command://navigation/next-tab` | Next tab | `nav-next-tab` | — |
| `command://navigation/prev-tab` | Previous tab | `nav-prev-tab` | — |
| `command://navigation/right` | Right | `nav-right` | — |
| `command://navigation/left` | Left | `nav-left` | — |
| `command://navigation/up` | Up | `nav-up` | — |
| `command://navigation/down` | Down | `nav-down` | — |
| `command://navigation/escape` | Escape | `nav-escape` | — |
| `command://navigation/trigger-control` | Trigger control | `nav-trigger-control` | — |
| `command://navigation/first-control` | First control | `nav-first-control` | — |
| `command://navigation/last-control` | Last control | `nav-last-control` | — |
| `command://navigation/nextrow-control` | Next row control | `nav-nextrow-control` | — |
| `command://navigation/prevrow-control` | Previous row control | `nav-prevrow-control` | — |
| `command://musesampler/check` | Check | `musesampler-check` | Check MuseSampler |
| `command://musesampler/reload` | Reload | `musesampler-reload` | Reload MuseSampler |
