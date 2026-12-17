# MSS commands by availability

Static commands registered in MuseScore Studio, grouped by the `Availability` flag.

Taken from MSS `75ad0665c0` (7 December 2026) and its framework submodule `fa09469226`. Test directories are excluded. One row per command is in [2026-12-17-mss-commands.csv](2026-12-17-mss-commands.csv). The 2 December 2026 census is the [2 December snapshot](2026-12-02-mss-commands-by-availability.md).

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
| UI | 315 | 315 | 0 |
| All | 198 | 136 | 62 |
| API | 53 | 53 | 0 |
| Internal | 35 | 35 | 0 |
| **Total** | **601** | **539** | **62** |

No static command uses `Disabled`, `Shortcut` alone, `Extension` alone, or `MCP` alone.

The 62 commands that omit the flag are the untyped commands in notation (33), project (17), and palette (11), plus the typed `FlipCommand`.

## Who can see a command

A command is counted once for each area its flag includes. `All` counts in every area. `UI` counts as Internal and Shortcut. `API` counts as Extension and MCP.

| Area | Commands |
| --- | ---: |
| Internal | 548 |
| Shortcut | 513 |
| Extension | 251 |
| MCP | 251 |

## By module

| Module | UI | All | API | Internal | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| notation | 308 | 107 | 51 | 4 | 470 |
| playback | 7 | 19 | 2 | 0 | 28 |
| appshell | 0 | 19 | 0 | 7 | 26 |
| project | 0 | 17 | 0 | 0 | 17 |
| framework/ui | 0 | 16 | 0 | 0 | 16 |
| framework/diagnostics | 0 | 1 | 0 | 11 | 12 |
| palette | 0 | 11 | 0 | 0 | 11 |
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
| **Total** | **315** | **198** | **53** | **35** | **601** |

Of the 601, 465 are typed commands registered with `makeCommandInfo`: 437 in notation and 28 in playback. The other 136 are hand-written `CommandInfo` values. All 53 `API` commands and all 315 `UI` commands are typed. Playback contributes 2 of the `API` commands and 7 of the `UI` commands. The rest are notation.

## Not in this count

Extension actions are registered later, one command per action, and they do not set `Availability`, so each of them inherits `All`. How many there are depends on the installed extensions.
