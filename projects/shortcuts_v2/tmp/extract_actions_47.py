#!/usr/bin/env python3
"""Extract MuseScore Studio 4.7 UiAction registrations into the refs catalog."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path("/mnt/s480/dev/4.7/MuseScore")
OUT_DIR = Path("/mnt/s480/dev/musescore-dev-docs/projects/shortcuts_v2/refs")

MODULES = [
    ("appshell", "Application", "src/appshell/internal/applicationuiactions.cpp"),
    ("project", "Project", "src/project/internal/projectuiactions.cpp"),
    ("notation", "Notation", "src/notationscene/internal/notationuiactions.cpp"),
    ("playback", "Playback", "src/playback/internal/playbackuiactions.cpp"),
    ("palette", "Palette", "src/palette/internal/paletteuiactions.cpp"),
    ("instruments", "Instruments", "src/instrumentsscene/internal/instrumentsuiactions.cpp"),
    ("navigation", "Navigation", "src/framework/ui/internal/navigationuiactions.cpp"),
    ("workspace", "Workspace", "src/framework/workspace/internal/workspaceuiactions.cpp"),
    ("extensions", "Extensions", "src/framework/extensions/internal/extensionsuiactions.cpp"),
    ("update", "Update", "src/framework/update/internal/updateuiactions.cpp"),
    ("musesampler", "Muse Sampler", "src/framework/musesampler/internal/musesampleruiactions.cpp"),
    ("vst", "VST", "src/framework/vst/internal/vstuiactions.cpp"),
    ("audio", "Audio", "src/framework/audio/main/internal/audiouiactions.cpp"),
    ("multiwindows", "Multi-windows", "src/framework/multiwindows/internal/multiwindowsuiactions.cpp"),
    ("diagnostics", "Diagnostics", "src/framework/diagnostics/internal/diagnosticsactions.cpp"),
    ("autobot", "Autobot", "src/framework/autobot/internal/autobotactions.cpp"),
]

WEB_APPSHELL = "src/web/appshell/internal/applicationuiactions.cpp"

UI_CONTEXTS = {
    "UiCtxUnknown",
    "UiCtxAny",
    "UiCtxHomeOpened",
    "UiCtxProjectOpened",
    "UiCtxProjectFocused",
    "UiCtxBrailleFocused",
    "UiCtxDialogOpened",
    "UiCtxPublishOpened",
    "UiCtxDevToolsOpened",
}

SC_CONTEXTS = {
    "CTX_DISABLED": "disabled",
    "CTX_ANY": "any",
    "CTX_PROJECT_OPENED": "project-opened",
    "CTX_PROJECT_FOCUSED": "project-focused",
    "CTX_NOT_PROJECT_FOCUSED": "not-project-focused",
    "CTX_NOTATION_OPENED": "project-opened",
    "CTX_NOTATION_FOCUSED": "project-focused",
    "CTX_NOT_NOTATION_FOCUSED": "not-project-focused",
    "CTX_NOTATION_NOT_NOTE_INPUT_STAFF_TAB": "notation-not-note-input-staff-tab",
    "CTX_NOTATION_NOTE_INPUT_STAFF_TAB": "notation-note-input-staff-tab",
    "CTX_NOTATION_TEXT_EDITING": "notation-text-editing",
    "CTX_NOTATION_LIST_SELECTION": "notation-list-selection",
}

SC_VALUES = set(SC_CONTEXTS.values())

# <std> values in shortcuts.xml are QKeySequence::StandardKey ordinals.
# The file stores the standard key, not a platform sequence.
STD_KEYS = {
    3: "Open",
    4: "Close",
    5: "Save",
    11: "Undo",
    12: "Redo",
    22: "Find",
}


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


def apply_ifdefs(src: str) -> str:
    """Studio builds with MUSE_MODULE_UI_NAVIGATION_EXCLUDEPROJECT=ON (the cmake default)."""
    pattern = re.compile(
        r"#ifdef MUSE_MODULE_UI_NAVIGATION_EXCLUDEPROJECT\n(.*?)#else\n.*?#endif\n",
        re.S,
    )
    return pattern.sub(lambda m: m.group(1), src)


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


def find_calls(text: str, name: str) -> list[str]:
    calls: list[str] = []
    i = 0
    while True:
        j = text.find(name, i)
        if j < 0:
            break
        if j > 0 and (text[j - 1].isalnum() or text[j - 1] == "_"):
            i = j + len(name)
            continue
        k = j + len(name)
        while k < len(text) and text[k].isspace():
            k += 1
        if k >= len(text) or text[k] != "(":
            i = j + len(name)
            continue
        end = match_closer(text, k, "(", ")")
        calls.append(text[k + 1 : end])
        i = end + 1
    return calls


def parse_string_literal(expr: str) -> str:
    expr = expr.strip()
    if not (expr.startswith('"') and expr.endswith('"') and len(expr) >= 2):
        raise ValueError(f"not a string literal: {expr}")
    return unescape_cpp(expr[1:-1])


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
    if last is None:
        return None
    recv, args, end = last
    if end != len(expr) - 1:
        return None
    return recv, args


class Env:
    def __init__(self) -> None:
        self.codes: dict[str, str] = {}
        self.strings: dict[str, str] = {}
        self.aliases: dict[str, str] = {}

    def load(self, text: str) -> None:
        for name, value in re.findall(
            r"\bconst\s+[\w:]*ActionCode\s+(\w+)\s*\(\s*\"((?:\\.|[^\"\\])*)\"\s*\)",
            text,
        ):
            self.codes[name] = unescape_cpp(value)
        for name, value in re.findall(
            r"\bconst\s+[\w:]*TranslatableString\s+(\w+)\s*=\s*[\w:]*TranslatableString\s*\(\s*\"(?:\\.|[^\"\\])*\"\s*,\s*\"((?:\\.|[^\"\\])*)\"\s*\)",
            text,
        ):
            self.strings[name] = unescape_cpp(value)
        for name, rhs in re.findall(
            r"\bconst\s+std::string\s+(\w+)\s*=\s*([A-Za-z_:][A-Za-z0-9_:]*)\s*;",
            text,
        ):
            ident = rhs.split("::")[-1]
            if ident not in SC_CONTEXTS:
                raise ValueError(f"unknown string alias {name} = {rhs}")
            self.aliases[name] = SC_CONTEXTS[ident]


def eval_text(expr: str, env: Env) -> str:
    expr = expr.strip()
    method = find_last_method(expr, "arg")
    if method is not None:
        recv, args_src = method
        template = eval_text(recv, env)
        parts = [eval_text(a, env) for a in split_args(args_src)]
        result = template
        for idx, part in enumerate(parts, 1):
            result = result.replace(f"%{idx}", part)
        return result
    if expr.startswith("TranslatableString::untranslatable"):
        inner = find_calls(expr, "untranslatable")
        if len(inner) != 1:
            raise ValueError(expr)
        return parse_string_literal(split_args(inner[0])[0])
    if expr.startswith("TranslatableString"):
        inner = find_calls(expr, "TranslatableString")
        if len(inner) != 1:
            raise ValueError(expr)
        args = split_args(inner[0])
        if len(args) < 2:
            raise ValueError(expr)
        return parse_string_literal(args[1])
    if expr.startswith('"'):
        return parse_string_literal(expr)
    if re.fullmatch(r"-?\d+", expr):
        return str(int(expr))
    ident = expr.split("::")[-1]
    if ident in env.strings:
        return env.strings[ident]
    raise ValueError(f"cannot evaluate text: {expr}")


def eval_code(expr: str, env: Env) -> str:
    expr = expr.strip()
    if expr.startswith('"'):
        return parse_string_literal(expr)
    ident = expr.split("::")[-1]
    if ident in env.codes:
        return env.codes[ident]
    raise ValueError(f"cannot evaluate code: {expr}")


def eval_ui(expr: str) -> str:
    ident = expr.strip().split("::")[-1]
    if ident not in UI_CONTEXTS:
        raise ValueError(f"unknown ui context: {expr}")
    return ident


def eval_sc(expr: str, env: Env) -> str:
    ident = expr.strip().split("::")[-1]
    if ident in env.aliases:
        return env.aliases[ident]
    if ident not in SC_CONTEXTS:
        raise ValueError(f"unknown sc context: {expr}")
    return SC_CONTEXTS[ident]


def is_skipped(expr: str) -> bool:
    e = expr.strip()
    return e.startswith("{") or e.startswith("IconCode::") or e.startswith("Checkable::") or e.startswith("QString")


def parse_action(inner: str, env: Env) -> dict[str, str] | None:
    args = [a for a in split_args(inner) if a and not is_skipped(a)]
    if not args:
        return None
    if len(args) < 3 or len(args) > 5:
        raise ValueError(f"unexpected arg count {len(args)}: {inner[:180]}")
    row = {
        "code": eval_code(args[0], env),
        "ui_context": eval_ui(args[1]),
        "sc_context": eval_sc(args[2], env),
        "title": without_mnemonic(eval_text(args[3], env)) if len(args) >= 4 else "",
        "description": eval_text(args[4], env) if len(args) >= 5 else "",
    }
    if row["ui_context"] not in UI_CONTEXTS or row["sc_context"] not in SC_VALUES:
        raise ValueError(row)
    if "\\" in row["title"] or "\\" in row["description"]:
        raise ValueError(f"unresolved escape in {row['code']}")
    return row


def parse_file(rel: str) -> list[dict[str, str]]:
    raw = (ROOT / rel).read_text(encoding="utf-8")
    text = strip_comments(apply_ifdefs(raw))
    expected = len(re.findall(r"\bUiAction\s*\(", raw))
    env = Env()
    env.load(text)
    rows: list[dict[str, str]] = []
    errors: list[str] = []
    for inner in find_calls(text, "UiAction"):
        try:
            row = parse_action(inner, env)
        except Exception as exc:  # noqa: BLE001 - report and continue so all failures show up
            errors.append(f"{exc}\n---\n{inner[:400]}")
            continue
        if row is not None:
            rows.append(row)
    if errors:
        raise SystemExit(f"{rel}: {len(errors)} parse errors\n\n" + "\n\n".join(errors[:8]))
    if len(rows) != expected:
        raise SystemExit(f"{rel}: parsed {len(rows)} actions, source has {expected} UiAction( calls")
    return rows


def md_cell(value: str) -> str:
    return (
        value.replace("\\", "\\\\")
        .replace("|", "\\|")
        .replace("`", "&#96;")
        .replace("\n", " ")
    )


def parse_default_shortcuts(path: Path) -> dict[str, str]:
    """Read default shortcuts from shortcuts.xml. Comments are not bindings."""
    xml = path.read_text(encoding="utf-8")
    xml = re.sub(r"<!--.*?-->", "", xml, flags=re.S)
    blocks = re.findall(r"<SC>(.*?)</SC>", xml, flags=re.S)
    sequences: dict[str, list[str]] = {}
    for block in blocks:
        keys = re.findall(r"<key>\s*([^<]+?)\s*</key>", block)
        seqs = re.findall(r"<seq>\s*([^<]+?)\s*</seq>", block)
        stds = re.findall(r"<std>\s*(\d+)\s*</std>", block)
        if len(keys) != 1 or len(stds) > 1:
            raise SystemExit(f"unexpected shortcut block: {block.strip()[:200]}")
        key = keys[0]
        if seqs:
            parts = seqs
        elif stds:
            number = int(stds[0])
            if number not in STD_KEYS:
                raise SystemExit(f"unknown <std> {number} for {key}")
            parts = [STD_KEYS[number]]
        else:
            parts = []
        sequences.setdefault(key, []).extend(parts)
    return {key: ", ".join(parts) for key, parts in sequences.items()}


def main() -> None:
    catalog: list[dict[str, str]] = []
    by_module: list[tuple[str, str, str, list[dict[str, str]]]] = []
    for module, title, rel in MODULES:
        rows = parse_file(rel)
        for row in rows:
            row["module"] = module
        catalog.extend(rows)
        by_module.append((module, title, rel, rows))
        print(f"{module:14} {len(rows):4}  {rel}")

    web_rows = parse_file(WEB_APPSHELL)
    desktop_by_code = {row["code"]: row for row in catalog if row["module"] == "appshell"}
    for row in web_rows:
        other = desktop_by_code.get(row["code"])
        if other is None:
            raise SystemExit(f"web appshell code missing from desktop: {row['code']}")
        for field in ("title", "description", "ui_context", "sc_context"):
            if row[field] != other[field]:
                raise SystemExit(
                    f"web/desktop mismatch for {row['code']} {field}: {row[field]!r} vs {other[field]!r}"
                )
    print(f"{'web-appshell':14} {len(web_rows):4}  subset of appshell, excluded")

    codes = [row["code"] for row in catalog]
    dupes = sorted({c for c in codes if codes.count(c) > 1})
    if dupes:
        raise SystemExit(f"duplicate action codes: {dupes}")

    expected = {
        "quit": ("Quit", "Quit", "UiCtxAny", "any"),
        "fullscreen": ("Full screen", "Full screen", "UiCtxAny", "any"),
        "note-c": ("C", "Enter note C", "UiCtxProjectOpened", "project-opened"),
        "chord-c": ("Add C to chord", "Add note C to chord", "UiCtxProjectOpened", "project-opened"),
        "insert-c": ("Insert C", "", "UiCtxProjectOpened", "project-opened"),
        "fret-0": ("Fret 0 (TAB)", "Enter TAB: fret 0", "UiCtxProjectOpened", "notation-note-input-staff-tab"),
        "rest-TAB": ("Rest (TAB)", "Enter rest (TAB)", "UiCtxProjectOpened", "notation-note-input-staff-tab"),
        "nav-right": ("", "", "UiCtxAny", "not-project-focused"),
        "nav-next-section": ("", "", "UiCtxAny", "any"),
        "action://copy": ("Copy", "Copy", "UiCtxAny", "any"),
        "action://notation/copy": ("Copy", "Copy", "UiCtxProjectOpened", "disabled"),
        "action://notation/cancel": ("", "", "UiCtxProjectOpened", "disabled"),
        "action://audio/dev/use-workermode": ("Worker mode", "", "UiCtxAny", "disabled"),
        "action://diagnostic/actions/query": ("Test query action", "", "UiCtxAny", "disabled"),
        "interval-6": ("Sixth below", "Enter interval: sixth below", "UiCtxProjectOpened", "project-opened"),
        "file-open": ("Open…", "Open", "UiCtxAny", "any"),
        "about-musescore": ("About MuseScore Studio…", "", "UiCtxAny", "any"),
        "toggle-transport": ("Playback controls", "Show/hide playback controls", "UiCtxProjectOpened", "project-opened"),
        "loop": ("Loop playback", "Toggle ‘Loop playback’", "UiCtxProjectOpened", "project-focused"),
        "pad-note-1-TAB": (
            "Whole note (TAB)",
            "Set duration: whole note (TAB)",
            "UiCtxProjectOpened",
            "project-opened",
        ),
        "masterpalette": ("Master palette…", "Open master palette", "UiCtxProjectOpened", "any"),
        "instruments": ("Add/remove instruments…", "Add/remove instruments", "UiCtxProjectOpened", "any"),
    }
    by_code = {row["code"]: row for row in catalog}
    for code, spec in expected.items():
        row = by_code.get(code)
        if row is None:
            raise SystemExit(f"missing expected action {code}")
        got = (row["title"], row["description"], row["ui_context"], row["sc_context"])
        if got != spec:
            raise SystemExit(f"mismatch {code}\n expected {spec}\n got      {got}")

    leftovers = [
        row["code"]
        for row in catalog
        if re.search(r"%\d", row["title"]) or re.search(r"%\d", row["description"])
    ]
    if leftovers:
        raise SystemExit(f"unsubstituted placeholders: {leftovers}")

    shortcuts = parse_default_shortcuts(ROOT / "src/app/configs/data/shortcuts.xml")
    known_codes = set(codes)
    missing_actions = sorted(key for key in shortcuts if key not in known_codes)
    for row in catalog:
        row["shortcut"] = shortcuts.get(row["code"], "")
    print(f"actions {len(catalog)}; shortcuts {len(shortcuts)}; keys without an action: {len(missing_actions)}")
    for key in missing_actions:
        print(f"  {key}")

    shortcut_expected = {
        "action://copy": "Ctrl+C",
        "action://cut": "Ctrl+X",
        "action://paste": "Ctrl+V",
        "action://undo": "Undo",
        "action://redo": "Redo",
        "action://delete": "Del, Backspace",
        "action://cancel": "Esc",
        "file-open": "Open",
        "file-save": "Save",
        "file-close": "Close",
        "file-new": "Ctrl+N",
        "find": "Find",
        "nav-next-section": "F6, `",
        "nav-trigger-control": "Return, Enter, Space",
        "zoomin": "Ctrl++, Ctrl+=",
        "fret-0": "0, A",
        "fret-10": "",
    }
    for code, shortcut in shortcut_expected.items():
        got = by_code[code]["shortcut"]
        if got != shortcut:
            raise SystemExit(f"shortcut mismatch {code}: expected {shortcut!r}, got {got!r}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = OUT_DIR / "mss-4.7-actions.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["code", "title", "description", "ui_context", "sc_context", "shortcut", "module"],
        )
        writer.writeheader()
        for row in catalog:
            writer.writerow({key: row[key] for key in writer.fieldnames})

    lines: list[str] = []
    a = lines.append
    a("# MuseScore Studio 4.7 actions")
    a("")
    a("Registered UI actions in MuseScore Studio 4.7.8 (`f40e076428`, tag `v4.7.8`).")
    a("")
    a("Source is the static `UiAction` lists under `src/` of `../../../4.7/MuseScore`. Each action is one row. Plugin actions built at runtime from extension manifests are not included; only the two static extension actions are. `src/web/appshell/internal/applicationuiactions.cpp` repeats a subset of the desktop application actions for the web build and is not a second catalog.")
    a("")
    a("The same rows are in [mss-4.7-actions.csv](mss-4.7-actions.csv). Column order there is `code`, `title`, `description`, `ui_context`, `sc_context`, `shortcut`, `module`.")
    a("")
    a("## Fields")
    a("")
    a("- **code** — `actions::ActionCode`. This is the id used by menus, toolbars, the dispatcher, and shortcut `<key>` entries.")
    a("- **title** — English source text of the action title, with the mnemonic marker removed. In source, `&` marks the mnemonic character and `&&` is a literal `&`. The value here is what `MnemonicString::qTranslatedWithoutMnemonic()` produces for the untranslated string.")
    a("- **description** — English source text of `UiAction::description`. Empty when the registration does not set one. Descriptions are not mnemonic-processed.")
    a("- **ui context** — `UiAction::uiCtx`, the `UiContext` string. It decides whether the action is available for the current page or panel. Matching is implemented in `src/context/internal/uicontextresolver.cpp`.")
    a("- **sc context** — `UiAction::scCtx`, the shortcut-context string (not the C++ constant name). It decides whether a key assigned to this action is active. `CTX_NOTATION_OPENED` and `CTX_PROJECT_OPENED` are the same string, `project-opened`. The notation-focused names alias the project-focused strings the same way.")
    a("- **shortcut** — default shortcut from `src/app/configs/data/shortcuts.xml`. Several `<seq>` values are listed in file order and separated by `, `. Six actions store a Qt standard key in `<std>` instead of a sequence; those cells use the standard-key name: `Open`, `Close`, `Save`, `Undo`, `Redo`, `Find`. The application resolves that name to the platform key binding when it loads the file. Empty when `shortcuts.xml` has no entry for the action.")
    a("")
    a("`module` in the CSV is the registering module. The source file for each module is listed below.")
    a("")
    a("## UI contexts")
    a("")
    a("| ui context | When it is current |")
    a("| --- | --- |")
    a("| `UiCtxAny` | The action is available in every UI context. |")
    a("| `UiCtxHomeOpened` | Home page is open. |")
    a("| `UiCtxProjectOpened` | A score is open. Also matches when the score panel or Braille panel is focused, and when the context is unknown while a score is loaded. |")
    a("| `UiCtxProjectFocused` | The notation navigation panel is active. Braille focus is treated as this context when matching actions. |")
    a("| `UiCtxBrailleFocused` | The Braille panel is active. Declared, but current resolution reports `UiCtxProjectFocused` for that panel. No action in this catalog uses it. |")
    a("| `UiCtxPublishOpened` | Publish page is open. |")
    a("| `UiCtxDevToolsOpened` | DevTools page is open. |")
    a("| `UiCtxDialogOpened` | A dialog is current, except the extensions dialog. |")
    a("| `UiCtxUnknown` | Fallback when none of the pages above match. |")
    a("")
    used_ui = {}
    for row in catalog:
        used_ui[row["ui_context"]] = used_ui.get(row["ui_context"], 0) + 1
    used_bits = ", ".join(f"`{name}` ({used_ui[name]})" for name in ("UiCtxAny", "UiCtxProjectOpened", "UiCtxProjectFocused"))
    a(f"Actions in this catalog use only {used_bits}. The other contexts exist in the resolver and are not set on any registered action.")
    a("")
    a("## Shortcut contexts")
    a("")
    a("Priority, low to high, from `ShortcutContextPriority`: `any`, `project-opened`, `not-project-focused`, `project-focused`, `notation-not-note-input-staff-tab`, `notation-note-input-staff-tab`, `notation-text-editing`. `notation-list-selection` is not in that priority list.")
    a("")
    a("| sc context | C++ constants | Active when |")
    a("| --- | --- | --- |")
    a("| `any` | `CTX_ANY` | Always allowed. |")
    a("| `disabled` | `CTX_DISABLED` | Never dispatched from a shortcut. The action can still be invoked from UI. |")
    a("| `project-opened` | `CTX_PROJECT_OPENED`, `CTX_NOTATION_OPENED` | A score is open (`UiCtxProjectOpened` matches). |")
    a("| `project-focused` | `CTX_PROJECT_FOCUSED`, `CTX_NOTATION_FOCUSED` | The score surface is focused. |")
    a("| `not-project-focused` | `CTX_NOT_PROJECT_FOCUSED`, `CTX_NOT_NOTATION_FOCUSED` | The score surface is not focused. Navigation arrows use this because the score has its own navigation. The default build sets `MUSE_MODULE_UI_NAVIGATION_EXCLUDEPROJECT=ON`. |")
    a("| `notation-not-note-input-staff-tab` | `CTX_NOTATION_NOT_NOTE_INPUT_STAFF_TAB` | Score is focused, and note input is off or the staff is not a tablature staff. |")
    a("| `notation-note-input-staff-tab` | `CTX_NOTATION_NOTE_INPUT_STAFF_TAB` | Score is focused, note input is on, and the staff is tablature. |")
    a("| `notation-text-editing` | `CTX_NOTATION_TEXT_EDITING` | Score is focused and text editing has started. |")
    a("| `notation-list-selection` | `CTX_NOTATION_LIST_SELECTION` | Score is focused and the selection is not a range selection. |")
    a("")
    a("## Counts")
    a("")
    a(f"{len(catalog)} actions.")
    a("")
    a("| module | actions | source |")
    a("| --- | ---: | --- |")
    for module, title, rel, rows in by_module:
        a(f"| {title} | {len(rows)} | `{rel}` |")
    a("")
    a("## Aliases")
    a("")
    a("Application registers generic edit actions whose `children` list delegates to the notation action with the same verb. Both codes are real actions with their own contexts.")
    a("")
    a("| code | delegates to |")
    a("| --- | --- |")
    for name in ("copy", "cut", "paste", "undo", "redo", "delete", "cancel"):
        a(f"| `action://{name}` | `action://notation/{name}` |")
    a("")
    if missing_actions:
        a("## Shortcut keys without an action")
        a("")
        a("These `<key>` values are present outside comments in `src/app/configs/data/shortcuts.xml`, and none of them is a `code` in this catalog. The application ignores a shortcut whose action is not registered.")
        a("")
        for key in missing_actions:
            a(f"- `{key}`")
        a("")
    a("## Actions")
    a("")
    for module, title, rel, rows in by_module:
        a(f"### {title}")
        a("")
        a(f"`{rel}`")
        a("")
        a("| code | title | description | ui context | sc context | shortcut |")
        a("| --- | --- | --- | --- | --- | --- |")
        for row in rows:
            a(
                "| `{code}` | {title} | {description} | `{ui}` | `{sc}` | {shortcut} |".format(
                    code=row["code"],
                    title=md_cell(row["title"]),
                    description=md_cell(row["description"]),
                    ui=row["ui_context"],
                    sc=row["sc_context"],
                    shortcut=md_cell(row["shortcut"]),
                )
            )
        a("")

    md_path = OUT_DIR / "mss-4.7-actions.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {csv_path}")
    print(f"wrote {md_path}")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
