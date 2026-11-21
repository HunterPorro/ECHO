"""ECHO combat deepening 3 — 9 more encounters, weapons, difficulty.

The systems pass (systems_deep.py) shipped 10 encounters, the
first combat-deep pass (combat_deep.py) added 8 on ch. 8 / 11 / 11b /
15 / 16, and combat-deep-2 added 9 on ch. 9 / 12 / 13 / 14 / 17 / 19
— 27 encounters in total. This module adds 9 on the chapters that
were still thin on combat: ch. 2 (the Rivers home, intro), ch. 6b
(Trial 2, 1978), ch. 10 (the car chase), ch. 13 (the knife), and
ch. 15 (the keycard). 36 encounters in total across the four modules.

Ch. 16 is NOT in this pass on purpose: J16.1, J16.1a, J16.2 and
J16.3 are all already covered (spider, spider nest, elevator,
stairwell breach), so there is no free beat left there — adding
one would double a fight chapter select already plays.

Same shape as combat_deep.py / combat_deep2.py, plus the two fields
this pass adds:

  weapon      a weapons.WEAPONS id (or None for stealth beats that
              never offer a shot) — the weapon the encounter is
              fought with, so the director's Firefight ammo comes
              from the weapon, not from a bare shooter profile
  detection   the Detection zone for stealth beats: range_cm,
              cone_deg, and the note that says what changes per
              difficulty
  checkpoint  the beat the director resets to on a fail — always the
              encounter's own beat. A fail is a retry, never a death.

Rules, same as combat.py / combat_deep.py / combat_deep2.py:
  - No encounter touches a fixed point. J15.4 (Ava's death) and
    J08.4 (the Khan flash) have no encounter and never will: the
    validator below asserts that. J19.2 / J19.4 stay untouched.
    The ch. 2 encounters never stage Isabella's death either —
    it is the fixed point the R01 beat's own text holds off-screen;
    the encounters are Rivers slipping through the dark house
    while the burglars sweep it, and the call he makes after.
  - Waves are non-decreasing across Story -> Normal -> Hard, and
    a firefight's ammo comes from its weapon (weapons.py), floored
    at 1 on Hard by difficulty.py.
  - "shooter" is the player character's weapon profile, matching
    the beat's own trigger where the beat is a combat beat
    (J10.4 fires as squad). Stealth beats have shooter None.
  - Encounters here never duplicate a beat already covered by the
    systems-deep / combat-deep / combat-deep-2 modules: T2B.10,
    J13.1, J13.1a, J13.2, J15.1 and J15.3 are taken, so this module
    uses the free beats around them.
  - Three of these are overlays on non-combat beats, by design:
    R01a is a dialogue beat (the call), J13.3 is a timed dialogue
    beat (the knife), J15.3a is a dialogue beat (Ava's last call).
    The encounter is the patrol the player must not attract while
    the beat runs; being seen resets the beat, never a death. The
    notes say so explicitly.
  - Everything here is pure Python director logic. The Blueprint /
    animation gaps are named in Docs/combat-deep.md and in each
    encounter note: no weapon Blueprint, no firing animation, no
    NPC perception AI — the director's Firefight / Detection are
    the playable stand-ins until Hunter builds those on his laptop.

    python3 -m echo_kit.combat_deep3  # validate offline, print the table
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
# plus the map bounds each table owns. combat_deep2 only needed
# Josh beats; this pass reaches ch. 2 and ch. 6b, so it needs all
# three.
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
    # R01 — come home, 11 PM, ch. 2. The house is dark and the
    # burglars are still sweeping it. Rivers slips room to room
    # in the dark; being seen resets to the front door, never a
    # death. Isabella's death is the fixed point the beat's own
    # text holds off-screen — this encounter never stages it.
    "CE3_ch2_home_dark": {
        "beat": "R01", "map": "L_Intro_RiversHome", "chapter": "2",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Sofa", "Cover_Doorframe"],
        "detection": {"range_cm": 1600, "cone_deg": 55,
                      "note": "The dark shortens sight to 1600 cm; "
                              "a burglar sweeps each room on Normal+, "
                              "two sweep on Hard."},
        "checkpoint": "R01",
        "note": "Stealth variant: the dark house — slip room to room "
                "while the burglars sweep it. Being seen resets to "
                "the front door, never a death. Isabella's death is "
                "the fixed point and is never staged here; the "
                "encounter is the approach, not the murder. "
                "Blueprint gap: no NPC perception AI yet — the "
                "director's Detection zone is the stand-in.",
        "barks": [("Rivers", "Dark. Stay in it.")],
    },
    # R01a — the call, ch. 2. A dialogue beat with a stealth
    # overlay: Rivers calls Detective Okafor while a burglar
    # sweeps the hall below. Whisper, stay out of the sweep;
    # being heard resets the call, never a death.
    "CE3_ch2_the_call": {
        "beat": "R01a", "map": "L_Intro_RiversHome", "chapter": "2",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Doorframe", "Cover_KitchenCounter"],
        "detection": {"range_cm": 1600, "cone_deg": 55,
                      "note": "One burglar sweeps the hall on "
                              "Normal+; on Story the hall is empty "
                              "and the call is free."},
        "checkpoint": "R01a",
        "note": "Stealth overlay on a dialogue beat: the call — "
                "Rivers phones Okafor while a burglar sweeps the "
                "hall below. Being heard resets the call, never a "
                "death. The choice of how much to tell him is the "
                "beat's own; the encounter is the pressure on top "
                "of it. Blueprint gap: no NPC perception AI yet.",
        "barks": [("Okafor", "Keep your voice down. Are you alone in there?")],
    },
    # T2B.3 — the rooftop chase, ch. 6b. Rivers (1978) chases the
    # arsonist across the rooftops; the lookout corners him at
    # the third roof and the chase becomes a firefight.
    "CE3_ch6b_rooftop_chase": {
        "beat": "T2B.3", "map": "L_Trial2_Riverside1978", "chapter": "6b",
        "kind": "stealth_to_firefight", "shooter": "rivers",
        "weapon": "rivers_pistol",
        "waves": {"story": [1], "normal": [1, 1], "hard": [2, 1]},
        "spider_sweep": None,
        "cover": ["Cover_Chimney", "Cover_WaterTank"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The lookout watches the third roof; "
                              "on Hard a second lookout watches the "
                              "second roof too."},
        "checkpoint": "T2B.3",
        "note": "Stealth-to-firefight: the rooftop chase — stay out "
                "of the lookout's cone across the first two roofs, "
                "then the third roof is a firefight (Rivers' "
                "pistol, 6 rounds; the Hard waves total 3 enemies, "
                "so it is winnable on every difficulty). Being seen "
                "early resets to the first roof, never a death. "
                "Blueprint gap: no weapon Blueprint or firing "
                "animation yet.",
        "barks": [("Rivers", "He is ahead of me. Third roof — I can see him.")],
    },
    # T2B.6b — the second can, ch. 6b. The hall, in smoke: a
    # second can sits under the stairs and the arsonist is still
    # in the hall. Take it quietly.
    "CE3_ch6b_second_can": {
        "beat": "T2B.6b", "map": "L_Trial2_Riverside1978", "chapter": "6b",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Stairwell", "Cover_TenantDoor"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "Smoke shortens sight to 1800 cm; the "
                              "arsonist crosses the hall on Normal+, "
                              "twice on Hard."},
        "checkpoint": "T2B.6b",
        "note": "Stealth variant: the second can — take it from "
                "under the stairs while the arsonist is still in "
                "the hall. The smoke is cover that moves; being "
                "seen resets to the hall door, never a death. The "
                "child-first choice of T2B.6 is the beat's own and "
                "is untouched here. Blueprint gap: no NPC "
                "perception AI yet.",
        "barks": [("Rivers", "Second can. Under the stairs. Quiet.")],
    },
    # J10.4 — the PIT flip, ch. 10. The escort's gunner fires —
    # clear him, then PIT, slow motion. The beat's own trigger
    # fires as squad, so the encounter shoots as squad.
    "CE3_ch10_pit_flip": {
        "beat": "J10.4", "map": "L_Josh_Riverside", "chapter": "10",
        "kind": "firefight", "shooter": "squad",
        "weapon": "squad_rifle",
        "waves": {"story": [1], "normal": [1, 1], "hard": [2, 1]},
        "spider_sweep": None,
        "cover": ["Cover_Car", "Cover_Wall"],
        "detection": None,
        "checkpoint": "J10.4",
        "note": "Firefight variant: the PIT flip — clear the "
                "escort's gunner, then PIT, slow motion. The squad "
                "rifle's 30 rounds cover the Hard waves (3 "
                "enemies) with room to spare, so this one is "
                "winnable on every difficulty. Blueprint gap: no "
                "weapon Blueprint or firing animation yet.",
        "barks": [("Dylan", "Gunner, on the escort — clear him first!")],
    },
    # J10.7 — helicopter cover, ch. 10. The helicopter walks fire
    # ahead of Josh to the gates: stay in the cover shadow as the
    # spotlight sweeps, move between sweeps.
    "CE3_ch10_heli_cover": {
        "beat": "J10.7", "map": "L_Josh_Riverside", "chapter": "10",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Dumpster", "Cover_Wall"],
        "detection": {"range_cm": 2200, "cone_deg": 60,
                      "note": "The helicopter spotlight is a wide "
                              "cone (2200 cm, 60 deg); it sweeps the "
                              "yard on Normal+, twice as fast on "
                              "Hard."},
        "checkpoint": "J10.7",
        "note": "Stealth variant: helicopter cover — the spotlight "
                "walks fire ahead of Josh to the gates. Stay in the "
                "cover shadow and move between sweeps; being lit "
                "resets to the yard gate, never a death. Blueprint "
                "gap: no NPC perception AI yet — the director's "
                "Detection zone is the stand-in.",
        "barks": [("Charlie", "Spotlight — down. Move when it passes.")],
    },
    # J13.3 — the knife, ch. 13. A timed dialogue beat (10 s) with
    # a stealth overlay: the FAR leader holds a knife to Josh's
    # throat while a squad patrol closes in. Talk, and do not let
    # the patrol see the talk. Being seen breaks the talk and
    # resets the beat (retry, not death); the timed answer is the
    # beat's own.
    "CE3_ch13_knife_talk": {
        "beat": "J13.3", "map": "L_Josh_FAR", "chapter": "13",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Crate", "Cover_Shelf"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A squad patrol closes on the talk; "
                              "on Hard the patrol is two, and the "
                              "10 s timer runs at 7.5 s."},
        "checkpoint": "J13.3",
        "note": "Stealth overlay on a timed dialogue beat: the "
                "knife — talk while a patrol closes in. Being seen "
                "breaks the talk and resets the beat, never a "
                "death. The 10 s answer (7.5 s on Hard) is the "
                "beat's own; the encounter is the pressure on top "
                "of it. Blueprint gap: no NPC perception AI yet.",
        "barks": [("FAR Leader", "Talk. Slowly. And do not look at them.")],
    },
    # J15.2 — the keycard, ch. 15. The guard room: grab the
    # keycard while the guard patrols it, Ava guiding on comms.
    # "Ava calls 'now'" is the beat's own trigger.
    "CE3_ch15_keycard_lift": {
        "beat": "J15.2", "map": "L_Josh_Campus", "chapter": "15",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Desk", "Cover_Cabinet"],
        "detection": {"range_cm": 2000, "cone_deg": 55,
                      "note": "The guard patrols the guard room; a "
                              "second guard joins the corridor on "
                              "Hard."},
        "checkpoint": "J15.2",
        "note": "Stealth variant: the keycard lift — grab the "
                "keycard while the guard patrols the guard room, "
                "Ava calling 'now' on comms. Being seen resets to "
                "the guard-room door, never a death. Blueprint gap: "
                "no NPC perception AI yet — the director's "
                "Detection zone is the stand-in.",
        "barks": [("Ava", "Now. The guard turns — go.")],
    },
    # J15.3a — Ava's last call, ch. 15. A dialogue beat with a
    # stealth overlay: Ava is on comms, and a guard patrol sweeps
    # the hall outside. Stay hidden while she talks; being seen
    # breaks the call and resets the beat, never a death. J15.4
    # follows this beat — the encounter never touches it.
    "CE3_ch15_last_call": {
        "beat": "J15.3a", "map": "L_Josh_Campus", "chapter": "15",
        "kind": "stealth", "shooter": None, "weapon": None,
        "waves": {"story": [], "normal": [], "hard": []},
        "spider_sweep": None,
        "cover": ["Cover_Pillar", "Cover_Crate"],
        "detection": {"range_cm": 1800, "cone_deg": 55,
                      "note": "A guard patrol sweeps the hall "
                              "outside on Normal+; on Story the hall "
                              "is empty and the call is free."},
        "checkpoint": "J15.3a",
        "note": "Stealth overlay on a dialogue beat: Ava's last "
                "call — stay hidden while she talks. Being seen "
                "breaks the call and resets the beat, never a "
                "death. J15.4 (Ava's death, the fixed point) "
                "follows this beat and is never touched here. "
                "Blueprint gap: no NPC perception AI yet.",
        "barks": [("Ava", "Josh. Listen. If this goes quiet —")],
    },
}

# Beats an encounter must never touch: fixed points, not fights.
FORBIDDEN_BEATS = ("J15.4", "J08.4")

# Beats already covered by the systems-deep / combat-deep /
# combat-deep-2 modules — this module must not duplicate them
# (one encounter per beat per module is enforced below;
# cross-module duplicates would double the same fight in
# chapter select).
TAKEN_BEATS = ("J13.1", "J13.1a", "J13.2", "J15.1", "J15.3",
               "J08.1", "J08.7", "J11.2", "J11B.6", "J15.1", "J16.3",
               "J16.1", "J09.4", "J12.1", "J14.2", "J14.3", "J17.1",
               "J19.1", "J19.3", "T2B.10", "J16.1a", "J16.2",
               "A4B.2", "H3B.6", "J9B.1a", "T3B.9", "J18.3")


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


def validate_combat_deep3():
    """Offline checks for the 9 encounters. Returns a list of errors."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    check(len(ENCOUNTERS) == 9,
          "combat deep 3 has %d encounters, expected 9" % len(ENCOUNTERS))
    chapters = sorted(set(e["chapter"] for e in ENCOUNTERS.values()))
    check(chapters == ["10", "13", "15", "2", "6b"],
          "encounters cover chapters %s, expected 2 / 6b / 10 / 13 / 15"
          % chapters)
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
              "systems-deep / combat-deep / combat-deep-2" % (eid, enc["beat"]))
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
              "beat %s has %d combat-deep-3 encounters, expected 1"
              % (bid, len(encounter_for_beat(bid))))
    # No new beat duplicates any earlier module's encounter.
    for eid, enc in ENCOUNTERS.items():
        check(enc["beat"] not in TAKEN_BEATS,
              "encounter %s duplicates taken beat %s" % (eid, enc["beat"]))
    return errors


def main():
    print("== combat deepening 3: 9 encounters, ch. 2 / 6b / 10 / 13 / 15 ==")
    errors = validate_combat_deep3()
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
          "combat-deep / combat-deep-2, weapons wired, difficulty tuned")
    return 0


if __name__ == "__main__":
    sys.exit(main())
