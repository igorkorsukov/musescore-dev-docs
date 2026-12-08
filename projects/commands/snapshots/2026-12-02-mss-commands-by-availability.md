# MSS commands by availability

Static commands registered in MuseScore Studio, grouped by the `Availability` flag.

Taken from MSS `c768ccf29e` (2 December 2026) and its framework submodule `b2bbc9f27f`. Test directories are excluded. One row per command is in [2026-12-02-mss-commands.csv](2026-12-02-mss-commands.csv).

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
| UI | 286 | 286 | 0 |
| All | 240 | 112 | 128 |
| API | 45 | 45 | 0 |
| Internal | 32 | 32 | 0 |
| **Total** | **603** | **475** | **128** |

No static command uses `Disabled`, `Shortcut` alone, `Extension` alone, or `MCP` alone.

The 128 commands that omit the flag are the untyped commands in notation (73), playback (26), project (17), and palette (11), plus the typed `FlipCommand`.

## Who can see a command

A command is counted once for each area its flag includes. `All` counts in every area. `UI` counts as Internal and Shortcut. `API` counts as Extension and MCP.

| Area | Commands |
| --- | ---: |
| Internal | 558 |
| Shortcut | 526 |
| Extension | 285 |
| MCP | 285 |

## By module

| Module | UI | All | API | Internal | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| notation | 286 | 142 | 45 | 1 | 474 |
| framework/ui | 0 | 16 | 0 | 0 | 16 |
| framework/diagnostics | 0 | 1 | 0 | 11 | 12 |
| playback | 0 | 26 | 0 | 0 | 26 |
| appshell | 0 | 19 | 0 | 7 | 26 |
| project | 0 | 17 | 0 | 0 | 17 |
| palette | 0 | 11 | 0 | 0 | 11 |
| framework/vst | 0 | 0 | 0 | 4 | 4 |
| framework/dockwindow | 0 | 1 | 0 | 3 | 4 |
| framework/workspace | 0 | 2 | 0 | 1 | 3 |
| framework/audio | 0 | 0 | 0 | 2 | 2 |
| framework/musesampler | 0 | 2 | 0 | 0 | 2 |
| instrumentsscene | 0 | 2 | 0 | 0 | 2 |
| framework/extensions | 0 | 0 | 0 | 1 | 1 |
| framework/multiwindows | 0 | 0 | 0 | 1 | 1 |
| framework/testflow | 0 | 0 | 0 | 1 | 1 |
| framework/update | 0 | 1 | 0 | 0 | 1 |
| **Total** | **286** | **240** | **45** | **32** | **603** |

Of the 603, 401 are typed notation commands registered with `makeCommandInfo`. The other 202 are hand-written `CommandInfo` values. All 45 `API` commands and all 286 `UI` commands are typed notation commands.

## Not in this count

Extension actions are registered later, one command per action, and they do not set `Availability`, so each of them inherits `All`. How many there are depends on the installed extensions.
