# MSS commands by availability

Static commands registered in MuseScore Studio, grouped by the `Availability` flag.

Taken from MSS `5593710517` (17 December 2026) and its framework submodule `76eca2a6af`. Test directories are excluded. One row per command is in [mss-commands.csv](mss-commands.csv). The previous census is in [snapshots](../snapshots/2026-12-17-mss-commands-by-availability.md).

`Availability` is who may see the command. It is not the enabled or checked state.

| Flag | Meaning |
| --- | --- |
| `Internal` | Dispatch inside the application |
| `Shortcut` | Shortcut bindings |
| `Extension` | Extension API |
| `MCP` | MCP |
| `UI` | `Internal` and `Shortcut` |
| `API` | `Extension` and `MCP` |
| `All` | `UI` and `API` |
| `Disabled` | None of the above |

The field defaults to `All` when a command does not set it. That default is marked temporary in `CommandInfo`.

## By declared availability

| Availability | Commands | Flag set on the command | Flag omitted, so the default `All` applies |
| --- | ---: | ---: | ---: |
| UI | 370 | 370 | 0 |
| All | 163 | 149 | 14 |
| API | 59 | 59 | 0 |
| Internal | 35 | 35 | 0 |
| **Total** | **627** | **613** | **14** |

No static command uses `Disabled`, `Shortcut` alone, `Extension` alone, or `MCP` alone.

The 14 commands that omit the flag are 12 untyped diagnostic commands in notation, the untyped `PIANO_KEYBOARD_SET_NUMBER_OF_KEYS_COMMAND`, and the typed `FlipCommand`.

## Who can see a command

A command is counted once for each area its flag includes. `All` counts in every area. `UI` counts as Internal and Shortcut. `API` counts as Extension and MCP.

| Area | Commands |
| --- | ---: |
| Internal | 568 |
| Shortcut | 533 |
| Extension | 222 |
| MCP | 222 |

## By module

| Module | UI | All | API | Internal | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| notation | 326 | 110 | 56 | 4 | 496 |
| playback | 7 | 19 | 2 | 0 | 28 |
| appshell | 19 | 0 | 1 | 7 | 27 |
| framework/ui | 0 | 16 | 0 | 0 | 16 |
| project | 7 | 9 | 0 | 0 | 16 |
| framework/diagnostics | 0 | 1 | 0 | 11 | 12 |
| palette | 11 | 0 | 0 | 0 | 11 |
| framework/dockwindow | 0 | 1 | 0 | 3 | 4 |
| framework/vst | 0 | 0 | 0 | 4 | 4 |
| framework/workspace | 0 | 2 | 0 | 1 | 3 |
| framework/audio | 0 | 0 | 0 | 2 | 2 |
| framework/musesampler | 0 | 2 | 0 | 0 | 2 |
| instrumentsscene | 0 | 2 | 0 | 0 | 2 |
| framework/extensions | 0 | 0 | 0 | 1 | 1 |
| framework/multiwindows | 0 | 0 | 0 | 1 | 1 |
| framework/testflow | 0 | 0 | 0 | 1 | 1 |
| framework/update | 0 | 1 | 0 | 0 | 1 |
| **Total** | **370** | **163** | **59** | **35** | **627** |

Of the 627, 612 are typed commands registered with `makeCommandInfo`. The other 15 are hand-written `CommandInfo` values: 13 in notation, and one each in `framework/extensions` and `framework/multiwindows`. All 59 `API` commands and all 370 `UI` commands are typed.

## Not in this count

Extension actions are registered later, one command per action, and they do not set `Availability`, so each of them inherits `All`. How many there are depends on the installed extensions.
