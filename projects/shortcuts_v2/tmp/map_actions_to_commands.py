#!/usr/bin/env python3
"""Map MuseScore Studio 4.7 actions to current commands.

A pair is kept when the traced call agrees, and the title or the description
agrees. Calls are followed only as far as NotationInteraction (or the
playback, navigation, or notation-view controller when the action never
enters NotationInteraction).
"""

import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path("/mnt/s480/dev/musescore-dev-docs/projects/shortcuts_v2")
MSS47 = Path("/mnt/s480/dev/4.7/MuseScore")
MSS = Path("/mnt/s480/dev/MuseScore")

STOP = {
    "a", "an", "the", "to", "of", "for", "and", "or", "in", "on", "with",
    "from", "by", "when", "at", "into", "per",
}


def norm(value):
    value = value.replace("…", " ").replace("...", " ")
    value = value.replace("‘", " ").replace("’", " ").replace("'", " ")
    value = value.replace("–", " ").replace("—", " ")
    value = re.sub(r"^accessibility:\s*", "", value.strip(), flags=re.I)
    value = re.sub(r"^diagnostic:\s*", "", value.strip(), flags=re.I)
    value = re.sub(r"\bshow/hide\b", "show", value, flags=re.I)
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def tokens(value):
    return [part for part in norm(value).split() if part not in STOP and len(part) > 1]


def jaccard(left, right):
    a, b = set(left), set(right)
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def shared(left, right):
    return set(left) & set(right)


def desc_score(action, command):
    ad, cd = norm(action["description"]), norm(command["description"])
    if ad and cd and ad == cd:
        return 100
    at, ct = tokens(action["description"]), tokens(command["description"])
    if at and ct and (set(at) <= set(ct) or set(ct) <= set(at)) and min(len(at), len(ct)) >= 2:
        return 70
    if ad and cd and (ad in cd or cd in ad) and min(len(ad), len(cd)) >= 8:
        return 60
    score = 10 * len(shared(at, ct)) + 10 * jaccard(at, ct)
    return score


def desc_ok(action, command):
    ad, cd = norm(action["description"]), norm(command["description"])
    if not ad or not cd:
        title = norm(action["title"])
        other = cd or ad
        if not other:
            return bool(title)
        return bool(title) and (title == other or title in other or other in title)
    if ad == cd:
        return True
    at, ct = tokens(action["description"]), tokens(command["description"])
    if len(shared(at, ct)) >= 2 and jaccard(at, ct) >= 0.34:
        return True
    if at and ct and set(at) <= set(ct) and len(at) >= 2:
        return True
    if len(at) == 1 and at[0] in ct:
        return True
    if len(ct) == 1 and ct[0] in at:
        return True
    if ad and cd and (ad in cd or cd in ad) and min(len(ad), len(cd)) >= 8:
        return True
    return False


def text_score(action, command):
    score = desc_score(action, command)
    if norm(action["title"]) and norm(action["title"]) == norm(command["title"]):
        score += 50
    else:
        score += 20 * jaccard(tokens(action["title"]), tokens(command["title"]))
    action_tab = "tab" in norm(action["title"] + " " + action["description"])
    command_tab = "tab" in norm(command["title"] + " " + command["description"])
    if action_tab and command_tab:
        score += 15
    elif action_tab != command_tab:
        score -= 15
    return score


def title_agrees(action, command):
    at, ct = norm(action["title"]), norm(command["title"])
    if not at or not ct:
        return False
    if at == ct:
        return True
    return jaccard(tokens(action["title"]), tokens(command["title"])) >= 0.5


def calls(text, name):
    found = []
    needle = name + "("
    start = 0
    while True:
        index = text.find(needle, start)
        if index < 0:
            break
        cursor = index + len(needle)
        depth = 1
        while cursor < len(text) and depth:
            char = text[cursor]
            if char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
            cursor += 1
        found.append(text[index + len(name) + 1:cursor - 1])
        start = cursor
    return found


def split_args(body):
    args = []
    buf = []
    depth = 0
    for char in body:
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        if char == "," and depth == 0:
            args.append("".join(buf).strip())
            buf = []
        else:
            buf.append(char)
    tail = "".join(buf).strip()
    if tail:
        args.append(tail)
    return args


def leaf(expr):
    expr = expr.strip()
    expr = re.sub(r"^mu::engraving::", "", expr)
    expr = re.sub(r"^.*::", "", expr)
    return expr


def is_noise(arg):
    compact = re.sub(r"\s+", "", arg)
    return (
        compact.startswith("&Controller::")
        or compact.startswith("&NotationActionController::")
        or compact.startswith("PlayMode::")
        or compact.startswith("TranslatableString")
        or compact in {"false", "true"} and False
    )


# --- command keys ----------------------------------------------------------

PAD_DURATION = {
    "NOTE00": "longa", "NOTE0": "breve", "NOTE1": "whole", "NOTE2": "half",
    "NOTE4": "quarter", "NOTE8": "eighth", "NOTE16": "16th", "NOTE32": "32nd",
    "NOTE64": "64th", "NOTE128": "128th", "NOTE256": "256th", "NOTE512": "512th",
    "NOTE1024": "1024th",
}
DURATION_NAME = {
    "V_LONG": "longa", "V_BREVE": "breve", "V_WHOLE": "whole", "V_HALF": "half",
    "V_QUARTER": "quarter", "V_EIGHTH": "eighth", "V_16TH": "16th", "V_32ND": "32nd",
    "V_64TH": "64th", "V_128TH": "128th", "V_256TH": "256th", "V_512TH": "512th",
    "V_1024TH": "1024th",
}
ORNAMENT = {
    "ornamentTurn": "TURN", "ornamentTurnInverted": "TURN_INVERTED",
    "ornamentTurnSlash": "TURN_SLASH", "ornamentTurnUp": "TURN_UP",
    "ornamentTurnUpS": "TURN_INVERTED_UP", "ornamentTrill": "TRILL",
    "ornamentShortTrill": "SHORT_TRILL", "ornamentMordent": "MORDENT",
    "ornamentHaydn": "HAYDN", "ornamentTremblement": "TREMBLEMENT",
    "ornamentPrallMordent": "PRALL_MORDENT", "ornamentShake3": "SHAKE",
    "ornamentShakeMuffat1": "SHAKE_MUFFAT",
    "ornamentTremblementCouperin": "TREMBLEMENT_COUPERIN",
}
SELECTION_MOVE = {
    ("EngravingItem", "Right"): "NextItem",
    ("EngravingItem", "Left"): "PrevItem",
    ("Track", "Right"): "NextTrack",
    ("Track", "Left"): "PrevTrack",
    ("Frame", "Right"): "NextFrame",
    ("Frame", "Left"): "PrevFrame",
    ("System", "Right"): "NextSystem",
    ("System", "Left"): "PrevSystem",
}
ADD_SELECTION = {
    ("Right", "Chord"): "NextChord",
    ("Left", "Chord"): "PrevChord",
    ("Right", "Measure"): "NextMeasure",
    ("Left", "Measure"): "PrevMeasure",
    ("Up", "Track"): "AboveStaff",
    ("Down", "Track"): "BelowStaff",
}
EXPAND = {
    "BeginSystem": "BeginSystem", "EndSystem": "EndSystem",
    "BeginScore": "BeginScore", "EndScore": "EndScore",
}

HANDLER_KEY = {
    "slashFill": "fillSelectionWithSlashes",
    "slashRhythm": "replaceSelectedNotesWithSlashes",
    "optimizeEnharmonicSpelling": "spellPitches",
    "toggleMmrest": "execute:cmdToggleMmrest",
    "toggleHideEmptyStaves": "execute:cmdToggleHideEmpty",
    "addFullMeasureRest": "execute:cmdFullMeasureRest",
    "splitMeasure": "splitSelectedMeasure",
    "joinMeasures": "joinSelectedMeasures",
    "resetBeams": "resetBeamMode",
    "resetShapesAndPositions": "resetShapesAndPosition",
    "showLocation": "showLocation",
    "copyPasteSwap": "swapSelection",
    "regroupRhythms": "regroupNotesAndRests",
    "addDynamic": "toggleDynamicPopup",
    "mirrorNotehead": "execute:cmdMirrorNoteHead",
    "putRestToSelection": "putRestToSelection",
    "toggleRest": "toggleRest",
    "openSelectionMoreOptions": "openSelectionMoreOptions",
    "startEditSelectedElement": "startEditSelectedElement",
    "startEditSelectedText": "startEditSelectedText",
    "doubleNoteInputDuration": "dur-change:double",
    "halveNoteInputDuration": "dur-change:halve",
}


def redirect_key(expr):
    compact = re.sub(r"\s+", "", expr)
    patterns = [
        (r"AddNoteCommand\(NoteName::(\w+),NoteAddingMode::(\w+)\)", r"add-note:\1:\2"),
        (r"SetDurationCommand\(DurationType::(\w+)\)", None),
        (r"ToggleDotsCommand\((\d+)\)", r"dots:\1"),
        (r"ChangeDurationCommand\(ChangeDurationMode::(\w+)\)", None),
        (r"ToggleNoteInputCommand\(NoteInputMethod::(\w+)\)", r"toggleNoteInput:\1"),
        (r"ToggleAccidentalCommand\(AccidentalType::(\w+),PlayMode::NoPlay,true\)", r"accidental:\1"),
        (r"UseVoiceCommand\((\d+)\)", r"voice:\1"),
        (r"SwapVoicesCommand\((\d+),(\d+)\)", r"swapVoices:\1:\2"),
        (r"AddTupletCommand\((\d+)\)", r"tuplet:\1"),
        (r"PasteCommand\(PastingType::(\w+)\)", r"paste:\1"),
        (r"SelectCommand\(SelectionTarget::(\w+)(?:,PlayMode::\w+)?\)", r"select:\1"),
        (r"AddToSelectionCommand\(SelectionTarget::(\w+)\)", r"add-selection:\1"),
        (r"AddGraceNoteCommand\(GraceNoteType::(\w+)\)", r"grace:\1"),
        (r"SetBeamCommand\(BeamMode::(\w+)\)", r"beam:\1"),
        (r"AddOrnamentCommand\(OrnamentType::(\w+)\)", r"ornament:\1"),
        (r"AddIntervalCommand\((-?\d+)\)", r"interval:\1"),
        (r"AddFretCommand\((\d+)\)", r"fret:\1"),
        (r"AddGuitarBendCommand\(GuitarBendType::(\w+)\)", r"bend:\1"),
        (r"AddTextCommand\(TextStyleType::(\w+)\)", r"text:\1"),
        (r"EditTextAdvanceCommand\(DurationType::(\w+)\)", None),
        (r"EditTextFontStyleCommand\(FontStyle::(\w+)\)", r"text-style:\1"),
        (r"EditTextValignCommand\(VerticalAlignment::Align(\w+)\)", r"text-valign:\1"),
        (r"TextNavigateCommand\(TextMoveDirection::(\w+),TextNavigationMode::(\w+)\)", r"text-nav:\1:\2"),
        (r"LyricsNavigateCommand\(LyricsNavigateAction::(\w+)\)", r"lyrics:\1"),
        (r"ToggleArticulationCommand\(ArticulationType::(\w+)\)", r"artic:\1"),
        (r"ChangeVoiceAssignmentCommand\(VoiceAssignment::(\w+)\)", r"voice-assign:\1"),
        (r"AddOttavaCommand\(OttavaType::(\w+)\)", r"ottava:\1"),
        (r"AddHairpinCommand\(HairpinType::(\w+)\)", r"hairpin:\1"),
        (r"ChangeDynamicCommand\((-?\d+)\)", r"dynamic:\1"),
        (r"ToggleBowCommand\(BowType::(\w+)\)", r"bow:\1"),
        (r"AddAccidentalBracketsCommand\(AccidentalBracketsMode::(\w+)\)", r"brackets:\1"),
        (r"AddClefCommand\(ClefType::(\w+)\)", r"clef:\1"),
        (r"MoveHorizontalCommand\(HorizontalDirection::(\w+),HorizontalMoveStep::(\w+)\)", r"move-h:\1:\2"),
        (r"CrossStaffMoveCommand\(VerticalDirection::(\w+)\)", r"cross-staff:\1"),
        (r"SwapChordRestCommand\(SwapDirection::(\w+)\)", r"swapChordRest:\1"),
        (r"ChangePitchCommand\(VerticalDirection::(\w+),PitchStep::Chromatic\)", r"pitch:\1:chromatic"),
        (r"ChangePitchCommand\(VerticalDirection::(\w+),PitchStep::Octave\)", r"pitch:\1:octave"),
        (r"ChangePitchCommand\(VerticalDirection::(\w+),PitchStep::Diatonic,DiatonicAlterationMode::Respell\)", r"pitch:\1:diatonic"),
        (r"ChangePitchCommand\(VerticalDirection::(\w+),PitchStep::Diatonic,DiatonicAlterationMode::KeepAlterations\)", r"pitch:\1:diatonic-keep"),
        (r"ToggleSnapToCommand\(SnapDirection::(\w+)\)", r"snap:\1"),
        (r"MoveMeasureToSystemCommand\(AdjacentDirection::(\w+)\)", r"measure-system:\1"),
        (r"MoveSystemToPageCommand\(AdjacentDirection::(\w+)\)", r"system-page:\1"),
        (r"ToggleLayoutBreakCommand\(LayoutBreakMode::(\w+)\)", None),
        (r"ChangeStretchCommand\((-?[\d.]+)\)", None),
        (r"ToggleScoreConfigCommand\(ScoreConfigType::(\w+)\)", r"scorecfg:\1"),
        (r"StaffImplodeExplodeCommand\(StaffImplodeExplodeMode::(\w+)\)", None),
        (r"RespellPitchesCommand\(RespellPitchesMode::(\w+)\)", None),
        (r"ChangeEnharmonicSpellingCommand\(EnharmonicSpellingMode::(\w+)\)", None),
        (r"TransposeSemitoneCommand\(TransposeDirection::(\w+)\)", None),
        (r"SetVisibleCommand\((true|false)\)", r"visible:\1"),
        (r"ToggleAutoplaceCommand\(AutoplaceScope::(\w+)\)", r"autoplace:\1"),
        (r"AddBoxesCommand\(BoxType::(\w+),AddBoxesTarget::(\w+)\)$", r"boxes:\1:\2"),
        (r"AddBoxesCommand\(BoxType::(\w+),AddBoxesTarget::(\w+),-1,true\)", r"boxes:\1:\2:prompt"),
        (r"PlayCommand\((true|false)\)", None),
        (r"PauseCommand\((true|false)\)", r"pause:\1"),
        (r"AddLoopCommand\(LoopBoundaryType::(\w+)\)", r"loop-boundary:\1"),
        (r"SetMidiInputPitchCommand\(MidiInputPitch::(\w+)\)", r"midi-pitch:\1"),
    ]
    for pattern, repl in patterns:
        match = re.fullmatch(pattern, compact)
        if not match:
            continue
        if repl:
            return match.expand(repl)
        if pattern.startswith("SetDuration") or pattern.startswith("EditTextAdvance"):
            kind = "duration" if pattern.startswith("SetDuration") else "text-advance"
            return f"{kind}:{DURATION_NAME[match.group(1)]}"
        if pattern.startswith("ChangeDuration"):
            return {
                "Double": "dur-change:double",
                "Halve": "dur-change:halve",
                "DoubleDotted": "dur-change:double-dotted",
                "HalveDotted": "dur-change:halve-dotted",
            }[match.group(1)]
        if pattern.startswith("ToggleLayoutBreak"):
            return {"System": "layout-break:LINE", "Page": "layout-break:PAGE", "Section": "layout-break:SECTION"}[match.group(1)]
        if pattern.startswith("ChangeStretch"):
            return "stretch:dec" if match.group(1).startswith("-") else "stretch:inc"
        if pattern.startswith("StaffImplode"):
            return "explodeSelectedStaff" if match.group(1) == "Explode" else "implodeSelectedStaff"
        if pattern.startswith("Respell"):
            return "spellPitchesWithSharps" if match.group(1) == "Sharps" else "spellPitchesWithFlats"
        if pattern.startswith("ChangeEnharmonic"):
            return "enh:both" if match.group(1) == "Both" else "enh:current"
        if pattern.startswith("Transpose"):
            return "transpose:1" if match.group(1) == "UP" else "transpose:-1"
        if pattern.startswith("PlayCommand"):
            return "playFromSelection" if match.group(1) == "true" else "play"
    return None


def parse_structs(path):
    text = path.read_text(errors="replace")
    rows = []
    for chunk in re.split(r"\nstruct ", text)[1:]:
        name = chunk.split("{", 1)[0].strip()
        id_match = re.search(r'cprop_decl id = Command\("([^"]+)"\)', chunk)
        redirect = re.search(r"cprop_decl redirect = ([^;]+);", chunk)
        if id_match:
            rows.append((name, id_match.group(1), redirect.group(1).strip() if redirect else None))
    return rows


def handler_map(path, pattern):
    text = path.read_text(errors="replace")
    return dict(re.findall(pattern, text))


def load_catalogs():
    actions = list(csv.DictReader((ROOT / "refs/mss-4.7-actions.csv").open()))
    commands = list(csv.DictReader((ROOT / "refs/mss-main-commands.csv").open()))
    return actions, commands


def action_keys():
    text = (ROOT / "tmp/init47.cpp").read_text()
    text = text.replace("UNDO_ACTION_CODE", '"action://notation/undo"')
    text = text.replace("REDO_ACTION_CODE", '"action://notation/redo"')
    keys = {}

    def put(code, key):
        if code and key:
            keys[code] = key

    for body in calls(text, "registerNoteAction"):
        args = split_args(body)
        code = args[0].strip('"')
        note = leaf(args[1])
        mode = leaf(args[2]) if len(args) > 2 else "NextChord"
        put(code, f"add-note:{note}:{mode}")

    for body in calls(text, "registerPadNoteAction") + calls(text, "registerTabPadNoteAction"):
        args = split_args(body)
        code = args[0].strip('"')
        pad = leaf(args[1])
        if pad in PAD_DURATION:
            put(code, f"duration:{PAD_DURATION[pad]}")
        elif pad.startswith("DOT"):
            dots = {"DOT": "1", "DOT2": "2", "DOT3": "3", "DOT4": "4"}[pad]
            put(code, f"dots:{dots}")

    for body in calls(text, "registerNoteInputAction"):
        args = split_args(body)
        put(args[0].strip('"'), f"toggleNoteInput:{leaf(args[1])}")

    for body in calls(text, "registerMoveSelectionAction"):
        args = split_args(body)
        target = SELECTION_MOVE.get((leaf(args[1]), leaf(args[2])))
        put(args[0].strip('"'), f"select:{target}" if target else None)

    for body in calls(text, "registerAction"):
        args = split_args(body)
        code = args[0].strip().strip('"')
        if not code.startswith("action://") and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:/-]*", code):
            continue
        handler = args[1] if len(args) > 1 else ""
        rest = [arg for arg in args[2:] if not is_noise(arg)]
        compact = re.sub(r"\s+", " ", handler)
        interaction = re.search(r"&Interaction::(\w+)", compact)
        controller = re.search(r"&Controller::(\w+)", compact)
        if interaction:
            method = interaction.group(1)
            put(code, interaction_key(method, rest))
        elif controller:
            method = controller.group(1)
            put(code, controller_key(method, rest))
        elif compact.startswith("["):
            put(code, lambda_key(compact))

    # Loops whose bounds are constants in the 4.7 controller.
    for interval in list(range(-10, 0)) + list(range(1, 11)):
        if interval != -1:
            put(f"interval{interval}", f"interval:{interval}")
    for voice in range(1, 5):
        put(f"voice-{voice}", f"voice:{voice}")
    for fret in range(0, 14):
        put(f"fret-{fret}", f"fret:{fret}")
    advances = {
        "advance-longa": "longa", "advance-breve": "breve", "advance-1": "whole",
        "advance-2": "half", "advance-4": "quarter", "advance-8": "eighth",
        "advance-16": "16th", "advance-32": "32nd", "advance-64": "64th",
    }
    for code, name in advances.items():
        put(code, f"text-advance:{name}")

    # These actions do not enter NotationInteraction.
    view = {
        "zoomin": "view:zoomIn", "zoomout": "view:zoomOut",
        "zoom-page-width": "view:zoomToPageWidth", "zoom-whole-page": "view:zoomToWholePage",
        "zoom-two-pages": "view:zoomToTwoPages", "zoom100": "view:setZoom:100",
        "view-mode-page": "view:setViewMode:PAGE", "view-mode-float": "view:setViewMode:FLOAT",
        "view-mode-continuous": "view:setViewMode:LINE", "view-mode-single": "view:setViewMode:SYSTEM",
        "scr-next": "view:nextScreen", "scr-prev": "view:previousScreen",
        "page-next": "view:nextPage", "page-prev": "view:previousPage",
        "page-top": "view:startOfScore", "page-end": "view:endOfScore",
        "notation-context-menu": "view:contextMenu", "find": "view:showSearch",
    }
    keys.update(view)
    nav = {
        "nav-next-section": "nav:NextSection", "nav-prev-section": "nav:PrevSection",
        "nav-next-panel": "nav:NextPanel", "nav-prev-panel": "nav:PrevPanel",
        "nav-next-tab": "nav:NextTab", "nav-prev-tab": "nav:PrevTab",
        "nav-right": "nav:Right", "nav-left": "nav:Left", "nav-up": "nav:Up", "nav-down": "nav:Down",
        "nav-escape": "nav:Escape", "nav-trigger-control": "nav:Trigger",
        "nav-first-control": "nav:FirstControl", "nav-last-control": "nav:LastControl",
        "nav-nextrow-control": "nav:NextRow", "nav-prevrow-control": "nav:PrevRow",
    }
    keys.update(nav)
    playback = {
        "play": "playback:togglePlay", "play-from-selection": "playFromSelection",
        "pause": "pause:false", "pause-and-select": "pause:true",
        "stop": "playback:stop", "rewind": "playback:rewind",
        "loop": "playback:toggleLoop", "loop-in": "loop-boundary:LoopIn",
        "loop-out": "loop-boundary:LoopOut", "metronome": "playback:toggleMetronome",
        "midi-on": "playback:toggleMidi", "countin": "playback:toggleCountIn",
        "midi-input-written-pitch": "midi-pitch:Written",
        "midi-input-sounding-pitch": "midi-pitch:Sounding",
        "repeat": "playback:toggleRepeats", "play-chord-symbols": "playback:toggleChordSymbols",
        "pan": "playback:togglePan",
        "toggle-hear-playback-when-editing": "playback:toggleHear",
        "playback-setup": "playback:setup", "playback-reload-cache": "playback:reload",
        "show-keys": "palette:specialCharacters",
        "musesampler-check": "musesampler:check",
        "musesampler-reload": "musesampler:reload",
    }
    keys.update(playback)
    debug_fields = {
        "show-element-bounding-rects": "showElementBoundingRects",
        "color-element-shapes": "colorElementShapes",
        "show-segment-shapes": "showSegmentShapes",
        "color-segment-shapes": "colorSegmentShapes",
        "show-skylines": "showSkylines",
        "show-system-bounding-rects": "showSystemBoundingRects",
        "show-element-masks": "showElementMasks",
        "show-line-attach-points": "showLineAttachPoints",
        "mark-empty-staff-visibility-overrides": "markEmptyStaffVisibilityOverrides",
        "mark-corrupted-measures": "markCorruptedMeasures",
        "show-gap-rests": "showGapRests",
    }
    for code, field in debug_fields.items():
        keys[code] = f"debug:{field}"
    # Appshell actions delegate to the notation action with the same call.
    for alias, child in {
        "action://copy": "action://notation/copy",
        "action://cut": "action://notation/cut",
        "action://paste": "action://notation/paste",
        "action://undo": "action://notation/undo",
        "action://redo": "action://notation/redo",
        "action://delete": "action://notation/delete",
        "action://cancel": "action://notation/cancel",
    }.items():
        if child in keys:
            keys[alias] = keys[child]
    return keys


def interaction_key(method, rest):
    args = [leaf(arg) for arg in rest if leaf(arg) not in {"false", "true"} or method in {"toggleAutoplace", "setVisible"}]
    # Keep booleans only for methods whose bool is the operation.
    if method == "toggleAutoplace":
        flag = leaf(rest[0]) if rest else ""
        return "autoplace:All" if flag == "true" else "autoplace:Selection"
    if method == "addToSelection" and len(rest) >= 2:
        target = ADD_SELECTION.get((leaf(rest[0]), leaf(rest[1])))
        return f"add-selection:{target}" if target else None
    if method == "expandSelection" and rest:
        mode = EXPAND.get(leaf(rest[0]))
        return f"add-selection:{mode}" if mode else None
    if method == "toggleLayoutBreak" and rest:
        return f"layout-break:{leaf(rest[0])}"
    if method == "swapVoices" and len(rest) >= 2:
        return f"swapVoices:{int(leaf(rest[0])) + 1}:{int(leaf(rest[1])) + 1}"
    if method == "addOttavaToSelection" and rest:
        return f"ottava:{leaf(rest[0])}"
    if method == "addGraceNotesToSelectedNotes" and rest:
        return f"grace:{leaf(rest[0])}"
    if method == "addBeamToSelectedChordRests" and rest:
        return f"beam:{leaf(rest[0])}"
    if method == "toggleOrnament" and rest:
        return f"ornament:{ORNAMENT.get(leaf(rest[0]), leaf(rest[0]))}"
    if method == "changeAccidental" and rest:
        return f"accidental-change:{leaf(rest[0])}"
    if method == "transposeSemitone" and rest:
        return f"transpose:{leaf(rest[0])}"
    if method == "addIntervalToSelectedNotes" and rest:
        return f"interval:{leaf(rest[0])}"
    if method == "addHairpinsToSelection" and rest:
        return f"hairpin:{leaf(rest[0])}"
    if method == "toggleArticulation" and rest:
        sym = leaf(rest[0])
        if sym == "stringsUpBow":
            return "bow:UP"
        if sym == "stringsDownBow":
            return "bow:DOWN"
        return None
    if method == "increaseDecreaseDuration" and len(rest) >= 2:
        direction, dotted = leaf(rest[0]), leaf(rest[1])
        if dotted == "true":
            return "dur-change:double-dotted" if direction == "-1" else "dur-change:halve-dotted"
        return "dur-change:double" if direction == "-1" else "dur-change:halve"
    if method == "swapChordRest" and rest:
        return f"swapChordRest:{leaf(rest[0]).title()}"
    if method == "moveChordRestToStaff" and rest:
        return f"cross-staff:{leaf(rest[0])}"
    if method == "toggleSnapToPrevious":
        return "snap:Prev"
    if method == "toggleSnapToNext":
        return "snap:Next"
    if method == "moveMeasureToPrevSystem":
        return "measure-system:Previous"
    if method == "moveMeasureToNextSystem":
        return "measure-system:Next"
    if method == "navigateToLyricsVerse" and rest:
        return "lyrics:NextVerse" if leaf(rest[0]) == "Down" else "lyrics:PrevVerse"
    if method == "navigateToNextSyllable":
        return "lyrics:NextSyllable"
    if method == "changeEnharmonicSpelling" and rest:
        return "enh:both" if leaf(rest[0]) == "true" else "enh:current"
    if method == "transposeDiatonicAlterations" and rest:
        return "pitch:Up:diatonic-keep" if leaf(rest[0]) == "UP" else "pitch:Down:diatonic-keep"
    if method == "changeSelectedElementsVoiceAssignment" and rest:
        return f"voice-assign:{leaf(rest[0])}"
    if method == "addBracketsToSelection" and rest:
        kind = leaf(rest[0])
        if kind == "Parentheses":
            return "parentheses"
        if kind == "Brackets":
            return "brackets:Brackets"
        if kind == "Braces":
            return "brackets:Braces"
    if method == "execute" and rest:
        return f"execute:{leaf(rest[0])}"
    if method == "getLocation":
        return "showLocation"
    if method == "selectFirstElement":
        return "select:FirstItem"
    if method == "selectLastElement":
        return "select:LastItem"
    if method == "selectAll":
        return "select:All"
    if method == "selectSection":
        return "select:Section"
    if method == "selectTopStaff":
        return "select:TopStaff"
    if method == "selectEmptyTrailingMeasure":
        return "select:EmptyTrailingMeasure"
    if method == "moveSegmentSelection" and rest:
        return "select:NextSegment" if leaf(rest[0]) == "Right" else "select:PrevSegment"
    if method == "putRestToSelection":
        return "putRestToSelection"
    if method in {"toggleBold", "toggleItalic", "toggleUnderline", "toggleStrike"}:
        return "text-style:" + {"toggleBold": "Bold", "toggleItalic": "Italic", "toggleUnderline": "Underline", "toggleStrike": "Strike"}[method]
    if method == "toggleSubScript":
        return "text-valign:SubScript"
    if method == "toggleSuperScript":
        return "text-valign:SuperScript"
    if method == "spellPitches":
        return "spellPitches"
    if method == "spellPitchesWithSharps":
        return "spellPitchesWithSharps"
    if method == "spellPitchesWithFlats":
        return "spellPitchesWithFlats"
    if method == "copySelection":
        return "copySelection"
    return method


def controller_key(method, rest):
    if method == "move" and len(rest) >= 2:
        direction, quickly = leaf(rest[0]), leaf(rest[1])
        if direction in {"Right", "Left"}:
            step = "Quick" if quickly == "true" else "Element"
            return f"move-h:{direction}:{step}"
        step = "octave" if quickly == "true" else "chromatic"
        return f"pitch:{direction}:{step}"
    if method == "movePitchDiatonic" and rest:
        return f"pitch:{leaf(rest[0])}:diatonic"
    if method == "toggleNoteInput" and not rest:
        return "toggleNoteInput:DEFAULT"
    if method == "doubleNoteInputDuration":
        return "dur-change:double"
    if method == "halveNoteInputDuration":
        return "dur-change:halve"
    if method == "getLocation":
        return "showLocation"
    if method == "selectAllSimilarElements":
        return "select:Similar"
    if method == "selectAllSimilarElementsInStaff":
        return "select:SimilarInStaff"
    if method == "selectAllSimilarElementsInRange":
        return "select:SimilarInRange"
    if method == "nextWord":
        return "text-nav:Next:Word"
    if method == "nextTextElement":
        return "text-nav:Next:Element"
    if method == "prevTextElement":
        return "text-nav:Prev:Element"
    if method == "nextBeatTextElement":
        return "text-nav:Next:Beat"
    if method == "prevBeatTextElement":
        return "text-nav:Prev:Beat"
    return HANDLER_KEY.get(method, method)


def lambda_key(text):
    patterns = [
        (r"toggleAccidental\(AccidentalType::(\w+)\)", r"accidental:\1"),
        (r"putTuplet\((\d+)\)", r"tuplet:\1"),
        (r"pasteSelection\(PastingType::(\w+)\)", r"paste:\1"),
        (r"addBoxes\(BoxType::(\w+), 1, AddBoxesTarget::(\w+)\)", r"boxes:\1:\2"),
        (r"addMeasures\(actionData, AddBoxesTarget::(\w+)\)", r"boxes:Measure:\1:prompt"),
        (r"addText\(TextStyleType::(\w+)\)", r"text:\1"),
        (r"addStretch\(-STRETCH_STEP\)", "stretch:dec"),
        (r"addStretch\(STRETCH_STEP\)", "stretch:inc"),
        (r"toggleScoreConfig\(ScoreConfigType::(\w+)\)", r"scorecfg:\1"),
        (r"moveWithinChord\(MoveDirection::(\w+)\)", None),
        (r"selectTopOrBottomOfChord\(MoveDirection::(\w+)\)", None),
        (r"insertClef\([^:]*ClefType::(\w+)\)", r"clef:\1"),
        (r"addGuitarBend\(GuitarBendType::(\w+)\)", r"bend:\1"),
        (r"toggleNoteInputInsert\(\)", "toggleNoteInputInsert"),
        (r"addImage\(\)", "addImage"),
        (r"addFiguredBass\(\)", "addFiguredBass"),
        (r"addFretboardDiagram\(\)", "addFretboardDiagram"),
        (r"openTupletOtherDialog\(\)", "openTupletOtherDialog"),
    ]
    for pattern, repl in patterns:
        match = re.search(pattern, text)
        if not match:
            continue
        if repl is None:
            direction = match.group(1)
            if "moveWithinChord" in pattern:
                return "select:UpNoteInChord" if direction == "Up" else "select:DownNoteInChord"
            return "select:TopNoteInChord" if direction == "Up" else "select:BottomNoteInChord"
        return match.expand(repl) if "\\1" in repl else repl
    return None


def command_keys(catalog_ids):
    keys = {}
    structs = parse_structs(MSS / "src/notation/notationcommands.h")
    structs += parse_structs(MSS / "src/playback/playbackcommands.h")
    handlers = handler_map(
        MSS / "src/notation/internal/notationactioncontroller.cpp",
        r"registerCommand<(\w+)>\(&Controller::(\w+)\)",
    )
    handlers.update(handler_map(
        MSS / "src/playback/internal/playbackcommandscontroller.cpp",
        r"registerCommand<(\w+)>\(&(?:IPlaybackController|PlaybackCommandsController)::(\w+)\)",
    ))
    for name, command_id, redirect in structs:
        if command_id not in catalog_ids:
            continue
        if redirect:
            key = redirect_key(redirect)
        else:
            method = handlers.get(name)
            key = HANDLER_KEY.get(method, method) if method else None
        if key:
            keys[command_id] = key
    explicit = {
        "command://notation/view/zoom-in": "view:zoomIn",
        "command://notation/view/zoom-out": "view:zoomOut",
        "command://notation/view/zoom-to-page-width": "view:zoomToPageWidth",
        "command://notation/view/zoom-to-whole-page": "view:zoomToWholePage",
        "command://notation/view/zoom-to-two-pages": "view:zoomToTwoPages",
        "command://notation/view/zoom-to-100": "view:setZoom:100",
        "command://notation/view/mode-page": "view:setViewMode:PAGE",
        "command://notation/view/mode-float": "view:setViewMode:FLOAT",
        "command://notation/view/mode-continuous": "view:setViewMode:LINE",
        "command://notation/view/mode-single": "view:setViewMode:SYSTEM",
        "command://notation/view/next-screen": "view:nextScreen",
        "command://notation/view/prev-screen": "view:previousScreen",
        "command://notation/view/next-page": "view:nextPage",
        "command://notation/view/prev-page": "view:previousPage",
        "command://notation/view/top-of-first-page": "view:startOfScore",
        "command://notation/view/bottom-of-last-page": "view:endOfScore",
        "command://notation/view/context-menu-of-selection": "view:contextMenu",
        "command://notation/view/show-search": "view:showSearch",
        "command://navigation/next-section": "nav:NextSection",
        "command://navigation/prev-section": "nav:PrevSection",
        "command://navigation/next-panel": "nav:NextPanel",
        "command://navigation/prev-panel": "nav:PrevPanel",
        "command://navigation/next-tab": "nav:NextTab",
        "command://navigation/prev-tab": "nav:PrevTab",
        "command://navigation/right": "nav:Right",
        "command://navigation/left": "nav:Left",
        "command://navigation/up": "nav:Up",
        "command://navigation/down": "nav:Down",
        "command://navigation/escape": "nav:Escape",
        "command://navigation/trigger-control": "nav:Trigger",
        "command://navigation/first-control": "nav:FirstControl",
        "command://navigation/last-control": "nav:LastControl",
        "command://navigation/nextrow-control": "nav:NextRow",
        "command://navigation/prevrow-control": "nav:PrevRow",
        "command://playback/toggle-play": "playback:togglePlay",
        "command://playback/stop": "playback:stop",
        "command://playback/rewind": "playback:rewind",
        "command://playback/toggle-loop": "playback:toggleLoop",
        "command://playback/toggle-metronome": "playback:toggleMetronome",
        "command://playback/toggle-midi": "playback:toggleMidi",
        "command://playback/toggle-countin": "playback:toggleCountIn",
        "command://playback/toggle-repeats": "playback:toggleRepeats",
        "command://playback/toggle-chordsymbols": "playback:toggleChordSymbols",
        "command://playback/toggle-pan": "playback:togglePan",
        "command://playback/toggle-hear-playback-when-editing": "playback:toggleHear",
        "command://playback/open-playback-setup": "playback:setup",
        "command://playback/reload-playback-cache": "playback:reload",
        "command://palette/toggle-special-characters": "palette:specialCharacters",
        "command://musesampler/check": "musesampler:check",
        "command://musesampler/reload": "musesampler:reload",
        "command://notation/add-parentheses": "parentheses",
        "command://notation/add-noteline": "addAnchoredLineToSelectedNotes",
        "command://notation/open-tuplet-configure": "openTupletOtherDialog",
        "command://playback/pause": "pause:false",
        "command://notation/diagnostic/show-element-bounding-rects": "debug:showElementBoundingRects",
        "command://notation/diagnostic/color-element-shapes": "debug:colorElementShapes",
        "command://notation/diagnostic/show-segment-shapes": "debug:showSegmentShapes",
        "command://notation/diagnostic/color-segment-shapes": "debug:colorSegmentShapes",
        "command://notation/diagnostic/show-skylines": "debug:showSkylines",
        "command://notation/diagnostic/show-system-bounding-rects": "debug:showSystemBoundingRects",
        "command://notation/diagnostic/show-element-masks": "debug:showElementMasks",
        "command://notation/diagnostic/show-line-attach-points": "debug:showLineAttachPoints",
        "command://notation/diagnostic/mark-empty-staff": "debug:markEmptyStaffVisibilityOverrides",
        "command://notation/diagnostic/mark-corrupted-measures": "debug:markCorruptedMeasures",
        "command://notation/diagnostic/show-gap-rests": "debug:showGapRests",
    }
    for command_id, key in explicit.items():
        if command_id in catalog_ids:
            keys[command_id] = key
    return keys


def basis_label(action, command, used_call):
    parts = []
    if title_agrees(action, command):
        parts.append("title")
    if desc_ok(action, command):
        parts.append("description")
    if used_call:
        parts.append("call")
    return "+".join(parts) if parts else "call"


def match():
    actions, commands = load_catalogs()
    by_action = {row["code"]: row for row in actions}
    by_command = {row["id"]: row for row in commands}
    akeys = action_keys()
    ckeys = command_keys(set(by_command))
    by_ckey = defaultdict(list)
    for command_id, key in ckeys.items():
        by_ckey[key].append(command_id)

    chosen = {}
    how = {}

    def take(code, command_id, used_call):
        if code in chosen or command_id not in by_command:
            return
        chosen[code] = command_id
        how[code] = (used_call, akeys.get(code, ""))

    # 1. Call agreement. A shared call is kept only when title or description
    # distinguishes the command.
    for action in actions:
        key = akeys.get(action["code"])
        if not key:
            continue
        candidates = [command_id for command_id in by_ckey.get(key, []) if command_id not in chosen.values() or True]
        candidates = [command_id for command_id in by_ckey.get(key, [])]
        if not candidates:
            continue
        if len(candidates) == 1:
            take(action["code"], candidates[0], True)
            continue
        ranked = sorted(candidates, key=lambda command_id: text_score(action, by_command[command_id]), reverse=True)
        best, second = ranked[0], ranked[1]
        best_score = text_score(action, by_command[best])
        second_score = text_score(action, by_command[second])
        command = by_command[best]
        if best_score >= second_score + 10 and (title_agrees(action, command) or desc_ok(action, command)):
            take(action["code"], best, True)

    # 2. Exact title, description must agree. Call keys must not contradict.
    by_title = defaultdict(list)
    for command in commands:
        by_title[norm(command["title"])].append(command)
    for action in actions:
        if action["code"] in chosen:
            continue
        title = norm(action["title"])
        if not title:
            continue
        pool = by_title.get(title, [])
        ranked = []
        for command in pool:
            exact = norm(action["description"]) and norm(action["description"]) == norm(command["description"])
            if not exact and not keys_compatible(akeys.get(action["code"]), ckeys.get(command["id"])):
                continue
            if desc_ok(action, command) or set(tokens(action["description"])) <= set(tokens(command["description"])):
                ranked.append(command)
        if not ranked:
            continue
        ranked.sort(key=lambda command: desc_score(action, command), reverse=True)
        if len(ranked) == 1 or desc_score(action, ranked[0]) >= desc_score(action, ranked[1]) + 20:
            take(action["code"], ranked[0]["id"], bool(akeys.get(action["code"])) and akeys.get(action["code"]) == ckeys.get(ranked[0]["id"]))

    # 3. Description equality when the title still shares a word.
    by_desc = defaultdict(list)
    for command in commands:
        description = norm(command["description"])
        if len(tokens(command["description"])) >= 3:
            by_desc[description].append(command)
    for action in actions:
        if action["code"] in chosen:
            continue
        description = norm(action["description"])
        if len(tokens(action["description"])) < 3:
            continue
        pool = [command for command in by_desc.get(description, []) if keys_compatible(akeys.get(action["code"]), ckeys.get(command["id"]))]
        pool = [command for command in pool if title_agrees(action, command) or shared(tokens(action["title"]), tokens(command["title"] + " " + command["description"]))]
        if len(pool) == 1:
            take(action["code"], pool[0]["id"], akeys.get(action["code"]) == ckeys.get(pool[0]["id"]) and bool(akeys.get(action["code"])))

    # 4. The action title contains the command title (wording grew on one side).
    for action in actions:
        if action["code"] in chosen:
            continue
        action_title = tokens(action["title"])
        if len(action_title) < 3:
            continue
        hits = []
        for command in commands:
            command_title = tokens(command["title"])
            if len(command_title) < 3:
                continue
            if not set(command_title) <= set(action_title):
                continue
            if not keys_compatible(akeys.get(action["code"]), ckeys.get(command["id"])):
                continue
            hits.append(command)
        if not hits:
            continue
        hits.sort(key=lambda command: len(tokens(command["title"])), reverse=True)
        if len(hits) == 1 or len(tokens(hits[0]["title"])) > len(tokens(hits[1]["title"])):
            take(action["code"], hits[0]["id"], akeys.get(action["code"]) == ckeys.get(hits[0]["id"]) and bool(akeys.get(action["code"])))

    # Tablature duration actions are removed. The staff pad-note-* actions keep the duration commands.
    for code in (
        "pad-note-1-TAB", "pad-note-2-TAB", "pad-note-4-TAB", "pad-note-8-TAB",
        "pad-note-16-TAB", "pad-note-32-TAB", "pad-note-64-TAB", "pad-note-128-TAB",
        "pad-note-256-TAB", "pad-note-512-TAB", "pad-note-1024-TAB",
    ):
        chosen.pop(code, None)

    rows = []
    for action in actions:
        command_id = chosen.get(action["code"])
        if not command_id:
            continue
        command = by_command[command_id]
        used_call, call = how[action["code"]]
        rows.append({
            "action_code": action["code"],
            "command_id": command_id,
            "basis": basis_label(action, command, used_call and call == ckeys.get(command_id, call)),
            "call": call if used_call else "",
            "action_title": action["title"],
            "command_title": command["title"],
            "action_description": action["description"],
            "command_description": command["description"],
        })
    return rows, actions, commands, akeys, ckeys, chosen


def keys_compatible(action_key, command_key):
    if not action_key or not command_key:
        return True
    return action_key == command_key


def main():
    rows, actions, commands, akeys, ckeys, chosen = match()
    published = [{key: row[key] for key in ("action_code", "command_id", "basis", "call")} for row in rows]
    out = ROOT / "refs/mss-4.7-actions-to-main-commands.csv"
    with out.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_code", "command_id", "basis", "call"])
        writer.writeheader()
        writer.writerows(published)
    review = ROOT / "tmp/mapping-review.csv"
    with review.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "action_code", "command_id", "basis", "call",
            "action_title", "command_title", "action_description", "command_description",
        ])
        writer.writeheader()
        writer.writerows(rows)
    matched_commands = {row["command_id"] for row in rows}
    print(f"matched {len(rows)} of {len(actions)} actions; commands used {len(matched_commands)} of {len(commands)}")
    print("--- weak (no title and no description) ---")
    for row in rows:
        if "title" not in row["basis"] and "description" not in row["basis"]:
            print(f"{row['action_code']} -> {row['command_id']} [{row['call']}] {row['action_title']!r} / {row['command_title']!r}")
    print("--- call missing, titles differ ---")
    for row in rows:
        if "call" not in row["basis"] and "title" not in row["basis"]:
            print(f"{row['action_code']} -> {row['command_id']} {row['action_title']!r} -> {row['command_title']!r}")
    expect = {
        "note-c": "command://notation/add-note/next-chord/c",
        "pitch-up": "command://notation/change-pitch/up",
        "string-above": "command://notation/change-pitch/string-above",
        "rest": "command://notation/enter-rest",
        "pad-rest": "command://notation/toggle-rest",
        "rest-TAB": "command://notation/enter-rest-tab",
        "file-open": "command://project/open",
        "action://copy": "command://notation/copy",
        "note-breve": "command://notation/set-duration/breve",
        "pad-note-1": "command://notation/set-duration/whole",
        "nav-up": "command://navigation/up",
        "select-similar": "command://notation/select/similar",
        "notation-swap": "command://notation/copy-paste-swap",
        "sharp": "command://notation/toggle-sharp",
    }
    print("--- expectations ---")
    for code, command_id in expect.items():
        got = chosen.get(code)
        if got != command_id:
            print(f"FAIL {code}: {got} != {command_id}")
    print("--- module clashes ---")
    action_module = {row["code"]: row["module"] for row in actions}
    command_module = {row["id"]: row["module"] for row in commands}
    for row in rows:
        am = action_module[row["action_code"]]
        cm = command_module[row["command_id"]]
        if am != cm and not (am == "appshell" and row["action_code"].startswith("action://")):
            print(f"{row['action_code']} ({am}) -> {row['command_id']} ({cm})")
    print("--- unmatched actions ---")
    for action in actions:
        if action["code"] not in chosen:
            print(f"{action['code']}|{action['title']}|{action['description']}|key={akeys.get(action['code'], '')}")
    print("--- commands with no action ---")
    for command in commands:
        if command["id"] not in matched_commands:
            print(f"{command['id']}|{command['title']}")


if __name__ == "__main__":
    main()
