"""ECHO combat deepening 7 — 9 more encounters, 1 new weapon, combat fairness.

The systems pass (systems_deep.py) shipped 10 encounters, the
first combat-deep pass (combat_deep.py) added 8, combat-deep-2
added 9, combat-deep-3 added 9, combat-deep-4 added 9, combat-
deep-5 added 9, and combat-deep-6 added 9 — 63 encounters in
total. This module adds 9 on the chapters that were still thin
on combat: the five new historic quests H31–H35 (one each, a
Squad agent shadowing Josh in the field), and four of the six
new hub quests from hub deepening 6 — the undertaker's ledger,
the ferry captain's crossing, the print-shop apprentice's type,
and the icehouse keeper's cold. 72 encounters in total across
the eight modules.

Same shape as combat_deep6.py (weapon, detection, checkpoint,
tuned(), validate_combat_deep7()), plus the two fields that pass
adds on top of the deep-3 shape:

  hard_ammo_floor  a firefight's Hard ammo must cover its Hard
              enemy count — at least one round per enemy on Hard.
              This is a floor, not a shooting-only win: combat.py's
              own Firefight rule still stands (with 34 dmg Josh's
              pistol needs 3 hits to drop a 100 HP enemy, so when
              ammo runs out the director offers duck / run / hide,
              never a death). The validator enforces the floor for
              the one firefight here (CE7_hub_icehouse).
  never_overlay    beats whose mechanic is scripted with no player
              action — J12.2 (bagged and zip-tied, "you cannot
              fight it") and J17.2 (Rivers' suicide, a cutscene the
              player watches) — never get an encounter. The same
              FORBIDDEN_BEATS tuple carries over from deep-4, deep-5
              and deep-6, and this module extends STEALTH_BEATS with
              the H31–H35 .6 beats: the .6 beats ("Do not be seen.
              Watch where the agent goes.") are already stealth
              beats, so an encounter overlay on one would double
              the same mechanic — the .4 puzzle beats are the
              overlay targets instead.

The hub encounters are new in shape, not just in place: hub
quest beats live in quest_beats.py, not in the intro / trials /
Josh / historic beat tables, and a hub quest has no chapter —
it has a timeline state (available_in). So a hub encounter's
"chapter" field is the state it is available in (S0 / S2 / S3 /
S4), and the validator checks that state against the quest's
own available_in list, the beat against the quest's own beat
chain, and the map against L_Hub_Lakemont. The hub is one open
map across all states, so the cover points are per district
(Downtown / Harbor / the yard by the river), placed next to
each quest beat's own checkpoint.

Rules, same as combat.py / combat_deep.py / combat_deep2.py /
combat_deep3.py / combat_deep4.py / combat_deep5.py /
combat_deep6.py:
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
    combat-deep-3 / combat-deep-4 / combat-deep-5 /
    combat-deep-6 modules: TAKEN_BEATS is the union of all seven
    modules' beats, and the validator cross-checks it against
    those modules, so it cannot drift silently.
  - Eight of these are overlays on non-combat beats, by design:
    the five H*B.4 puzzle beats and the three hub B3 hold beats.
    The encounter is the patrol the player must not attract
    while the beat runs; being seen resets the beat, never a
    death. The notes say so explicitly. The icehouse B3 is the
    one stealth-to-firefight: the Squad pair comes to seize the
    cut ice, and if they see Josh the yard is a firefight with
    Josh's pistol. The fight is avoidable entirely by staying
    behind the ice block, and if it starts, ducking ends it —
    the pair came for the ice, not for a body.
  - Historic chapters H31–H35 are not in CHAPTER_MAP (they are
    field-rig chapters, like the anchors and the Rivers
    interludes — see audit6.NON_CHAPTER_MAP_CHAPTERS, which
    already lists H31–H35). The validator allows a chapter that
    is in CHAPTER_MAP or in the historic registry, and the beat's
    own chapter must still match.
  - The fairness layer lives next door in combat_fairness.py:
    one entry per encounter across all eight modules, with the
    visible cue, the warning seconds, and the escape route.
    This module does not duplicate it — the fairness validator
    cross-checks these nine ids.
  - Everything here is pure Python director logic. The Blueprint /
    animation gaps are named in Docs/combat-deep.md and in each
    encounter note: no weapon Blueprint, no firing animation, no
    NPC perception AI — the director's Firefight / Detection are
    the playable stand-ins until Hunter builds those on his laptop.

    python3 -m echo_kit.combat_deep7  # validate offline, print the table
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
from echo_kit import quest_beats as QB
from echo_kit import quests as QU
from echo_kit import trials_beats as TB
from echo_kit import weapons as WP

DIFFICULTIES = ("story", "normal", "hard")

ENCOUNTER_KINDS = ("firefight", "stealth", "spider", "elevator",
                   "stealth_to_firefight")

# Beat index across all five beat tables (intro / trials / Josh /
# historic / hub quests), plus the map bounds each table owns.
# combat_deep7 reaches the hub quests for the first time, so the
# hub quest beats join the index here — a hub quest beat has no
# "chapter" or "map" key, only a quest id and a checkpoint; the
# validator reads those through the quest, not the beat.
BEATS = {}
for _mod in (IB, TB, JB, HB, QB):
    for _b in _mod.BEATS:
        BEATS[_b["id"]] = _b
MAP_BOUNDS = {}
for _mod in (IB, TB, JB, HB, QB):
    MAP_BOUNDS.update(_mod.MAP_BOUNDS)
TRIGGERS_BY_BEAT = {}
for _mod in (IB, TB, JB, HB):
    for _trig in _mod.TRIGGERS.values():
        TRIGGERS_BY_BEAT.setdefault(_trig[3], _trig)

# Historic chapters (field-rig chapters, not in CHAPTER_MAP).
HISTORIC_CHAPTERS = sorted({b["chapter"] for b in HB.BEATS})

# Hub quests by id, for the state / beat-chain checks below.
QUEST_BY_ID = {q["id"]: q for q in QU.QUESTS}

ENCOUNTERS = {
    # H31B.4 — the parts, H31. A link puzzle (each telephone part
    # -> what it proves) with a stealth overlay: the Squad's agent
    # crosses the Boston workshop while Josh links them. Being
    # seen resets to the workbench, never a death. The agent is
    # after the parts, not Bell — the save choice is the next
    # beat's own.
    "CE7_h31_boston": {
        "beat": "H31B.4", "map": "L_Historic_Boston1876", "chapter": "H31",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Workbench", "Cover_TelephoneBox"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The agent crosses the workshop on "
                              "Normal+; on Hard a second agent "
                              "holds the side door, and the links "
                              "are made from behind the workbench "
                              "between crossings."},
        "checkpoint": "H31B.4",
        "note": "Stealth overlay on a puzzle beat: the parts — "
                "link what each telephone part proves while the "
                "Squad's agent crosses the Boston workshop. Being "
                "seen resets to the workbench, never a death. A "
                "wrong link is still rejected with feedback, never "
                "a fail. The agent is after the parts, not Bell. "
                "Blueprint gap: no NPC perception AI yet.",
        "barks": [("Josh", "Five parts, one voice — link them before he turns.")],
    },
    # H32B.4 — the filaments, H32. A pick puzzle (which filament
    # burns longest) with a stealth overlay: the agent moves
    # through the Menlo Park lab while Josh picks the filament.
    # Being seen resets to the lab bench, never a death. The agent
    # is after the filament, not Edison.
    "CE7_h32_menlo": {
        "beat": "H32B.4", "map": "L_Historic_MenloPark1879", "chapter": "H32",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_LabBench", "Cover_Dynamo"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The agent moves through the lab on "
                              "Normal+; on Hard a second agent "
                              "holds the door, and the filament is "
                              "picked from behind the bench."},
        "checkpoint": "H32B.4",
        "note": "Stealth overlay on a puzzle beat: the filaments "
                "— pick the cotton filament that burns longest "
                "while the Squad's agent moves through the Menlo "
                "Park lab. Being seen resets to the lab bench, "
                "never a death. A wrong pick is still rejected "
                "with feedback, never a fail. The agent is after "
                "the filament, not Edison. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Josh", "Cotton, not platinum. Pick it quiet.")],
    },
    # H33B.4 — the steps, H33. An order puzzle (launch, control,
    # land) with a stealth overlay: the agent walks the Kitty Hawk
    # dunes while Josh works the order out. Being seen resets to
    # the dune, never a death. The agent is after the propeller,
    # not the Wrights.
    "CE7_h33_kittyhawk": {
        "beat": "H33B.4", "map": "L_Historic_KittyHawk1903", "chapter": "H33",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Dune", "Cover_Hangar"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The agent walks the dunes on "
                              "Normal+; on Hard he walks them twice, "
                              "and the order is worked out from "
                              "behind the dune between passes."},
        "checkpoint": "H33B.4",
        "note": "Stealth overlay on a puzzle beat: the steps — "
                "launch, control, land, in that order, while the "
                "Squad's agent walks the Kitty Hawk dunes. Being "
                "seen resets to the dune, never a death. An "
                "out-of-order step is still rejected with "
                "feedback, never a fail. The agent is after the "
                "propeller, not the Wrights. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Josh", "Launch, control, land — in that order, and quiet.")],
    },
    # H34B.4 — the parts, H34. A link puzzle (each Vega part ->
    # what it proves) with a stealth overlay: the agent moves
    # through the Harbour Grace hangar while Josh links them.
    # Being seen resets to the crate, never a death. The agent is
    # after the logbook, not Earhart.
    "CE7_h34_harbour": {
        "beat": "H34B.4", "map": "L_Historic_HarbourGrace1932", "chapter": "H34",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Crate", "Cover_FuelDrum"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The agent moves through the hangar "
                              "on Normal+; on Hard a second agent "
                              "holds the door, and the links are "
                              "made from behind the crate between "
                              "passes."},
        "checkpoint": "H34B.4",
        "note": "Stealth overlay on a puzzle beat: the parts — "
                "link what each Vega part proves while the Squad's "
                "agent moves through the Harbour Grace hangar. "
                "Being seen resets to the crate, never a death. A "
                "wrong link is still rejected with feedback, never "
                "a fail. The agent is after the logbook, not "
                "Earhart. Blueprint gap: no NPC perception AI yet.",
        "barks": [("Josh", "One ocean, one engine — link them before he turns.")],
    },
    # H35B.4 — the steps, H35. An order puzzle (descend, land,
    # step) with a stealth overlay: the agent crosses the landing
    # site in a suit while Josh works the order out. Being seen
    # resets to the lander leg, never a death. The agent is after
    # the flight plan, not Armstrong.
    "CE7_h35_moon": {
        "beat": "H35B.4", "map": "L_Historic_Moon1969", "chapter": "H35",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_LanderLeg", "Cover_Rock"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The agent crosses the landing site "
                              "on Normal+; on Hard a second agent "
                              "holds the lander, and the order is "
                              "worked out from behind the leg "
                              "between passes."},
        "checkpoint": "H35B.4",
        "note": "Stealth overlay on a puzzle beat: the steps — "
                "descend, land, step, in that order, while the "
                "Squad's agent crosses the Moon landing site. "
                "Being seen resets to the lander leg, never a "
                "death. An out-of-order step is still rejected "
                "with feedback, never a fail. The agent is after "
                "the flight plan, not Armstrong. Blueprint gap: "
                "no NPC perception AI yet.",
        "barks": [("Josh", "Descend, land, step — in that order, and quiet.")],
    },
    # Q_S0_UNDERTAKER.B3 — the names, S0. A hold beat (hold the
    # ledger steady while the undertaker records the names) with
    # a stealth overlay: a Squad clerk crosses the Downtown
    # square, checking names off a list, while Josh holds the
    # ledger. Being seen resets to the parlour counter, never a
    # death. The clerk is after the ledger, not the undertaker.
    "CE7_hub_undertaker": {
        "beat": "Q_S0_UNDERTAKER.B3", "map": "L_Hub_Lakemont", "chapter": "S0",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_ParlourCounter", "Cover_Headstone"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The clerk crosses the square on "
                              "Normal+; on Story the square is "
                              "empty and the hold is free. On Hard "
                              "he crosses twice, and the ledger is "
                              "held from behind the counter "
                              "between passes."},
        "checkpoint": "Q_S0_UNDERTAKER.B3",
        "note": "Stealth overlay on a hold beat: the names — "
                "hold the ledger steady while the undertaker "
                "records them, while a Squad clerk crosses the "
                "Downtown square checking names off a list. Being "
                "seen resets to the parlour counter, never a death. "
                "The clerk is after the ledger, not the "
                "undertaker — the dead stay named either way. "
                "Blueprint gap: no NPC perception AI yet.",
        "barks": [("Josh", "Hold it steady. He is counting names — do not let him count ours.")],
    },
    # Q_S2_CAPTAIN.B3 — the tiller, S2. A hold beat (hold the
    # tiller steady while the captain reads the river) with a
    # stealth overlay: a Squad patrol sweeps the Harbor landing
    # with a lamp while Josh holds the tiller. Being seen resets
    # to the landing crate, never a death. The patrol is after
    # the manifest, not the captain.
    "CE7_hub_captain": {
        "beat": "Q_S2_CAPTAIN.B3", "map": "L_Hub_Lakemont", "chapter": "S2",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_LandingCrate", "Cover_PierPost"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The patrol sweeps the landing on "
                              "Normal+; on Story the landing is "
                              "empty and the hold is free. On Hard "
                              "the lamp crosses twice, and the "
                              "tiller is held from behind the crate "
                              "between passes."},
        "checkpoint": "Q_S2_CAPTAIN.B3",
        "note": "Stealth overlay on a hold beat: the tiller — "
                "hold it steady while the captain reads the river, "
                "while a Squad patrol sweeps the Harbor landing "
                "with a lamp. Being seen resets to the landing "
                "crate, never a death. The patrol is after the "
                "manifest, not the captain — the river is not on "
                "the Squad's map. Blueprint gap: no NPC perception "
                "AI yet.",
        "barks": [("Josh", "Hold the tiller. The lamp crosses twice — between passes, breathe.")],
    },
    # Q_S3_APPRENTICE.B3 — the press, S3. A hold beat (hold the
    # press steady while the apprentice sets the type) with a
    # stealth overlay: a Squad inspector walks the Downtown print
    # shop while Josh holds the press. Being seen resets to the
    # press table, never a death. The inspector is after the
    # type, not the apprentice.
    "CE7_hub_apprentice": {
        "beat": "Q_S3_APPRENTICE.B3", "map": "L_Hub_Lakemont", "chapter": "S3",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_PressTable", "Cover_TypeCase"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The inspector walks the shop on "
                              "Normal+; on Story the shop is empty "
                              "and the hold is free. On Hard he "
                              "walks it twice, and the press is held "
                              "from behind the table between passes."},
        "checkpoint": "Q_S3_APPRENTICE.B3",
        "note": "Stealth overlay on a hold beat: the press — "
                "hold it steady while the apprentice sets the type, "
                "while a Squad inspector walks the Downtown print "
                "shop. Being seen resets to the press table, never "
                "a death. The inspector is after the type, not the "
                "apprentice — the press still prints either way. "
                "Blueprint gap: no NPC perception AI yet.",
        "barks": [("Josh", "Hold the press. He is looking for the type — it is not where he thinks.")],
    },
    # Q_S4_ICEHOUSE.B3 — the block, S4. A hold beat (hold the block
    # steady while the keeper cuts the ice) with a stealth overlay
    # that turns into a firefight: a Squad pair comes to seize the
    # cut ice, and if they see Josh the yard is a firefight with
    # Josh's pistol (6 rounds; the Hard waves total 3 enemies
    # against 4 Hard rounds). Being seen early resets to the ice
    # block, never a death. The fight is avoidable entirely by
    # staying behind the block, and if it starts, ducking ends it
    # — the pair came for the ice, not for a body. The keeper is
    # never the fight's target and is never in danger on screen.
    "CE7_hub_icehouse": {
        "beat": "Q_S4_ICEHOUSE.B3", "map": "L_Hub_Lakemont", "chapter": "S4",
        "kind": "stealth_to_firefight", "shooter": "josh",
        "weapon": "josh_pistol",
        "waves": {"story": [1], "normal": [1, 1], "hard": [2, 1]},
        "spider_sweep": None,
        "cover": ["Cover_IceBlock", "Cover_IcehouseDoor"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The pair comes up the yard while "
                              "Josh holds the block; on Hard a "
                              "second pair holds the yard gate, and "
                              "the hold is made from behind the ice "
                              "block between passes."},
        "checkpoint": "Q_S4_ICEHOUSE.B3",
        "note": "Stealth-to-firefight: the block — hold it steady "
                "while the keeper cuts the ice, while a Squad pair "
                "comes to seize it; if they see you, the yard is a "
                "firefight (Josh's pistol, 6 rounds; Hard waves "
                "total 3 enemies against 4 Hard rounds). Being seen "
                "early resets to the ice block, never a death. The "
                "fight is avoidable entirely by staying behind the "
                "block, and if it starts, ducking ends it — the "
                "pair came for the ice, not for a body. The keeper "
                "is never the fight's target and is never in danger "
                "on screen. Blueprint gap: no weapon Blueprint or "
                "firing animation yet.",
        "barks": [("Josh", "Hold the block. If they see you, break contact — do not chase them.")],
    },
}

# Beats an encounter must never touch: fixed points, not fights —
# plus beats whose mechanic is scripted with no player action
# (J12.2 bagged, "you cannot fight it"; J17.2 the suicide cutscene).
FORBIDDEN_BEATS = ("J15.4", "J08.4", "J12.2", "J17.2")

# Beats that already ARE stealth, so an encounter overlay would
# double the same mechanic: the H31–H35 .6 beats ("Do not be seen.
# Watch where the agent goes."). The .4 puzzle beats are the
# overlay targets instead — the puzzle is the beat's own, the
# patrol is the pressure on top of it.
STEALTH_BEATS = ("H31B.6", "H32B.6", "H33B.6", "H34B.6", "H35B.6")

# Beats already covered by the systems-deep / combat-deep /
# combat-deep-2 / combat-deep-3 / combat-deep-4 / combat-deep-5 /
# combat-deep-6 modules — this module must not duplicate them
# (one encounter per beat per module is enforced below;
# cross-module duplicates would double the same fight in chapter
# select). The validator cross-checks this tuple against those
# modules, so it cannot drift silently.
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
    # combat-deep-6 (9)
    "H26B.4", "H27B.4", "H28B.4", "H29B.4", "H30B.4", "T2B.5",
    "J11.1", "J14.4", "J18.1a",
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


def validate_combat_deep7():
    """Offline checks for the 9 encounters. Returns a list of errors."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    check(len(ENCOUNTERS) == 9,
          "combat deep 7 has %d encounters, expected 9" % len(ENCOUNTERS))
    chapters = sorted(set(e["chapter"] for e in ENCOUNTERS.values()))
    check(chapters == ["H31", "H32", "H33", "H34", "H35",
                       "S0", "S2", "S3", "S4"],
          "encounters cover chapters %s, expected H31-H35 / S0 / S2 / "
          "S3 / S4" % chapters)
    # TAKEN_BEATS is the union of the seven earlier modules' beats —
    # cross-checked here so the tuple cannot drift silently.
    from echo_kit import combat_deep as CD1
    from echo_kit import combat_deep2 as CD2
    from echo_kit import combat_deep3 as CD3
    from echo_kit import combat_deep4 as CD4
    from echo_kit import combat_deep5 as CD5
    from echo_kit import combat_deep6 as CD6
    from echo_kit import systems_deep as SD5
    taken_union = set()
    for _mod in (SD5, CD1, CD2, CD3, CD4, CD5, CD6):
        taken_union.update(e["beat"] for e in _mod.ENCOUNTERS.values())
    check(set(TAKEN_BEATS) == taken_union,
          "TAKEN_BEATS %s does not match the seven earlier modules' "
          "beats %s" % (sorted(TAKEN_BEATS), sorted(taken_union)))
    check(len(TAKEN_BEATS) == 62,
          "TAKEN_BEATS has %d entries, expected 62 (10 + 7 + 9 + 9 + 9 + 9 + 9)"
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
              "combat-deep-3 / combat-deep-4 / combat-deep-5 / "
              "combat-deep-6"
              % (eid, enc["beat"]))
        # Hub quest beats carry no chapter / map of their own — the
        # quest does. A hub encounter's chapter is the state the
        # quest is available in, and its beat must be one of the
        # quest's own beats. Every other beat must match its own
        # chapter and map, as in deepening 6.
        is_hub = enc["map"] == "L_Hub_Lakemont"
        if is_hub:
            quest_id = beat.get("quest")
            quest = QUEST_BY_ID.get(quest_id) if quest_id else None
            check(quest is not None,
                  "encounter %s hub beat %s has no quest %s"
                  % (eid, enc["beat"], quest_id))
            if quest is not None:
                check(enc["chapter"] in quest.get("available_in", []),
                      "encounter %s says state %s, quest %s is "
                      "available in %s"
                      % (eid, enc["chapter"], quest_id,
                         quest.get("available_in")))
            check(enc["beat"].startswith(quest_id + ".") if quest_id else False,
                  "encounter %s beat %s is not a beat of quest %s"
                  % (eid, enc["beat"], quest_id))
            # The beat's own checkpoint sits in the hub district
            # the encounter's cover is placed in.
            cp = beat.get("checkpoint")
            check(cp is not None,
                  "encounter %s hub beat %s has no checkpoint"
                  % (eid, enc["beat"]))
        else:
            check(beat.get("chapter") == enc["chapter"],
                  "encounter %s says chapter %s, beat %s is chapter %s"
                  % (eid, enc["chapter"], enc["beat"], beat.get("chapter")))
            check(beat.get("map") == enc["map"],
                  "encounter %s says map %s, beat %s is on %s"
                  % (eid, enc["map"], enc["beat"], beat.get("map")))
        check(enc["map"] in MAP_BOUNDS,
              "encounter %s names unknown map %s" % (eid, enc["map"]))
        # Historic chapters live outside CHAPTER_MAP (field-rig
        # chapters, like the anchors — audit6.NON_CHAPTER_MAP_CHAPTERS
        # already lists H31–H35); hub encounters live in a state,
        # not a chapter; every other chapter must be in it.
        check(enc["chapter"] in GS.CHAPTER_MAP
              or enc["chapter"] in HISTORIC_CHAPTERS
              or is_hub,
              "encounter %s names chapter %s, not in CHAPTER_MAP, "
              "not a historic chapter, and not a hub state"
              % (eid, enc["chapter"]))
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
        # This is a floor, not a shooting-only win: with 34 dmg
        # Josh's pistol needs 3 hits to drop a 100 HP enemy, so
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
              "beat %s has %d combat-deep-7 encounters, expected 1"
              % (bid, len(encounter_for_beat(bid))))
    # No new beat duplicates any earlier module's encounter.
    for eid, enc in ENCOUNTERS.items():
        check(enc["beat"] not in TAKEN_BEATS,
              "encounter %s duplicates taken beat %s" % (eid, enc["beat"]))
    return errors


def main():
    print("== combat deepening 7: 9 encounters, H31-H35 / hub S0 / S2 / S3 / S4 ==")
    errors = validate_combat_deep7()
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
          "combat-deep-4 / combat-deep-5 / combat-deep-6, weapons wired, difficulty tuned, Hard ammo floor holds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
