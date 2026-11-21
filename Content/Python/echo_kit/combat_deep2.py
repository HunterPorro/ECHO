"""ECHO combat deepening 2 — 9 more encounters for the thin chapters.

The systems pass (systems_deep.py) shipped 10 encounters and the first
combat-deep pass (combat_deep.py) added 8 more on ch. 8 / 11 / 11b / 15 /
16. This module adds 9 on the chapters that were still thin on combat:
ch. 9, 12, 13, 14, 17 and 19 — 27 encounters in total across the three
modules. Same shape as combat_deep.py, plus the three fields a playtest
actually needs:

  cover       cover-point labels from combat.COVER_POINTS for the map
              (the director's nearest_cover() reads that table)
  detection   the Detection zone for stealth beats: range_cm, cone_deg,
              and the note that says what changes per difficulty
  checkpoint  the beat the director resets to on a fail — always the
              encounter's own beat. A fail is a retry, never a death.

Rules, same as combat.py / combat_deep.py:
  - No encounter touches a fixed point. J15.4 (Ava's death) and J08.4
    (the Khan flash) have no encounter and never will: the validator
    below asserts that. J19.2 (kill / spare / talk — the pick is
    recorded, it changes nothing yet) and J19.4 (the final ripple,
    Q1 unresolved) have no encounter either: the first is a dialogue
    choice, the second is a cutscene, and neither is a fight.
  - Waves are non-decreasing across Story -> Standard -> Hard, and a
    firefight's ammo comes from combat.SHOOTERS for its shooter.
  - "shooter" is the player character's weapon profile, matching the
    beat's own trigger where the beat is a combat beat (J13.1a is
    josh). Stealth beats have shooter None.
  - Encounters here never duplicate a beat already covered by the
    systems-deep or combat-deep modules: J13.1 (CE_far_yard_holdout)
    and J15.3 (CE_campus_hall_clear) are taken, so this module uses
    J13.1a / J13.2 instead.
  - Two of these are overlays on non-combat beats, by design: J09.4
    is a sight hold (the patrol passes the schoolyard while Josh
    holds the sight on the textbook) and J17.1 is a dialogue beat
    (a guard patrol sweeps the hall behind Rivers while the
    confrontation plays). The encounter is the patrol the player
    must not attract while the beat runs; being seen resets the
    beat, never a death. The notes say so explicitly.
  - Everything here is pure Python director logic. The Blueprint /
    animation gaps are named in Docs/combat-deep.md and in each
    encounter note: no weapon Blueprint, no firing animation, no
    NPC perception AI — the director's Firefight / Detection are the
    playable stand-ins until Hunter builds those on his laptop.

    python3 -m echo_kit.combat_deep2  # validate offline, print the table
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import accessibility as ACC
from echo_kit import combat as CB
from echo_kit import game_state as GS
from echo_kit import josh_beats as JB

DIFFICULTIES = ("story", "standard", "hard")

ENCOUNTER_KINDS = ("firefight", "stealth", "spider", "elevator",
                   "stealth_to_firefight")

ENCOUNTERS = {
    # J09.4 — the textbook, ch. 9. A sight hold with a patrol overlay:
    # a Death Squad patrol crosses the schoolyard while Josh holds
    # Timeline Sight on the textbook. Being seen breaks the hold and
    # resets the sight, never a death.
    "CE2_ch9_textbook_sight": {
        "beat": "J09.4", "map": "L_Josh_Riverside", "chapter": "9",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Car", "Cover_Wall"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "One patrol crosses the schoolyard on "
                              "Standard+; on Story the yard is empty "
                              "and the sight hold is free."},
        "checkpoint": "J09.4",
        "note": "Stealth overlay on a sight beat: the patrol passes "
                "the schoolyard while Josh holds Timeline Sight on "
                "the textbook. Being seen breaks the hold and resets "
                "to the sight start, never a death. Blueprint gap: "
                "no NPC perception AI yet — the director's Detection "
                "zone is the stand-in.",
        "barks": [("Dylan", "Patrol — keep your head down until it passes.")],
    },
    # J12.1 — the FAR yard, ch. 12. The beat is already a stealth
    # trigger; the encounter is the patrol whose cone the player
    # must stay out of to reach the abduction.
    "CE2_ch12_yard_stealth": {
        "beat": "J12.1", "map": "L_Josh_FAR", "chapter": "12",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Crate", "Cover_Barrel"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The yard patrol walks 2 waypoints; a "
                              "second patrol joins the fence line on "
                              "Hard."},
        "checkpoint": "J12.1",
        "note": "Stealth variant: the FAR yard — stay out of the "
                "patrol's sight cone to reach the abduction. Being "
                "seen resets to the yard gate, never a death. "
                "Blueprint gap: no NPC perception AI yet.",
        "barks": [("Dylan", "He turns at the fence. Go on my mark.")],
    },
    # J13.1a — the soldier's last stand, ch. 13. Covering fire, one
    # wave on the beat's own trigger; Josh shoots (6 rounds).
    "CE2_ch13_last_stand": {
        "beat": "J13.1a", "map": "L_Josh_FAR", "chapter": "13",
        "kind": "firefight", "shooter": "josh",
        "waves": {"story": [1], "standard": [1, 1], "hard": [2, 1]},
        "spider_sweep": None,
        "cover": ["Cover_Crate", "Cover_Shelf"],
        "detection": None,
        "checkpoint": "J13.1a",
        "note": "Firefight variant: the soldier's last stand — "
                "covering fire while the FAR line falls back. Josh "
                "has 6 rounds; the Hard waves (3 enemies) fit the "
                "ammo, so this one is winnable on every difficulty. "
                "Blueprint gap: no weapon Blueprint or firing "
                "animation yet.",
        "barks": [("FAR Leader", "Covering fire — go, now!")],
    },
    # J13.2 — smoke waypoints, ch. 13. Three waypoints through the
    # smoke with patrols moving; the smoke shortens every sight
    # line, which is the encounter's whole point.
    "CE2_ch13_smoke_waypoints": {
        "beat": "J13.2", "map": "L_Josh_FAR", "chapter": "13",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Shelf", "Cover_Crate"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "Smoke shortens sight to 1800 cm; a "
                              "patrol crosses each waypoint on "
                              "Standard+, two on Hard."},
        "checkpoint": "J13.2",
        "note": "Stealth variant: the smoke waypoints — move between "
                "the three waypoints while patrols cross them. The "
                "smoke is cover that moves; being seen resets to "
                "the first waypoint, never a death. Blueprint gap: "
                "no NPC perception AI yet.",
        "barks": [("Ava", "Smoke is your cover. Move when it thickens.")],
    },
    # J14.2 — the manhole, ch. 14. The guide's route: a squad sweep
    # crosses the manhole while Josh follows the guide down.
    "CE2_ch14_manhole_route": {
        "beat": "J14.2", "map": "L_Josh_Sewers", "chapter": "14",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Pipe", "Cover_Grate"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A squad sweep crosses the manhole on "
                              "Standard+; on Story the street above "
                              "is empty."},
        "checkpoint": "J14.2",
        "note": "Stealth variant: the manhole — follow the guide down "
                "while the sweep crosses above. Being seen resets to "
                "the street, never a death. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Guide", "Down, quick — the sweep is coming back.")],
    },
    # J14.3 — sewer waypoints, ch. 14. Three waypoints, stealth,
    # rising water: the water is the clock, the patrol is the test.
    "CE2_ch14_sewer_water": {
        "beat": "J14.3", "map": "L_Josh_Sewers", "chapter": "14",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Junction", "Cover_Pipe"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "One guard walks the junction on "
                              "Standard+; on Hard a second guard "
                              "walks the far pipe."},
        "checkpoint": "J14.3",
        "note": "Stealth variant: the sewer waypoints — three "
                "waypoints in rising water while a guard walks the "
                "junction. Being seen resets to the first waypoint, "
                "never a death. Blueprint gap: no NPC perception AI "
                "yet.",
        "barks": [("Dylan", "Water is up to my knees. Keep moving.")],
    },
    # J17.1 — the confrontation, ch. 17. A dialogue beat with a
    # patrol overlay: a guard patrol sweeps the hall behind Rivers
    # while he confronts Josh. The player must not attract it while
    # the dialogue plays.
    "CE2_ch17_confrontation_patrol": {
        "beat": "J17.1", "map": "L_Josh_Campus", "chapter": "17",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Pillar", "Cover_Crate"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "A guard patrol sweeps the hall behind "
                              "Rivers on Standard+; on Story the hall "
                              "is empty and the confrontation is free."},
        "checkpoint": "J17.1",
        "note": "Stealth overlay on a dialogue beat: the confrontation "
                "draws eyes, and a guard patrol sweeps the hall "
                "behind Rivers while it plays. Being seen resets the "
                "confrontation, never a death. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Ava", "Do not let them see you while he talks.")],
    },
    # J19.1 — ask 2 students, ch. 19. Social stealth: do not stand
    # out. A prefect patrols the hall; standing in the open while
    # asking is what gets Josh noticed.
    "CE2_ch19_social_stealth": {
        "beat": "J19.1", "map": "L_Miami1989", "chapter": "19",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Locker", "Cover_Bench"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A prefect patrols the hall; asking a "
                              "student in the open on Standard+ draws "
                              "his eye. On Story the hall is empty."},
        "checkpoint": "J19.1",
        "note": "Stealth variant: social stealth — ask 2 students "
                "without standing out. Being noticed resets to the "
                "hall door, never a death. Cover is the locker row "
                "and the bench (new points in combat.COVER_POINTS, "
                "inside the Miami bounds). Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Charlie", "Act like you belong here. You do not, but act like it.")],
    },
    # J19.3 — the hallway run, ch. 19. Two waypoints, firing behind
    # you — run, do not fight. Being seen resets to the hallway
    # door; the encounter never offers a shot back.
    "CE2_ch19_hallway_run": {
        "beat": "J19.3", "map": "L_Miami1989", "chapter": "19",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Column", "Cover_Locker"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "Firing behind you the whole way; a "
                              "squad member enters the hall on Hard "
                              "and cuts the first waypoint off."},
        "checkpoint": "J19.3",
        "note": "Stealth variant: the hallway run — two waypoints "
                "with firing behind you. Run, do not fight: the "
                "encounter never offers a shot back, and being seen "
                "resets to the hallway door, never a death. This "
                "beat sits one beat before J19.4 (the final ripple, "
                "Q1 unresolved); the encounter never touches it. "
                "Blueprint gap: no NPC perception AI yet.",
        "barks": [("Dylan", "Run. Do not stop. Do not fight.")],
    },
}

# Beats an encounter must never touch: fixed points, not fights.
FORBIDDEN_BEATS = ("J15.4", "J08.4")

# Beats already covered by the systems-deep / combat-deep modules —
# this module must not duplicate them (one encounter per beat per
# module is enforced below; cross-module duplicates would double
# the same fight in chapter select).
TAKEN_BEATS = ("J13.1", "J15.3", "J08.1", "J08.7", "J11.2", "J11B.6",
               "J15.1", "J16.3", "J16.1")


def tuned(encounter_id, difficulty):
    """Difficulty-tuned values for one encounter, computed from
    accessibility.DIFFICULTY — the same multipliers the rest of the
    game uses, so the base tunables in combat.py never move.

    suspicion_rate  45 %/s * mult  -> 27 / 45 / 63
    ammo            base * mult, floored at 1 -> 12 / 6 / 4 (base 6)
    spider_sweep    8 s * mult     -> 12 / 8 / 6
    detection_range 2000 cm * mult -> 1600 / 2000 / 2200
    """
    if encounter_id not in ENCOUNTERS:
        raise ValueError("unknown encounter %s" % encounter_id)
    if difficulty not in DIFFICULTIES:
        raise ValueError("unknown difficulty %s" % difficulty)
    enc = ENCOUNTERS[encounter_id]
    mult = ACC.DIFFICULTY[difficulty]
    out = {
        "suspicion_rate": round(CB.SUSPICION_RATE * mult["suspicion_rate_mult"], 1),
        "detection_range_cm": round(CB.DETECTION_RANGE * mult["detection_range_mult"]),
        "waves": list(enc["waves"][difficulty]),
        "enemies": sum(enc["waves"][difficulty]),
    }
    if enc["shooter"] is not None:
        base_ammo = CB.SHOOTERS[enc["shooter"]]["ammo"]
        out["ammo"] = max(1, int(base_ammo * mult["ammo_mult"]))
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


def validate_combat_deep2():
    """Offline checks for the 9 encounters. Returns a list of errors."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    check(len(ENCOUNTERS) == 9,
          "combat deep 2 has %d encounters, expected 9" % len(ENCOUNTERS))
    chapters = sorted(set(e["chapter"] for e in ENCOUNTERS.values()))
    check(chapters == ["12", "13", "14", "17", "19", "9"],
          "encounters cover chapters %s, expected 9 / 12 / 13 / 14 / 17 / 19"
          % chapters)
    for eid, enc in ENCOUNTERS.items():
        beat = JB.beat(enc["beat"])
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
              "systems-deep / combat-deep" % (eid, enc["beat"]))
        check(beat["chapter"] == enc["chapter"],
              "encounter %s says chapter %s, beat %s is chapter %s"
              % (eid, enc["chapter"], enc["beat"], beat["chapter"]))
        check(beat["map"] == enc["map"],
              "encounter %s says map %s, beat %s is on %s"
              % (eid, enc["map"], enc["beat"], beat["map"]))
        check(enc["map"] in JB.MAP_BOUNDS,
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
        # A combat beat's encounter must use the beat's own shooter:
        # the weapon profile is the player character's, not a free pick.
        trig = JB.TRIGGERS.get(beat["trigger"])
        if trig is not None and trig[0] == "combat":
            check(enc["shooter"] == trig[5].get("shooter"),
                  "encounter %s shooter is %s, beat %s fires as %s"
                  % (eid, enc["shooter"], enc["beat"],
                     trig[5].get("shooter")))
        check(set(enc["waves"].keys()) == set(DIFFICULTIES),
              "encounter %s waves cover %s, expected story/standard/hard"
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
    # Tuning runs for every encounter on every difficulty.
    for eid in ENCOUNTERS:
        for diff in DIFFICULTIES:
            try:
                tuned(eid, diff)
            except Exception as exc:
                errors.append("tuned(%s, %s) failed: %s" % (eid, diff, exc))
    # No beat carries two encounters from this module.
    for bid in set(e["beat"] for e in ENCOUNTERS.values()):
        check(len(encounter_for_beat(bid)) == 1,
              "beat %s has %d combat-deep-2 encounters, expected 1"
              % (bid, len(encounter_for_beat(bid))))
    return errors


def main():
    print("== combat deepening 2: 9 encounters, ch. 9 / 12 / 13 / 14 / 17 / 19 ==")
    errors = validate_combat_deep2()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    for eid, enc in ENCOUNTERS.items():
        t = tuned(eid, "standard")
        print("  %-32s %s ch. %-3s %-20s waves %s ammo %s" % (
            eid, enc["beat"], enc["chapter"], enc["kind"],
            t["waves"], t["ammo"]))
    print("PASSED: 9 encounters, waves non-decreasing, checkpoints own-beat, "
          "no forbidden beats, no duplicates with systems-deep / combat-deep")
    return 0


if __name__ == "__main__":
    sys.exit(main())
