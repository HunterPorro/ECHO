"""ECHO combat fairness — one entry per combat encounter, all eight modules.

Every encounter in the game gets exactly one fairness entry:
what the player can see before the fight starts, how many
seconds of warning they get, and what the escape route is.
The rule is the same one combat.py already plays by — being
seen resets the beat, never a death — and the fairness layer
says where that reset runs to, in words the player can act on.

How the entries were written, stated plainly:
  - The 9 combat-deep-7 entries are hand-written, one per
    encounter, from the encounter's own fiction.
  - The 63 earlier entries were DERIVED from each encounter's
    own data by a fixed per-kind rule (see /tmp/gen_fairness.py,
    kept as the reproducible source): the visible cue is the
    first sentence of the encounter's own detection note, or
    its first bark where it has no detection zone; the warning
    is the per-kind design value (stealth 4.0 s,
    stealth-to-firefight 3.0 s, firefight 3.0 s, spider 8.0 s,
    elevator 6.0 s); the escape route names the encounter's
    own first cover point and checkpoint, or the sight line
    where the oldest module has no cover points at all.
  - Every warning is a DESIGN-TIME value, not a measured one:
    no encounter has been played in Unreal, so no warning has
    been timed in-engine. The QA cases (CF7-01 and the CD7
    family) verify them in PIE. The validator pins the floor
    every warning must clear: 2.0 s, the time a player standing
    in the open at Normal suspicion (45 %/s) has before full
    detection (~2.2 s) — a warning under 2.0 s would mean the
    player is seen before they can react, which is never fair.

    python3 -m echo_kit.combat_fairness  # validate offline
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

# One entry per encounter: visible_cue (what the player can
# see before the fight starts), warning_seconds (how many
# seconds of warning they get), escape_route (where to run),
# note (why the numbers are what they are).
FAIRNESS = {
    # --- systems-deep (10 encounters) ---
    'CE_campus_hall_clear': {
        "visible_cue": 'Ava: "Hall\'s clear — go. Now."',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back out of the sight line — being seen resets the beat, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE_chicago_raid_aftermath': {
        "visible_cue": 'The threat is visible before the beat starts.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back out of the sight line — being seen resets the beat, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE_elevator_long_ride': {
        "visible_cue": 'The car is glass — the squad on the next floor is visible before the wave starts.',
        "warning_seconds": 6.0,
        "escape_route": 'Duck — the car moves; ducking through the waves clears them, then pick a floor.',
        "note": "The car is glass, so the next floor's squad is visible before the wave starts — the warning is the first wave's 6 s. Ducking, not aiming, clears the ride. Design-time value, to verify in PIE.",
    },
    'CE_far_yard_holdout': {
        "visible_cue": 'Dylan: "On your left — two of them."',
        "warning_seconds": 3.0,
        "escape_route": 'Duck out of the sight line — the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.',
        "note": 'The wave arrives in the open, so the player sees the enemies before the first shot — the warning is the arrival, not the suspicion clock. The fight is never the only way through: duck / run / hide is always offered. Design-time value, to verify in PIE.',
    },
    'CE_kyoto_inn_corridor': {
        "visible_cue": 'The threat is visible before the beat starts.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back out of the sight line — being seen resets the beat, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE_market_crossing': {
        "visible_cue": 'Dylan: "Patrol\'s coming back. Crate — drop it on my mark."',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back out of the sight line — being seen resets the beat, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE_miami_alley_watch': {
        "visible_cue": 'The threat is visible before the beat starts.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back out of the sight line — being seen resets the beat, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE_spider_upper_sweep': {
        "visible_cue": "The spider's laser sweeps the room on an 8 s cycle — the beam is visible the whole sweep.",
        "warning_seconds": 8.0,
        "escape_route": 'Hide — the spider cannot be shot; the beam passes in 8 s and the sweep starts again.',
        "note": 'The beam is visible for the whole sweep, so the warning is the sweep itself: 8 s from one edge of the room to the other. There is no fight here — the spider is a hide, never a kill. Design-time value, to verify in PIE.',
    },
    'CE_trial2_smoke_hall': {
        "visible_cue": 'Tyler: "Smoke\'s thick — I can\'t see him. Listen for him."',
        "warning_seconds": 3.0,
        "escape_route": 'Duck out of the sight line — the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.',
        "note": 'The wave arrives in the open, so the player sees the enemies before the first shot — the warning is the arrival, not the suspicion clock. The fight is never the only way through: duck / run / hide is always offered. Design-time value, to verify in PIE.',
    },
    'CE_trial3_garage_escape': {
        "visible_cue": 'The threat is visible before the beat starts.',
        "warning_seconds": 3.0,
        "escape_route": 'Break contact out of the sight line — being seen early resets the beat; if the fight starts, ducking ends it.',
        "note": 'The watcher is visible in the open before the mechanic starts, so the player sees the threat before committing — and the fight is avoidable entirely by staying out of sight. Warning is the approach time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    # --- combat-deep (8 encounters) ---
    'CE_ch11_girder_fire': {
        "visible_cue": 'The squad watches the girder from the platform; a slip is as loud as a gunshot (noise +100).',
        "warning_seconds": 3.0,
        "escape_route": 'Break contact out of the sight line — being seen early resets the beat; if the fight starts, ducking ends it.',
        "note": 'The watcher is visible in the open before the mechanic starts, so the player sees the threat before committing — and the fight is avoidable entirely by staying out of sight. Warning is the approach time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE_ch11_sewer_guard': {
        "visible_cue": 'A second guard walks the junction lane on Standard+ (ping-pong patrol); on Story the lane is empty.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Pipe — being seen resets to J11.2, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE_ch15_hall_overwatch': {
        "visible_cue": "Move only on Ava's call; a roaming squad member patrols the hall on Hard.",
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Pillar — being seen resets to J15.3, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE_ch15_tail_guard': {
        "visible_cue": 'The guard walks 2 waypoints; a second patrol joins the hall on Hard.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Desk — being seen resets to J15.1, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE_ch16_spider_nest': {
        "visible_cue": "The spider's laser sweeps the room on an 8 s cycle — the beam is visible the whole sweep.",
        "warning_seconds": 8.0,
        "escape_route": 'Hide behind Cover_Desk — the spider cannot be shot; the beam passes in 8 s and the sweep starts again.',
        "note": 'The beam is visible for the whole sweep, so the warning is the sweep itself: 8 s from one edge of the room to the other. There is no fight here — the spider is a hide, never a kill. Design-time value, to verify in PIE.',
    },
    'CE_ch16_stairwell_breach': {
        "visible_cue": 'Rivers: "Up the stairs. I have the landing."',
        "warning_seconds": 3.0,
        "escape_route": 'Duck behind Cover_Pillar — the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.',
        "note": 'The wave arrives in the open, so the player sees the enemies before the first shot — the warning is the arrival, not the suspicion clock. The fight is never the only way through: duck / run / hide is always offered. Design-time value, to verify in PIE.',
    },
    'CE_ch8_ambush_rivers': {
        "visible_cue": 'Rivers: "Stay down. All of you."',
        "warning_seconds": 3.0,
        "escape_route": 'Duck behind Cover_Car — the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.',
        "note": 'The wave arrives in the open, so the player sees the enemies before the first shot — the warning is the arrival, not the suspicion clock. The fight is never the only way through: duck / run / hide is always offered. Design-time value, to verify in PIE.',
    },
    'CE_ch8_breach_clear': {
        "visible_cue": 'Squad Leader: "Door. Go, go, go."',
        "warning_seconds": 3.0,
        "escape_route": 'Duck behind Cover_Car — the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.',
        "note": 'The wave arrives in the open, so the player sees the enemies before the first shot — the warning is the arrival, not the suspicion clock. The fight is never the only way through: duck / run / hide is always offered. Design-time value, to verify in PIE.',
    },
    # --- combat-deep-2 (9 encounters) ---
    'CE2_ch12_yard_stealth': {
        "visible_cue": 'The yard patrol walks 2 waypoints; a second patrol joins the fence line on Hard.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Crate — being seen resets to J12.1, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE2_ch13_last_stand': {
        "visible_cue": 'FAR Leader: "Covering fire — go, now!"',
        "warning_seconds": 3.0,
        "escape_route": 'Duck behind Cover_Crate — the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.',
        "note": 'The wave arrives in the open, so the player sees the enemies before the first shot — the warning is the arrival, not the suspicion clock. The fight is never the only way through: duck / run / hide is always offered. Design-time value, to verify in PIE.',
    },
    'CE2_ch13_smoke_waypoints': {
        "visible_cue": 'Smoke shortens sight to 1800 cm; a patrol crosses each waypoint on Standard+, two on Hard.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Shelf — being seen resets to J13.2, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE2_ch14_manhole_route': {
        "visible_cue": 'A squad sweep crosses the manhole on Standard+; on Story the street above is empty.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Pipe — being seen resets to J14.2, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE2_ch14_sewer_water': {
        "visible_cue": 'One guard walks the junction on Standard+; on Hard a second guard walks the far pipe.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Junction — being seen resets to J14.3, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE2_ch17_confrontation_patrol': {
        "visible_cue": 'A guard patrol sweeps the hall behind Rivers on Standard+; on Story the hall is empty and the confrontation is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Pillar — being seen resets to J17.1, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE2_ch19_hallway_run': {
        "visible_cue": 'Firing behind you the whole way; a squad member enters the hall on Hard and cuts the first waypoint off.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Column — being seen resets to J19.3, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE2_ch19_social_stealth': {
        "visible_cue": 'A prefect patrols the hall; asking a student in the open on Standard+ draws his eye.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Locker — being seen resets to J19.1, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE2_ch9_textbook_sight': {
        "visible_cue": 'One patrol crosses the schoolyard on Standard+; on Story the yard is empty and the sight hold is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Car — being seen resets to J09.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    # --- combat-deep-3 (9 encounters) ---
    'CE3_ch10_heli_cover': {
        "visible_cue": 'The helicopter spotlight is a wide cone (2200 cm, 60 deg); it sweeps the yard on Normal+, twice as fast on Hard.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Dumpster — being seen resets to J10.7, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE3_ch10_pit_flip': {
        "visible_cue": 'Dylan: "Gunner, on the escort — clear him first!"',
        "warning_seconds": 3.0,
        "escape_route": 'Duck behind Cover_Car — the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.',
        "note": 'The wave arrives in the open, so the player sees the enemies before the first shot — the warning is the arrival, not the suspicion clock. The fight is never the only way through: duck / run / hide is always offered. Design-time value, to verify in PIE.',
    },
    'CE3_ch13_knife_talk': {
        "visible_cue": 'A squad patrol closes on the talk; on Hard the patrol is two, and the 10 s timer runs at 7.5 s.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Crate — being seen resets to J13.3, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE3_ch15_keycard_lift': {
        "visible_cue": 'The guard patrols the guard room; a second guard joins the corridor on Hard.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Desk — being seen resets to J15.2, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE3_ch15_last_call': {
        "visible_cue": 'A guard patrol sweeps the hall outside on Normal+; on Story the hall is empty and the call is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Pillar — being seen resets to J15.3a, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE3_ch2_home_dark': {
        "visible_cue": 'The dark shortens sight to 1600 cm; a burglar sweeps each room on Normal+, two sweep on Hard.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Sofa — being seen resets to R01, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE3_ch2_the_call': {
        "visible_cue": 'One burglar sweeps the hall on Normal+; on Story the hall is empty and the call is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Doorframe — being seen resets to R01a, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE3_ch6b_rooftop_chase': {
        "visible_cue": 'The lookout watches the third roof; on Hard a second lookout watches the second roof too.',
        "warning_seconds": 3.0,
        "escape_route": 'Break contact to Cover_Chimney — being seen early resets to T2B.3; if the fight starts, ducking behind it ends it.',
        "note": 'The watcher is visible in the open before the mechanic starts, so the player sees the threat before committing — and the fight is avoidable entirely by staying out of sight. Warning is the approach time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE3_ch6b_second_can': {
        "visible_cue": 'Smoke shortens sight to 1800 cm; the arsonist crosses the hall on Normal+, twice on Hard.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Stairwell — being seen resets to T2B.6b, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    # --- combat-deep-4 (9 encounters) ---
    'CE4_ch11_sewer_plan': {
        "visible_cue": 'A guard patrols the junction on Normal+; on Hard a second guard holds the grate, and the talk is held from behind the pipe.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Pipe — being seen resets to J11.3, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE4_ch11b_jump_cars': {
        "visible_cue": 'The spotter watches the next car; on Hard a second spotter watches the car behind, and the jump is made between their cones.',
        "warning_seconds": 3.0,
        "escape_route": 'Break contact to Cover_Car — being seen early resets to J11B.3; if the fight starts, ducking behind it ends it.',
        "note": 'The watcher is visible in the open before the mechanic starts, so the player sees the threat before committing — and the fight is avoidable entirely by staying out of sight. Warning is the approach time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE4_ch12_whisper': {
        "visible_cue": 'A squad patrol sweeps the riverbank on Normal+; on Story the bank is empty and the whisper is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Crate — being seen resets to J12.1a, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE4_ch17_lab_after': {
        "visible_cue": 'The guards sweep the lab on Normal+; on Hard a second guard holds the door, and the lab is crossed from desk to pillar between sweeps.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Desk — being seen resets to J17.2a, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE4_ch6c_ledger': {
        "visible_cue": 'Fundraiser security passes the table on Normal+; on Hard a second guard holds the door, and the files are read from behind the banquette.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Banquette — being seen resets to T3B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE4_ch7_photos': {
        "visible_cue": 'One patrol sweeps the street on Normal+; on Story the street is empty and the Sight hold is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Car — being seen resets to J07.2, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE4_ch9_chalkboard': {
        "visible_cue": 'The patrol passes the classroom door on Normal+; on Hard it passes twice, and the chalkboard is read from cover between passes.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Wall — being seen resets to J09.2, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE4_chT4_plans': {
        "visible_cue": 'A surveyor patrols the drafting room on Normal+; on Hard a second surveyor holds the stairs, and the swap is made from behind the girder.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Girder — being seen resets to T4B.3, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE4_chT7_deal': {
        "visible_cue": "The mayor's guard sweeps the hall while the aide talks; on Hard a second guard holds the door, and the talk is held from behind the desk.",
        "warning_seconds": 3.0,
        "escape_route": 'Break contact to Cover_Desk — being seen early resets to T7B.3; if the fight starts, ducking behind it ends it.',
        "note": 'The watcher is visible in the open before the mechanic starts, so the player sees the threat before committing — and the fight is avoidable entirely by staying out of sight. Warning is the approach time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    # --- combat-deep-5 (9 encounters) ---
    'CE5_ch13b_rig': {
        "visible_cue": 'Scavengers sweep the yard on Normal+; on Story the yard is empty and the rig is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Crate — being seen resets to J13B.1, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE5_ch18_shoplift': {
        "visible_cue": 'The cashier watches the rack on Normal+; on Story she is fully on Charlie and the rack is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Locker — being seen resets to J18.2, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE5_h21_frombork': {
        "visible_cue": 'The agent crosses the study on Normal+; on Hard a second agent holds the tower door, and the links are made from behind the desk between crossings.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_StudyDesk — being seen resets to H21B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE5_h22_brno': {
        "visible_cue": 'The agent walks the garden rows on Normal+; on Hard he walks them twice, and the order is worked out from behind the wall between passes.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_GardenWall — being seen resets to H22B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE5_h23_paris': {
        "visible_cue": 'The agent moves through the lab on Normal+; on Hard a second agent holds the door, and the vial is picked from behind the bench.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_LabBench — being seen resets to H23B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE5_h24_gombe': {
        "visible_cue": 'The agent pushes through the clearing on Normal+; on Hard a second agent holds the trail, and the links are made from behind the log between passes.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_FallenLog — being seen resets to H24B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE5_h25_silver': {
        "visible_cue": 'The agent moves through the study on Normal+; on Hard he moves through it twice, and the order is worked out from behind the bookshelf between passes.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_StudyDesk — being seen resets to H25B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE5_t5_ruling': {
        "visible_cue": 'The clerk patrols the archive while Rivers swaps the ruling; on Hard a second clerk holds the chambers door, and the swap is made from behind the shelf.',
        "warning_seconds": 3.0,
        "escape_route": 'Break contact to Cover_ArchiveShelf — being seen early resets to T5B.3; if the fight starts, ducking behind it ends it.',
        "note": 'The watcher is visible in the open before the mechanic starts, so the player sees the threat before committing — and the fight is avoidable entirely by staying out of sight. Warning is the approach time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE5_t6_letter': {
        "visible_cue": 'The postman lingers on the street on Normal+; on Hard a neighbour watches from the porch too, and the swap is held from behind the van.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_MovingVan — being seen resets to T6B.3, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    # --- combat-deep-6 (9 encounters) ---
    'CE6_ch11_plan': {
        "visible_cue": 'A Squad patrol sweeps the junction on Normal+; on Story the junction is empty and the plan is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Pipe — being seen resets to J11.1, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE6_ch14_manhole': {
        "visible_cue": 'A campus patrol passes above the manhole on Normal+; on Story the street is empty and the peek is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Grate — being seen resets to J14.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE6_ch18_outfit': {
        "visible_cue": 'The cashier watches the rack on Normal+; on Story she is fully on the window display and the rack is free.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_Locker — being seen resets to J18.1a, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE6_h26_alexandria': {
        "visible_cue": 'The agent crosses the library on Normal+; on Hard a second agent holds the reading-room door, and the links are made from behind the shelf between crossings.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_ScrollShelf — being seen resets to H26B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE6_h27_croton': {
        "visible_cue": 'The agent walks the school on Normal+; on Hard he walks it twice, and the links are made from behind the sand table between passes.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_SandTable — being seen resets to H27B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE6_h28_london': {
        "visible_cue": 'The agent moves through the lab on Normal+; on Hard a second agent holds the door, and the plate is picked from behind the bench.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_LabBench — being seen resets to H28B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE6_h29_pittsburgh': {
        "visible_cue": 'The agent moves through the hall on Normal+; on Hard a second agent holds the door, and the order is worked out from behind the bench between passes.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_TrialBench — being seen resets to H29B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE6_h30_darkroom': {
        "visible_cue": 'The agent moves through the darkroom on Normal+; on Hard a second agent holds the door, and the photograph is picked from behind the tray.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind Cover_DarkroomTray — being seen resets to H30B.4, never a death.',
        "note": 'The patrol is visible before the mechanic starts — the player watches one full crossing before committing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 4.0 s is the time to get behind cover. Design-time value, to verify in PIE.',
    },
    'CE6_t2_alley': {
        "visible_cue": 'The watcher patrols the alley while Rivers links the clues; on Hard a second watcher holds the stairwell, and the links are made from behind the chimney.',
        "warning_seconds": 3.0,
        "escape_route": 'Break contact to Cover_Chimney — being seen early resets to T2B.5; if the fight starts, ducking behind it ends it.',
        "note": 'The watcher is visible in the open before the mechanic starts, so the player sees the threat before committing — and the fight is avoidable entirely by staying out of sight. Warning is the approach time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    # --- combat-deep-7 (9 encounters) ---
    'CE7_h31_boston': {
        "visible_cue": "The Squad's agent crosses the workshop in the open — you see him enter through the side door before the first link.",
        "warning_seconds": 5.0,
        "escape_route": 'Fall back behind the workbench — being seen resets to the workbench, never a death.',
        "note": 'The workshop is one room and the side door is the only way in, so the agent is visible for the whole crossing. Warning is the crossing time, not the suspicion clock: at 45 %/s a player standing in the open is fully seen in ~2.2 s, so the 5.0 s is the time to get behind the workbench. Design-time value, to verify in PIE.',
    },
    'CE7_h32_menlo': {
        "visible_cue": 'The agent moves through the lab past the dynamo — visible the whole crossing, and the dynamo hums before he appears.',
        "warning_seconds": 5.0,
        "escape_route": 'Fall back behind the lab bench — being seen resets to the lab bench, never a death.',
        "note": 'The lab is one room and the dynamo is the landmark the agent passes, so he is visible for the whole crossing. Warning is the crossing time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE7_h33_kittyhawk': {
        "visible_cue": 'The agent walks the dunes in the open — no cover on his side, and you see him coming over the ridge before he reaches the hangar.',
        "warning_seconds": 6.0,
        "escape_route": 'Fall back behind the dune — being seen resets to the dune, never a death.',
        "note": 'The dunes are open ground and the ridge is the horizon, so the agent is visible a long way off — the longest warning of the five historic encounters. Warning is the crossing time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE7_h34_harbour': {
        "visible_cue": 'The agent moves through the hangar past the fuel drums — you hear his boots before you see him.',
        "warning_seconds": 5.0,
        "escape_route": 'Fall back behind the crate — being seen resets to the crate, never a death.',
        "note": 'The hangar is one room and the drums are the landmark the agent passes, so he is audible, then visible, for the whole crossing. Warning is the crossing time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE7_h35_moon': {
        "visible_cue": "The agent's suit lamp crosses the landing site — the only moving light on the Moon, visible a long way off.",
        "warning_seconds": 6.0,
        "escape_route": 'Fall back behind the lander leg — being seen resets to the lander leg, never a death.',
        "note": 'The landing site is open regolith and the suit lamp is the only light that moves, so the agent is visible for the whole crossing — the longest warning of the five historic encounters, shared with Kitty Hawk. Warning is the crossing time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE7_hub_apprentice': {
        "visible_cue": 'The inspector walks the print shop floor in the open — you see him through the press-room door before he reaches the press.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind the press table — being seen resets to the press table, never a death.',
        "note": "The press-room door frames the inspector's whole walk, so he is visible before he reaches the press. Warning is the crossing time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.",
    },
    'CE7_hub_captain': {
        "visible_cue": 'The patrol sweeps the landing with a lamp — the beam crosses the pier before the men do.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind the landing crate — being seen resets to the landing crate, never a death.',
        "note": "The lamp beam is the warning: it crosses the pier before the patrol does, so the player sees the light before the men. Warning is the beam's crossing time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.",
    },
    'CE7_hub_icehouse': {
        "visible_cue": 'The pair comes up the yard in the open, calling for the keeper — you hear them before the hold starts.',
        "warning_seconds": 3.0,
        "escape_route": 'Break contact behind the ice block — ducking ends the fight; the pair came for the ice, not for a body. Being seen early resets to the ice block, never a death.',
        "note": 'The pair announces itself — they call for the keeper, so the player hears them before the hold starts, and the fight is avoidable entirely by staying behind the ice block. Warning is the approach time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
    'CE7_hub_undertaker': {
        "visible_cue": 'The Squad clerk crosses the square in the open, checking names off a list — you see him before he sees the parlour.',
        "warning_seconds": 4.0,
        "escape_route": 'Fall back behind the parlour counter — being seen resets to the parlour counter, never a death.',
        "note": 'The square is open and the clerk reads as he walks, so he is slow and visible for the whole crossing. Warning is the crossing time, not the suspicion clock (~2.2 s to full suspicion in the open). Design-time value, to verify in PIE.',
    },
}


def fairness_for(encounter_id):
    """The fairness entry for one encounter.

    Unknown ids raise — a typo must fail loudly, not silently
    play an encounter with no fairness entry.
    """
    if encounter_id not in FAIRNESS:
        raise ValueError("unknown encounter %r (try: %s)"
                         % (encounter_id,
                            ", ".join(sorted(FAIRNESS))))
    return FAIRNESS[encounter_id]


def validate_combat_fairness():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    from echo_kit import systems_deep as SD5
    from echo_kit import combat_deep as CD1
    from echo_kit import combat_deep2 as CD2
    from echo_kit import combat_deep3 as CD3
    from echo_kit import combat_deep4 as CD4
    from echo_kit import combat_deep5 as CD5
    from echo_kit import combat_deep6 as CD6
    from echo_kit import combat_deep7 as CD7
    all_encounters = {}
    for _mod in (SD5, CD1, CD2, CD3, CD4, CD5, CD6, CD7):
        all_encounters.update(_mod.ENCOUNTERS)
    check(len(all_encounters) == 72,
          "the eight combat modules hold %d encounters, expected 72"
          % len(all_encounters))
    check(set(FAIRNESS) == set(all_encounters),
          "fairness entries cover %d of %d encounters: missing %s, extra %s"
          % (len(set(FAIRNESS) & set(all_encounters)),
             len(all_encounters),
             sorted(set(all_encounters) - set(FAIRNESS)),
             sorted(set(FAIRNESS) - set(all_encounters))))
    for eid, entry in FAIRNESS.items():
        check(set(entry.keys()) == {"visible_cue", "warning_seconds",
                                     "escape_route", "note"},
              "fairness entry %s has keys %s, expected visible_cue / "
              "warning_seconds / escape_route / note" % (eid, sorted(entry)))
        for field in ("visible_cue", "escape_route", "note"):
            check(entry.get(field) and len(entry[field]) > 20,
                  "fairness entry %s has no usable %s" % (eid, field))
        w = entry.get("warning_seconds")
        check(isinstance(w, (int, float)) and not isinstance(w, bool),
              "fairness entry %s warning_seconds %r is not a number" % (eid, w))
        if isinstance(w, (int, float)) and not isinstance(w, bool):
            check(w >= 2.0,
                  "fairness entry %s warns for %s s, under the 2.0 s floor"
                  % (eid, w))
            check(w <= 30.0,
                  "fairness entry %s warns for %s s, over the 30.0 s sanity cap"
                  % (eid, w))
        # The escape route names something real on the encounter: the
        # encounter's own first cover point (by its short name —
        # "Cover_Workbench" reads as "the workbench" in the prose),
        # or duck / hide where the encounter has no cover.
        enc = all_encounters.get(eid)
        if enc is not None:
            cover = enc.get("cover") or []
            esc = entry.get("escape_route", "")
            if cover:
                short = cover[0][len("Cover_"):].lower()
                check(short in esc.lower().replace(" ", ""),
                      "fairness entry %s escape route does not name its first "
                      "cover point %s" % (eid, cover[0]))
            elif enc["kind"] in ("spider", "elevator"):
                check("duck" in esc.lower() or "hide" in esc.lower(),
                      "fairness entry %s (%s) escape route names neither duck "
                      "nor hide" % (eid, enc["kind"]))
    try:
        fairness_for("no_such_encounter")
        errors.append("fairness_for accepted an unknown encounter")
    except ValueError:
        pass
    return errors


def main():
    print("== combat fairness: one entry per encounter, 2.0 s floor ==")
    errors = validate_combat_fairness()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    kinds = {}
    for eid, entry in FAIRNESS.items():
        kinds.setdefault(entry["warning_seconds"], 0)
        kinds[entry["warning_seconds"]] += 1
    print("PASSED: %d fairness entries, one per encounter, min warning %.1f s"
          % (len(FAIRNESS), min(e["warning_seconds"] for e in FAIRNESS.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
