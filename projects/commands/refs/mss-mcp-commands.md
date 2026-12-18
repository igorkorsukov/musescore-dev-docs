# MCP commands

Static MuseScore Studio commands that MCP lists as tools. A command is included when its `Availability` flag contains `MCP`: `API`, `All`, or the flag left unset. An unset flag uses the `CommandInfo` default, `All`.

Taken from MSS `5593710517` (2026-12-17) and the framework checkout `7927849c3a` (2026-12-17). MSS records the framework at `76eca2a6af`; the commits between them do not change this list. Test directories are excluded. One row per command is in [mss-mcp-commands.csv](mss-mcp-commands.csv). One row per argument is in [mss-mcp-command-arguments.csv](mss-mcp-command-arguments.csv).

## Fields

- **Tool** — the name `tools/list` returns. `command://notation/add-note` is `notation.add-note`.
- **Title** — English source text, with the mnemonic marker removed. In source, `&` marks the mnemonic character and `&&` is a literal `&`. MCP sends the title with those markers still in the string.
- **Description** — English source text.
- **Arguments** — the input schema. An argument is required unless it is marked optional. An enum travels as a string; the listed values are the wire values. Bounds are inclusive.
- **Returns** — the output schema, when the command declares one.

The annotation default is destructive. A command listed here keeps that default unless a line says otherwise. Extension actions are registered later, one command per action, and they do not set `Availability`, so each of them inherits `All` and is visible to MCP. How many there are depends on the installed extensions. They are not in this list.

## Counts

222 commands. 69 take arguments. 1 returns data.

14 of them omit the availability flag. They are listed because the default is `All`.

| Module | Commands | With arguments |
| --- | ---: | ---: |
| notation | 166 | 58 |
| playback | 21 | 8 |
| project | 9 | 2 |
| appshell | 1 | 1 |
| instrumentsscene | 2 | 0 |
| framework/ui | 16 | 0 |
| framework/dockwindow | 1 | 0 |
| framework/workspace | 2 | 0 |
| framework/update | 1 | 0 |
| framework/musesampler | 2 | 0 |
| framework/diagnostics | 1 | 0 |

## notation

### notation.add-accidental-brackets

`command://notation/add-accidental-brackets`

**Add brackets or braces to accidental.** Add brackets or braces to the selected accidental

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `mode` | string | yes | brackets, braces | Brackets or braces |

### notation.add-boxes

`command://notation/add-boxes`

**Add boxes.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | vertical, horizontal, measure, text, fret | Box type |
| `target` | string | yes | after-selection, before-selection, at-start-of-score, at-end-of-score | Target |
| `count` | integer | no |  | Count |
| `need-input-count` | boolean | no |  | Need input count (interactive mode) |

### notation.add-boxline

`command://notation/add-boxline`

**Box (staff-attached).** Add box (staff-attached)

No arguments.

### notation.add-clef

`command://notation/add-clef`

**Add clef.** Insert a clef at the current position

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | G (treble clef), G15mb (treble clef 15ma bassa), G8vb (treble clef 8va bassa), G8va (treble clef 8va alta), G15ma (treble clef 15ma alta), G8vbo (double treble clef 8va bassa on 2nd line), G8vbp (treble clef optional 8va bassa), G1 (french violin clef), C1 (soprano clef), C2 (mezzo-soprano clef), C3 (alto clef), C4 (tenor clef), C5 (baritone clef (C clef)), C_19C (C clef, H shape (19th century)), C1_F18C (soprano clef (French, 18th century)), C3_F18C (alto clef (French, 18th century)), C4_F18C (tenor clef (French, 18th century)), C1_F20C (soprano clef (French, 20th century)), C3_F20C (alto clef (French, 20th century)), C4_F20C (tenor clef (French, 20th century)), F (bass clef), F15mb (bass clef 15ma bassa), F8vb (bass clef 8va bassa), F8va (bass clef 8va alta), F15ma (bass clef 15ma alta), F3 (baritone clef (F clef)), F5 (subbass clef), F_F18C (F clef (French, 18th century)), F_19C (F clef (19th century)), PERC (percussion), PERC2 (percussion 2), TAB (tablature), TAB4 (tablature 4 lines), TAB2 (tablature serif), TAB4_SERIF (tablature serif 4 lines), C4_8VB (tenor clef 8va bassa), G8vbc (G clef ottava bassa with C clef) | Clef type |

### notation.add-drum-note

`command://notation/add-drum-note`

**Add drum note.**

| Argument | Type | Required | Bounds | Values | Description |
| --- | --- | --- | --- | --- | --- |
| `pitch` | integer | yes | 0..127 |  | Drum pitch (e.g. 35, 36, 37, 38, 39, 40, 41) |
| `mode` | string | yes |  | to-current-chord (add to current chord), to-next-chord (add to next chord), insert-to-chord | Adding mode |

### notation.add-figured-bass

`command://notation/add-figured-bass`

**Figured bass.** Add text: figured bass

No arguments.

### notation.add-fret

`command://notation/add-fret`

**Add fret.**

| Argument | Type | Required | Bounds | Description |
| --- | --- | --- | --- | --- |
| `num` | integer | yes | 0..14 | Number |

### notation.add-fretboard-diagram

`command://notation/add-fretboard-diagram`

**Add fretboard diagram.**

No arguments.

### notation.add-full-measure-rest

`command://notation/add-full-measure-rest`

**Full measure rest.** Insert full measure rest

No arguments.

### notation.add-grace-note

`command://notation/add-grace-note`

**Add grace note.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | normal, acciaccatura, appoggiatura, grace4, grace16, grace32, grace8-after, grace16-after, grace32-after | Grace note type |

### notation.add-guitar-bend

`command://notation/add-guitar-bend`

**Add guitar bend.** Add a guitar bend

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | bend (standard bend), pre-bend, grace-note-bend, slight-bend, dive, pre-dive, dip, scoop | Guitar bend type |

### notation.add-hairpin

`command://notation/add-hairpin`

**Add hairpin.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | crescendo (crescendo hairpin), diminuendo (diminuendo hairpin), crescendo-line, diminuendo-line | Hairpin type |

### notation.add-hammer-on-pull-off

`command://notation/add-hammer-on-pull-off`

**Hammer-on/pull-off.** Add hammer-on/pull-off

No arguments.

### notation.add-image

`command://notation/add-image`

**Image.** Add image

No arguments.

### notation.add-interval

`command://notation/add-interval`

**Add interval.**

| Argument | Type | Required | Bounds | Description |
| --- | --- | --- | --- | --- |
| `interval` | integer | yes | -10..10 | Interval from -10 to 10, excluding 0 and -1 |

### notation.add-note

`command://notation/add-note`

**Add note.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `note` | string | yes | c (note C), d (note D), e (note E), f (note F), g (note G), a (note A), b (note B) | Note name |
| `mode` | string | no | to-current-chord (add to current chord), to-next-chord (add to next chord), insert-to-chord | Adding mode |

### notation.add-noteline

`command://notation/add-noteline`

**Note-anchored line.** Add note-anchored line

No arguments.

### notation.add-ornament

`command://notation/add-ornament`

**Add ornament.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | turn, turn-inverted, turn-slash, turn-up, turn-inverted-up, trill, short-trill, mordent, haydn, tremblement, prall-mordent, shake, shake-muffat, tremblement-couperin | Ornament type |

### notation.add-ottava

`command://notation/add-ottava`

**Add ottava.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | 8va (8va alta), 8vb (8va bassa), 15ma (15ma alta), 15mb (15ma bassa), 22ma (22ma alta), 22mb (22ma bassa) | Ottava type |

### notation.add-parentheses

`command://notation/add-parentheses`

**Add parentheses to element.**

No arguments.

### notation.add-slur

`command://notation/add-slur`

**Slur.** Add slur

No arguments.

### notation.add-text

`command://notation/add-text`

**Add text.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | title, subtitle, composer, lyricist, instrument-excerpt, frame, system, staff, expression, rehearsalmark, instrument-change, fingering, sticking, chord, roman-numeral, nashville-number, lyrics, tempo | Text style type |

### notation.add-to-selection

`command://notation/add-to-selection`

**Add to selection.** Add items to selection by target

Annotations: None.

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `target` | string | yes | first-item (select first item), last-item (select last item), next-item (select next item), prev-item (select previous item), next-segment (select next segment), prev-segment (select previous segment), next-chord (select next chord), prev-chord (select previous chord), next-measure (select next measure), prev-measure (select previous measure), next-track (select next track), prev-track (select previous track), next-frame (select next frame), prev-frame (select previous frame), next-system (select next system), prev-system (select previous system), above-staff (select above staff), below-staff (select below staff), up-note-in-chord (select up note in chord), down-note-in-chord (select down note in chord), top-note-in-chord (select top note in chord), bottom-note-in-chord (select bottom note in chord), top-staff (select top staff), notes-in-chord (select notes in chord), empty-trailing-measure (select empty trailing measure), similar (select similar), similar-in-staff (select similar in staff), similar-in-range (select similar in range), all (select all), section (select section), begin-system (select begin system), end-system (select end system), begin-score (select begin score), end-score (select end score) | Selection target |

### notation.add-tuplet

`command://notation/add-tuplet`

**Tuplet.** Add tuplet

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `ratio` | string | yes |  | Tuplet ratio (e.g. 3/2, 4/3, 5/4, 6/5, 7/6, 8/7, 9/8) |
| `number-type` | string | no | number (show number), relation (show relation), none (no text), default (default (from style)) | Tuplet number type |
| `bracket-type` | string | no | auto (auto bracket), show (show bracket), none (no bracket), default (default (from style)) | Tuplet bracket type |
| `auto-baselen` | boolean | no |  | Auto base length |
| `selected-duration-as` | string | no | subdivision, tuplet-length, default (default (from configuration)) | Use selected duration as subdivision or tuplet-length |

### notation.apply-page-lock

`command://notation/apply-page-lock`

**Add/remove page lock.**

No arguments.

### notation.apply-system-lock

`command://notation/apply-system-lock`

**Add/remove system lock.**

No arguments.

### notation.automation-delete

`command://notation/automation-delete`

**Delete automation node.** Delete the selected automation node and select an adjacent node

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `select-direction` | string | yes | left, right | Direction of the node to select after deleting |

### notation.automation-navigate

`command://notation/automation-navigate`

**Navigate automation nodes.** Select an automation node relative to the selected one

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | left, right, up, down | Direction in which to move |
| `to-top-bottom` | boolean | no |  | When moving up or down, move to the top or bottom staff |

### notation.automation-nudge

`command://notation/automation-nudge`

**Nudge automation node.** Nudge the selected automation node

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | left, right, up, down | Direction in which to nudge: up and down change the value, left and right change the position |
| `more` | boolean | no |  | Nudge by a larger amount |

### notation.cancel

`command://notation/cancel`

**Cancel.** Cancel the current notation operation

No arguments.

### notation.change-duration

`command://notation/change-duration`

**Change duration.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `mode` | string | yes | double, halve, double-dotted, halve-dotted | Change duration mode |

### notation.change-dynamic

`command://notation/change-dynamic`

**Change dynamics.** Change selected dynamics

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `delta` | integer | yes | Delta (+1 increase, -1 decrease) |

### notation.change-leading-space

`command://notation/change-leading-space`

**Change leading space.** Change the leading space of the selected notes or rests

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | left, right | Right increases the leading space, left decreases it |
| `step` | string | no | element (next element), quick (quickly) | Step size: element (normal) or quick (larger) |

### notation.change-pitch

`command://notation/change-pitch`

**Change pitch.** Change pitch by a chromatic step, a diatonic step, or an octave

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | up, down | Direction |
| `step` | string | yes | chromatic (chromatic step), octave, diatonic (diatonic step) | Pitch step |
| `alterations` | string | no | respell (respell from the key), keep-alterations (keep degree alterations) | How a diatonic step treats accidentals |

### notation.change-stretch

`command://notation/change-stretch`

**Change layout stretch.**

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `value` | number | yes | Stretch delta |

### notation.copy

`command://notation/copy`

**Copy.** Copy the current notation element

Annotations: Idempotent.

No arguments.

### notation.copy-lyrics

`command://notation/copy-lyrics`

**Copy lyrics to clipboard.** Copy lyrics

No arguments.

### notation.copy-paste-swap

`command://notation/copy-paste-swap`

**Swap with clipboard.** Copy/paste: swap with clipboard

No arguments.

### notation.cross-staff-move

`command://notation/cross-staff-move`

**Move to staff.** Move selected note/rest to the staff above or below

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | up, down | Staff direction |

### notation.cut

`command://notation/cut`

**Cut.** Cut the current notation element

No arguments.

### notation.delete

`command://notation/delete`

**Delete.** Delete the current notation element

No arguments.

### notation.diagnostic.check-for-score-corruptions

`command://notation/diagnostic/check-for-score-corruptions`

**Check for score corruptions.** Diagnostic: Check for score corruptions

No arguments.

### notation.diagnostic.color-element-shapes

`command://notation/diagnostic/color-element-shapes`

**Color element shapes.** Diagnostic: Color element shapes

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.color-segment-shapes

`command://notation/diagnostic/color-segment-shapes`

**Color segment shapes.** Diagnostic: Color segment shapes

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.mark-corrupted-measures

`command://notation/diagnostic/mark-corrupted-measures`

**Mark corrupted measures.** Diagnostic: Mark corrupted measures

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.mark-empty-staff

`command://notation/diagnostic/mark-empty-staff`

**Mark empty staff.** Diagnostic: Mark empty staff

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.show-element-bounding-rects

`command://notation/diagnostic/show-element-bounding-rects`

**Show element bounding rects.** Diagnostic: Show element bounding rects

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.show-element-masks

`command://notation/diagnostic/show-element-masks`

**Show element masks.** Diagnostic: Show element masks

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.show-gap-rests

`command://notation/diagnostic/show-gap-rests`

**Show gap rests.** Diagnostic: Show gap rests

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.show-line-attach-points

`command://notation/diagnostic/show-line-attach-points`

**Show line attach points.** Diagnostic: Show line attach points

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.show-origin-and-combined

`command://notation/diagnostic/show-origin-and-combined`

**Show origin and combined.** Diagnostic: Show origin and combined

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.show-segment-shapes

`command://notation/diagnostic/show-segment-shapes`

**Show segment shapes.** Diagnostic: Show segment shapes

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.show-skylines

`command://notation/diagnostic/show-skylines`

**Show Skylines.** Diagnostic: Show Skylines

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.show-system-bounding-rects

`command://notation/diagnostic/show-system-bounding-rects`

**Show system bounding rects.** Diagnostic: Show system bounding rects

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.diagnostic.view-redraw

`command://notation/diagnostic/view-redraw`

**View redraw.** Diagnostic: Redraw the view

No arguments.

### notation.editlyrics-add-melisma

`command://notation/editlyrics-add-melisma`

**Add extension line.** Lyrics: enter extension line

No arguments.

### notation.editlyrics-add-verse

`command://notation/editlyrics-add-verse`

**Add lyrics verse.**

No arguments.

### notation.edittext-advance

`command://notation/edittext-advance`

**Advance cursor.** Advance cursor in chord symbols / figured bass

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `duration` | string | yes | longa, breve, whole, half, quarter, eighth, 16th, 32nd, 64th, 128th, 256th, 512th, 1024th | Duration to advance by |

### notation.edittext.fontstyle

`command://notation/edittext/fontstyle`

**Toggle font style.** Toggle font style of the edited text

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `style` | string | yes | bold, italic, underline, strike | Font style |

### notation.edittext.valign

`command://notation/edittext/valign`

**Toggle vertical alignment.** Toggle subscript / superscript of the edited text

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `align` | string | yes | subscript, superscript | Vertical alignment |

### notation.enharmonic-spell

`command://notation/enharmonic-spell`

**Change enharmonic spelling.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `mode` | string | yes | both (concert and transposed pitch), current (current pitch mode only) | Enharmonic spelling mode |

### notation.enter-rest

`command://notation/enter-rest`

**Rest.** Enter rest

No arguments.

### notation.enter-rest-tab

`command://notation/enter-rest-tab`

**Rest (TAB).** Enter rest (TAB)

No arguments.

### notation.extend-to-next-note

`command://notation/extend-to-next-note`

**Extend to next note.**

No arguments.

### notation.flip

`command://notation/flip`

**Flip direction.**

Availability flag omitted, so the default `All` applies.

No arguments.

### notation.flip-horizontally

`command://notation/flip-horizontally`

**Flip horizontally.**

No arguments.

### notation.freeze-current-placement

`command://notation/freeze-current-placement`

**Freeze current placement.** Turn off auto-place and freeze the selection’s current position

No arguments.

### notation.join-measures

`command://notation/join-measures`

**Join selected measures.**

No arguments.

### notation.load-style

`command://notation/load-style`

**Load style…**

No arguments.

### notation.lock-all-systems-and-pages

`command://notation/lock-all-systems-and-pages`

**Lock all systems and pages.** Lock all systems and pages in the selection, or in the whole score if nothing is selected

No arguments.

### notation.lyrics-navigate

`command://notation/lyrics-navigate`

**Navigate lyrics.** Navigate between lyric verses or syllables

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `action` | string | yes | next-verse (next lyric verse), prev-verse (previous lyric verse), next-syllable | Lyrics navigation action |

### notation.make-into-page

`command://notation/make-into-page`

**Create page from selection.**

No arguments.

### notation.make-into-system

`command://notation/make-into-system`

**Create system from selection.**

No arguments.

### notation.mirror-notehead

`command://notation/mirror-notehead`

**Mirror notehead.**

No arguments.

### notation.move-horizontal

`command://notation/move-horizontal`

**Move horizontally.** Go to the next or previous notation element

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | left, right | Direction |
| `step` | string | yes | element (next element), quick (quickly) | How far to move |

### notation.move-measure-to-system

`command://notation/move-measure-to-system`

**Move measure to system.** Move measure to the previous or next system

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | previous, next | System direction |

### notation.move-system-to-page

`command://notation/move-system-to-page`

**Move system to page.** Move system to the previous or next page

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | previous, next | Page direction |

### notation.open-breaks

`command://notation/open-breaks`

**Measures per system…**

No arguments.

### notation.open-edit-strings

`command://notation/open-edit-strings`

**Edit strings…**

No arguments.

### notation.open-editgridsize

`command://notation/open-editgridsize`

**Grid size…**

No arguments.

### notation.open-measure-properties

`command://notation/open-measure-properties`

**Measure properties…**

No arguments.

### notation.open-page-settings

`command://notation/open-page-settings`

**Page settings…**

No arguments.

### notation.open-parts

`command://notation/open-parts`

**Parts.** Manage parts

No arguments.

### notation.open-realizechordsymbols

`command://notation/open-realizechordsymbols`

**Realize chord symbols.**

No arguments.

### notation.open-staff-properties

`command://notation/open-staff-properties`

**Staff/Part properties…**

No arguments.

### notation.open-staff-text-properties

`command://notation/open-staff-text-properties`

**Staff text properties…**

No arguments.

### notation.open-system-text-properties

`command://notation/open-system-text-properties`

**System text properties…**

No arguments.

### notation.open-transpose

`command://notation/open-transpose`

**Transpose…**

No arguments.

### notation.paste

`command://notation/paste`

**Paste.** Paste the current notation element

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | no | default, half (half duration), double (double duration), special | Pasting type |

### notation.piano-keyboard.set-number-of-keys

`command://notation/piano-keyboard/set-number-of-keys`

**Piano keyboard: Set number of keys.** Set number of keys for piano keyboard

Availability flag omitted, so the default `All` applies.

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `keys` | integer | yes | Number of keys |

### notation.pitch-spell

`command://notation/pitch-spell`

**Optimize enharmonic spelling.**

No arguments.

### notation.realtime-advance

`command://notation/realtime-advance`

**Real-time advance.**

No arguments.

### notation.redo

`command://notation/redo`

**Redo.** Redo the last notation operation

No arguments.

### notation.regroup-rhythms

`command://notation/regroup-rhythms`

**Regroup rhythms.**

No arguments.

### notation.remove-empty-trailing-measures

`command://notation/remove-empty-trailing-measures`

**Remove empty trailing measures.**

No arguments.

### notation.remove-layout-breaks-and-locks

`command://notation/remove-layout-breaks-and-locks`

**Remove all layout breaks and locks.** Remove all layout breaks and locks from the selection, or from the whole score if nothing is selected

No arguments.

### notation.remove-selected-range

`command://notation/remove-selected-range`

**Remove selected range.** Delete selected measures

No arguments.

### notation.repeat-selection

`command://notation/repeat-selection`

**Repeat selection.**

No arguments.

### notation.request-noteinput-state

`command://notation/request-noteinput-state`

**Get note input state.**

Annotations: ReadOnly.

No arguments.

Returns:

| Field | Type | Values | Description |
| --- | --- | --- | --- |
| `enabled` | boolean |  | Flag indicating whether the note input mode is enabled |
| `method` | string | default (default note input method), by-note-name (input by note name), by-duration (input by duration), repitch, rhythm, realtime-auto, realtime-manual, timewise | The method used to input the note |

### notation.resequence-rehearsal-marks

`command://notation/resequence-rehearsal-marks`

**Resequence rehearsal marks.**

No arguments.

### notation.reset-beams

`command://notation/reset-beams`

**Reset beams.** Reset beams to default grouping

No arguments.

### notation.reset-shapes-and-positions

`command://notation/reset-shapes-and-positions`

**Reset shapes and positions.**

No arguments.

### notation.reset-text-style-overrides

`command://notation/reset-text-style-overrides`

**Reset text style overrides.** Reset all text style overrides to default

No arguments.

### notation.reset-to-default-layout

`command://notation/reset-to-default-layout`

**Reset entire score to default layout.**

No arguments.

### notation.respell-pitches

`command://notation/respell-pitches`

**Respell pitches.** Respell pitches with sharps or flats

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `mode` | string | yes | sharps, flats | Sharps or flats |

### notation.save-style

`command://notation/save-style`

**Save style…**

No arguments.

### notation.select

`command://notation/select`

**Select.** Select items by target

Annotations: None.

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `target` | string | yes | first-item (select first item), last-item (select last item), next-item (select next item), prev-item (select previous item), next-segment (select next segment), prev-segment (select previous segment), next-chord (select next chord), prev-chord (select previous chord), next-measure (select next measure), prev-measure (select previous measure), next-track (select next track), prev-track (select previous track), next-frame (select next frame), prev-frame (select previous frame), next-system (select next system), prev-system (select previous system), above-staff (select above staff), below-staff (select below staff), up-note-in-chord (select up note in chord), down-note-in-chord (select down note in chord), top-note-in-chord (select top note in chord), bottom-note-in-chord (select bottom note in chord), top-staff (select top staff), notes-in-chord (select notes in chord), empty-trailing-measure (select empty trailing measure), similar (select similar), similar-in-staff (select similar in staff), similar-in-range (select similar in range), all (select all), section (select section), begin-system (select begin system), end-system (select end system), begin-score (select begin score), end-score (select end score) | Selection target |
| `play-mode` | string | no | none (no play), note (play note), chord (play chord) | Play mode |

### notation.select-automation-type

`command://notation/select-automation-type`

**Automation type.** Select automation type

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | dynamics, tempo, volume, pan, master-volume, master-pan | Automation type |

### notation.set-beam

`command://notation/set-beam`

**Set beam.** Set beam by mode

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `mode` | string | yes | auto, none, begin, begin16, begin32, mid | Beam mode |

### notation.set-beam.selected-range

`command://notation/set-beam/selected-range`

**Beam selected range.**

No arguments.

### notation.set-duration

`command://notation/set-duration`

**Set duration.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `duration` | string | yes | longa, breve, whole, half, quarter, eighth, 16th, 32nd, 64th, 128th, 256th, 512th, 1024th | Duration |

### notation.set-visible

`command://notation/set-visible`

**Set visibility.** Set visibility of selected element(s)

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `visible` | boolean | yes | Visible |

### notation.show

`command://notation/show`

**Show.** Toggle score display option

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | invisible (invisible elements), unprintable (formatting), frames, pageborders (page margins), soundflags (sound flags), irregular (irregular measures) | Score display option |

### notation.slash-fill

`command://notation/slash-fill`

**Fill with slashes.**

No arguments.

### notation.slash-rhythm

`command://notation/slash-rhythm`

**Toggle rhythmic slash notation.**

No arguments.

### notation.split-measure

`command://notation/split-measure`

**Split measure before selected note/rest.**

No arguments.

### notation.staff-implode-explode

`command://notation/staff-implode-explode`

**Implode or explode.** Implode or explode the selected staff

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `mode` | string | yes | explode, implode | Implode or explode |

### notation.stretch-reset

`command://notation/stretch-reset`

**Reset layout stretch.**

No arguments.

### notation.swap-chord-rest

`command://notation/swap-chord-rest`

**Move chord/rest.** Move chord/rest left or right

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | left, right | Direction to move the chord or rest |

### notation.swap-voices

`command://notation/swap-voices`

**Swap voices.** Swap two voices

Annotations: None.

| Argument | Type | Required | Bounds | Description |
| --- | --- | --- | --- | --- |
| `voice-a` | integer | yes | 1..4 | First of the two voices to swap |
| `voice-b` | integer | yes | 1..4 | Second of the two voices to swap |

### notation.text-navigate

`command://notation/text-navigate`

**Navigate to text.** Navigate to the next or previous text element

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | next, prev | Navigation direction |
| `mode` | string | no | element, word, beat | Navigation mode |

### notation.toggle-accidental

`command://notation/toggle-accidental`

**Toggle accidental.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | flat2 (double flat), flat, natural, sharp, sharp2 (double sharp) | Accidental type |
| `play-mode` | string | no | none (no play), note (play note), chord (play chord) | Play mode |
| `affect-note-input` | boolean | no |  | Affect note input |

### notation.toggle-articulation

`command://notation/toggle-articulation`

**Toggle articulation.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | marcato, sforzato (accent), tenuto, staccato | Articulation type |

### notation.toggle-automation

`command://notation/toggle-automation`

**Automation.** Toggle automation

No arguments.

### notation.toggle-autoplace

`command://notation/toggle-autoplace`

**Toggle automatic placement.** Toggle automatic placement for the selection or all

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `scope` | string | yes | selection (selected elements), all | Automatic placement scope |

### notation.toggle-bow

`command://notation/toggle-bow`

**Toggle bow.** Toggle bowing

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | up (up bow), down (down bow) | Bow type |

### notation.toggle-concert-pitch

`command://notation/toggle-concert-pitch`

**Concert pitch.** Toggle concert pitch

No arguments.

### notation.toggle-dots

`command://notation/toggle-dots`

**Toggle dots.**

| Argument | Type | Required | Bounds | Description |
| --- | --- | --- | --- | --- |
| `dots` | integer | yes | 1..4 | Number of dots |

### notation.toggle-hide-empty-staves

`command://notation/toggle-hide-empty-staves`

**Toggle empty staves.** Show/hide empty staves

No arguments.

### notation.toggle-laissez-vibrer

`command://notation/toggle-laissez-vibrer`

**Laissez vibrer.** Add laissez vibrer

No arguments.

### notation.toggle-layout-break

`command://notation/toggle-layout-break`

**Add/remove layout break.** Add/remove a system, page, or section break

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | system (system break), page (page break), section (section break) | Layout break type |

### notation.toggle-mmrest

`command://notation/toggle-mmrest`

**Toggle multimeasure rests.**

No arguments.

### notation.toggle-note-input

`command://notation/toggle-note-input`

**Toggle note input.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `method` | string | yes | default (default note input method), by-note-name (input by note name), by-duration (input by duration), repitch, rhythm, realtime-auto, realtime-manual, timewise | Note input method |

### notation.toggle-page-lock

`command://notation/toggle-page-lock`

**Lock/unlock selected page(s).**

No arguments.

### notation.toggle-rest

`command://notation/toggle-rest`

**Rest.** Toggle rest mode for the next note; outside note input, replace selected notes with rests

No arguments.

### notation.toggle-score-lock

`command://notation/toggle-score-lock`

**Lock/unlock all systems.**

No arguments.

### notation.toggle-score-page-lock

`command://notation/toggle-score-page-lock`

**Lock/unlock all pages.**

No arguments.

### notation.toggle-snap-to

`command://notation/toggle-snap-to`

**Toggle snap to item.** Toggle snapping of the selected hairpin or tempo change to the adjacent item

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | prev (snap to the previous item), next (snap to the next item) | Direction of the adjacent item |

### notation.toggle-system-lock

`command://notation/toggle-system-lock`

**Lock/unlock selected system(s).**

No arguments.

### notation.toggle-tie

`command://notation/toggle-tie`

**Tie.** Add tied note

No arguments.

### notation.toggle-visible

`command://notation/toggle-visible`

**Toggle visibility of elements.**

No arguments.

### notation.transpose-semitone

`command://notation/transpose-semitone`

**Transpose by semitone.** Transpose by one semitone

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `direction` | string | yes | up (transpose up), down (transpose down) | Transpose direction |

### notation.undo

`command://notation/undo`

**Undo.** Undo the last notation operation

No arguments.

### notation.unroll-repeats

`command://notation/unroll-repeats`

**Unroll repeats.**

No arguments.

### notation.use-voice

`command://notation/use-voice`

**Voice.** Use voice

Annotations: Idempotent.

| Argument | Type | Required | Bounds | Description |
| --- | --- | --- | --- | --- |
| `voice` | integer | yes | 1..4 | Voice |

### notation.view.bottom-of-last-page

`command://notation/view/bottom-of-last-page`

**Page: Bottom of last.** Jump to bottom of last page

No arguments.

### notation.view.context-menu-of-selection

`command://notation/view/context-menu-of-selection`

**Context menu of selection.** Open context menu of selection

No arguments.

### notation.view.mode-continuous

`command://notation/view/mode-continuous`

**Continuous view (horizontal).** Display continuous view (horizontal)

No arguments of its own. It redirects to `SetViewModeCommand` with fixed arguments.

### notation.view.mode-float

`command://notation/view/mode-float`

**Floating.** Display floating view

No arguments of its own. It redirects to `SetViewModeCommand` with fixed arguments.

### notation.view.mode-page

`command://notation/view/mode-page`

**Page view.** Display page view

No arguments of its own. It redirects to `SetViewModeCommand` with fixed arguments.

### notation.view.mode-single

`command://notation/view/mode-single`

**Continuous view (vertical).** Display continuous view (vertical)

No arguments of its own. It redirects to `SetViewModeCommand` with fixed arguments.

### notation.view.next-page

`command://notation/view/next-page`

**Page: Next.** Jump to next page

No arguments.

### notation.view.next-screen

`command://notation/view/next-screen`

**Screen: Next.** Jump to next screen

No arguments.

### notation.view.prev-page

`command://notation/view/prev-page`

**Page: Previous.** Jump to previous page

No arguments.

### notation.view.prev-screen

`command://notation/view/prev-screen`

**Screen: Previous.** Jump to previous screen

No arguments.

### notation.view.set-view-mode

`command://notation/view/set-view-mode`

**Set view mode.** Set the view mode

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `view-mode` | string | yes | page (page view), float (floating view), continuous (continuous view (horizontal)), single (continuous view (vertical)) | View mode |

### notation.view.show-search

`command://notation/view/show-search`

**Find / Go to.**

No arguments.

### notation.view.top-of-first-page

`command://notation/view/top-of-first-page`

**Page: Top of first.** Jump to top of first page

No arguments.

### notation.view.zoom-in

`command://notation/view/zoom-in`

**Zoom in.**

No arguments.

### notation.view.zoom-out

`command://notation/view/zoom-out`

**Zoom out.**

No arguments.

### notation.view.zoom-to-100

`command://notation/view/zoom-to-100`

**Zoom to 100%.**

No arguments of its own. It redirects to `ZoomToPercentCommand` with fixed arguments.

### notation.view.zoom-to-page-width

`command://notation/view/zoom-to-page-width`

**Zoom to page width.**

No arguments.

### notation.view.zoom-to-percent

`command://notation/view/zoom-to-percent`

**Zoom to percent.**

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `percent` | integer | yes | Percent |

### notation.view.zoom-to-two-pages

`command://notation/view/zoom-to-two-pages`

**Zoom to two pages.**

No arguments.

### notation.view.zoom-to-whole-page

`command://notation/view/zoom-to-whole-page`

**Zoom to whole page.**

No arguments.

### notation.voice-assignment

`command://notation/voice-assignment`

**Change voice assignment.** Change which voices the selection applies to

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `assignment` | string | yes | all-in-instrument (all voices on instrument), all-in-staff (all voices on staff), current-voice-only | Voice assignment |

## playback

### playback.clear-onlinesounds-cache

`command://playback/clear-onlinesounds-cache`

**Clear online sounds cache for this score.**

No arguments.

### playback.midi-input-pitch

`command://playback/midi-input-pitch`

**MIDI input pitch.** Set MIDI input pitch

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `pitch` | string | yes | written (input written pitch), sounding (input sounding pitch) | MIDI input pitch |

### playback.pause

`command://playback/pause`

**Pause.** Pause playback

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `select` | boolean | no | Select playback position |

### playback.play

`command://playback/play`

**Play.** Play the current score

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `selection` | boolean | no | Play from selection |

### playback.process-onlinesounds

`command://playback/process-onlinesounds`

**Process online sounds.**

No arguments.

### playback.reload-playback-cache

`command://playback/reload-playback-cache`

**Reload playback cache.**

No arguments.

### playback.rewind

`command://playback/rewind`

**Rewind.**

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `position` | number | no | Playback position in seconds |

### playback.set-loop

`command://playback/set-loop`

**Set loop boundary.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `type` | string | yes | loop-in (set loop marker left), loop-out (set loop marker right) | Loop boundary type |

### playback.stop

`command://playback/stop`

**Stop.** Stop playback

No arguments.

### playback.toggle-aux-channel

`command://playback/toggle-aux-channel`

**Toggle aux channel.**

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `auxchannel-index` | integer | yes | Aux channel index |

### playback.toggle-aux-send

`command://playback/toggle-aux-send`

**Toggle aux send.**

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `auxsend-index` | integer | yes | Aux send index |

### playback.toggle-chordsymbols

`command://playback/toggle-chordsymbols`

**Play chord symbols.** Toggle play chord symbols

No arguments.

### playback.toggle-countin

`command://playback/toggle-countin`

**Enable count-in when playing.**

No arguments.

### playback.toggle-hear-playback-when-editing

`command://playback/toggle-hear-playback-when-editing`

**Hear playback when editing.** Toggle hear playback when editing

No arguments.

### playback.toggle-loop

`command://playback/toggle-loop`

**Loop playback.** Toggle ‘Loop playback’

No arguments.

### playback.toggle-metronome

`command://playback/toggle-metronome`

**Metronome.** Toggle metronome playback

No arguments.

### playback.toggle-midi

`command://playback/toggle-midi`

**Enable MIDI input.** Toggle MIDI input

No arguments.

### playback.toggle-mixer-section

`command://playback/toggle-mixer-section`

**Toggle mixer section.**

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `section` | string | yes | labels, sound, audio-fx, balance, volume, fader, mute-and-solo, title | Mixer section (labels, sound, audio-fx, balance, volume, fader, mute-and-solo, title) |

### playback.toggle-pan

`command://playback/toggle-pan`

**Pan score automatically.** Toggle pan score automatically during playback

No arguments.

### playback.toggle-play

`command://playback/toggle-play`

**Play.**

No arguments.

### playback.toggle-repeats

`command://playback/toggle-repeats`

**Play repeats.** Toggle play repeats

No arguments.

## project

### project.clear-recent

`command://project/clear-recent`

**Clear list of recent files.**

No arguments.

### project.close

`command://project/close`

**Close.** Close the project

No arguments.

### project.continue-last-session

`command://project/continue-last-session`

**Continue last session.** Continue the last session

No arguments.

### project.convert-to-score

`command://project/convert-to-score`

**Convert file…** Convert a file to a score

No arguments.

### project.export

`command://project/export`

**Export…** Export the project

No arguments.

### project.open

`command://project/open`

**Open…** Open a project

| Argument | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | no | URL of the project to open (optional) |
| `display_name` | string | no | Display name of the project (optional) |

### project.publish

`command://project/publish`

**Publish to MuseScore.com…** Publish the project to MuseScore.com

No arguments.

### project.save

`command://project/save`

**Save.** Save the project

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `kind` | string | no | save, as (save as), at (save at), copy (save a copy), selection (save selection), cloud (save to cloud) | Save kind |
| `path` | string | no |  | Path of the project to save |

### project.share-audio

`command://project/share-audio`

**Share on Audio.com…** Share the project on Audio.com

No arguments.

## appshell

### app.dock.toggle

`command://app/dock/toggle`

**Toggle panel.** Show or hide a panel

| Argument | Type | Required | Values | Description |
| --- | --- | --- | --- | --- |
| `panel` | string | yes | playback (playback controls), note-input (note input toolbar), palettes, instruments (layout panel), properties, selection-filter, undo-history, navigator, braille (braille panel), timeline, mixer, piano-keyboard, percussion (percussion panel), status-bar | Dock panel |

## instrumentsscene

### instruments.change

`command://instruments/change`

**Select instrument…**

No arguments.

### instruments.select

`command://instruments/select`

**Add/remove instruments…**

No arguments.

## framework/ui

### navigation.down

`command://navigation/down`

**Down.** Navigate down

No arguments.

### navigation.escape

`command://navigation/escape`

**Escape.** Navigate escape

No arguments.

### navigation.first-control

`command://navigation/first-control`

**First control.** Navigate first control

No arguments.

### navigation.last-control

`command://navigation/last-control`

**Last control.** Navigate last control

No arguments.

### navigation.left

`command://navigation/left`

**Left.** Navigate left

No arguments.

### navigation.next-panel

`command://navigation/next-panel`

**Next panel.** Navigate next panel

No arguments.

### navigation.next-section

`command://navigation/next-section`

**Next section.** Navigate next section

No arguments.

### navigation.next-tab

`command://navigation/next-tab`

**Next tab.** Navigate next tab

No arguments.

### navigation.nextrow-control

`command://navigation/nextrow-control`

**Next row control.** Navigate next row control

No arguments.

### navigation.prev-panel

`command://navigation/prev-panel`

**Previous panel.** Navigate previous panel

No arguments.

### navigation.prev-section

`command://navigation/prev-section`

**Previous section.** Navigate previous section

No arguments.

### navigation.prev-tab

`command://navigation/prev-tab`

**Previous tab.** Navigate previous tab

No arguments.

### navigation.prevrow-control

`command://navigation/prevrow-control`

**Previous row control.** Navigate previous row control

No arguments.

### navigation.right

`command://navigation/right`

**Right.** Navigate right

No arguments.

### navigation.trigger-control

`command://navigation/trigger-control`

**Trigger control.** Navigate trigger control

No arguments.

### navigation.up

`command://navigation/up`

**Up.** Navigate up

No arguments.

## framework/dockwindow

### dock.restore-default-layout

`command://dock/restore-default-layout`

**Restore the default layout.**

No arguments.

## framework/workspace

### workspace.configure

`command://workspace/configure`

**Edit workspaces…**

No arguments.

### workspace.create

`command://workspace/create`

**Create new workspace.**

No arguments.

## framework/update

### update.check

`command://update/check`

**Check for update.**

No arguments.

## framework/musesampler

### musesampler.check

`command://musesampler/check`

**Check MuseSampler.**

No arguments.

### musesampler.reload

`command://musesampler/reload`

**Reload MuseSampler.**

No arguments.

## framework/diagnostics

### diagnostics.save-files

`command://diagnostics/save-files`

**Save diagnostic files.**

No arguments.

