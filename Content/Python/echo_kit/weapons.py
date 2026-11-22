"""ECHO weapons + tools — the registry the combat modules draw from.

There was no weapons.py before this sprint: combat.py had shooter
profiles (aim + ammo + damage) but no weapon objects — no damage /
range / ammo / unlock per weapon, and no tools at all. This module
is the registry, in two halves:

  Registry (existing profiles, made explicit): the three firearms
  the directors already hand out — Josh's pistol, the squad rifle,
  Rivers' pistol — with the same damage / ammo the shooter profiles
  already use, so nothing already tuned moves.

  New (11): the FAR rifle, the flare gun, the crowbar, and the
  smoke canister (combat deepening 3), plus the Death Squad
  pistol and the flashlight (combat deepening 4), plus the squad
  knife and the binoculars (combat deepening 5), plus the FAR
  shotgun and the lockpick set (combat deepening 6), plus the
  fireman's axe (combat deepening 7). Six are
  firearms, three are melee, five are tools — tools do 0 damage and are for
  distraction, cover and light, not for killing. Every weapon
  names its unlock: the beat where the player gets it, so the
  validator can check the beat exists and chapter select can
  gate it.

Rules:
  - A firearm's damage matches its shooter's profile where it has
    one (squad rifle 50 = squad, Rivers' pistol 50 = rivers,
    Josh's pistol 34 = josh). A weapon never silently re-tunes a
    profile the combat modules already balance on.
  - Tools have damage 0 and kind "tool"; melee has range <= 300 cm.
  - Ammo None means infinite (the crowbar never runs out).
  - Unlock beats must exist in the intro / trials / Josh beat
    tables, so a weapon can never be gated behind a beat that was
    cut.
  - Nothing here stages a kill the story forbids: the flare gun
    and the smoke canister cannot kill, and no weapon is ever
    offered on a fixed-point beat.

    python3 -m echo_kit.weapons  # validate offline, print the table
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import combat as CB
from echo_kit import difficulty as DF
from echo_kit import intro_beats as IB
from echo_kit import josh_beats as JB
from echo_kit import trials_beats as TB

WEAPON_KINDS = ("firearm", "melee", "tool")

# weapon: label, kind, damage, range_cm, ammo (None = infinite),
# shooter (combat.SHOOTERS key, or None for a tool nobody aims),
# unlock beat, unlock text, note.
WEAPONS = {
    # --- registry: firearms the directors already hand out -----------
    "josh_pistol": {
        "label": "Josh's pistol", "kind": "firearm", "damage": 34.0,
        "range_cm": 1200, "ammo": 6, "shooter": "josh",
        "unlock": "J08.1",
        "unlock_text": "Ch. 8, the breach — Josh's sidearm, the "
                       "6-round pistol the directors already give him.",
        "note": "Registry, not new: damage 34 and ammo 6 are the "
                "josh shooter profile, unchanged. Untrained aim, "
                "scarce ammo — the fight is won by cover, not by "
                "spraying.",
    },
    "squad_rifle": {
        "label": "Death Squad rifle", "kind": "firearm", "damage": 50.0,
        "range_cm": 2400, "ammo": 30, "shooter": "squad",
        "unlock": "J08.1",
        "unlock_text": "Ch. 8, the breach — carried by the squad; "
                       "Josh fires it from the escort in ch. 10.",
        "note": "Registry, not new: damage 50 and ammo 30 are the "
                "squad shooter profile, unchanged. The escort "
                "gunner in ch. 10 fires it; the PIT flip clears him.",
    },
    "rivers_pistol": {
        "label": "Rivers' pistol", "kind": "firearm", "damage": 50.0,
        "range_cm": 1200, "ammo": 6, "shooter": "rivers",
        "unlock": "J08.7",
        "unlock_text": "Ch. 8, the ambush — Rivers' own pistol, the "
                       "one he carries through the altered timeline.",
        "note": "Registry, not new: damage 50 and ammo 6 are the "
                "rivers shooter profile, unchanged. In Trial 2 "
                "(1978) Rivers carries it on the rooftop chase.",
    },
    # --- new: 4 weapons / tools --------------------------------------
    "far_rifle": {
        "label": "FAR rifle", "kind": "firearm", "damage": 40.0,
        "range_cm": 2400, "ammo": 12, "shooter": "josh",
        "unlock": "J13.1a",
        "unlock_text": "Ch. 13, the last stand — the FAR Leader "
                       "hands it over as the line falls back.",
        "note": "NEW: the first rifle Josh owns outright. 40 damage "
                "sits between his pistol (34) and a squad rifle "
                "(50): a resistance weapon, not a military one. "
                "12 rounds, so a Hard firefight with it is winnable "
                "without ducking every wave.",
    },
    "flare_gun": {
        "label": "Flare gun", "kind": "tool", "damage": 0.0,
        "range_cm": 1500, "ammo": 3, "shooter": "josh",
        "unlock": "J09.4",
        "unlock_text": "Ch. 9, the textbook — found in the Riverside "
                       "school caretaker's locker.",
        "note": "NEW: a tool, not a weapon — it cannot kill. Firing "
                "a flare pulls a patrol toward the light and away "
                "from Josh, for one crossing. 3 flares; once they "
                "are gone, stealth is the only way through.",
    },
    "crowbar": {
        "label": "Crowbar", "kind": "melee", "damage": 30.0,
        "range_cm": 150, "ammo": None, "shooter": "josh",
        "unlock": "J11.2",
        "unlock_text": "Ch. 11, the sewer rehearsal — pried from a "
                       "junction crate on the route.",
        "note": "NEW: melee, arm's reach only (150 cm), never runs "
                "out. 30 damage — three swings to drop an operative, "
                "so it is a last resort, not a loadout. It also "
                "opens the sewer grates the traversal routes use.",
    },
    "smoke_canister": {
        "label": "Smoke canister", "kind": "tool", "damage": 0.0,
        "range_cm": 800, "ammo": 2, "shooter": "josh",
        "unlock": "J13.2",
        "unlock_text": "Ch. 13, the smoke escape — pocketed from a "
                       "FAR crate on the way out.",
        "note": "NEW: a tool, not a weapon — it cannot kill. Popping "
                "one drops every sight line in the room to 800 cm "
                "for the crossing, the same smoke the J13.2 beat "
                "already plays with. 2 canisters.",
    },
    # --- new in combat deepening 4 (Nov 21): 2 more ------------------
    "squad_pistol": {
        "label": "Death Squad pistol", "kind": "firearm", "damage": 45.0,
        "range_cm": 1500, "ammo": 8, "shooter": "josh",
        "unlock": "J14.4",
        "unlock_text": "Ch. 14, the manhole peek — lifted from a "
                       "downed squad operative at the sewer mouth.",
        "note": "NEW: a captured Death Squad sidearm. 45 damage "
                "sits between Josh's pistol (34) and a squad rifle "
                "(50): a military pistol in untrained hands. "
                "8 rounds — 16 on Story, 6 on Hard, so a Hard "
                "firefight with it is won by cover, not spraying.",
    },
    "flashlight": {
        "label": "Flashlight", "kind": "tool", "damage": 0.0,
        "range_cm": 1000, "ammo": None, "shooter": "josh",
        "unlock": "J07.2",
        "unlock_text": "Ch. 7, the photos — found in the Riverside "
                       "darkroom drawer, next to the two photos.",
        "note": "NEW: a tool, not a weapon — it cannot kill. Its "
                "beam lights dark corners so Josh can read patrol "
                "routes in the ruined street, and it is the light "
                "the J07.2 photos encounter is played by. It never "
                "runs out; it is not a weapon and never becomes one.",
    },
    # --- new in combat deepening 5 (Nov 22): 2 more ------------------
    "squad_knife": {
        "label": "Death Squad knife", "kind": "melee", "damage": 25.0,
        "range_cm": 150, "ammo": None, "shooter": "josh",
        "unlock": "J13B.1",
        "unlock_text": "Ch. 13b, the rig theft — found in the "
                       "scavenger yard, wrapped in oilcloth, a "
                       "squad knife lost in the S3 fighting.",
        "note": "NEW: melee, arm's reach only (150 cm), never runs "
                "out. 25 damage — four swings to drop an operative, "
                "so it is quieter than the crowbar and weaker than "
                "it, a last resort, not a loadout. It also cuts "
                "the rig's straps the J13B.1 beat already plays with.",
    },
    "binoculars": {
        "label": "Binoculars", "kind": "tool", "damage": 0.0,
        "range_cm": 3000, "ammo": None, "shooter": "josh",
        "unlock": "J18.2",
        "unlock_text": "Ch. 18, the shoplift — lifted from the "
                       "sporting-goods rack while Charlie distracts "
                       "the cashier, Miami 1989.",
        "note": "NEW: a tool, not a weapon — it cannot kill. Its "
                "lenses let Josh read a patrol route from 30 m out "
                "instead of walking into it, and it is the glass "
                "the J18.2 shoplift encounter is played by. It "
                "never runs out; it is not a weapon and never "
                "becomes one.",
    },
    # --- new in combat deepening 6 (Nov 22): 2 more ------------------
    "far_shotgun": {
        "label": "FAR shotgun", "kind": "firearm", "damage": 55.0,
        "range_cm": 600, "ammo": 4, "shooter": "josh",
        "unlock": "J14.1",
        "unlock_text": "Ch. 14, the march — the FAR armoury hands "
                       "it over as the crowd forms at the sewer "
                       "mouth.",
        "note": "NEW: close range only (600 cm) and 4 shells — 8 "
                "on Story, 3 on Hard. 55 damage drops a Normal "
                "enemy in 2 hits, a Hard enemy (125 HP) in 3, so "
                "3 Hard shells are one enemy's worth and the "
                "director offers duck / run / hide after that, "
                "never a death. A crowd weapon for a crowd "
                "chapter, not a loadout.",
    },
    "lockpick_set": {
        "label": "Lockpick set", "kind": "tool", "damage": 0.0,
        "range_cm": 800, "ammo": None, "shooter": "josh",
        "unlock": "J11.1",
        "unlock_text": "Ch. 11, the sewer plan — found in the "
                       "junction crate, left by the sewer guide.",
        "note": "NEW: a tool, not a weapon — it cannot kill. Its "
                "picks open the locked sewer grates and service "
                "doors the traversal routes use, so a locked door "
                "is a 3 s hold instead of a dead end. It never "
                "runs out; it is not a weapon and never becomes "
                "one.",
    },
    # --- new in combat deepening 7 (Nov 22): 1 more ------------------
    "firemans_axe": {
        "label": "Fireman's axe", "kind": "melee", "damage": 35.0,
        "range_cm": 150, "ammo": None, "shooter": "josh",
        "unlock": "J07.3",
        "unlock_text": "Ch. 7, the flickering street — pulled from "
                       "the Riverside firehouse door, where the fire "
                       "crew left it when the street changed.",
        "note": "NEW: melee, arm's reach only (150 cm), never runs "
                "out. 35 damage — three swings to drop an operative, "
                "so it is a last resort, not a loadout. It also "
                "pries the firehouse door the J07.3 beat already "
                "plays with. A tool that doubles as a weapon: it was "
                "made to open doors, not to fight, and it never "
                "becomes a loadout.",
    },
}

NEW_WEAPONS = ("far_rifle", "flare_gun", "crowbar", "smoke_canister",
               "squad_pistol", "flashlight", "squad_knife", "binoculars",
               "far_shotgun", "lockpick_set", "firemans_axe")


def weapon_for_beat(beat_id):
    """Weapons unlocked on one beat (usually none, never more than one)."""
    return [wid for wid, w in WEAPONS.items() if w["unlock"] == beat_id]


def effective_damage(weapon_id, mode):
    """Damage on a difficulty. Enemy damage scales with the mode;
    the player's weapon damage does not — the mode changes what the
    player faces, not what the player carries. Tools stay 0."""
    if weapon_id not in WEAPONS:
        raise ValueError("unknown weapon %s" % weapon_id)
    return WEAPONS[weapon_id]["damage"]


def effective_ammo(weapon_id, mode):
    """Rounds carried on a difficulty (None = infinite, unchanged)."""
    if weapon_id not in WEAPONS:
        raise ValueError("unknown weapon %s" % weapon_id)
    ammo = WEAPONS[weapon_id]["ammo"]
    if ammo is None:
        return None
    return DF.effective_ammo(mode, ammo)


def validate_weapons():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    beats = {}
    for mod in (IB, TB, JB):
        for b in mod.BEATS:
            beats[b["id"]] = b
    check(len(WEAPONS) == 14,
          "weapons registry has %d entries, expected 14 (3 registry + 11 new)"
          % len(WEAPONS))
    check(set(NEW_WEAPONS) <= set(WEAPONS),
          "new weapons %s are not all in the registry" % (NEW_WEAPONS,))
    for wid, w in WEAPONS.items():
        check(w["kind"] in WEAPON_KINDS,
              "weapon %s has kind %r, not in %s"
              % (wid, w["kind"], WEAPON_KINDS))
        check(0.0 <= w["damage"] <= 60.0,
              "weapon %s damage %s is outside 0-60" % (wid, w["damage"]))
        check(100 <= w["range_cm"] <= 3000,
              "weapon %s range %s is outside 100-3000 cm"
              % (wid, w["range_cm"]))
        check(w["ammo"] is None or w["ammo"] >= 1,
              "weapon %s ammo %s is not None or >= 1" % (wid, w["ammo"]))
        check(w["shooter"] is None or w["shooter"] in CB.SHOOTERS,
              "weapon %s shooter %r is not a combat profile"
              % (wid, w["shooter"]))
        check(w["unlock"] in beats,
              "weapon %s unlocks on beat %s, which does not exist"
              % (wid, w["unlock"]))
        check(w.get("unlock_text"),
              "weapon %s has no unlock text" % wid)
        check(w.get("note") and len(w["note"]) > 40,
              "weapon %s has no usable note" % wid)
        if w["kind"] == "tool":
            check(w["damage"] == 0.0,
                  "tool %s deals %s damage, expected 0" % (wid, w["damage"]))
        if w["kind"] == "firearm":
            check(w["damage"] > 0,
                  "firearm %s deals no damage" % wid)
        if w["kind"] == "melee":
            check(w["range_cm"] <= 300,
                  "melee %s reaches %s cm, expected <= 300"
                  % (wid, w["range_cm"]))
            check(w["ammo"] is None,
                  "melee %s has finite ammo %s, expected infinite"
                  % (wid, w["ammo"]))
        # A firearm's damage matches its shooter profile where it
        # has one: a weapon never silently re-tunes a profile.
        if w["kind"] == "firearm" and w["shooter"] is not None:
            check(w["damage"] == CB.SHOOTERS[w["shooter"]]["damage"]
                  or wid in NEW_WEAPONS,
                  "weapon %s damage %s does not match shooter %s (%s)"
                  % (wid, w["damage"], w["shooter"],
                     CB.SHOOTERS[w["shooter"]]["damage"]))
    # New weapons only: each unlocks on a different beat.
    check(len(set(WEAPONS[w]["unlock"] for w in NEW_WEAPONS)) == 11,
          "new weapons share unlock beats: %s"
          % [WEAPONS[w]["unlock"] for w in NEW_WEAPONS])
    # No weapon unlocks on a forbidden beat.
    for wid, w in WEAPONS.items():
        check(w["unlock"] not in ("J15.4", "J08.4"),
              "weapon %s unlocks on forbidden beat %s" % (wid, w["unlock"]))
    # Difficulty wiring: ammo scales, damage does not, tools stay 0.
    for wid in WEAPONS:
        for mode in DF.MODES:
            try:
                effective_ammo(wid, mode)
                effective_damage(wid, mode)
            except Exception as exc:
                errors.append("effective_* (%s, %s) failed: %s"
                              % (wid, mode, exc))
    check(effective_ammo("far_rifle", "story") == 24,
          "far rifle story ammo is %s, expected 24"
          % effective_ammo("far_rifle", "story"))
    check(effective_ammo("far_rifle", "hard") == 9,
          "far rifle hard ammo is %s, expected 9"
          % effective_ammo("far_rifle", "hard"))
    check(effective_ammo("crowbar", "hard") is None,
          "crowbar hard ammo is not infinite")
    check(effective_damage("flare_gun", "hard") == 0.0,
          "flare gun deals damage on hard")
    check(effective_ammo("squad_pistol", "story") == 16,
          "squad pistol story ammo is %s, expected 16"
          % effective_ammo("squad_pistol", "story"))
    check(effective_ammo("squad_pistol", "hard") == 6,
          "squad pistol hard ammo is %s, expected 6"
          % effective_ammo("squad_pistol", "hard"))
    check(effective_damage("squad_pistol", "hard") == 45.0,
          "squad pistol damage is %s on hard, expected 45 (damage "
          "never scales with difficulty)"
          % effective_damage("squad_pistol", "hard"))
    check(effective_ammo("flashlight", "hard") is None,
          "flashlight hard ammo is not infinite")
    check(effective_damage("flashlight", "hard") == 0.0,
          "flashlight deals damage on hard")
    check(effective_ammo("squad_knife", "hard") is None,
          "squad knife hard ammo is not infinite")
    check(effective_damage("squad_knife", "hard") == 25.0,
          "squad knife damage is %s on hard, expected 25 (damage "
          "never scales with difficulty)"
          % effective_damage("squad_knife", "hard"))
    check(effective_ammo("binoculars", "hard") is None,
          "binoculars hard ammo is not infinite")
    check(effective_damage("binoculars", "hard") == 0.0,
          "binoculars deal damage on hard")
    check(effective_ammo("far_shotgun", "story") == 8,
          "far shotgun story ammo is %s, expected 8"
          % effective_ammo("far_shotgun", "story"))
    check(effective_ammo("far_shotgun", "hard") == 3,
          "far shotgun hard ammo is %s, expected 3"
          % effective_ammo("far_shotgun", "hard"))
    check(effective_damage("far_shotgun", "hard") == 55.0,
          "far shotgun damage is %s on hard, expected 55 (damage "
          "never scales with difficulty)"
          % effective_damage("far_shotgun", "hard"))
    check(effective_ammo("lockpick_set", "hard") is None,
          "lockpick set hard ammo is not infinite")
    check(effective_damage("lockpick_set", "hard") == 0.0,
          "lockpick set deals damage on hard")
    check(effective_ammo("firemans_axe", "hard") is None,
          "fireman's axe hard ammo is not infinite")
    check(effective_damage("firemans_axe", "hard") == 35.0,
          "fireman's axe damage is %s on hard, expected 35 (damage "
          "never scales with difficulty)"
          % effective_damage("firemans_axe", "hard"))
    return errors


def main():
    print("== weapons: 3 registry firearms + 11 new ==")
    errors = validate_weapons()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    for wid, w in WEAPONS.items():
        tag = "NEW  " if wid in NEW_WEAPONS else "     "
        print("  %s%-14s %-8s dmg %-5s range %-5s ammo %-4s unlock %s"
              % (tag, wid, w["kind"], w["damage"], w["range_cm"],
                 w["ammo"], w["unlock"]))
    print("PASSED: 14 weapons, tools deal 0, melee infinite, unlocks real, "
          "ammo scales with difficulty")
    return 0


if __name__ == "__main__":
    sys.exit(main())
