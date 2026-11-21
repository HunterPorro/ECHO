"""ECHO combat deepening — 8 fuller encounters for the Josh arc.

The systems pass (systems_deep.py) shipped 10 encounters; this module
adds 8 more, all on Josh-arc beats in chapters 8, 11, 11b, 15 and 16 —
the chapters the second vertical slice (vertical_slice_2.py) plays
through. Same shape as the systems-deep encounters, plus the three
fields a playtest actually needs:

  cover       cover-point labels from combat.COVER_POINTS for the map
              (the director's nearest_cover() reads that table)
  detection   the Detection zone for stealth beats: range_cm, cone_deg,
              and the note that says what changes per difficulty
  checkpoint  the beat the director resets to on a fail — always the
              encounter's own beat. A fail is a retry, never a death.

Rules, same as combat.py:
  - No encounter touches a fixed point. J15.4 (Ava's death) and J08.4
    (the Khan flash) have no encounter and never will: the validator
    below asserts that.
  - Waves are non-decreasing across Story -> Standard -> Hard, and a
    firefight's ammo comes from combat.SHOOTERS for its shooter — so a
    Hard wave list that outruns the ammo (J16.3) is a duck / run
    fight by design, and the encounter note says so.
  - "shooter" is the player character's weapon profile, matching the
    beat's own trigger where the beat is a combat beat (J08.1 squad,
    J08.7 rivers). Stealth beats have shooter None.
  - Everything here is pure Python director logic. The Blueprint /
    animation gaps are named in Docs/combat-deep.md and in each
    encounter note: no weapon Blueprint, no firing animation, no
    spider mesh, no NPC perception AI — the director's Firefight /
    Detection / SpiderScan are the playable stand-ins until Hunter
    builds those on his laptop.

    python3 -m echo_kit.combat_deep   # validate offline, print the table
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
    # J08.1 — the breach, ch. 8. The beat is a staged breach-and-clear
    # (Unit 14); the player holds the door while the squad clears.
    # The waves are the squad's targets, not the player's kills.
    "CE_ch8_breach_clear": {
        "beat": "J08.1", "map": "L_Josh_Riverside", "chapter": "8",
        "kind": "firefight", "shooter": "squad",
        "waves": {"story": [2], "standard": [2, 1], "hard": [2, 2]},
        "spider_sweep": None,
        "cover": ["Cover_Car", "Cover_Wall"],
        "detection": None,
        "checkpoint": "J08.1",
        "note": "Firefight variant: the breach — Unit 14 holds the door "
                "while the squad clears room by room. Waves are the "
                "squad's targets; the player never shoots a civilian, "
                "and no shot is ever aimed at the Khan flash (J08.4, "
                "which has no encounter). Blueprint gap: no weapon "
                "Blueprint or firing animation yet — the director's "
                "Firefight is the stand-in.",
        "barks": [("Squad Leader", "Door. Go, go, go.")],
    },
    # J08.7 — the ambush, ch. 8. Staged: Rivers takes the burglars;
    # the player (Unit 14) holds the perimeter. Isabella lives is the
    # fixed point — the encounter never offers a shot at her.
    "CE_ch8_ambush_rivers": {
        "beat": "J08.7", "map": "L_Josh_Riverside", "chapter": "8",
        "kind": "firefight", "shooter": "rivers",
        "waves": {"story": [2], "standard": [2], "hard": [2, 1]},
        "spider_sweep": None,
        "cover": ["Cover_Car", "Cover_Dumpster"],
        "detection": None,
        "checkpoint": "J08.7",
        "note": "Firefight variant: the ambush — Rivers takes the "
                "burglars while Unit 14 holds the perimeter. The player "
                "never fires on Rivers and no wave ever targets "
                "Isabella: her living is the fixed point (J08.8). "
                "Blueprint gap: no weapon Blueprint or firing "
                "animation yet.",
        "barks": [("Rivers", "Stay down. All of you.")],
    },
    # J11.2 — the rehearsal, ch. 11. A stealth test of the sewer
    # route: a second guard walks the junction lane on Standard+.
    "CE_ch11_sewer_guard": {
        "beat": "J11.2", "map": "L_Josh_Sewers", "chapter": "11",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Pipe", "Cover_Junction"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "A second guard walks the junction lane "
                              "on Standard+ (ping-pong patrol); on "
                              "Story the lane is empty."},
        "checkpoint": "J11.2",
        "note": "Stealth variant: the rehearsal — the guard lane is "
                "the route's test. Being seen resets the rehearsal to "
                "the manhole, never a death. Blueprint gap: no NPC "
                "perception AI yet — the director's Detection zone is "
                "the stand-in.",
        "barks": [("Dylan", "Wait — he turns at the junction. Go on my mark.")],
    },
    # J11B.6 — the girder, ch. 11b. The route is under fire
    # (traversal girder_severed_line, under_fire True); there is no
    # cover on a girder, which is the point. If seen, the squad opens
    # up and the crossing becomes a firefight.
    "CE_ch11_girder_fire": {
        "beat": "J11B.6", "map": "L_Josh_Riverside", "chapter": "11b",
        "kind": "stealth_to_firefight", "shooter": "josh",
        "waves": {"story": [1], "standard": [2], "hard": [2, 1]},
        "spider_sweep": None,
        "cover": [],
        "detection": {"range_cm": 2200, "cone_deg": 55,
                      "note": "The squad watches the girder from the "
                              "platform; a slip is as loud as a gunshot "
                              "(noise +100)."},
        "checkpoint": "J11B.6",
        "note": "Stealth-to-firefight variant: the girder under fire. "
                "No cover exists on the route — the only defence is "
                "speed and the grip meter. A slip or a shot resets to "
                "the car roof checkpoint, never a death. Blueprint "
                "gap: no weapon Blueprint yet.",
        "barks": [("Dylan", "Keep moving — they can see the girder from the platform!")],
    },
    # J15.1 — tail the guard, ch. 15. The guard walks 2 waypoints;
    # Ava calls them on comms. A second patrol joins on Hard.
    "CE_ch15_tail_guard": {
        "beat": "J15.1", "map": "L_Josh_Campus", "chapter": "15",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Desk", "Cover_Cabinet"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The guard walks 2 waypoints; a second "
                              "patrol joins the hall on Hard."},
        "checkpoint": "J15.1",
        "note": "Stealth variant: tail the guard — do not be seen. Ava "
                "calls the waypoints on comms; being seen resets to "
                "the stairwell door. Blueprint gap: no NPC perception "
                "AI yet — the director's Detection zone is the "
                "stand-in.",
        "barks": [("Ava", "He is turning. Hold — now. Go.")],
    },
    # J15.3 — overwatch, ch. 15. Move only when Ava says the hall is
    # clear; on Hard a roaming squad member patrols the hall.
    "CE_ch15_hall_overwatch": {
        "beat": "J15.3", "map": "L_Josh_Campus", "chapter": "15",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Pillar", "Cover_Crate"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "Move only on Ava's call; a roaming squad "
                              "member patrols the hall on Hard."},
        "checkpoint": "J15.3",
        "note": "Stealth variant: overwatch — Ava says when the hall is "
                "clear. Moving early is a reset to the stairwell door, "
                "never a death. This beat sits two beats before J15.4 "
                "(Ava's death, a fixed point); the encounter never "
                "touches it. Blueprint gap: no NPC perception AI yet.",
        "barks": [("Ava", "Clear. Go — now, now, now.")],
    },
    # J16.3 — the stairwell breach, ch. 16. Two waypoints, then the
    # wave. Josh shoots (6 rounds); on Hard the third wave outruns
    # the ammo, so the fight is duck / run by design (see combat.py).
    "CE_ch16_stairwell_breach": {
        "beat": "J16.3", "map": "L_Josh_Campus", "chapter": "16",
        "kind": "firefight", "shooter": "josh",
        "waves": {"story": [2], "standard": [2, 1], "hard": [2, 2, 1]},
        "spider_sweep": None,
        "cover": ["Cover_Pillar", "Cover_Cabinet"],
        "detection": None,
        "checkpoint": "J16.3",
        "note": "Firefight variant: the stairwell breach — 2 waypoints, "
                "then the wave. Josh has 6 rounds; on Hard the third "
                "wave (5 enemies total) cannot be shot through, so the "
                "director must offer duck / run — that is the design, "
                "not a bug (see combat.py). Blueprint gap: no weapon "
                "Blueprint or firing animation yet.",
        "barks": [("Rivers", "Up the stairs. I have the landing.")],
    },
    # J16.1 — the spider, ch. 16. The sweep is 360 degrees: there is
    # no safe angle, only timing. The scaffold route (J16.1a,
    # spider_scaffold) is the way over it.
    "CE_ch16_spider_nest": {
        "beat": "J16.1", "map": "L_Josh_Campus", "chapter": "16",
        "kind": "spider", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": 8.0,
        "cover": ["Cover_Desk"],
        "detection": {"range_cm": 1600, "cone_deg": 90,
                      "note": "The spider's sweep is 360 degrees — "
                              "there is no safe angle, only timing. "
                              "Sweep 12 s Story / 8 s Standard / 6 s Hard."},
        "checkpoint": "J16.1",
        "note": "Spider variant: the nest — hold your breath with "
                "D.breath() while the beam is on you; being spotted "
                "resets to the desk, never a death. The scaffold route "
                "spider_scaffold (J16.1a) is the way over it. "
                "Blueprint gap: no spider mesh or laser yet.",
        "barks": [("Ava", "Hold your breath when the beam turns. It cannot see you if you do not move.")],
    },
}

# Beats an encounter must never touch: fixed points, not fights.
FORBIDDEN_BEATS = ("J15.4", "J08.4")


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


def validate_combat_deep():
    """Offline checks for the 8 encounters. Returns a list of errors."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    check(len(ENCOUNTERS) == 8,
          "combat deep has %d encounters, expected 8" % len(ENCOUNTERS))
    chapters = sorted(set(e["chapter"] for e in ENCOUNTERS.values()))
    check(chapters == ["11", "11b", "15", "16", "8"],
          "encounters cover chapters %s, expected 8 / 11 / 11b / 15 / 16"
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
              "beat %s has %d combat-deep encounters, expected 1"
              % (bid, len(encounter_for_beat(bid))))
    return errors


def main():
    print("== combat deepening: 8 encounters, ch. 8 / 11 / 11b / 15 / 16 ==")
    errors = validate_combat_deep()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    for eid, enc in ENCOUNTERS.items():
        t = tuned(eid, "standard")
        print("  %-26s %s ch. %-3s %-20s waves %s ammo %s" % (
            eid, enc["beat"], enc["chapter"], enc["kind"],
            t["waves"], t["ammo"]))
    print("PASSED: 8 encounters, waves non-decreasing, checkpoints own-beat, "
          "no forbidden beats")
    return 0


if __name__ == "__main__":
    sys.exit(main())
