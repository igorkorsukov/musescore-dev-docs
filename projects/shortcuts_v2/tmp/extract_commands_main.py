#!/usr/bin/env python3
"""Extract current MuseScore Studio commands into the refs catalog."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path("/mnt/s480/dev/MuseScore")
OUT_DIR = Path("/mnt/s480/dev/musescore-dev-docs/projects/shortcuts_v2/refs")
REVISION = "82fb81f8e7"

MODULES = [
    ("appshell", "Application", "src/appshell/internal/appshellcommandsregister.cpp"),
    ("project", "Project", "src/project/internal/projectcommandsregister.cpp"),
    ("notation", "Notation", "src/notation/internal/notationcommandsregister.cpp"),
    ("playback", "Playback", "src/playback/internal/playbackcommandsregister.cpp"),
    ("palette", "Palette", "src/palette/internal/palettecommandsregister.cpp"),
    ("instruments", "Instruments", "src/instrumentsscene/internal/instrumentscommandsregister.cpp"),
    ("navigation", "Navigation", "muse/framework/ui/internal/navigationcommandsregister.cpp"),
    ("dock", "Dock", "muse/framework/dockwindow/internal/dockcommandsregister.cpp"),
    ("workspace", "Workspace", "muse/framework/workspace/internal/workspacecommandsregister.cpp"),
    ("extensions", "Extensions", "muse/framework/extensions/internal/extensionscommandsregister.cpp"),
    ("update", "Update", "muse/framework/update/internal/updatecommandsregister.cpp"),
    ("musesampler", "Muse Sampler", "muse/framework/musesampler/internal/musesamplercommandsregister.cpp"),
    ("vst", "VST", "muse/framework/vst/internal/vstcommandsregister.cpp"),
    ("audio", "Audio", "muse/framework/audio/main/internal/audiocommandsregister.cpp"),
    ("multiwindows", "Multi-windows", "muse/framework/multiwindows/internal/multiwindowscommandsregister.cpp"),
    ("diagnostics", "Diagnostics", "muse/framework/diagnostics/internal/diagnosticscommandsregister.cpp"),
    ("testflow", "Testflow", "muse/framework/testflow/internal/testflowcommandsregister.cpp"),
]


def strip_comments(src: str) -> str:
    out: list[str] = []
    i = 0
    n = len(src)
    while i < n:
        if src[i] == '"':
            out.append('"')
            i += 1
            while i < n:
                if src[i] == "\\" and i + 1 < n:
                    out.append(src[i])
                    out.append(src[i + 1])
                    i += 2
                    continue
                out.append(src[i])
                if src[i] == '"':
                    i += 1
                    break
                i += 1
            continue
        if src.startswith("//", i):
            while i < n and src[i] != "\n":
                i += 1
            continue
        if src.startswith("/*", i):
            i += 2
            while i < n and not src.startswith("*/", i):
                if src[i] == "\n":
                    out.append("\n")
                i += 1
            i += 2
            out.append(" ")
            continue
        out.append(src[i])
        i += 1
    return "".join(out)


def unescape_cpp(s: str) -> str:
    out: list[str] = []
    i = 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s):
            nch = s[i + 1]
            out.append({"n": "\n", "t": "\t", "r": "\r", "\\": "\\", '"': '"', "'": "'"}.get(nch, nch))
            i += 2
        else:
            out.append(s[i])
            i += 1
    return "".join(out)


def without_mnemonic(s: str) -> str:
    if len(s) <= 1:
        return s
    result: list[str] = []
    i = 0
    while i < len(s):
        if s[i] == "&":
            i += 1
            if i >= len(s):
                break
        result.append(s[i])
        i += 1
    return "".join(result)


def match_closer(text: str, open_at: int, opener: str, closer: str) -> int:
    depth = 0
    i = open_at
    in_str = False
    while i < len(text):
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            i += 1
            continue
        if c == opener:
            depth += 1
        elif c == closer:
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError(f"unbalanced {opener} at {open_at}")


def split_args(inner: str) -> list[str]:
    args: list[str] = []
    buf: list[str] = []
    depth_paren = depth_brace = depth_brack = 0
    in_str = False
    i = 0
    while i < len(inner):
        c = inner[i]
        if in_str:
            buf.append(c)
            if c == "\\":
                if i + 1 < len(inner):
                    buf.append(inner[i + 1])
                    i += 2
                    continue
            elif c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            buf.append(c)
            i += 1
            continue
        if c == "(":
            depth_paren += 1
        elif c == ")":
            depth_paren -= 1
        elif c == "{":
            depth_brace += 1
        elif c == "}":
            depth_brace -= 1
        elif c == "[":
            depth_brack += 1
        elif c == "]":
            depth_brack -= 1
        if c == "," and depth_paren == depth_brace == depth_brack == 0:
            args.append("".join(buf).strip())
            buf = []
            i += 1
            continue
        buf.append(c)
        i += 1
    tail = "".join(buf).strip()
    if tail:
        args.append(tail)
    return args


def find_last_method(expr: str, name: str) -> tuple[str, str] | None:
    depth = 0
    in_str = False
    last: tuple[str, str, int] | None = None
    i = 0
    while i < len(expr):
        c = expr[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            i += 1
            continue
        if c in "({[":
            depth += 1
        elif c in ")}]":
            depth -= 1
        elif depth == 0 and expr.startswith("." + name, i):
            j = i + 1 + len(name)
            while j < len(expr) and expr[j].isspace():
                j += 1
            if j < len(expr) and expr[j] == "(":
                end = match_closer(expr, j, "(", ")")
                last = (expr[:i].strip(), expr[j + 1 : end], end)
        i += 1
    if last is None or last[2] != len(expr) - 1:
        return None
    return last[0], last[1]


def parse_string_literal(expr: str) -> str:
    expr = expr.strip()
    if not (expr.startswith('"') and expr.endswith('"') and len(expr) >= 2):
        raise ValueError(f"not a string literal: {expr}")
    return unescape_cpp(expr[1:-1])


def call_args(expr: str, name: str) -> list[str]:
    j = expr.find(name)
    if j < 0:
        raise ValueError(expr)
    k = j + len(name)
    while k < len(expr) and expr[k].isspace():
        k += 1
    if k >= len(expr) or expr[k] != "(":
        raise ValueError(expr)
    end = match_closer(expr, k, "(", ")")
    return split_args(expr[k + 1 : end])


def read_until_semicolon(text: str, start: int) -> str:
    depth_paren = depth_brace = 0
    in_str = False
    i = start
    while i < len(text):
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
        elif c == "(":
            depth_paren += 1
        elif c == ")":
            depth_paren -= 1
        elif c == "{":
            depth_brace += 1
        elif c == "}":
            depth_brace -= 1
        elif c == ";" and depth_paren == depth_brace == 0:
            return text[start:i].strip()
        i += 1
    raise ValueError(f"unterminated assignment at {start}")


def is_ident_boundary(text: str, at: int) -> bool:
    return at == 0 or not (text[at - 1].isalnum() or text[at - 1] == "_")


class CatalogIndex:
    def __init__(self) -> None:
        self.commands: dict[str, str] = {}
        self.structs: dict[str, tuple[str, str, str]] = {}
        self.templates: dict[str, str] = {}

    def add_command(self, name: str, value: str, source: str) -> None:
        previous = self.commands.get(name)
        if previous is not None and previous != value:
            raise SystemExit(f"{name} is {previous!r} and {value!r} ({source})")
        self.commands[name] = value

    def load_headers(self) -> None:
        headers = list(ROOT.glob("src/**/*commands.h")) + list(ROOT.glob("muse/**/*commands.h"))
        for path in headers:
            text = strip_comments(path.read_text(encoding="utf-8"))
            for name, value in re.findall(r"\bCommand\s+(\w+)\s*\(\s*\"((?:\\.|[^\"\\])*)\"\s*\)", text):
                self.add_command(name, unescape_cpp(value), str(path))
            for name, value in re.findall(
                r"inline const TS&\s+(\w+)\(\)\s*\{\s*static const TS s = TranslatableString\(\s*\"(?:\\.|[^\"\\])*\"\s*,\s*\"((?:\\.|[^\"\\])*)\"\s*\)",
                text,
            ):
                self.templates[name] = unescape_cpp(value)
            self._load_structs(text, path)

    def _load_structs(self, text: str, path: Path) -> None:
        i = 0
        while True:
            j = text.find("struct ", i)
            if j < 0:
                break
            if not is_ident_boundary(text, j):
                i = j + 7
                continue
            m = re.match(r"struct\s+(\w+)\s*\{", text[j:])
            if not m:
                i = j + 7
                continue
            name = m.group(1)
            brace = j + m.end() - 1
            end = match_closer(text, brace, "{", "}")
            body = text[brace + 1 : end]
            i = end + 1
            if "cprop_decl id" not in body:
                continue
            command_id = self._prop(body, "id")
            title = self._prop(body, "title")
            description = self._prop(body, "description")
            if name in self.structs:
                raise SystemExit(f"duplicate command struct {name} in {path}")
            self.structs[name] = (command_id, title, description, self._prop_optional(body, "availabilities"))

    def _prop(self, body: str, name: str) -> str:
        value = self._prop_optional(body, name)
        if value is None:
            raise ValueError(f"missing {name}")
        return value

    def _prop_optional(self, body: str, name: str) -> str | None:
        m = re.search(rf"cprop_decl\s+{name}\s*=\s*", body)
        if not m:
            return None
        return read_until_semicolon(body, m.end())

    def eval_text(self, expr: str) -> str:
        expr = expr.strip()
        method = find_last_method(expr, "arg")
        if method is not None:
            recv, args_src = method
            template = self.eval_text(recv)
            parts = [self.eval_text(arg) for arg in split_args(args_src)]
            result = template
            for idx, part in enumerate(parts, 1):
                result = result.replace(f"%{idx}", part)
            return result
        if expr.startswith("TranslatableString::untranslatable"):
            return parse_string_literal(call_args(expr, "untranslatable")[0])
        if expr.startswith("TranslatableString") or expr.startswith("MnemonicString"):
            kind = "TranslatableString" if expr.startswith("TranslatableString") else "MnemonicString"
            args = call_args(expr, kind)
            if args and args[0].strip().startswith('"'):
                if len(args) < 2:
                    raise ValueError(expr)
                return parse_string_literal(args[1])
            return self.eval_text(args[0])
        if expr.startswith('"'):
            return parse_string_literal(expr)
        call = re.fullmatch(r"(?:[\w:]+::)?(\w+)\s*\(\s*\)", expr)
        if call:
            name = call.group(1)
            if name not in self.templates:
                raise ValueError(f"unknown text function {expr}")
            return self.templates[name]
        if re.fullmatch(r"-?\d+", expr):
            return str(int(expr))
        raise ValueError(f"cannot evaluate {expr}")

    def eval_title(self, expr: str) -> str:
        return without_mnemonic(self.eval_text(expr))

    def eval_command(self, expr: str) -> str:
        expr = expr.strip()
        if "(" in expr:
            return parse_string_literal(call_args(expr, "Command")[0])
        name = expr.split("::")[-1]
        if name not in self.commands:
            raise ValueError(f"unknown command constant {expr}")
        return self.commands[name]


def initializer_body(text: str) -> str:
    m = re.search(r"\bs_commandInfos\s*=\s*\{", text)
    if not m:
        raise ValueError("no s_commandInfos")
    brace = m.end() - 1
    end = match_closer(text, brace, "{", "}")
    return text[brace + 1 : end]


def next_ident(text: str, names: tuple[str, ...], start: int) -> tuple[str, int] | None:
    found: tuple[str, int] | None = None
    for name in names:
        i = start
        while True:
            j = text.find(name, i)
            if j < 0:
                break
            if is_ident_boundary(text, j):
                after = j + len(name)
                if after >= len(text) or not (text[after].isalnum() or text[after] == "_"):
                    if found is None or j < found[1]:
                        found = (name, j)
                    break
            i = j + len(name)
    return found


def availability_name(expr: str | None) -> str | None:
    if expr is None:
        return None
    names = re.findall(r"Availability::(\w+)", expr)
    if len(names) != 1:
        raise ValueError(f"unexpected availability: {expr!r}")
    return names[0]


def parse_register(rel: str, index: CatalogIndex) -> list[dict[str, str]]:
    text = strip_comments((ROOT / rel).read_text(encoding="utf-8"))
    body = initializer_body(text)
    rows: list[dict[str, str]] = []
    i = 0
    while True:
        found = next_ident(body, ("makeCommandInfo", "CommandInfo"), i)
        if found is None:
            break
        name, at = found
        if name == "makeCommandInfo":
            m = re.match(r"makeCommandInfo\s*<\s*(\w+)\s*>\s*\(\s*\)", body[at:])
            if not m:
                raise ValueError(f"{rel}: bad makeCommandInfo at {body[at:at+80]!r}")
            struct = m.group(1)
            if struct not in index.structs:
                raise ValueError(f"{rel}: unknown struct {struct}")
            command_expr, title_expr, desc_expr, availability_expr = index.structs[struct]
            i = at + m.end()
        else:
            k = at + len("CommandInfo")
            while k < len(body) and body[k].isspace():
                k += 1
            if k >= len(body) or body[k] not in "({":
                raise ValueError(f"{rel}: CommandInfo not opened at {body[at:at+40]!r}")
            opener, closer = ("(", ")") if body[k] == "(" else ("{", "}")
            end = match_closer(body, k, opener, closer)
            args = split_args(body[k + 1 : end])
            if len(args) < 3:
                raise ValueError(f"{rel}: CommandInfo has {len(args)} args")
            command_expr, title_expr, desc_expr = args[0], args[1], args[2]
            flags = [arg for arg in args[3:] if "Availability::" in arg]
            if len(flags) > 1:
                raise ValueError(f"{rel}: several availability args")
            availability_expr = flags[0] if flags else None
            i = end + 1
        rows.append({
            "id": index.eval_command(command_expr),
            "title": index.eval_title(title_expr),
            "description": index.eval_text(desc_expr),
            "availability": availability_name(availability_expr),
        })
    expected_make = len(re.findall(r"\bmakeCommandInfo\s*<", text))
    expected_info = len(re.findall(r"\bCommandInfo\s*[\{\(]", text))
    if len(rows) != expected_make + expected_info:
        raise SystemExit(
            f"{rel}: parsed {len(rows)}, source has {expected_make} makeCommandInfo "
            f"and {expected_info} CommandInfo"
        )
    return rows


def format_shortcut(entries: list[tuple[str, list[str]]]) -> str:
    groups: dict[tuple[str, ...], list[str]] = {}
    order: list[tuple[str, ...]] = []
    for scope, sequences in entries:
        key = tuple(sequences)
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(scope)
    present = [key for key in order if key]
    if not present:
        return ""
    if len(order) == 1:
        return ", ".join(order[0])
    parts: list[str] = []
    for key in order:
        shown = ", ".join(key) if key else "(none)"
        parts.append(f"{', '.join(groups[key])}: {shown}")
    return "; ".join(parts)


def load_shortcuts() -> tuple[dict[str, str], list[str]]:
    path = ROOT / "src/app/configs/data/shortcuts.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    raw: dict[str, list[tuple[str, list[str]]]] = {}
    order: list[str] = []
    for block in data:
        scope = block["scope"]
        for item in block["shortcuts"]:
            command = item["command"]
            sequences = list(item.get("sequences") or [])
            if command not in raw:
                raw[command] = []
                order.append(command)
            raw[command].append((scope, sequences))
    return {command: format_shortcut(raw[command]) for command in order}, order


def md_cell(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("\\", "\\\\")
        .replace("|", "\\|")
        .replace("`", "&#96;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\n", " ")
    )


KEEP_AVAILABILITY = {None, "UI", "All"}


def main() -> None:
    index = CatalogIndex()
    index.load_headers()
    catalog: list[dict[str, str]] = []
    registered: list[dict[str, str]] = []
    by_module: list[tuple[str, str, str, list[dict[str, str]]]] = []
    for module, title, rel in MODULES:
        rows = parse_register(rel, index)
        for row in rows:
            row["module"] = module
        registered.extend(rows)
        kept = [row for row in rows if row["availability"] in KEEP_AVAILABILITY]
        catalog.extend(kept)
        if kept:
            by_module.append((module, title, rel, kept))
        print(f"{module:14} {len(kept):4} kept / {len(rows):<4} {rel}")

    ids = [row["id"] for row in registered]
    dupes = sorted({item for item in ids if ids.count(item) > 1})
    if dupes:
        raise SystemExit(f"duplicate command ids: {dupes}")
    registered_ids = set(ids)
    by_id = {row["id"]: row for row in catalog}

    shortcuts, shortcut_order = load_shortcuts()
    missing = [command for command in shortcut_order if command not in registered_ids]
    for row in catalog:
        row["shortcut"] = shortcuts.get(row["id"], "")
    kept_unset = sum(1 for row in catalog if row["availability"] is None)
    excluded: dict[str, int] = {}
    for row in registered:
        if row["availability"] not in KEEP_AVAILABILITY:
            name = row["availability"] or "(unset)"
            excluded[name] = excluded.get(name, 0) + 1
    print(f"kept {len(catalog)} (unset {kept_unset}); excluded {excluded}")
    for command in missing:
        print(f"  {command}: {shortcuts[command]!r}")

    expected = {
        "command://app/quit": ("Quit", "Quit", "Ctrl+Q"),
        "command://app/fullscreen": ("Full screen", "Full screen", "F11"),
        "command://project/new": ("New…", "Create a new project", "Ctrl+N"),
        "command://notation/copy": ("Copy", "Copy the current notation element", "Ctrl+C"),
        "command://notation/add-note/next-chord/c": ("C", "Enter note C", "C"),
        "command://notation/add-fret/0": ("Fret 0 (TAB)", "Enter TAB: fret 0", "0, A"),
        "command://navigation/next-section": ("Next section", "Navigate next section", "F6, `"),
        "command://navigation/prev-section": ("Previous section", "Navigate previous section", "Shift+F6, ~"),
        "command://dock/restore-default-layout": ("Restore default layout", "Dock: Restore default layout", ""),
        "command://notation/set-duration/whole": (
            "Whole note",
            "Set duration: whole note",
            "NOTATION: 7, Num+7; NOTATION_TAB: &, Num+7",
        ),
        "command://notation/set-duration/128th": (
            "128th note",
            "Set duration: 128th note",
            "NOTATION: (none); NOTATION_TAB: ), Num+0",
        ),
        "command://notation/view/zoom-in": ("Zoom in", "Zoom in", "Ctrl++, Ctrl+="),
    }
    for command, spec in expected.items():
        row = by_id.get(command)
        if row is None:
            raise SystemExit(f"missing {command}")
        got = (row["title"], row["description"], row["shortcut"])
        if got != spec:
            raise SystemExit(f"mismatch {command}\n expected {spec}\n got      {got}")

    leftovers = [
        row["id"]
        for row in catalog
        if re.search(r"%\d", row["title"]) or re.search(r"%\d", row["description"])
    ]
    if leftovers:
        raise SystemExit(f"unsubstituted placeholders: {leftovers}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = OUT_DIR / "mss-main-commands.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["id", "title", "description", "shortcut", "module"])
        writer.writeheader()
        for row in catalog:
            writer.writerow({key: row[key] for key in writer.fieldnames})

    lines: list[str] = []
    a = lines.append
    a("# MuseScore Studio commands")
    a("")
    a(f"Registered commands in the current MuseScore Studio tree (`{REVISION}`) whose `availabilities` is `Availability::UI`, `Availability::All`, or not set. An unset flag uses the `CommandInfo` default, `Availability::All`. Commands marked `Availability::API` or `Availability::Internal` are omitted.")
    a("")
    a("Source is the static `s_commandInfos` lists in the command registers. Each command is one row. Commands created at runtime from extension manifests are not included; only the static extension command is, and only when its availability matches. The same rows are in [mss-main-commands.csv](mss-main-commands.csv). Columns: `id`, `title`, `description`, `shortcut`, `module`.")
    a("")
    a("## Fields")
    a("")
    a("- **id** — command id, `command://...`. This is the id used by menus, the dispatcher, and `shortcuts.json`.")
    a("- **title** — English source text, with the mnemonic marker removed. In source, `&` marks the mnemonic character and `&&` is a literal `&`.")
    a("- **description** — English source text. Empty when the command does not set one.")
    a("- **shortcut** — default shortcut from `src/app/configs/data/shortcuts.json`. Several sequences are listed in file order and separated by `, `. Empty when the file has no sequences for the command. A few commands have a different sequence per scope; those cells name the scope: `NOTATION: 7, Num+7; NOTATION_TAB: &, Num+7`. `(none)` means that scope lists the command with an empty sequence.")
    a("")
    a("`module` in the CSV is the registering module.")
    a("")
    a("## Counts")
    a("")
    bound = sum(1 for row in catalog if row["shortcut"])
    omitted = len(registered) - len(catalog)
    a(f"{len(catalog)} commands. {bound} have a default shortcut. {omitted} registered commands are omitted because their availability is not `UI`, `All`, or unset.")
    a("")
    a("| module | commands | source |")
    a("| --- | ---: | --- |")
    for module, title, rel, rows in by_module:
        a(f"| {title} | {len(rows)} | `{rel}` |")
    a("")
    if missing:
        a("## Shortcuts without a command")
        a("")
        a("These `command` values are in `shortcuts.json`, and none of them is a registered command id:")
        a("")
        notes = {
            "command://none": "The entry disables those keys.",
            "command://playback/play-selection": "The registered command is `command://playback/play/selection`.",
            "command://playback/pause-and-select": "The registered command is `command://playback/pause/select`.",
        }
        for command in missing:
            shown = shortcuts[command] or "(no sequence)"
            note = notes.get(command, "")
            suffix = f" {note}" if note else ""
            a(f"- `{command}` — {md_cell(shown)}.{suffix}")
        a("")
    a("## Commands")
    a("")
    for module, title, rel, rows in by_module:
        a(f"### {title}")
        a("")
        a(f"`{rel}`")
        a("")
        a("| id | title | description | shortcut |")
        a("| --- | --- | --- | --- |")
        for row in rows:
            a(
                "| `{id}` | {title} | {description} | {shortcut} |".format(
                    id=row["id"],
                    title=md_cell(row["title"]),
                    description=md_cell(row["description"]),
                    shortcut=md_cell(row["shortcut"]),
                )
            )
        a("")

    md_path = OUT_DIR / "mss-main-commands.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {csv_path}")
    print(f"wrote {md_path}")


if __name__ == "__main__":
    main()
