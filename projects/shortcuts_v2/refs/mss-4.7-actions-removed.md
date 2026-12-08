# 4.7 actions with no corresponding command

Actions from MuseScore Studio 4.7.8 that have no pair in [mss-4.7-actions-to-main-commands.md](mss-4.7-actions-to-main-commands.md). The current command catalog keeps only commands whose availability is `UI`, `All`, or unset, so these actions have no corresponding command there. They are the removed actions. The same rows are in [mss-4.7-actions-removed.csv](mss-4.7-actions-removed.csv).

59 actions. Order follows the 4.7 action catalog.

## Fields

- **code** — 4.7 action code.
- **title** — English title, mnemonic marker already removed. Empty when the action sets none. The table below shows that empty title as —.
- **description** — English description. Empty when the action sets none.

| code | title | description |
| --- | --- | --- |
| `about-musescore` | About MuseScore Studio… | |
| `about-qt` | About Qt… | |
| `about-musicxml` | About MusicXML… | |
| `online-handbook` | Online handbook | Open online handbook |
| `ask-help` | Ask for help | |
| `accessibility-statement` | Accessibility statement | |
| `revert-factory` | Revert to factory settings | Revert to factory settings |
| `toggle-scorecmp-tool` | Score comparison tool | |
| `put-note` | Put note | |
| `remove-note` | Remove note | |
| `beam-feathered-decelerate` | Feathered beam, decelerate | Add feathered beam: decelerate |
| `beam-feathered-accelerate` | Feathered beam, accelerate | Add feathered beam: accelerate |
| `chord-tie` | Add tied note to chord | |
| `help` | Context sensitive help | |
| `reset-style` | Reset style | Reset all style values to default |
| `sharp2-post` | Add double-sharp | Add accidental: double-sharp |
| `sharp-post` | Add sharp | Add accidental: sharp |
| `nat-post` | Add natural | Add accidental: natural |
| `flat-post` | Add flat | Add accidental: flat |
| `flat2-post` | Add double-flat | Add accidental: double-flat |
| `pad-note-1-TAB` | Whole note (TAB) | Set duration: whole note (TAB) |
| `pad-note-2-TAB` | Half note (TAB) | Set duration: half note (TAB) |
| `pad-note-4-TAB` | Quarter note (TAB) | Set duration: quarter note (TAB) |
| `pad-note-8-TAB` | Eighth note (TAB) | Set duration: eighth note (TAB) |
| `pad-note-16-TAB` | 16th note (TAB) | Set duration: 16th note (TAB) |
| `pad-note-32-TAB` | 32nd note (TAB) | Set duration: 32nd note (TAB) |
| `pad-note-64-TAB` | 64th note (TAB) | Set duration: 64th note (TAB) |
| `pad-note-128-TAB` | 128th note (TAB) | Set duration: 128th note (TAB) |
| `pad-note-256-TAB` | 256th note (TAB) | Set duration: 256th note (TAB) |
| `pad-note-512-TAB` | 512th note (TAB) | Set duration: 512th note (TAB) |
| `pad-note-1024-TAB` | 1024th note (TAB) | Set duration: 1024th note (TAB) |
| `cross-staff-beaming` | Cross-staff beaming | |
| `tuplet` | Tuplet | |
| `insert-staff-type-change` | Staff type change | Insert staff type change |
| `notation-popup-menu` | — | |
| `nav-dev-show-controls` | — | |
| `select-workspace` | Select workspace | |
| `manage-plugins` | Manage plugins… | Manage plugins… |
| `extensions-show-apidump` | Show API dump | |
| `vst-use-oldview` | Use old view | |
| `vst-use-newview` | Use new view | |
| `action://audio/dev/use-workermode` | Worker mode | |
| `action://audio/dev/use-drivermode` | Driver mode | |
| `action://audio/dev/use-workerrpcmode` | Worker RPC mode | |
| `multiwindows-dev-show-info` | Multiinstances | |
| `diagnostic-show-paths` | Show paths… | Show paths |
| `diagnostic-show-profiler` | Show profiler… | Show profiler |
| `diagnostic-show-graphicsinfo` | Show graphics info… | Show graphics info |
| `diagnostic-show-navigation-tree` | Show navigation tree… | Show navigation tree |
| `diagnostic-show-accessible-tree` | Show accessibility tree… | Show accessibility tree |
| `diagnostic-accessible-tree-dump` | Dump accessibility tree to console | Dump accessibility tree to console |
| `diagnostic-show-engraving-elements` | Show engraving elements | Show engraving elements |
| `diagnostic-show-engraving-undostack` | Show engraving undo stack | Show engraving undo stack |
| `diagnostic-show-engraving-style` | Show engraving style options list | Show engraving style options list |
| `diagnostic-show-actions` | Show actions list | Show actions list |
| `action://diagnostic/actions/query` | Test query action | |
| `action://diagnostic/actions/query_params1` | Test query action with params 1 | |
| `action://diagnostic/actions/query_params2` | Test query action with params 2 | |
| `autobot-show-scripts` | Show scripts… | Show scripts |

| module | actions |
| --- | ---: |
| Application | 8 |
| Notation | 27 |
| Navigation | 1 |
| Workspace | 1 |
| Extensions | 2 |
| VST | 2 |
| Audio | 3 |
| Multiwindows | 1 |
| Diagnostics | 13 |
| Autobot | 1 |
