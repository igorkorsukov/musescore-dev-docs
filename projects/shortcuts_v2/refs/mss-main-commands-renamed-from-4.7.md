# Commands whose title differs from the 4.7 action

Commands in the current tree whose display title is not the same string as the title of the paired MuseScore Studio 4.7 action. Pairs come from [mss-4.7-actions-to-main-commands.md](mss-4.7-actions-to-main-commands.md). The same rows are in [mss-main-commands-renamed-from-4.7.csv](mss-main-commands-renamed-from-4.7.csv).

A command is listed when `show(command title)` differs from `show(action title)`. `show` only collapses whitespace and treats `…` and `...` as the same character. Letter case is kept. An empty action title counts as a difference: the command now has a title the action did not. The description is listed either way, including when it is the same string.

39 commands, 40 rows. `command://notation/cancel` is two rows because both `action://cancel` and `action://notation/cancel` have no title.

20 rows had no action title: both cancel actions, the notation context menu, Edit strings, and the 16 navigation actions.

## Fields

- **command_id** — current command id.
- **command_title** — current English title, mnemonic marker already removed.
- **command_description** — current English description. Empty when the command sets none. The table below shows that empty text as —.
- **action_code** — paired 4.7 action.
- **action_title** — 4.7 English title. Empty in the CSV when the action sets none.
- **action_description** — 4.7 English description. Empty in the CSV when the action sets none.

| command_id | command_title | command_description | action_code | action_title | action_description |
| --- | --- | --- | --- | --- | --- |
| `command://notation/cancel` | Cancel | Cancel the current notation operation | `action://cancel` | — | — |
| `command://notation/cancel` | Cancel | Cancel the current notation operation | `action://notation/cancel` | — | — |
| `command://notation/change-pitch/up` | Pitch up | Pitch up the current note | `pitch-up` | Up | Move pitch/selection up |
| `command://notation/change-pitch/down` | Pitch down | Pitch down the current note | `pitch-down` | Down | Move pitch/selection down |
| `command://notation/change-pitch/down-octave` | Pitch down octave | Pitch down the current note by an octave | `pitch-down-octave` | Down octave | Move pitch down an octave |
| `command://notation/change-pitch/up-octave` | Pitch up octave | Pitch up the current note by an octave | `pitch-up-octave` | Up octave | Move pitch up an octave |
| `command://notation/add-to-selection/prev-measure` | Add previous measure to selection | Add to selection: previous measure | `select-prev-measure` | Select to beginning of measure | Select to beginning of measure |
| `command://notation/add-to-selection/next-measure` | Add next measure to selection | Add to selection: next measure | `select-next-measure` | Select to end of measure | Select to end of measure |
| `command://notation/edittext/fontstyle/bold` | Toggle bold | Toggle bold | `text-b` | Bold face | Format text: bold |
| `command://notation/edittext/fontstyle/italic` | Toggle italic | Toggle italic | `text-i` | Italic | Format text: italic |
| `command://notation/edittext/fontstyle/underline` | Toggle underline | Toggle underline | `text-u` | Underline | Format text: underline |
| `command://notation/edittext/fontstyle/strike` | Toggle strike | Toggle strike | `text-s` | Strikethrough | Format text: strikethrough |
| `command://notation/edittext/valign/subscript` | Toggle subscript | Toggle subscript | `text-sub` | Subscript | Format text: subscript |
| `command://notation/edittext/valign/superscript` | Toggle superscript | Toggle superscript | `text-sup` | Superscript | Format text: superscript |
| `command://notation/add-ornament/turn-up` | Toggle turn up | Add ornament: turn up | `add-turn-up` | Toggle vertical turn | Add ornament: vertical turn |
| `command://notation/toggle-note-input/by-duration` | Note input by duration | Toggle note input mode by duration | `note-input-by-duration` | Input by duration | Toggle note input mode: input by duration |
| `command://notation/set-duration/breve` | Breve | Set duration: breve | `note-breve` | Double whole note | Set duration: double whole note |
| `command://notation/view/context-menu-of-selection` | Context menu of selection | Open context menu of selection | `notation-context-menu` | — | — |
| `command://notation/diagnostic/show-element-bounding-rects` | Show element bounding rects | Diagnostic: Show element bounding rects | `show-element-bounding-rects` | Show element bounding rectangles | Show/hide element bounding rectangles |
| `command://notation/diagnostic/show-skylines` | Show Skylines | Diagnostic: Show Skylines | `show-skylines` | Show skylines | Show/hide skylines |
| `command://notation/diagnostic/show-system-bounding-rects` | Show system bounding rects | Diagnostic: Show system bounding rects | `show-system-bounding-rects` | Show system bounding rectangles | Show/hide system bounding rectangles |
| `command://notation/diagnostic/show-line-attach-points` | Show line attach points | Diagnostic: Show line attach points | `show-line-attach-points` | Show line-attach points | Show/hide line-attach points |
| `command://notation/diagnostic/mark-empty-staff` | Mark empty staff | Diagnostic: Mark empty staff | `mark-empty-staff-visibility-overrides` | Mark empty staff visibility overrides | Mark empty staff visibility overrides |
| `command://notation/open-edit-strings` | Edit strings… | Edit strings | `edit-strings` | — | — |
| `command://navigation/next-section` | Next section | Navigate next section | `nav-next-section` | — | — |
| `command://navigation/prev-section` | Previous section | Navigate previous section | `nav-prev-section` | — | — |
| `command://navigation/next-panel` | Next panel | Navigate next panel | `nav-next-panel` | — | — |
| `command://navigation/prev-panel` | Previous panel | Navigate previous panel | `nav-prev-panel` | — | — |
| `command://navigation/next-tab` | Next tab | Navigate next tab | `nav-next-tab` | — | — |
| `command://navigation/prev-tab` | Previous tab | Navigate previous tab | `nav-prev-tab` | — | — |
| `command://navigation/right` | Right | Navigate right | `nav-right` | — | — |
| `command://navigation/left` | Left | Navigate left | `nav-left` | — | — |
| `command://navigation/up` | Up | Navigate up | `nav-up` | — | — |
| `command://navigation/down` | Down | Navigate down | `nav-down` | — | — |
| `command://navigation/escape` | Escape | Navigate escape | `nav-escape` | — | — |
| `command://navigation/trigger-control` | Trigger control | Navigate trigger control | `nav-trigger-control` | — | — |
| `command://navigation/first-control` | First control | Navigate first control | `nav-first-control` | — | — |
| `command://navigation/last-control` | Last control | Navigate last control | `nav-last-control` | — | — |
| `command://navigation/nextrow-control` | Next row control | Navigate next row control | `nav-nextrow-control` | — | — |
| `command://navigation/prevrow-control` | Previous row control | Navigate previous row control | `nav-prevrow-control` | — | — |
