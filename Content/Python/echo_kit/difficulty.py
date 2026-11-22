"""ECHO difficulty modes — Story / Normal / Hard, one table.

There was no difficulty.py before this sprint: the multipliers lived
in accessibility.DIFFICULTY as story / standard / hard, and each
combat module re-derived its tuned values from them. This module is
the single home for difficulty, in the names the menus show the
player — Story, Normal, Hard — with concrete modifiers for every
system that scales:

  enemy_health_mult   enemy HP (base 100, combat.ENEMY_HEALTH)
  enemy_damage_mult   enemy damage (base 50, the squad operative)
  detection_range_mult  sight range (base 2000 cm)
  detection_rate_mult   suspicion %/s (base 45)
  ammo_mult             rounds carried (base: the shooter's ammo)
  timed_seconds_mult    timed dialogue / puzzle seconds (floor 5 s)
  spider_sweep_mult     spider laser sweep seconds (base 8 s)
  grip_drain_mult       traversal grip drain

"Normal" is the same mode the rest of the code calls "standard":
mode_for() accepts both names, so no existing module moves. The
shared multipliers are pinned equal to accessibility.DIFFICULTY —
validate_difficulty() fails if they ever drift apart, so there is
exactly one source of truth per tunable and two spellings of one
mode name, not two tunables.

ENCOUNTER_BALANCE (combat deepening 4) adds per-kind, per-mode
balance notes the encounter modules are tuned against — the
firefight Hard note states the ammo floor (Hard rounds must
cover Hard enemies, 1 round per enemy minimum).

    python3 -m echo_kit.difficulty  # validate offline, print the table
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import accessibility as ACC
from echo_kit import combat as CB

# The names the menus show. "standard" is kept as an alias for
# "normal" only — every new call site uses the menu names.
MODES = ("story", "normal", "hard")
ALIASES = {"standard": "normal"}

DIFFICULTY_MODES = {
    "story": {
        "enemy_health_mult": 0.75, "enemy_damage_mult": 0.6,
        "detection_range_mult": 0.8, "detection_rate_mult": 0.6,
        "ammo_mult": 2.0, "timed_seconds_mult": 1.5,
        "spider_sweep_mult": 1.5, "grip_drain_mult": 0.6,
        "shake_mult": 0.5,
        "note": "Story: the game is a story. Enemies are softer and "
                "hit softer, stealth is forgiving, timers give you "
                "half as long again, and you carry twice the ammo."},
    "normal": {
        "enemy_health_mult": 1.0, "enemy_damage_mult": 1.0,
        "detection_range_mult": 1.0, "detection_rate_mult": 1.0,
        "ammo_mult": 1.0, "timed_seconds_mult": 1.0,
        "spider_sweep_mult": 1.0, "grip_drain_mult": 1.0,
        "shake_mult": 1.0,
        "note": "Normal: the base tunables, as the directors were "
                "written. This is the mode the game is balanced for."},
    "hard": {
        "enemy_health_mult": 1.25, "enemy_damage_mult": 1.4,
        "detection_range_mult": 1.1, "detection_rate_mult": 1.4,
        "ammo_mult": 0.75, "timed_seconds_mult": 0.75,
        "spider_sweep_mult": 0.75, "grip_drain_mult": 1.4,
        "shake_mult": 1.0,
        "note": "Hard: enemies take a quarter more damage to drop "
                "and hit 40% harder, suspicion runs 40% faster, "
                "timers run a quarter short, and ammo is scarce. "
                "Timed beats never go below 5 s."},
}

# Keys this module shares with accessibility.DIFFICULTY, and the
# accessibility key each one pins to. The validator checks equality,
# so a tuning change in one place cannot silently diverge.
SHARED_KEYS = {
    "detection_rate_mult": "suspicion_rate_mult",
    "ammo_mult": "ammo_mult",
    "timed_seconds_mult": "timed_seconds_mult",
    "spider_sweep_mult": "spider_sweep_mult",
    "grip_drain_mult": "grip_drain_mult",
    "detection_range_mult": "detection_range_mult",
    "shake_mult": "shake_mult",
}


# Encounter balance notes (combat deepening 4, Nov 21; stealth kind
# added in combat deepening 5, Nov 22): per-kind, per-mode
# guidance the encounter modules are tuned against, in words a
# playtester can check in PIE. Three kinds, three modes each.
# The firefight Hard note states the ammo floor the deep-4
# validator enforces: a firefight's Hard rounds must cover its
# Hard enemy count (1 round per enemy minimum). That is a floor,
# not a shooting-only win — with 34 dmg a pistol needs 3 hits to
# drop a 100 HP enemy, so when ammo runs out the director offers
# duck / run / hide, per the Firefight rule in combat.py. The
# stealth Hard note states the floor does NOT apply there: a
# stealth encounter has no firefight, so there is nothing to
# cover, and being seen only resets the beat.
ENCOUNTER_BALANCE = {
    "firefight": {
        "story": "Story: enemy HP 75, so Josh's pistol (34 dmg) "
                 "drops one in 3 hits and the squad rifle (50 dmg) "
                 "in 2; ammo x2.0, so a 3-enemy wave list is "
                 "comfortable. The fight is still won by cover, "
                 "not by spraying.",
        "normal": "Normal: the mode the encounters are balanced "
                  "for — enemy HP 100, damage 50; Josh's pistol "
                  "needs 3 hits per enemy, the squad rifle 2, "
                  "the FAR rifle 3. Ammo as listed on the weapon.",
        "hard": "Hard: enemy HP 125, damage 70 — Josh's pistol "
                "needs 4 hits per enemy and Hard ammo is x0.75, "
                "so a firefight's Hard rounds must cover its Hard "
                "enemy count (1 round per enemy minimum); when "
                "ammo runs out the director offers duck / run / "
                "hide, never a death.",
    },
    "stealth_to_firefight": {
        "story": "Story: the stealth half is forgiving — detection "
                 "1600 cm, suspicion 27 %/s — and the firefight "
                 "half opens with the full Story ammo (x2.0). "
                 "Being seen early resets to the first roof or "
                 "car, never a death.",
        "normal": "Normal: the mode the encounters are balanced "
                  "for — detection 2000 cm, suspicion 45 %/s, "
                  "then the firefight on the weapon's listed ammo. "
                  "The stealth half and the firefight half are "
                  "one encounter, one checkpoint.",
        "hard": "Hard: detection 2200 cm, suspicion 63 %/s, and "
                "the firefight half runs on x0.75 ammo — so the "
                "Hard ammo floor applies here too (Hard rounds "
                ">= Hard enemies), and the director offers duck / "
                "run / hide when the rounds run out.",
    },
    "stealth": {
        "story": "Story: the stealth half is forgiving — detection "
                 "1600 cm, suspicion 27 %/s — and on Story the "
                 "patrol is often empty, so a puzzle, a dialogue "
                 "or a hold can be played free. Being seen resets "
                 "the beat, never a death.",
        "normal": "Normal: the mode the encounters are balanced "
                  "for — detection 2000 cm, suspicion 45 %/s, one "
                  "patrol on the beat. The encounter is pressure "
                  "on a puzzle, a dialogue or a hold, never a "
                  "second fight.",
        "hard": "Hard: detection 2200 cm, suspicion 63 %/s, and a "
                "second guard holds the far door — so the Hard "
                "ammo floor does not apply here (there is no "
                "firefight), and being seen still only resets the "
                "beat, never a death.",
    },
}


# Weapon balance notes (combat deepening 6, Nov 22): per-weapon,
# per-mode guidance for the two new weapons, in words a playtester
# can check in PIE. The shotgun note states the ammo floor in its
# own terms: 3 Hard shells against 125 HP enemies is one enemy's
# worth (3 hits at 55 dmg), so the floor binds and the director
# offers duck / run / hide after that, never a death. The lockpick
# note states the tool has no combat effect on any mode — it
# cannot kill, so the floor does not apply to it at all.
WEAPON_BALANCE = {
    "far_shotgun": {
        "story": "Story: 8 shells, 55 damage — a Normal enemy "
                 "drops in 2 hits, a Story enemy (75 HP) in 2, "
                 "so the shotgun is generous at close range and "
                 "the fight is still won by cover, not spraying.",
        "normal": "Normal: the mode the weapon is balanced for — "
                  "4 shells, 55 damage, 600 cm range. A Normal "
                  "enemy (100 HP) drops in 2 hits; the range is "
                  "the limit, not the ammo.",
        "hard": "Hard: 3 shells, 55 damage — a Hard enemy (125 "
                "HP) takes 3 hits, so 3 Hard shells are one "
                "enemy's worth and the Hard ammo floor binds; "
                "when the shells run out the director offers duck "
                "/ run / hide, never a death.",
    },
    "lockpick_set": {
        "story": "Story: a tool, not a weapon — it cannot kill. "
                 "Its picks open a locked grate or service door "
                 "as a 3 s hold, and the ammo floor does not apply "
                 "to it on any mode.",
        "normal": "Normal: a tool, not a weapon — it cannot kill. "
                  "Its picks open a locked grate or service door "
                  "as a 3 s hold, and the ammo floor does not apply "
                  "to it on any mode.",
        "hard": "Hard: a tool, not a weapon — it cannot kill. "
                "Its picks open a locked grate or service door "
                "as a 3 s hold, and the ammo floor does not apply "
                "to it on any mode.",
    },
    "firemans_axe": {
        "story": "Story: melee, never runs out — 35 damage, three "
                 "swings to drop a Story enemy (75 HP) in 3, so "
                 "the axe is a last resort even on Story, and the "
                 "ammo floor does not apply to it on any mode.",
        "normal": "Normal: the mode the weapon is balanced for — "
                  "35 damage, 150 cm, never runs out. A Normal "
                  "enemy (100 HP) takes 3 swings; the range is the "
                  "limit, not the ammo, and the fight is won by "
                  "cover, not by swinging.",
        "hard": "Hard: 35 damage — a Hard enemy (125 HP) takes 4 "
                "swings, so the axe is one enemy's worth of work "
                "and then some; the ammo floor does not apply (a "
                "melee weapon never runs out), and when the swings "
                "run out the director offers duck / run / hide, "
                "never a death.",
    },
}


def weapon_balance_note(weapon_id, mode):
    """The balance note for one weapon on one mode.

    Unknown weapons and modes raise — a typo must fail loudly, not
    silently play Normal guidance.
    """
    if weapon_id not in WEAPON_BALANCE:
        raise ValueError("unknown weapon %r (try: %s)"
                         % (weapon_id, ", ".join(WEAPON_BALANCE)))
    return WEAPON_BALANCE[weapon_id][mode_for(mode)]


def balance_note(kind, mode):
    """The balance note for one encounter kind on one mode.

    Unknown kinds and modes raise — a typo must fail loudly, not
    silently play Normal guidance.
    """
    if kind not in ENCOUNTER_BALANCE:
        raise ValueError("unknown encounter kind %r (try: %s)"
                         % (kind, ", ".join(ENCOUNTER_BALANCE)))
    return ENCOUNTER_BALANCE[kind][mode_for(mode)]


def mode_for(name):
    """Canonical mode name for a menu name or a legacy name.

    "standard" (the name the rest of the code uses) is "normal".
    Anything else unknown raises — a typo must fail loudly, not
    silently play Normal.
    """
    name = str(name).lower()
    name = ALIASES.get(name, name)
    if name not in DIFFICULTY_MODES:
        raise ValueError("unknown difficulty %r (try: story, normal, hard)"
                         % name)
    return name


def effective_enemy_health(mode, base=CB.ENEMY_HEALTH):
    """Enemy HP on a mode. Story 75, Normal 100, Hard 125."""
    return round(float(base) * DIFFICULTY_MODES[mode_for(mode)][
        "enemy_health_mult"], 1)


def effective_enemy_damage(mode, base=CB.SHOOTERS["squad"]["damage"]):
    """Enemy damage per hit on a mode. Story 30, Normal 50, Hard 70."""
    return round(float(base) * DIFFICULTY_MODES[mode_for(mode)][
        "enemy_damage_mult"], 1)


def effective_detection_range(mode, base=CB.DETECTION_RANGE):
    """Sight range on a mode. Story 1600, Normal 2000, Hard 2200."""
    return round(float(base) * DIFFICULTY_MODES[mode_for(mode)][
        "detection_range_mult"])


def effective_suspicion_rate(mode, base=CB.SUSPICION_RATE):
    """Suspicion %/s on a mode. Story 27, Normal 45, Hard 63."""
    return round(float(base) * DIFFICULTY_MODES[mode_for(mode)][
        "detection_rate_mult"], 1)


def effective_ammo(mode, base_ammo):
    """Rounds carried on a mode, floored at 1. Story doubles, Hard
    cuts to three quarters."""
    return max(1, int(base_ammo * DIFFICULTY_MODES[mode_for(mode)][
        "ammo_mult"]))


def effective_timed_seconds(mode, base_seconds):
    """Timed-beat seconds on a mode. Never below 5 s, so Hard never
    makes a timed dialogue unanswerable."""
    scaled = base_seconds * DIFFICULTY_MODES[mode_for(mode)][
        "timed_seconds_mult"]
    return max(ACC.MIN_TIMED_SECONDS, round(scaled, 1))


def validate_difficulty():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    check(tuple(DIFFICULTY_MODES.keys()) == MODES,
          "difficulty modes are %r, expected story / normal / hard"
          % (tuple(DIFFICULTY_MODES.keys()),))
    # Shared multipliers pin to accessibility.DIFFICULTY exactly:
    # "normal" here is "standard" there, same values.
    for mode in MODES:
        acc_key = "standard" if mode == "normal" else mode
        for mine, theirs in SHARED_KEYS.items():
            check(DIFFICULTY_MODES[mode][mine] ==
                  ACC.DIFFICULTY[acc_key][theirs],
                  "difficulty %s %s is %s, accessibility %s is %s"
                  % (mode, mine, DIFFICULTY_MODES[mode][mine],
                     theirs, ACC.DIFFICULTY[acc_key][theirs]))
    # Ordering: Story easiest, Hard hardest, on every scaling key.
    for key in ("enemy_health_mult", "enemy_damage_mult",
                "detection_range_mult", "detection_rate_mult",
                "grip_drain_mult"):
        vals = [DIFFICULTY_MODES[m][key] for m in MODES]
        check(vals == sorted(vals) and len(set(vals)) == 3,
              "difficulty %s is not strictly increasing: %s" % (key, vals))
    for key in ("ammo_mult", "timed_seconds_mult", "spider_sweep_mult"):
        vals = [DIFFICULTY_MODES[m][key] for m in MODES]
        check(vals == sorted(vals, reverse=True) and len(set(vals)) == 3,
              "difficulty %s is not strictly decreasing: %s" % (key, vals))
    # Concrete numbers the menus and the QA cases quote.
    check(effective_enemy_health("story") == 75.0, "story enemy HP is %s, expected 75" % effective_enemy_health("story"))
    check(effective_enemy_health("hard") == 125.0, "hard enemy HP is %s, expected 125" % effective_enemy_health("hard"))
    check(effective_enemy_damage("story") == 30.0, "story enemy damage is %s, expected 30" % effective_enemy_damage("story"))
    check(effective_enemy_damage("hard") == 70.0, "hard enemy damage is %s, expected 70" % effective_enemy_damage("hard"))
    check(effective_detection_range("story") == 1600, "story detection range is %s, expected 1600" % effective_detection_range("story"))
    check(effective_suspicion_rate("hard") == 63.0, "hard suspicion is %s, expected 63" % effective_suspicion_rate("hard"))
    check(effective_ammo("story", 6) == 12, "story ammo for 6 base is %s, expected 12" % effective_ammo("story", 6))
    check(effective_ammo("hard", 6) == 4, "hard ammo for 6 base is %s, expected 4" % effective_ammo("hard", 6))
    check(effective_timed_seconds("hard", 10.0) == 7.5, "hard timed 10 s is %s, expected 7.5" % effective_timed_seconds("hard", 10.0))
    check(effective_timed_seconds("hard", 5.0) == 5.0, "hard timed 5 s is %s, expected 5 (floor)" % effective_timed_seconds("hard", 5.0))
    check(mode_for("standard") == "normal", "mode_for('standard') is %r, expected 'normal'" % mode_for("standard"))
    try:
        mode_for("impossible")
        errors.append("mode_for accepted an unknown difficulty")
    except ValueError:
        pass
    # Encounter balance notes: three kinds, all three modes, each a
    # usable note, and the accessor refuses unknown kinds/modes.
    check(set(ENCOUNTER_BALANCE.keys()) == {"firefight", "stealth_to_firefight", "stealth"},
          "balance notes cover %s, expected firefight / stealth_to_firefight / stealth"
          % sorted(ENCOUNTER_BALANCE.keys()))
    for kind, notes in ENCOUNTER_BALANCE.items():
        check(set(notes.keys()) == set(MODES),
              "balance notes for %s cover %s, expected story / normal / hard"
              % (kind, sorted(notes.keys())))
        for mode, note in notes.items():
            check(note and len(note) > 40,
                  "balance note %s / %s is not a usable note" % (kind, mode))
    check("1 round per enemy" in ENCOUNTER_BALANCE["firefight"]["hard"],
          "firefight hard note does not state the ammo floor")
    check("1 round per enemy" in ENCOUNTER_BALANCE["stealth_to_firefight"]["hard"]
          or "Hard rounds" in ENCOUNTER_BALANCE["stealth_to_firefight"]["hard"],
          "stealth-to-firefight hard note does not state the ammo floor")
    check("does not apply" in ENCOUNTER_BALANCE["stealth"]["hard"],
          "stealth hard note does not state the ammo floor does not apply")
    try:
        balance_note("spider", "normal")
        errors.append("balance_note accepted an unknown encounter kind")
    except ValueError:
        pass
    try:
        balance_note("firefight", "impossible")
        errors.append("balance_note accepted an unknown difficulty")
    except ValueError:
        pass
    # Weapon balance notes: the two deep-6 weapons plus the deep-7
    # axe, all three modes, each a usable note, and the accessor
    # refuses unknown weapons/modes.
    check(set(WEAPON_BALANCE.keys()) == {"far_shotgun", "lockpick_set",
                                         "firemans_axe"},
          "weapon balance notes cover %s, expected far_shotgun / "
          "lockpick_set / firemans_axe"
          % sorted(WEAPON_BALANCE.keys()))
    for wid, notes in WEAPON_BALANCE.items():
        check(set(notes.keys()) == set(MODES),
              "weapon balance notes for %s cover %s, expected story / normal / hard"
              % (wid, sorted(notes.keys())))
        for mode, note in notes.items():
            check(note and len(note) > 40,
                  "weapon balance note %s / %s is not a usable note" % (wid, mode))
    check("one enemy's worth" in WEAPON_BALANCE["far_shotgun"]["hard"],
          "far shotgun hard note does not state the ammo floor binds")
    check("does not apply" in WEAPON_BALANCE["lockpick_set"]["hard"],
          "lockpick set hard note does not state the ammo floor does not apply")
    check("does not apply" in WEAPON_BALANCE["firemans_axe"]["hard"],
          "fireman's axe hard note does not state the ammo floor does not apply")
    try:
        weapon_balance_note("josh_pistol", "normal")
        errors.append("weapon_balance_note accepted a weapon with no balance note")
    except ValueError:
        pass
    try:
        weapon_balance_note("far_shotgun", "impossible")
        errors.append("weapon_balance_note accepted an unknown difficulty")
    except ValueError:
        pass
    check(weapon_balance_note("far_shotgun", "standard") ==
          WEAPON_BALANCE["far_shotgun"]["normal"],
          "weapon_balance_note('far_shotgun', 'standard') is not the normal note")
    check(balance_note("firefight", "standard") ==
          ENCOUNTER_BALANCE["firefight"]["normal"],
          "balance_note('firefight', 'standard') is not the normal note")
    for mode in MODES:
        check(DIFFICULTY_MODES[mode].get("note"),
              "difficulty %s has no menu note" % mode)
    return errors


def main():
    print("== difficulty: Story / Normal / Hard ==")
    errors = validate_difficulty()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    for mode in MODES:
        print("  %-7s enemy HP %-6s dmg %-5s detect %-5s suspicion %-5s ammo x%s timed x%s"
              % (mode, effective_enemy_health(mode),
                 effective_enemy_damage(mode),
                 effective_detection_range(mode),
                 effective_suspicion_rate(mode),
                 DIFFICULTY_MODES[mode]["ammo_mult"],
                 DIFFICULTY_MODES[mode]["timed_seconds_mult"]))
    print("PASSED: 3 modes, shared multipliers pinned to accessibility, "
          "ordering strict, timed floor 5 s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
