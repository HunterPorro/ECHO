"""ECHO combat deepening 4 — 9 more encounters, 2 new weapons, balance notes.

The systems pass (systems_deep.py) shipped 10 encounters, the
first combat-deep pass (combat_deep.py) added 8, combat-deep-2
added 9, and combat-deep-3 added 9 — 36 encounters in total. This
module adds 9 on the chapters that were still thin on combat:
ch. 7 (none), ch. 9 (one), ch. 11 (one), ch. 11b (one), ch. 12
(one), ch. 6c (Trial 3, one), T4 and T7 (Trials 4 and 7, none),
and ch. 17 (one). 45 encounters in total across the five modules.

Same shape as combat_deep3.py (weapon, detection, checkpoint,
tuned(), validate_combat_deep4()), plus the two fields this pass
adds on top of the deep-3 shape:

  hard_ammo_floor  a firefight's Hard ammo must cover its Hard
              enemy count — at least one round per enemy on Hard.
              This is a floor, not a shooting-only win: combat.py's
              own Firefight rule still stands (with 34 dmg a pistol
              needs 3 hits to drop a 100 HP enemy, so when ammo runs
              out the director offers duck / run / hide, never a
              death). The validator enforces the floor for the two
              firefights here.
  never_overlay    beats whose mechanic is scripted with no player
              action — J12.2 (bagged and zip-tied, "you cannot
              fight it") and J17.2 (Rivers' suicide, a cutscene the
              player watches) — never get an encounter. J17.2a
              (the lab, after the shot) is the free beat around
              J17.2, and the encounter starts after the shot.

Rules, same as combat.py / combat_deep.py / combat_deep2.py /
combat_deep3.py:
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
    combat-deep-3 modules: TAKEN_BEATS is the union of all four
    modules' beats, and the validator cross-checks it against
    those modules, so it cannot drift silently.
  - Five of these are overlays on non-combat beats, by design:
    J07.2 (a Sight hold), J09.2 (a puzzle), J11.3 (a dialogue),
    T3B.4 (a puzzle), T7B.3 (a dialogue). The encounter is the
    patrol the player must not attract while the beat runs;
    being seen resets the beat, never a death. The notes say so
    explicitly. J12.1a, J17.2a, T4B.3 and J11B.3 are overlays on
    a dialogue / objective / checklist beat the same way.
  - Everything here is pure Python director logic. The Blueprint /
    animation gaps are named in Docs/combat-deep.md and in each
    encounter note: no weapon Blueprint, no firing animation, no
    NPC perception AI — the director's Firefight / Detection are
    the playable stand-ins until Hunter builds those on his laptop.

    python3 -m echo_kit.combat_deep4  # validate offline, print the table
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import combat as CB
from echo_kit import difficulty as DF
from echo_kit import game_state as GS
from echo_kit import intro_beats as IB
from echo_kit import josh_beats as JB
from echo_kit import trials_beats as TB
from echo_kit import weapons as WP

DIFFICULTIES = ("story", "normal", "hard")

ENCOUNTER_KINDS = ("firefight", "stealth", "spider", "elevator",
                   "stealth_to_firefight")

# Beat index across all three beat tables (intro / trials / Josh),
# plus the map bounds each table owns. combat_deep4 reaches ch. 6c,
# T4 and T7, so it needs all three, like combat_deep3.
BEATS = {}
for _mod in (IB, TB, JB):
    for _b in _mod.BEATS:
        BEATS[_b["id"]] = _b
MAP_BOUNDS = {}
for _mod in (IB, TB, JB):
    MAP_BOUNDS.update(_mod.MAP_BOUNDS)
TRIGGERS_BY_BEAT = {}
for _mod in (IB, TB, JB):
    for _trig in _mod.TRIGGERS.values():
        TRIGGERS_BY_BEAT.setdefault(_trig[3], _trig)

ENCOUNTERS = {
    # J07.2 — two photos, ch. 7. Josh holds Timeline Sight on the
    # photos (3 s, +3 headache) while a Death Squad patrol sweeps
    # the ruined street outside. The Sight hold is the beat's own;
    # the encounter is the patrol that must not catch him standing
    # still in the open. Being seen resets to the photos, never a
    # death.
    "CE4_ch7_photos": {
        "beat": "J07.2", "map": "L_Josh_Riverside", "chapter": "7",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Car", "Cover_Wall"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "One patrol sweeps the street on "
                              "Normal+; on Story the street is "
                              "empty and the Sight hold is free. "
                              "On Hard the patrol is two, and the "
                              "3 s hold runs under a 2200 cm cone."},
        "checkpoint": "J07.2",
        "note": "Stealth overlay on a Sight beat: the photos — "
                "hold Timeline Sight for 3 s while a patrol sweeps "
                "the street outside. Being seen resets to the "
                "photos, never a death. The +3 headache is the "
                "beat's own; the encounter is the pressure on top "
                "of it. Blueprint gap: no NPC perception AI yet — "
                "the director's Detection zone is the stand-in.",
        "barks": [("Josh", "Both photos are real. Both of them.")],
    },
    # J09.2 — the chalkboard, ch. 9. Josh links the bodega, the
    # fire and Rivers on the chalkboard while a patrol passes the
    # classroom door. The link puzzle is the beat's own; the
    # encounter is the patrol outside it.
    "CE4_ch9_chalkboard": {
        "beat": "J09.2", "map": "L_Josh_Riverside", "chapter": "9",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Wall", "Cover_Dumpster"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "The patrol passes the classroom door "
                              "on Normal+; on Hard it passes twice, "
                              "and the chalkboard is read from cover "
                              "between passes."},
        "checkpoint": "J09.2",
        "note": "Stealth overlay on a puzzle beat: the chalkboard — "
                "link the bodega, the fire and Rivers while a "
                "patrol passes the classroom door. Being seen "
                "resets to the chalkboard, never a death. Wrong "
                "links are still rejected with feedback, never a "
                "fail; the encounter is the pressure on top of the "
                "puzzle. Blueprint gap: no NPC perception AI yet.",
        "barks": [("Josh", "Bodega, fire, Rivers — link them before the patrol turns.")],
    },
    # J11.3 — the distraction, ch. 11. A dialogue beat (protest
    # now, or go to the F.A.R. first) with a stealth overlay: a
    # guard patrols the sewer junction while Josh chooses. Being
    # seen breaks the talk and resets the beat, never a death.
    "CE4_ch11_sewer_plan": {
        "beat": "J11.3", "map": "L_Josh_Sewers", "chapter": "11",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Pipe", "Cover_Junction"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A guard patrols the junction on "
                              "Normal+; on Hard a second guard "
                              "holds the grate, and the talk is "
                              "held from behind the pipe."},
        "checkpoint": "J11.3",
        "note": "Stealth overlay on a dialogue beat: the "
                "distraction — choose protest now or the F.A.R. "
                "first while a guard patrols the sewer junction. "
                "Being seen breaks the talk and resets the beat, "
                "never a death. The choice is the beat's own; the "
                "encounter is the pressure on top of it. Blueprint "
                "gap: no NPC perception AI yet.",
        "barks": [("Dylan", "Pick the distraction. I will sell it.")],
    },
    # J11B.3 — jump cars, ch. 11b. Josh climbs along the outside
    # of the train (3-car checklist) while a squad spotter watches
    # the next car. Stay low across the first two cars; if the
    # spotter sees him, the third car is a firefight with Josh's
    # pistol (6 rounds; the Hard waves total 2 enemies, so the
    # Hard ammo floor of 4 rounds covers them).
    "CE4_ch11b_jump_cars": {
        "beat": "J11B.3", "map": "L_Josh_Riverside", "chapter": "11b",
        "kind": "stealth_to_firefight", "shooter": "josh",
        "weapon": "josh_pistol",
        "waves": {"story": [1], "normal": [1, 1], "hard": [1, 1]},
        "spider_sweep": None,
        "cover": ["Cover_Car", "Cover_Dumpster"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The spotter watches the next car; "
                              "on Hard a second spotter watches the "
                              "car behind, and the jump is made "
                              "between their cones."},
        "checkpoint": "J11B.3",
        "note": "Stealth-to-firefight: jump cars — climb along the "
                "outside of the train while a spotter watches the "
                "next car, then the third car is a firefight "
                "(Josh's pistol, 6 rounds; Hard waves total 2 "
                "enemies against 4 Hard rounds). Being seen early "
                "resets to the first car, never a death. When ammo "
                "runs out the director offers duck / run / hide, "
                "per the Firefight rule in combat.py. Blueprint "
                "gap: no weapon Blueprint or firing animation yet.",
        "barks": [("Charlie", "Next car. Do not look down.")],
    },
    # J12.1a — Dylan's whisper, ch. 12. A dialogue beat (ask now,
    # or save it for after) with a stealth overlay: under the
    # bridge, Dylan whispers about his parents while a squad
    # patrol sweeps the riverbank. Being heard breaks the talk
    # and resets the beat, never a death. J12.2 (bagged, scripted,
    # "you cannot fight it") is deliberately not an encounter.
    "CE4_ch12_whisper": {
        "beat": "J12.1a", "map": "L_Josh_FAR", "chapter": "12",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Crate", "Cover_Shelf"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A squad patrol sweeps the riverbank "
                              "on Normal+; on Story the bank is "
                              "empty and the whisper is free. On "
                              "Hard the patrol is two."},
        "checkpoint": "J12.1a",
        "note": "Stealth overlay on a dialogue beat: Dylan's "
                "whisper — ask now or save it for after, while a "
                "squad patrol sweeps the riverbank under the "
                "bridge. Being heard breaks the talk and resets "
                "the beat, never a death. The choice is the beat's "
                "own; the encounter is the pressure on top of it. "
                "Blueprint gap: no NPC perception AI yet.",
        "barks": [("Dylan", "Whisper. The patrol is on the bank.")],
    },
    # T3B.4 — the file, ch. 6c. A pick puzzle (Councilman Hale,
    # from 3 files) with a stealth overlay: the fundraiser's
    # security passes the table while Rivers reads the files.
    # Being seen resets to the table, never a death. The pick is
    # the beat's own; the encounter is the pressure on top of it.
    "CE4_ch6c_ledger": {
        "beat": "T3B.4", "map": "L_Trial3_Midtown1990s", "chapter": "6c",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Banquette", "Cover_Podium"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "Fundraiser security passes the table "
                              "on Normal+; on Hard a second guard "
                              "holds the door, and the files are "
                              "read from behind the banquette."},
        "checkpoint": "T3B.4",
        "note": "Stealth overlay on a puzzle beat: the file — pick "
                "the councilman from 3 files while fundraiser "
                "security passes the table. Being seen resets to "
                "the table, never a death. A wrong pick is still "
                "rejected with feedback, never a fail. Blueprint "
                "gap: no NPC perception AI yet — the director's "
                "Detection zone is the stand-in.",
        "barks": [("Rivers", "Three files. One councilman. Read them quiet.")],
    },
    # T4B.3 — swap the plans, T4. A checklist beat (swap both plan
    # tubes, or the build goes ahead) with a stealth overlay: a
    # surveyor patrols the drafting room while Rivers swaps them.
    # Being seen resets to the drafting table, never a death.
    "CE4_chT4_plans": {
        "beat": "T4B.3", "map": "L_Trial4_Elevated1960s", "chapter": "T4",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Girder", "Cover_Scaffold"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A surveyor patrols the drafting room "
                              "on Normal+; on Hard a second surveyor "
                              "holds the stairs, and the swap is "
                              "made from behind the girder."},
        "checkpoint": "T4B.3",
        "note": "Stealth overlay on a checklist beat: swap the "
                "plans — swap both tubes while a surveyor patrols "
                "the drafting room. Being seen resets to the "
                "drafting table, never a death. Swapping one tube "
                "is still not enough, per the beat's own rule; the "
                "encounter is the pressure on top of it. Blueprint "
                "gap: no NPC perception AI yet.",
        "barks": [("Rivers", "Two tubes. Swap both, and do not be seen holding them.")],
    },
    # T7B.3 — the deal, T7. A dialogue beat (the mayor's aide —
    # she trusts you, and she should not) with a stealth overlay
    # that turns into a firefight: while the aide talks, the
    # mayor's guard sweeps the hall; if he sees Rivers, the hall
    # is a firefight with Rivers' pistol (6 rounds; the Hard
    # waves total 3 enemies against 4 Hard rounds).
    "CE4_chT7_deal": {
        "beat": "T7B.3", "map": "L_Trial7_CityHall", "chapter": "T7",
        "kind": "stealth_to_firefight", "shooter": "rivers",
        "weapon": "rivers_pistol",
        "waves": {"story": [1], "normal": [1, 1], "hard": [2, 1]},
        "spider_sweep": None,
        "cover": ["Cover_Desk", "Cover_Column"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The mayor's guard sweeps the hall "
                              "while the aide talks; on Hard a "
                              "second guard holds the door, and the "
                              "talk is held from behind the desk."},
        "checkpoint": "T7B.3",
        "note": "Stealth-to-firefight: the deal — the aide trusts "
                "you while the mayor's guard sweeps the hall; if "
                "he sees you, the hall is a firefight (Rivers' "
                "pistol, 6 rounds; Hard waves total 3 enemies "
                "against 4 Hard rounds). Being seen early resets "
                "to the desk, never a death. The deal itself is "
                "the beat's own; the encounter is the pressure on "
                "top of it. Blueprint gap: no weapon Blueprint or "
                "firing animation yet.",
        "barks": [("Rivers", "She trusts me. The guard in the hall must not.")],
    },
    # J17.2a — the lab, after, ch. 17. An objective beat (look at
    # the lab after the shot — what stays, what you take) with a
    # stealth overlay: the guards are coming, slip through the lab
    # while they sweep it. The encounter starts AFTER the shot;
    # J17.2 itself (Rivers' suicide, a cutscene the player
    # watches, no player action) is never touched, by design.
    "CE4_ch17_lab_after": {
        "beat": "J17.2a", "map": "L_Josh_Campus", "chapter": "17",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Desk", "Cover_Pillar"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The guards sweep the lab on Normal+; "
                              "on Hard a second guard holds the "
                              "door, and the lab is crossed from "
                              "desk to pillar between sweeps."},
        "checkpoint": "J17.2a",
        "note": "Stealth overlay on an objective beat: the lab, "
                "after — take what matters from the lab while the "
                "guards sweep it. The encounter starts after the "
                "shot; J17.2 (Rivers' suicide, a cutscene with no "
                "player action) is never touched. Being seen "
                "resets to the lab door, never a death. Blueprint "
                "gap: no NPC perception AI yet — the director's "
                "Detection zone is the stand-in.",
        "barks": [("Josh", "The lab is quiet. The guards are coming — take what matters and go.")],
    },
}

# Beats an encounter must never touch: fixed points, not fights —
# plus beats whose mechanic is scripted with no player action
# (J12.2 bagged, "you cannot fight it"; J17.2 the suicide cutscene).
FORBIDDEN_BEATS = ("J15.4", "J08.4", "J12.2", "J17.2")

# Beats already covered by the systems-deep / combat-deep /
# combat-deep-2 / combat-deep-3 modules — this module must not
# duplicate them (one encounter per beat per module is enforced
# below; cross-module duplicates would double the same fight in
# chapter select). The validator cross-checks this tuple against
# those four modules, so it cannot drift silently.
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


def validate_combat_deep4():
    """Offline checks for the 9 encounters. Returns a list of errors."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    check(len(ENCOUNTERS) == 9,
          "combat deep 4 has %d encounters, expected 9" % len(ENCOUNTERS))
    chapters = sorted(set(e["chapter"] for e in ENCOUNTERS.values()))
    check(chapters == ["11", "11b", "12", "17", "6c", "7", "9", "T4", "T7"],
          "encounters cover chapters %s, expected 6c / 7 / 9 / 11 / 11b / "
          "12 / 17 / T4 / T7" % chapters)
    # TAKEN_BEATS is the union of the four earlier modules' beats —
    # cross-checked here so the tuple cannot drift silently.
    from echo_kit import combat_deep as CD1
    from echo_kit import combat_deep2 as CD2
    from echo_kit import combat_deep3 as CD3
    from echo_kit import systems_deep as SD5
    taken_union = set()
    for _mod in (SD5, CD1, CD2, CD3):
        taken_union.update(e["beat"] for e in _mod.ENCOUNTERS.values())
    check(set(TAKEN_BEATS) == taken_union,
          "TAKEN_BEATS %s does not match the four earlier modules' "
          "beats %s" % (sorted(TAKEN_BEATS), sorted(taken_union)))
    check(len(TAKEN_BEATS) == 35,
          "TAKEN_BEATS has %d entries, expected 35 (10 + 7 + 9 + 9)"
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
        check(enc["beat"] not in TAKEN_BEATS,
              "encounter %s duplicates beat %s, already covered by "
              "systems-deep / combat-deep / combat-deep-2 / "
              "combat-deep-3" % (eid, enc["beat"]))
        check(beat["chapter"] == enc["chapter"],
              "encounter %s says chapter %s, beat %s is chapter %s"
              % (eid, enc["chapter"], enc["beat"], beat["chapter"]))
        check(beat["map"] == enc["map"],
              "encounter %s says map %s, beat %s is on %s"
              % (eid, enc["map"], enc["beat"], beat["map"]))
        check(enc["map"] in MAP_BOUNDS,
              "encounter %s names unknown map %s" % (eid, enc["map"]))
        check(enc["chapter"] in GS.CHAPTER_MAP,
              "encounter %s names chapter %s, not in CHAPTER_MAP"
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
        # This is a floor, not a shooting-only win: with 34 dmg a
        # pistol needs 3 hits to drop a 100 HP enemy, so when ammo
        # runs out the director offers duck / run / hide.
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
              "beat %s has %d combat-deep-4 encounters, expected 1"
              % (bid, len(encounter_for_beat(bid))))
    # No new beat duplicates any earlier module's encounter.
    for eid, enc in ENCOUNTERS.items():
        check(enc["beat"] not in TAKEN_BEATS,
              "encounter %s duplicates taken beat %s" % (eid, enc["beat"]))
    return errors


def main():
    print("== combat deepening 4: 9 encounters, ch. 6c / 7 / 9 / 11 / 11b / 12 / 17 / T4 / T7 ==")
    errors = validate_combat_deep4()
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
          "no forbidden beats, no duplicates with systems-deep / "
          "combat-deep / combat-deep-2 / combat-deep-3, weapons wired, "
          "difficulty tuned, Hard ammo floor holds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
