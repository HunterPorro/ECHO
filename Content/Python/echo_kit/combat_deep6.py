"""ECHO combat deepening 6 — 9 more encounters, 2 new weapons, weapon balance notes.

The systems pass (systems_deep.py) shipped 10 encounters, the
first combat-deep pass (combat_deep.py) added 8, combat-deep-2
added 9, combat-deep-3 added 9, combat-deep-4 added 9, and
combat-deep-5 added 9 — 54 encounters in total. This module adds
9 on the chapters that were still thin on combat: the five new
historic quests H26–H30 (one each, a Squad agent shadowing Josh
in the field), Trial 2 (the tenement alley, one stealth-to-
firefight — the rooftop chase and the second can already have
encounters, the clue-linking beat did not), and three Josh
chapters still thin — ch. 11 (the sewer plan), ch. 14 (the
manhole peek) and ch. 18 (the Miami outfit pick). 63 encounters
in total across the seven modules.

Same shape as combat_deep5.py (weapon, detection, checkpoint,
tuned(), validate_combat_deep6()), plus the two fields that pass
adds on top of the deep-3 shape:

  hard_ammo_floor  a firefight's Hard ammo must cover its Hard
              enemy count — at least one round per enemy on Hard.
              This is a floor, not a shooting-only win: combat.py's
              own Firefight rule still stands (with 50 dmg Rivers'
              pistol needs 2 hits to drop a 100 HP enemy, so when
              ammo runs out the director offers duck / run / hide,
              never a death). The validator enforces the floor for
              the one firefight here (CE6_t2_alley).
  never_overlay    beats whose mechanic is scripted with no player
              action — J12.2 (bagged and zip-tied, "you cannot
              fight it") and J17.2 (Rivers' suicide, a cutscene the
              player watches) — never get an encounter. The same
              FORBIDDEN_BEATS tuple carries over from deep-4 and
              deep-5, and this module extends STEALTH_BEATS with
              the H26–H30 .6 beats: the .6 beats ("Do not be seen.
              Watch where the agent goes.") are already stealth
              beats, so an encounter overlay on one would double
              the same mechanic — the .4 puzzle beats are the
              overlay targets instead.

Rules, same as combat.py / combat_deep.py / combat_deep2.py /
combat_deep3.py / combat_deep4.py / combat_deep5.py:
  - No encounter touches a fixed point. J15.4 (Ava's death) and
    J08.4 (the Khan flash) have no encounter and never will; the
    validator below asserts that, and adds J12.2 / J17.2 to the
    forbidden list for the reason above.
  - Waves are non-decreasing across Story -> Normal -> Hard, and
    a firefight's ammo comes from its weapon (weapons.py), floored
    at 1 on Hard by difficulty.py.
  - "shooter" is the player character's weapon profile, matching
    the beat's own trigger where the beat is a combat beat
    (none of these nine beats is a combat beat, so no trigger
    shooter constrains them — the check still runs).
  - Encounters here never duplicate a beat already covered by
    the systems-deep / combat-deep / combat-deep-2 /
    combat-deep-3 / combat-deep-4 / combat-deep-5 modules:
    TAKEN_BEATS is the union of all six modules' beats, and the
    validator cross-checks it against those modules, so it cannot
    drift silently.
  - Eight of these are overlays on non-combat beats, by design:
    the five H*B.4 puzzle beats, J11.1 (a place puzzle), J14.4
    (a sight hold) and J18.1a (a pick puzzle). The encounter is
    the patrol the player must not attract while the beat runs;
    being seen resets the beat, never a death. The notes say so
    explicitly. T2B.5 is the one stealth-to-firefight: the
    landlord's watcher patrols the alley while Rivers links the
    clues, and if he sees Rivers the alley is a firefight with
    Rivers' pistol.
  - Historic chapters H26–H30 are not in CHAPTER_MAP (they are
    field-rig chapters, like the anchors and the Rivers
    interludes — see audit6.NON_CHAPTER_MAP_CHAPTERS, which
    already lists H26–H30). The validator allows a chapter that
    is in CHAPTER_MAP or in the historic registry, and the beat's
    own chapter must still match.
  - Everything here is pure Python director logic. The Blueprint /
    animation gaps are named in Docs/combat-deep.md and in each
    encounter note: no weapon Blueprint, no firing animation, no
    NPC perception AI — the director's Firefight / Detection are
    the playable stand-ins until Hunter builds those on his laptop.

    python3 -m echo_kit.combat_deep6  # validate offline, print the table
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import combat as CB
from echo_kit import difficulty as DF
from echo_kit import game_state as GS
from echo_kit import historic_beats as HB
from echo_kit import intro_beats as IB
from echo_kit import josh_beats as JB
from echo_kit import trials_beats as TB
from echo_kit import weapons as WP

DIFFICULTIES = ("story", "normal", "hard")

ENCOUNTER_KINDS = ("firefight", "stealth", "spider", "elevator",
                   "stealth_to_firefight")

# Beat index across all four beat tables (intro / trials / Josh /
# historic), plus the map bounds each table owns. combat_deep6
# reaches the historic quests, like combat_deep5 before it.
BEATS = {}
for _mod in (IB, TB, JB, HB):
    for _b in _mod.BEATS:
        BEATS[_b["id"]] = _b
MAP_BOUNDS = {}
for _mod in (IB, TB, JB, HB):
    MAP_BOUNDS.update(_mod.MAP_BOUNDS)
TRIGGERS_BY_BEAT = {}
for _mod in (IB, TB, JB, HB):
    for _trig in _mod.TRIGGERS.values():
        TRIGGERS_BY_BEAT.setdefault(_trig[3], _trig)

# Historic chapters (field-rig chapters, not in CHAPTER_MAP).
HISTORIC_CHAPTERS = sorted({b["chapter"] for b in HB.BEATS})

ENCOUNTERS = {
    # H26B.4 — the axioms, H26. A link puzzle (each axiom -> what
    # it proves) with a stealth overlay: the Squad's agent crosses
    # the Alexandria library while Josh links them. Being seen
    # resets to the scroll shelf, never a death. The link is the
    # beat's own; the encounter is the pressure on top of it.
    "CE6_h26_alexandria": {
        "beat": "H26B.4", "map": "L_Historic_Alexandria300", "chapter": "H26",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_ScrollShelf", "Cover_Column"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The agent crosses the library on "
                              "Normal+; on Hard a second agent "
                              "holds the reading-room door, and the "
                              "links are made from behind the shelf "
                              "between crossings."},
        "checkpoint": "H26B.4",
        "note": "Stealth overlay on a puzzle beat: the axioms — "
                "link what each axiom proves while the Squad's "
                "agent crosses the Alexandria library. Being seen "
                "resets to the scroll shelf, never a death. A "
                "wrong link is still rejected with feedback, never "
                "a fail. The agent is after the manuscript, not "
                "Euclid — the save choice is the next beat's own. "
                "Blueprint gap: no NPC perception AI yet.",
        "barks": [("Josh", "Five postulates, one book — link them before he turns.")],
    },
    # H27B.4 — the numbers, H27. A link puzzle (each number ->
    # what it proves) with a stealth overlay: the agent walks the
    # Croton school while Josh links them. Being seen resets to
    # the sand table, never a death.
    "CE6_h27_croton": {
        "beat": "H27B.4", "map": "L_Historic_Croton530", "chapter": "H27",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_SandTable", "Cover_Colonnade"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The agent walks the school on "
                              "Normal+; on Hard he walks it twice, "
                              "and the links are made from behind "
                              "the sand table between passes."},
        "checkpoint": "H27B.4",
        "note": "Stealth overlay on a puzzle beat: the numbers — "
                "link what each number proves while the Squad's "
                "agent walks the Croton school. Being seen resets "
                "to the sand table, never a death. A wrong link is "
                "still rejected with feedback, never a fail. The "
                "agent is after the figures in the sand, not "
                "Pythagoras. Blueprint gap: no NPC perception AI "
                "yet.",
        "barks": [("Josh", "Three, four, five — link them before he reaches the figures.")],
    },
    # H28B.4 — the plate, H28. A pick puzzle (which plate is the
    # discovery) with a stealth overlay: the agent moves through
    # the London lab while Josh picks the plate. Being seen resets
    # to the lab bench, never a death. The agent is after the
    # plate, not Fleming.
    "CE6_h28_london": {
        "beat": "H28B.4", "map": "L_Historic_London1928", "chapter": "H28",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_LabBench", "Cover_Cabinet"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The agent moves through the lab on "
                              "Normal+; on Hard a second agent "
                              "holds the door, and the plate is "
                              "picked from behind the bench."},
        "checkpoint": "H28B.4",
        "note": "Stealth overlay on a puzzle beat: the plate — "
                "pick the mouldy plate that is the discovery while "
                "the Squad's agent moves through the London lab. "
                "Being seen resets to the lab bench, never a "
                "death. A wrong pick is still rejected with "
                "feedback, never a fail. The agent is after the "
                "plate, not Fleming. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Josh", "One plate has the clear ring. Pick it quiet.")],
    },
    # H29B.4 — the order of the work, H29. An order puzzle (grow,
    # kill, test) with a stealth overlay: the agent moves through
    # the Pittsburgh trial hall while Josh works the order out.
    # Being seen resets to the trial bench, never a death. The
    # agent is after the vials, never the children — the trial
    # children are participants only, never a target, never in
    # danger on screen.
    "CE6_h29_pittsburgh": {
        "beat": "H29B.4", "map": "L_Historic_Pittsburgh1955", "chapter": "H29",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_TrialBench", "Cover_VialRack"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The agent moves through the hall on "
                              "Normal+; on Hard a second agent "
                              "holds the door, and the order is "
                              "worked out from behind the bench "
                              "between passes."},
        "checkpoint": "H29B.4",
        "note": "Stealth overlay on a puzzle beat: the order of "
                "the work — grow, kill, test, while the Squad's "
                "agent moves through the Pittsburgh trial hall. "
                "Being seen resets to the trial bench, never a "
                "death. An out-of-order step is still rejected "
                "with feedback, never a fail. The agent is after "
                "the vials, never the children — the trial "
                "children are participants only, never a target, "
                "never in danger on screen. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Josh", "Grow, kill, test — in that order, and quiet.")],
    },
    # H30B.4 — the photograph, H30. A pick puzzle (which
    # photograph is the discovery) with a stealth overlay: the
    # agent moves through the London darkroom while Josh picks
    # the photograph. Being seen resets to the darkroom tray,
    # never a death. The agent is after the photograph, not
    # Franklin.
    "CE6_h30_darkroom": {
        "beat": "H30B.4", "map": "L_Historic_London1953", "chapter": "H30",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_DarkroomTray", "Cover_Shelf"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The agent moves through the darkroom "
                              "on Normal+; on Hard a second agent "
                              "holds the door, and the photograph "
                              "is picked from behind the tray."},
        "checkpoint": "H30B.4",
        "note": "Stealth overlay on a puzzle beat: the photograph "
                "— pick the one that shows the helix while the "
                "Squad's agent moves through the London darkroom. "
                "Being seen resets to the darkroom tray, never a "
                "death. A wrong pick is still rejected with "
                "feedback, never a fail. The agent is after the "
                "photograph, not Franklin. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Josh", "One photograph has the cross. Pick it in the dark.")],
    },
    # T2B.5 — who set the fire, T2. A link puzzle (3 clues -> the
    # arsonist) with a stealth overlay that turns into a
    # firefight: while Rivers links the clues, the landlord's
    # watcher patrols the tenement alley; if he sees Rivers, the
    # alley is a firefight with Rivers' pistol (6 rounds; the
    # Hard waves total 3 enemies against 4 Hard rounds). The
    # arsonist himself slips into the tenement and is never the
    # firefight's target — the T2B.6 choice (the child or the
    # can) is untouched, and no child is in danger on screen.
    "CE6_t2_alley": {
        "beat": "T2B.5", "map": "L_Trial2_Riverside1978", "chapter": "6b",
        "kind": "stealth_to_firefight", "shooter": "rivers",
        "weapon": "rivers_pistol",
        "waves": {"story": [1], "normal": [1, 1], "hard": [2, 1]},
        "spider_sweep": None,
        "cover": ["Cover_Chimney", "Cover_Stairwell"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The watcher patrols the alley while "
                              "Rivers links the clues; on Hard a "
                              "second watcher holds the stairwell, "
                              "and the links are made from behind "
                              "the chimney."},
        "checkpoint": "T2B.5",
        "note": "Stealth-to-firefight: the fire — link the clues "
                "to the arsonist while the landlord's watcher "
                "patrols the tenement alley; if he sees you, the "
                "alley is a firefight (Rivers' pistol, 6 rounds; "
                "Hard waves total 3 enemies against 4 Hard "
                "rounds). Being seen early resets to the chimney, "
                "never a death. The arsonist himself slips into "
                "the tenement and is never the firefight's target "
                "— the T2B.6 choice is untouched, and no child is "
                "in danger on screen. Blueprint gap: no weapon "
                "Blueprint or firing animation yet.",
        "barks": [("Rivers", "Link the clues. If he sees you, break contact — do not chase him.")],
    },
    # J11.1 — plan the heist, ch. 11. A place puzzle (order the 3
    # sewer steps) with a stealth overlay: a Squad patrol sweeps
    # the sewer junction while Josh orders the steps. Being seen
    # resets to the junction, never a death. The plan is the
    # beat's own; the encounter is the pressure on top of it.
    "CE6_ch11_plan": {
        "beat": "J11.1", "map": "L_Josh_Sewers", "chapter": "11",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Pipe", "Cover_Junction"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A Squad patrol sweeps the junction "
                              "on Normal+; on Story the junction is "
                              "empty and the plan is free. On Hard "
                              "a second operative holds the far "
                              "pipe."},
        "checkpoint": "J11.1",
        "note": "Stealth overlay on a puzzle beat: the plan — "
                "order the three sewer steps while a Squad patrol "
                "sweeps the junction. Being seen resets to the "
                "junction, never a death. An out-of-order step is "
                "still rejected with feedback, never a fail. The "
                "plan is the beat's own; the encounter is the "
                "pressure on top of it. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Josh", "Three steps, in order — and quiet, or the patrol hears us.")],
    },
    # J14.4 — the manhole peek, ch. 14. A sight hold (3 s, first
    # person, the campus through the manhole) with a stealth
    # overlay: a campus patrol passes above while Josh holds the
    # peek. Being seen resets to the grate, never a death. The
    # peek is the beat's own; the encounter is the pressure on
    # top of it.
    "CE6_ch14_manhole": {
        "beat": "J14.4", "map": "L_Josh_Sewers", "chapter": "14",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Grate", "Cover_Pipe"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A campus patrol passes above the "
                              "manhole on Normal+; on Story the "
                              "street is empty and the peek is "
                              "free. On Hard the patrol passes "
                              "twice, and the peek is held from "
                              "behind the grate between passes."},
        "checkpoint": "J14.4",
        "note": "Stealth overlay on a hold beat: the peek — hold "
                "the 3 s manhole peek while a campus patrol passes "
                "above. Being seen resets to the grate, never a "
                "death. The peek is the beat's own; the encounter "
                "is the pressure on top of it. The squad pistol "
                "unlocks on this beat, but the encounter never "
                "fires it. Blueprint gap: no NPC perception AI "
                "yet.",
        "barks": [("Josh", "Three seconds. Look, then drop — do not let the patrol see the grate move.")],
    },
    # J18.1a — the outfits, ch. 18. A pick puzzle (the outfit that
    # does not stand out) with a stealth overlay: the cashier
    # watches the rack while Josh picks. Being seen by her resets
    # to the lockers, never a death. Miami 1989 has no war and no
    # patrols — the "guard" here is one shopkeeper's attention,
    # and the encounter says so.
    "CE6_ch18_outfit": {
        "beat": "J18.1a", "map": "L_Miami1989", "chapter": "18",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Locker", "Cover_Column"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The cashier watches the rack on "
                              "Normal+; on Story she is fully on "
                              "the window display and the rack is "
                              "free. On Hard she glances over "
                              "twice, and the outfit is picked from "
                              "behind the lockers between glances."},
        "checkpoint": "J18.1a",
        "note": "Stealth overlay on a puzzle beat: the outfits — "
                "pick the one that does not stand out while the "
                "cashier watches the rack. Being seen resets to "
                "the lockers, never a death. A wrong pick is still "
                "rejected with feedback, never a fail. Miami 1989 "
                "has no war and no patrols; the patrol here is one "
                "shopkeeper's attention, and the encounter is "
                "played that way. Blueprint gap: no NPC perception "
                "AI yet.",
        "barks": [("Charlie", "Pastel, not leather. Pick it while she looks at the window.")],
    },
}

# Beats an encounter must never touch: fixed points, not fights —
# plus beats whose mechanic is scripted with no player action
# (J12.2 bagged, "you cannot fight it"; J17.2 the suicide cutscene).
FORBIDDEN_BEATS = ("J15.4", "J08.4", "J12.2", "J17.2")

# Beats that already ARE stealth, so an encounter overlay would
# double the same mechanic: the H21–H30 .6 beats ("Do not be seen.
# Watch where the agent goes."). The .4 puzzle beats are the
# overlay targets instead — the puzzle is the beat's own, the
# patrol is the pressure on top of it.
STEALTH_BEATS = ("H21B.6", "H22B.6", "H23B.6", "H24B.6", "H25B.6",
                 "H26B.6", "H27B.6", "H28B.6", "H29B.6", "H30B.6")

# Beats already covered by the systems-deep / combat-deep /
# combat-deep-2 / combat-deep-3 / combat-deep-4 / combat-deep-5
# modules — this module must not duplicate them (one encounter per
# beat per module is enforced below; cross-module duplicates would
# double the same fight in chapter select). The validator
# cross-checks this tuple against those six modules, so it cannot
# drift silently.
TAKEN_BEATS = (
    # systems-deep (10)
    "A4B.2", "H3B.6", "J13.1", "J15.3", "J16.1a", "J16.2", "J18.3",
    "J9B.1a", "T2B.10", "T3B.9",
    # combat-deep (8, one already in systems-deep: J15.3)
    "J08.1", "J08.7", "J11.2", "J11B.6", "J15.1", "J16.1", "J16.3",
    # combat-deep-2 (9)
    "J09.4", "J12.1", "J13.1a", "J13.2", "J14.2", "J14.3", "J17.1",
    "J19.1", "J19.3",
    # combat-deep-3 (9)
    "J10.4", "J10.7", "J13.3", "J15.2", "J15.3a", "R01", "R01a",
    "T2B.3", "T2B.6b",
    # combat-deep-4 (9)
    "J07.2", "J09.2", "J11.3", "J11B.3", "J12.1a", "T3B.4", "T4B.3",
    "T7B.3", "J17.2a",
    # combat-deep-5 (9)
    "H21B.4", "H22B.4", "H23B.4", "H24B.4", "H25B.4", "T5B.3",
    "T6B.3", "J13B.1", "J18.2",
)


def tuned(encounter_id, difficulty):
    """Difficulty-tuned values for one encounter, computed from
    difficulty.DIFFICULTY_MODES — the single home for difficulty,
    so the base tunables in combat.py never move.

    suspicion_rate  45 %/s * mult  -> 27 / 45 / 63
    ammo            weapon ammo * mult, floored at 1
    spider_sweep    8 s * mult     -> 12 / 8 / 6
    detection_range 2000 cm * mult -> 1600 / 2000 / 2200
    enemy_health    100 * mult     -> 75 / 100 / 125
    enemy_damage    50 * mult      -> 30 / 50 / 70
    """
    if encounter_id not in ENCOUNTERS:
        raise ValueError("unknown encounter %s" % encounter_id)
    mode = DF.mode_for(difficulty)
    enc = ENCOUNTERS[encounter_id]
    mult = DF.DIFFICULTY_MODES[mode]
    out = {
        "suspicion_rate": round(CB.SUSPICION_RATE * mult["detection_rate_mult"], 1),
        "detection_range_cm": round(CB.DETECTION_RANGE * mult["detection_range_mult"]),
        "waves": list(enc["waves"][mode]),
        "enemies": sum(enc["waves"][mode]),
        "enemy_health": DF.effective_enemy_health(mode),
        "enemy_damage": DF.effective_enemy_damage(mode),
    }
    if enc["weapon"] is not None:
        out["ammo"] = WP.effective_ammo(enc["weapon"], mode)
    elif enc["shooter"] is not None:
        base_ammo = CB.SHOOTERS[enc["shooter"]]["ammo"]
        out["ammo"] = DF.effective_ammo(mode, base_ammo)
    else:
        out["ammo"] = None
    if enc["spider_sweep"] is not None:
        out["spider_sweep_seconds"] = round(
            enc["spider_sweep"] * mult["spider_sweep_mult"], 1)
    else:
        out["spider_sweep_seconds"] = None
    return out


def encounter_for_beat(beat_id):
    """Encounter ids tied to one beat (usually one, never more than two)."""
    return [eid for eid, enc in ENCOUNTERS.items() if enc["beat"] == beat_id]


def validate_combat_deep6():
    """Offline checks for the 9 encounters. Returns a list of errors."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    check(len(ENCOUNTERS) == 9,
          "combat deep 6 has %d encounters, expected 9" % len(ENCOUNTERS))
    chapters = sorted(set(e["chapter"] for e in ENCOUNTERS.values()))
    check(chapters == ["11", "14", "18", "6b", "H26", "H27", "H28",
                       "H29", "H30"],
          "encounters cover chapters %s, expected 11 / 14 / 18 / "
          "6b / H26-H30" % chapters)
    # TAKEN_BEATS is the union of the six earlier modules' beats —
    # cross-checked here so the tuple cannot drift silently.
    from echo_kit import combat_deep as CD1
    from echo_kit import combat_deep2 as CD2
    from echo_kit import combat_deep3 as CD3
    from echo_kit import combat_deep4 as CD4
    from echo_kit import combat_deep5 as CD5
    from echo_kit import systems_deep as SD5
    taken_union = set()
    for _mod in (SD5, CD1, CD2, CD3, CD4, CD5):
        taken_union.update(e["beat"] for e in _mod.ENCOUNTERS.values())
    check(set(TAKEN_BEATS) == taken_union,
          "TAKEN_BEATS %s does not match the six earlier modules' "
          "beats %s" % (sorted(TAKEN_BEATS), sorted(taken_union)))
    check(len(TAKEN_BEATS) == 53,
          "TAKEN_BEATS has %d entries, expected 53 (10 + 7 + 9 + 9 + 9 + 9)"
          % len(TAKEN_BEATS))
    for eid, enc in ENCOUNTERS.items():
        beat = BEATS.get(enc["beat"])
        check(beat is not None,
              "encounter %s names beat %s, which does not exist"
              % (eid, enc["beat"]))
        if beat is None:
            continue
        check(enc["beat"] not in FORBIDDEN_BEATS,
              "encounter %s touches forbidden beat %s"
              % (eid, enc["beat"]))
        check(enc["beat"] not in STEALTH_BEATS,
              "encounter %s overlays %s, which is already a stealth "
              "beat — the overlay would double the mechanic"
              % (eid, enc["beat"]))
        check(enc["beat"] not in TAKEN_BEATS,
              "encounter %s duplicates beat %s, already covered by "
              "systems-deep / combat-deep / combat-deep-2 / "
              "combat-deep-3 / combat-deep-4 / combat-deep-5"
              % (eid, enc["beat"]))
        check(beat["chapter"] == enc["chapter"],
              "encounter %s says chapter %s, beat %s is chapter %s"
              % (eid, enc["chapter"], enc["beat"], beat["chapter"]))
        check(beat["map"] == enc["map"],
              "encounter %s says map %s, beat %s is on %s"
              % (eid, enc["map"], enc["beat"], beat["map"]))
        check(enc["map"] in MAP_BOUNDS,
              "encounter %s names unknown map %s" % (eid, enc["map"]))
        # Historic chapters live outside CHAPTER_MAP (field-rig
        # chapters, like the anchors — audit6.NON_CHAPTER_MAP_CHAPTERS
        # already lists H26–H30); every other chapter must be in it.
        check(enc["chapter"] in GS.CHAPTER_MAP
              or enc["chapter"] in HISTORIC_CHAPTERS,
              "encounter %s names chapter %s, not in CHAPTER_MAP and "
              "not a historic chapter" % (eid, enc["chapter"]))
        check(enc["kind"] in ENCOUNTER_KINDS,
              "encounter %s has kind %r, not in ENCOUNTER_KINDS"
              % (eid, enc["kind"]))
        check(enc["shooter"] is None or enc["shooter"] in CB.SHOOTERS,
              "encounter %s has shooter %r, not in combat.SHOOTERS"
              % (eid, enc["shooter"]))
        check(enc["weapon"] is None or enc["weapon"] in WP.WEAPONS,
              "encounter %s has weapon %r, not in weapons.WEAPONS"
              % (eid, enc["weapon"]))
        if enc["weapon"] is not None and enc["shooter"] is not None:
            check(WP.WEAPONS[enc["weapon"]]["shooter"] == enc["shooter"],
                  "encounter %s weapon %s is wielded by %s, encounter "
                  "shooter is %s"
                  % (eid, enc["weapon"],
                     WP.WEAPONS[enc["weapon"]]["shooter"], enc["shooter"]))
        if enc["kind"] in ("firefight", "stealth_to_firefight"):
            check(enc["weapon"] is not None,
                  "encounter %s (%s) has no weapon"
                  % (eid, enc["kind"]))
        else:
            check(enc["weapon"] is None,
                  "encounter %s (%s) carries a weapon it never fires"
                  % (eid, enc["kind"]))
        # A combat beat's encounter must use the beat's own shooter:
        # the weapon profile is the player character's, not a free pick.
        trig = TRIGGERS_BY_BEAT.get(enc["beat"])
        if trig is not None and trig[0] == "combat":
            check(enc["shooter"] == trig[5].get("shooter"),
                  "encounter %s shooter is %s, beat %s fires as %s"
                  % (eid, enc["shooter"], enc["beat"],
                     trig[5].get("shooter")))
        check(set(enc["waves"].keys()) == set(DIFFICULTIES),
              "encounter %s waves cover %s, expected story/normal/hard"
              % (eid, sorted(enc["waves"].keys())))
        sums = [sum(enc["waves"][d]) for d in DIFFICULTIES]
        if enc["kind"] in ("firefight", "stealth_to_firefight"):
            check(all(s > 0 for s in sums),
                  "encounter %s (%s) has an empty wave list: %s"
                  % (eid, enc["kind"], sums))
        else:
            check(all(s == 0 for s in sums),
                  "encounter %s (%s) has waves, expected none: %s"
                  % (eid, enc["kind"], sums))
        check(sums == sorted(sums),
              "encounter %s waves decrease across difficulties: %s"
              % (eid, sums))
        if enc["kind"] == "spider":
            check(enc["spider_sweep"] is not None,
                  "encounter %s is a spider with no sweep time" % eid)
        else:
            check(enc["spider_sweep"] is None,
                  "encounter %s is not a spider but has a sweep time" % eid)
        # Cover points must be real points on the encounter's map.
        known = [label for label, _c, _k in
                 CB.COVER_POINTS.get(enc["map"], [])]
        for label in enc["cover"]:
            check(label in known,
                  "encounter %s cover %r is not a cover point on %s"
                  % (eid, label, enc["map"]))
        # Detection zones: stealth kinds need one; staged firefights
        # must not carry one (there is nothing to detect).
        if enc["kind"] in ("stealth", "stealth_to_firefight", "spider"):
            det = enc["detection"]
            check(det is not None,
                  "encounter %s (%s) has no detection zone"
                  % (eid, enc["kind"]))
            if det is not None:
                check(1200 <= det["range_cm"] <= 2600,
                      "encounter %s detection range %s is outside 1200-2600"
                      % (eid, det["range_cm"]))
                check(30 <= det["cone_deg"] <= 180,
                      "encounter %s detection cone %s is outside 30-180"
                      % (eid, det["cone_deg"]))
                check(det.get("note"),
                      "encounter %s detection zone has no note" % eid)
        else:
            check(enc["detection"] is None,
                  "encounter %s (%s) carries a detection zone it never uses"
                  % (eid, enc["kind"]))
        # The checkpoint is the encounter's own beat: a fail replays
        # the beat, never an earlier chapter.
        check(enc["checkpoint"] == enc["beat"],
              "encounter %s checkpoints to %s, expected its own beat %s"
              % (eid, enc["checkpoint"], enc["beat"]))
        check(enc["note"] and len(enc["note"]) > 40,
              "encounter %s has no usable note" % eid)
        for speaker, line in enc["barks"]:
            check(speaker and line,
                  "encounter %s has an empty bark" % eid)
        # Hard ammo floor (this pass): a firefight's Hard ammo must
        # cover its Hard enemy count — at least one round per enemy.
        # This is a floor, not a shooting-only win: with 50 dmg
        # Rivers' pistol needs 2 hits to drop a 100 HP enemy, so
        # when ammo runs out the director offers duck / run / hide.
        if enc["kind"] in ("firefight", "stealth_to_firefight"):
            hard_ammo = WP.effective_ammo(enc["weapon"], "hard")
            hard_enemies = sum(enc["waves"]["hard"])
            check(hard_ammo >= hard_enemies,
                  "encounter %s Hard ammo %s does not cover %s Hard "
                  "enemies" % (eid, hard_ammo, hard_enemies))
    # Tuning runs for every encounter on every difficulty, under
    # both spellings of Normal ("normal" and legacy "standard").
    for eid in ENCOUNTERS:
        for diff in list(DIFFICULTIES) + ["standard"]:
            try:
                tuned(eid, diff)
            except Exception as exc:
                errors.append("tuned(%s, %s) failed: %s" % (eid, diff, exc))
    # No beat carries two encounters from this module.
    for bid in set(e["beat"] for e in ENCOUNTERS.values()):
        check(len(encounter_for_beat(bid)) == 1,
              "beat %s has %d combat-deep-6 encounters, expected 1"
              % (bid, len(encounter_for_beat(bid))))
    # No new beat duplicates any earlier module's encounter.
    for eid, enc in ENCOUNTERS.items():
        check(enc["beat"] not in TAKEN_BEATS,
              "encounter %s duplicates taken beat %s" % (eid, enc["beat"]))
    return errors


def main():
    print("== combat deepening 6: 9 encounters, H26-H30 / T2 / 11 / 14 / 18 ==")
    errors = validate_combat_deep6()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    for eid, enc in ENCOUNTERS.items():
        t = tuned(eid, "normal")
        print("  %-28s %s ch. %-3s %-20s waves %s ammo %s enemy HP %s"
              % (eid, enc["beat"], enc["chapter"], enc["kind"],
                 t["waves"], t["ammo"], t["enemy_health"]))
    print("PASSED: 9 encounters, waves non-decreasing, checkpoints own-beat, "
          "no forbidden beats, no stealth-beat overlays, no duplicates with "
          "systems-deep / combat-deep / combat-deep-2 / combat-deep-3 / "
          "combat-deep-4 / combat-deep-5, weapons wired, difficulty tuned, Hard ammo floor holds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
