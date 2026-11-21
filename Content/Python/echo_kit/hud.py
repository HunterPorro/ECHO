"""Original HUD — the paper-and-time HUD (design doc ch. 10.3), pure data.

Hunter's own mockups have AI-baked GTA / Red Dead-style HUDs in them
(a minimap, health and armor bars, an "Objective prompt", the words
"Red Dead Redemption"). NONE of that ships. This module is the HUD
that does ship, as data the directors (and, on the laptop, a UMG
widget) read:

    - Objectives appear as torn-paper notes, not a prompt bar:
      `objective_note(beat)` — "OBJECTIVE — <name>" on one torn
      edge, the objective line, and the chapter, in the Lakemont
      Ledger typeface family (open fonts only, see FONTS).
    - The headache meter reads as a subtle vignette and pulse, not a
      bar: `headache_vignette(headache)` — opacity 0..0.35, pulse
      rate, and a "rest" hint at 80+. No number, no bar.
    - The timeline-state indicator appears ONLY during Timeline
      Sight: `state_indicator(state, sight_on)` — the state name and
      era, hidden otherwise.
    - The map is a sparse, hand-drawn-style map that redraws per
      state (`map_redraw(from_state, to_state)`): old labels burn
      away like torn paper, new ones form. No minimap, no icon
      clutter, no GTA-style radar.
    - Brands are fictional only (FICTIONAL_BRANDS). Real brands from
      the mockups (Budweiser, the Chicago Tribune masthead, the
      Dolphins-style jacket) are listed in BANNED_BRANDS and the
      validator rejects any HUD string that contains one.
    - The Erased page (`erased_page(gs)`) is the Journal's record of
      expired quests — the only place the player can see what a
      ripple took.

Fonts: open fonts only (the repo has no licensed font). The widget
spec in Docs/game-systems.md names the UMG text blocks that read
these strings; the directors print them on screen with
unreal.SystemLibrary.print_string today.
"""
from . import timeline as TL

# Open fonts only — no licensed / Rockstar fonts, no GTA / RDR type.
FONTS = {
    "headline": "Playfair Display (open, SIL OFL)",
    "body": "Libre Franklin (open, SIL OFL)",
    "ledger": "Special Elite (open, SIL OFL) — the Lakemont Ledger masthead",
}

# Fictional brands only. Everything in-world — the paper, the beer,
# the teams, the stores — is invented (design doc ch. 4.0).
FICTIONAL_BRANDS = ["Lakemont Ledger", "Lucky Star Deli", "Echo", "Rivers Industries",
                    "Joshua Industries", "Lakemont Lager", "Delancey Deli", "The Lakemont Post"]

# Real marks that appear in Hunter's mockups as reference only. They
# must never appear in a HUD string, a note, or a prop label.
BANNED_BRANDS = ["Budweiser", "Chicago Tribune", "Red Dead Redemption",
                 "Grand Theft Auto", "GTA", "Dolphins", "Miami Dolphins"]

VIGNETTE_MAX_OPACITY = 0.35


def objective_note(beat):
    """A torn-paper objective note for a beat dict. Returns one string."""
    return "OBJECTIVE — %s\n%s\n— ch. %s, %s" % (
        beat["name"], beat["objective"], beat["chapter"], beat["map"])


def headache_vignette(headache):
    """Headache (0..100) -> vignette spec. No bar, no number on screen."""
    h = max(0.0, min(100.0, float(headache)))
    return {"opacity": round(VIGNETTE_MAX_OPACITY * h / 100.0, 3),
            "pulse_hz": 0.0 if h < 30 else (0.5 if h < 70 else 1.5),
            "rest_hint": h >= 80.0,
            "label": "headache" if h >= 30 else ""}


def state_indicator(state_sid, sight_on):
    """Timeline-state indicator: visible ONLY during Timeline Sight."""
    if not sight_on:
        return {"visible": False, "text": ""}
    st = TL.STATES.get(state_sid)
    if st is None:
        return {"visible": False, "text": ""}
    return {"visible": True, "text": "%s — %s (%s)" % (st["name"], state_sid, st["era"])}


def map_redraw(from_sid, to_sid):
    """What the sparse map does on a ripple: old labels burn away
    like torn paper, new ones form. No minimap, no icons."""
    if from_sid not in TL.STATES or to_sid not in TL.STATES:
        raise ValueError("unknown timeline state %s -> %s" % (from_sid, to_sid))
    frm, to = TL.STATES[from_sid], TL.STATES[to_sid]
    removed = [d for d in frm["districts"] if d not in to["districts"]]
    added = [d for d in to["districts"] if d not in frm["districts"]]
    return {"burn_away": removed, "form": added,
            "note": "The map redraws: %s burns away, %s forms." % (
                ", ".join(removed) if removed else "nothing",
                ", ".join(added) if added else "nothing")}


def erased_page(gs):
    """The Journal's Erased page: expired quests, in the order they died."""
    return [{"quest": qid, "from_state": frm, "to_state": to}
            for qid, frm, to in gs.erased_log]


def validate_hud():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # No banned brand in any HUD string, font name, or brand list.
    haystack = " ".join(FICTIONAL_BRANDS + list(FONTS.values()))
    for banned in BANNED_BRANDS:
        if banned.lower() in haystack.lower():
            errors.append("HUD mentions banned brand %s" % banned)
    # Vignette: 0 headache = invisible, 100 = max opacity, never a bar.
    if headache_vignette(0)["opacity"] != 0.0:
        errors.append("headache vignette visible at 0 headache")
    if headache_vignette(100)["opacity"] != VIGNETTE_MAX_OPACITY:
        errors.append("headache vignette at 100 is not the max opacity")
    if headache_vignette(50)["pulse_hz"] == 0.0:
        errors.append("headache vignette does not pulse at 50")
    if not headache_vignette(90)["rest_hint"]:
        errors.append("headache vignette gives no rest hint at 90")
    # State indicator: hidden unless Timeline Sight is on.
    if state_indicator("S2", False)["visible"]:
        errors.append("state indicator visible without Timeline Sight")
    if not state_indicator("S2", True)["visible"]:
        errors.append("state indicator hidden during Timeline Sight")
    if state_indicator("S9", True)["visible"]:
        errors.append("state indicator visible for an unknown state")
    # Map redraw: S1 -> S2 burns the old Riverside and forms the new one.
    out = map_redraw("S1", "S2")
    if not out["burn_away"] and not out["form"]:
        errors.append("map redraw S1->S2 changed nothing")
    try:
        map_redraw("S1", "S9")
        errors.append("map redraw accepted an unknown state")
    except ValueError:
        pass
    # Objective note: torn-paper shape, no minimap / health bar language.
    note = objective_note({"name": "Arrival", "objective": "Hide the suits.",
                           "chapter": "6", "map": "L_Trial1_Riverside2008"})
    if "OBJECTIVE" not in note or "Hide the suits." not in note:
        errors.append("objective note lost the beat name / objective")
    for banned_word in ("minimap", "health bar", "armor bar", "Red Dead"):
        if banned_word.lower() in note.lower():
            errors.append("objective note uses banned HUD language: %s" % banned_word)
    return errors
