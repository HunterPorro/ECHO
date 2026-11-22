"""Trials 2-7 beat charts — chapters 6b, 6c, T4, T5, T6, T7 (design doc ch. 4.1, 8).

Pure data, no `unreal` import, in the same shape as josh_beats.py so
trials_runtime.py can run them with the same trigger kinds:

    objective / hold / checklist / dialogue / sight / collectible
    shift        a ripple trigger: the director plays the ripple
                 (timeline_runtime.begin_ripple) for the (from, to) in
                 the trigger extra, teleports the player, and advances
                 the shared state via state_diffs.apply_diff()
    combat       a staged Firefight (combat.py)
    stealth      a Detection zone (combat.py)
    puzzle       a PuzzleSession (puzzles.py): D.link / D.pick
    vehicle      a DriveSession (vehicles.py): the ch. 6c car chase.
                 SCAFFOLDING until BP_GetawayCar exists on the laptop —
                 the beat falls back to a walk objective and says so.

What these are, and what they are NOT:
    - Trial 2 (6b, "The Fire of '78", design doc ch. 8): Rivers, Tyler
      and John go back to 1978 Riverside to stop the arson that burned
      a tenement and killed 30 people. A heroic edit — and the one that
      teaches Rivers he can do good with the machine. A partial fire
      happens anyway; they carry a child out of a collapsing building.
      Ripple S1 -> S1a (Saved Block).
    - Trial 3 (6c, "The Councilman", design doc ch. 8): Rivers erases
      a corrupt 1990s Lakemont councilman — fictional, never a real
      person — who blocked his early research funding. A stealth
      infiltration of a political fundraiser (a dark mirror of the
      gala), the kill, then a car chase through period Midtown.
      Ripple S1a -> S1b (Rivers' City). The assistant's doubts start
      here; the design doc notes ch. 5's cage scene could move after
      6c — that ordering question is Hunter's, not decided here.
    - Trial 4 (T4, interlude, unlocked at ch. 11): the Death Squad
      erases the 1960s construction of the Elevated extension, to cut
      the rebels' supply routes. Play as a Death Squad operative
      (Unit 14) in 1960s Lakemont: steal the survey, swap the plans.
      No one is killed in this trial — it is sabotage, not murder.
      Ripple S2 -> S2a (The Severed Line), the edit Josh rides
      through in ch. 11b.
    - Trial 5 (T5, interlude, unlocked at ch. 12): the Death Squad
      erases a fictional 1980s Lakemont judge who would have blocked
      the martial-law decree. Play as Unit 14 in the courthouse
      archive: find the file, swap the ruling, get out. Ripple
      S2a -> S3 (Martial Law).
    - Trial 6 (T6, interlude, unlocked at ch. 13c): Rivers, hunting
      the "anomaly", edits Josh's own family history — his parents
      never move to Lakemont. Play as Unit 14 in 1990s Lakemont:
      intercept the job letter, redirect the moving van. No one is
      hurt; the cruelty is the point. Ripple S3 -> S3a (No Home), the
      edit Josh watches happen to his own street in ch. 13c.
    - Trial 7 (T7, interlude, unlocked at ch. 15): the Death Squad
      erases a fictional Lakemont mayor who would have negotiated
      peace after the protest, so the crackdown happens instead.
      Play as Unit 14 at City Hall. Ripple S3a -> S4 (Lockdown).

Fixed points, stated plainly: none of these trials touches Isabella,
Cortaz, Capone, Khan, Ava or Rivers — those stay in
time_travel.FIXED_POINTS. Trials 2/3 are Rivers' own edits (design
doc ch. 4.1, approved in principle Nov 19, specifics needing Hunter's
sign-off — this pass builds them as playable, it does not claim Hunter
signed off the targets; the targets are fictional Lakemont figures,
never real people). Trials 4-7 are the design doc's own ladder steps
(timeline.py `requires`): Trial 4 -> S2a, Trial 5 -> S3,
Trial 6 -> S3a, Trial 7 -> S4. Their targets are invented here from
those ladder steps, and are flagged as such in Docs/trials-plan.md.
"""
GROUND = 120.0
ROOF = 420.0

MAP_T2 = "L_Trial2_Riverside1978"
MAP_T3 = "L_Trial3_Midtown1990s"
MAP_T4 = "L_Trial4_Elevated1960s"
MAP_T5 = "L_Trial5_Courthouse1980s"
MAP_T6 = "L_Trial6_Family1990s"
MAP_T7 = "L_Trial7_CityHall"

MAP_BOUNDS = {
    MAP_T2: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_T3: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_T4: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_T5: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_T6: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_T7: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
}

# chapter -> (map, timeline state on entry, play as, unlock)
# 6b/6c run straight after Trial 1 (ch. 6). T4-T7 are interludes:
# they are unlocked when Josh reaches the chapter that experiences
# their ripple, and they return him there when they end.
CHAPTERS = {
    "6b": (MAP_T2, "S1", "Rivers (+Tyler, John)"),
    "6c": (MAP_T3, "S1a", "Rivers"),
    "T4": (MAP_T4, "S2", "Death Squad operative (Unit 14)"),
    "T5": (MAP_T5, "S2a", "Death Squad operative (Unit 14)"),
    "T6": (MAP_T6, "S3", "Death Squad operative (Unit 14)"),
    "T7": (MAP_T7, "S3a", "Death Squad operative (Unit 14)"),
}

# chapter -> Josh chapter the interlude returns to (None = next trial).
RETURN_TO = {"6b": "6c", "6c": "7", "T4": "11b", "T5": "12", "T6": "13c", "T7": "15"}

MARKS = {
    MAP_T2: {
        "PlayerStart": (-2000, 0, GROUND, 0),
        "Tenement": (-1500, 0, GROUND, 0),
        "Rooftop": (-500, 0, GROUND, 0),
        "SavedBlock": (1500, 0, GROUND, 0),
        "ChildRoom": (-1500, 500, GROUND, 0),
    },
    MAP_T3: {
        "PlayerStart": (-2000, 0, GROUND, 0),
        "FundraiserHall": (1500, 0, GROUND, 0),
        "GetawayCar": (-2000, -1000, GROUND, 0),
        "RiversPlaza": (1500, 1000, GROUND, 0),
    },
    MAP_T4: {
        "PlayerStart": (-1500, 0, GROUND, 0),
        "ConstructionSite": (0, 0, GROUND, 0),
        "PlanningOffice": (1500, 0, GROUND, 0),
        "ElevatedTrack": (0, -1000, GROUND, 0),
    },
    MAP_T5: {
        "PlayerStart": (-1500, 0, GROUND, 0),
        "Courthouse": (-1000, 0, GROUND, 0),
        "Archive": (1000, 0, GROUND, 0),
        "Chambers": (1000, -1000, GROUND, 0),
    },
    MAP_T6: {
        "PlayerStart": (-1500, 0, GROUND, 0),
        "PostOffice": (0, -1000, GROUND, 0),
        "MovingVan": (-1000, 0, GROUND, 0),
        "FamilyHouse": (1000, 0, GROUND, 0),
    },
    MAP_T7: {
        "PlayerStart": (-2000, 0, GROUND, 0),
        "CityHall": (0, 0, GROUND, 0),
        "Plaza": (-1500, 0, GROUND, 0),
        "Garage": (1500, -1000, GROUND, 0),
    },
}


def _b(bid, chapter, name, objective, trigger, mechanic, on_start, on_done, checkpoint,
       reads_flags=()):
    d = {"id": bid, "chapter": chapter, "map": CHAPTERS[chapter][0],
         "name": name, "objective": objective, "trigger": trigger,
         "mechanic": mechanic, "on_start": on_start, "on_done": on_done,
         "checkpoint": checkpoint}
    # A beat that reads a flag set by an earlier beat's dialogue choice
    # (Sprint 3 deepening, same shape as intro_beats / trial1_beats):
    # the flag must be produced by an earlier beat in the same chapter
    # or an earlier chapter — deepen3_validate.py checks the order.
    if reads_flags:
        d["reads_flags"] = list(reads_flags)
    return d


BEATS = [
    # ---- ch. 6b Trial 2: The Fire of '78 (S1 -> S1a) ----
    _b("T2B.1", "6b", "Arrival, 1978",
       "1978 Riverside. Hide the suits.",
       "TRG_T2_Arrival", "hold (1.5 s) at the dumpster — the portal folds shut",
       "1978. Riverside, Lakemont. The tenement is still standing — for now.",
       "Suits hidden. Caps on. Three men who do not belong in 1978.",
       (-2000, 0, GROUND, 0)),
    _b("T2B.2", "6b", "The Tenement",
       "Walk to the tenement. Thirty people live here.",
       "TRG_T2_Tenement", "walk: the block, before the fire",
       "", "The tenement. Laundry lines, kids on the stoop. Thirty people.",
       (-1500, 0, GROUND, 0)),
    _b("T2B.3", "6b", "Rooftop Chase",
       "Chase the arsonist across the rooftops.",
       "TRG_T2_Roof1", "checklist: 3 rooftops — the arsonist is ahead of you",
       "There — on the roofs. He has the can.",
       "You are gaining. He is not getting away.",
       (-500, 0, GROUND, 0)),
    # Sprint 3: a tenant on the roof saw the arsonist's face. The pick
    # is a real choice — ask about the man, or warn her to leave — and
    # the flag is read by the aftermath beat T2B.12a.
    _b("T2B.3a", "6b", "The Tenant on the Roof",
       "A tenant on the roof saw him. Ask about the man, or warn her to leave.",
       "TRG_T2_Tenant", "dialogue: the tenant saw the arsonist — ask, or warn",
       "A tenant, on the roof, watching the man with the can. She saw his face.",
       "Choice recorded. The tenant believes you — or she believes the fear in your voice.",
       (-500, 500, GROUND, 0)),
    _b("T2B.4", "6b", "The Arsonist",
       "Do not be seen. Watch where he goes.",
       "TRG_T2_Watch", "stealth: the arsonist checks the alley — stay out of sight",
       "He stops. He looks back. Do not move.",
       "He goes in the back door. The can is inside.",
       (-1000, 0, GROUND, 0)),
    _b("T2B.5", "6b", "The Clues",
       "Work out who set the fire. Link the clues.",
       "TRG_T2_Clues", "puzzle: link 3 clues to the arsonist (D.link)",
       "Gas can. A note. A matchbook. Three clues, one man.",
       "It is him. The landlord's man. He was paid to burn it.",
       (-1500, 500, GROUND, 0)),
    # Sprint 3: a second deduction beat — the matchbook in his coat.
    # One of the three is from the landlord's bar, and that is the proof.
    _b("T2B.5a", "6b", "The Matchbook",
       "Three matchbooks in his coat. Pick the one that proves who paid him.",
       "TRG_T2_Matchbook", "puzzle: pick the matchbook from the landlord's bar (D.pick)",
       "Three matchbooks in his coat. One of them is from the landlord's bar.",
       "The Golden Lantern. The landlord drinks there. He was paid there.",
       (-1500, 500, GROUND, 0)),
    _b("T2B.6", "6b", "Stop the Ignition",
       "Stop him lighting it. Choose: save the child first, or the building?",
       "TRG_T2_Choose", "dialogue: the child in the back room, or the can in the hall",
       "A child, asleep in the back room. The can, in the hall.",
       "Choice recorded. What you save is what the ripple remembers.",
       (-1500, 500, GROUND, 0)),
    # Sprint 3: the hall, in smoke — the arsonist is still inside with
    # a second can. Stealth depth between the choice and the fire.
    _b("T2B.6a", "6b", "The Hall, in Smoke",
       "Move through the hall in the smoke. He is still inside, with a second can.",
       "TRG_T2_Hall", "stealth: the hall, in smoke — the arsonist is still inside",
       "Smoke in the hall. He is still in there, with a second can.",
       "Past him. He never saw you. The second can is in your hand now.",
       (-1500, 0, GROUND, 0)),
    _b("T2B.6b", "6b", "The Second Can",
       "A second can, under the stairs. Take it quietly — he is still in the hall.",
       "TRG_T2_Can2", "stealth: the hall, in smoke — the second can is under the stairs",
       "Under the stairs. A second can. He did not bring one.",
       "The second can is in your hand now. The hall is yours to cross.",
       (-1500, 250, GROUND, 0)),
    _b("T2B.7", "6b", "Partial Fire",
       "The fire starts anyway. Get everyone out.",
       "TRG_T2_Fire", "hold (3 s): pull the alarm — the tenement empties",
       "Smoke. The alarm. People are running.",
       "They are out. All of them — except the child, upstairs.",
       (-1500, 0, GROUND, 0)),
    _b("T2B.8", "6b", "Carry the Child",
       "Carry the child out through the smoke.",
       "TRG_T2_Carry1", "checklist: 2 stairwell waypoints, carrying the child",
       "Up the stairs. The smoke is thick. The child is coughing.",
       "Out. The child is alive. The building is not.",
       (-1000, 500, GROUND, 0)),
    _b("T2B.9", "6b", "Collapse",
       "Run. The tenement is coming down.",
       "TRG_T2_Collapse", "objective: run clear as the roof goes",
       "The roof goes. Run.",
       "You are clear. Behind you, the tenement folds.",
       (0, 0, GROUND, 0)),
    _b("T2B.10", "6b", "The Arsonist, Again",
       "He is still here. End it — or let him run.",
       "TRG_T2_End", "combat: one wave, 1 enemy — the arsonist, armed",
       "He has a knife. He is not running.",
       "He is down. Tyler ties him up. The police will find him in the morning — in 1978.",
       (0, 0, GROUND, 0)),
    # Sprint 3: the tied-up arsonist begs. What Rivers tells the 1978
    # police is a tone-only pick — the outcome is the same either way.
    _b("T2B.10a", "6b", "The Arsonist's Plea",
       "He is tied up, and begging. What do you tell the 1978 police?",
       "TRG_T2_Plea", "dialogue: the tied-up arsonist begs — tell the police, or say nothing",
       "He is tied up, and begging. 'It was the landlord. He paid me.'",
       "Tyler ties the knot tighter. The police will find him in the morning — in 1978.",
       (0, 0, GROUND, 0)),
    _b("T2B.10b", "6b", "The Landlord's Man",
       "He is tied up, and he knows who paid him. Press him for the name, or let him go quiet.",
       "TRG_T2_Name", "dialogue: the tied-up arsonist knows the landlord's name — press him, or let him go quiet",
       "He is tied up. 'I will tell you his name. But then he will know I talked.'",
       "Choice recorded. A name, or silence. Either way, the landlord will hire another man.",
       (0, 500, GROUND, 0)),
    # Deepening 6 (Nov 22): T2, +2 beats — the landlord sent a second
    # man to watch the roof, and the roof run to reach him. Each has a
    # fail state and a consequence: a fail is a retry, never a death,
    # and the world reacts (see FAIL_STATES below).
    _b("T2B.10c", "6b", "The Second Man",
       "The arsonist says the landlord sent a second man to watch the roof. Pick which roof he is on.",
       "TRG_T2_SecondMan", "puzzle: pick the roof the second man is watching from (D.pick)",
       "Three roofs, one sightline. The second man is watching the alley — find his roof before he sees Tyler.",
       "The roof is right. The second man is up there, watching the alley — and he has not seen Tyler yet.",
       (0, 0, GROUND, 0)),
    _b("T2B.10d", "6b", "The Roof Run",
       "Cross the rooftops to the second man without being seen.",
       "TRG_T2_RoofRun", "stealth: the rooftops — the second man is watching; seen twice and he raises the alarm (fail: restart the beat)",
       "The rooftops, in the dark. The second man is watching the alley below.",
       "Past him. He is watching the alley, and you are already behind him.",
       (-500, 0, GROUND, 0)),
    _b("T2B.11", "6b", "Snap-Back",
       "The portal pulls you home. S1 -> S1a, live.",
       "TRG_T2_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. The block rewrites itself while you watch.",
       "S1a Saved Block. The tenement never burned.",
       (1500, 0, GROUND, 0)),
    _b("T2B.12", "6b", "Aftermath",
       "Walk the saved block. See what changed.",
       "TRG_T2_Aftermath", "objective: the rebuilt block — new families, a park that is houses",
       "The block is alive. A boy who would have died is a teenager on the corner.",
       "TRIAL 2 - COMPLETE. The cost: a community centre built for the fire victims never existed.",
       (1500, 0, GROUND, 0)),
    # Sprint 3: the aftermath's emotional close — the teenager on the
    # corner, seen in both versions of the block. Reads the T2B.6 choice
    # (saved_child_1978 / saved_building_1978) and the T2B.3a choice
    # (tenant_warned / tenant_named_landlord): the block remembers what
    # Rivers chose, and who he warned.
    _b("T2B.12a", "6b", "The Boy on the Corner",
       "The teenager on the corner. In one version of this block, he died in the fire.",
       "TRG_T2_Boy", "sight: hold (3 s) — Timeline Sight: the boy, in both versions of the block",
       "The teenager on the corner. In one version of this block, he died in the fire.",
       "He is alive in this one. The block remembers what you chose — the child, the building, the tenant who warned the others.",
       (1500, 0, GROUND, 0),
       reads_flags=("saved_child_1978", "saved_building_1978",
                    "tenant_warned", "tenant_named_landlord")),
    _b("T2B.12b", "6b", "The Centre That Never Was",
       "Look at the saved block through Timeline Sight. A centre that would have been built for the fire victims never existed.",
       "TRG_T2_Centre", "sight: hold (3 s) — Timeline Sight: the community centre that was never built",
       "The block, through the Sight. No community centre. It was only ever built for the fire victims.",
       "No centre. The block is alive, and the price is written in what is not here. The landlord's name is in your pocket now — or it is not.",
       (1500, 500, GROUND, 0),
       reads_flags=("t2_pressed_name", "t2_let_quiet")),
    # Deepening 2 (Nov 21): the trial is over — the snap-back already
    # happened — but the block keeps talking. A real choice with the
    # tenant from T2B.3a, and a Sight close that reads it. The choice
    # changes what the present remembers, never the trial outcome.
    _b("T2B.12c", "6b", "The Tenant's Window",
       "The tenant from the roof is at her window. Tell her what happened to the landlord's man, or keep it to yourself.",
       "TRG_T2_Window", "dialogue: the tenant, at her window — tell her, or keep it to yourself",
       "The tenant, at her window. She has been waiting to hear what happened to the landlord's man.",
       "Choice recorded. The block remembers what you told her — or what you kept from her.",
       (-500, 500, GROUND, 0)),
    _b("T2B.12d", "6b", "The Block, in Both Versions",
       "Look at the saved block through Timeline Sight, one last time. The block, in both versions.",
       "TRG_T2_BothVersions", "sight: hold (3 s) — Timeline Sight: the block, in both versions",
       "The block, through the Sight. The fire, and no fire. The centre, and no centre.",
       "Both versions, at once. The tenant knows, or she does not — and the block is alive either way.",
       (1500, 500, GROUND, 0),
       reads_flags=("t2b_told_tenant", "t2b_kept_quiet")),
    # Deepening 3 (Nov 21): the block, the morning after — the boy's
    # mother wants a name for the stranger who saved her son, and the
    # rebuilt block wants a name on its cornerstone. A real choice,
    # then a pick puzzle about whose name the block should carry.
    _b("T2B.12e", "6b", "The Boy's Mother",
       "The teenager's mother is on the corner. Tell her who pulled her son out of the fire, or keep it to yourself.",
       "TRG_T2_Mother", "dialogue: the boy's mother — tell her, or keep it to yourself",
       "The teenager's mother, on the corner. She wants to know who pulled her son out of the fire.",
       "Choice recorded. She knows a stranger's name, or she never will, and the block is alive either way.",
       (-500, 0, GROUND, 0)),
    _b("T2B.12f", "6b", "The Block's New Name",
       "The rebuilt block gets a cornerstone, and the city wants a name on it. Pick the name the block should carry.",
       "TRG_T2_BlockName", "puzzle: pick the name the rebuilt block should carry (D.pick)",
       "A cornerstone, for the rebuilt block. Three names, one stone.",
       "The name is right. The block remembers the tenant who warned it, not the landlord who paid to burn it.",
       (1500, 500, GROUND, 0),
       reads_flags=("t2c_told_mother", "t2c_kept_quiet")),
    # Deepening 4 (Nov 22): T2, +2 beats — the cornerstone, read aloud.
    _b("T2B.12g", "6b", "The Cornerstone, Read Aloud",
       "The mother reads the cornerstone aloud, and asks who the tenant was.",
       "TRG_T2_Cornerstone", "dialogue: the cornerstone — tell her, or let the stone speak",
       "The mother, at the cornerstone, reading the name aloud. She wants to know who the tenant was.",
       "Choice recorded. She knows the tenant warned the block, or the stone says it for her.",
       (-500, 0, GROUND, 0)),
    _b("T2B.12h", "6b", "The Block, Years Later",
       "The Sight holds the block, years on. Pick the line the memorial should carry.",
       "TRG_T2_Memorial", "puzzle: pick the line the memorial should carry (D.pick)",
       "A memorial, for the block, years later. Three lines, one stone.",
       "The line is right. The block remembers the tenant who warned it.",
       (1500, 500, GROUND, 0),
       reads_flags=("t2d_told_mother2", "t2d_let_stone")),
    # Deepening 5 (Nov 22): T2, +2 beats — the tenant's granddaughter
    # asks who warned the block, and the block, in the present.
    _b("T2B.12i", "6b", "The Tenant's Granddaughter",
       "The tenant's granddaughter asks who warned the block that night.",
       "TRG_T2_Granddaughter", "dialogue: the tenant's granddaughter — tell her, or let the family tell it",
       "The tenant's granddaughter, on the corner. She wants to know who warned the block.",
       "Choice recorded. She knows her grandmother warned the block, or the family tells it their way.",
       (-500, 0, GROUND, 0)),
    _b("T2B.12j", "6b", "The Block, in the Present",
       "Look at the block in the present, through Timeline Sight. The granddaughter's family still lives there.",
       "TRG_T2_BlockPresent", "sight: hold (3 s) — Timeline Sight: the block, in the present",
       "The block, in the present. The tenant's line, on the stone, and her granddaughter's family inside.",
       "Both versions, at once. She knows, or the family tells it, and the block is alive either way.",
       (1500, 500, GROUND, 0),
       reads_flags=("t2e_told_granddaughter", "t2e_let_family")),
    # ---- ch. 6c Trial 3: The Councilman (S1a -> S1b) ----
    _b("T3B.1", "6c", "Arrival, 1990s",
       "1990s Midtown. Hide the suits.",
       "TRG_T3_Arrival", "hold (1.5 s) — the portal folds shut",
       "1990s Midtown. The fundraiser is tonight, in the hall across the plaza.",
       "Suits hidden. You are a donor now. Act like one.",
       (-2000, 0, GROUND, 0)),
    _b("T3B.2", "6c", "The Fundraiser",
       "Blend in at the fundraiser. A dark mirror of the gala.",
       "TRG_T3_Hall", "stealth: the fundraiser — do not stand out, do not be seen twice",
       "Champagne. Speeches. The same room as the gala, ten years earlier, smaller.",
       "You are in. Nobody has looked at you twice.",
       (1500, 0, GROUND, 0)),
    # Sprint 3: a waiter mistakes Rivers for a donor from the old days.
    # The pick is a real choice — pump him for the councilman's night,
    # or deflect — and the flag is read by the corridor beat T3B.5a.
    _b("T3B.2a", "6c", "The Waiter",
       "A waiter mistakes you for a donor from the old days. Pump him, or deflect.",
       "TRG_T3_Waiter", "dialogue: the waiter knows the councilman's night — ask, or deflect",
       "A waiter, with champagne. He thinks he knows you. He knows the councilman better.",
       "Choice recorded. The councilman's night is either on a schedule, or on your patience.",
       (1500, 500, GROUND, 0)),
    _b("T3B.3", "6c", "The Donors",
       "Listen. Find out who the councilman is here with.",
       "TRG_T3_Listen", "dialogue: a donor, talking too much after two drinks",
       "A donor, talking. The councilman blocked Rivers' funding. He brags about it.",
       "He blocked it for a kickback. He will do it again next year.",
       (1500, 500, GROUND, 0)),
    _b("T3B.4", "6c", "The File",
       "Pick the right file. One man is the target.",
       "TRG_T3_File", "puzzle: pick the councilman from 3 files (D.pick)",
       "Three files on the table. One of them is the man who blocked you.",
       "Councilman Hale. Corrupt, and proud of it.",
       (1500, -500, GROUND, 0)),
    # Sprint 3: a second deduction beat — the ledger's second page.
    # Link the donor, the amount and the date to what each one proves.
    _b("T3B.4a", "6c", "The Ledger's Second Page",
       "The ledger's second page. Link the donor, the amount and the date to what they prove.",
       "TRG_T3_Ledger", "puzzle: link 3 ledger entries to what they prove (D.link)",
       "Three entries, one kickback. The donor, the amount, the date.",
       "The kickback, the blocked funding, the vote. Three entries, one man.",
       (1500, -500, GROUND, 0)),
    # Sprint 3: the service corridor, before the kill — wait for eleven,
    # do not be seen. Reads the waiter's tip (T3B.2a): with the schedule
    # Rivers knows when to expect him; without it, he waits blind.
    _b("T3B.5a", "6c", "The Service Corridor",
       "Wait in the service corridor. Eleven sharp, if the waiter was right.",
       "TRG_T3_Corridor", "stealth: the service corridor — wait for eleven, do not be seen",
       "The corridor. Eleven sharp, if the waiter was right. If he was not, you wait anyway.",
       "Eleven. Footsteps. He is coming down the corridor, alone.",
       (1000, 0, GROUND, 0),
       reads_flags=("waiter_schedule", "waiter_deflected")),
    _b("T3B.5", "6c", "The Kill",
       "Follow him to the service corridor. End it, quietly.",
       "TRG_T3_Kill", "hold (3 s): the corridor — staged, quiet, fixed outcome",
       "The corridor. No cameras. No witnesses.",
       "It is done. Quiet. The fundraiser goes on, downstairs.",
       (1000, 0, GROUND, 0)),
    _b("T3B.5b", "6c", "The Coat Check",
       "His coat, on the hook. What was he carrying tonight?",
       "TRG_T3_Coat", "objective: the coat check — the councilman's coat, and what is inside it",
       "His coat. Heavy, in the pocket. An envelope.",
       "The envelope: a donor list, and your name crossed out in his hand. He knew who you were.",
       (1000, 500, GROUND, 0)),
    _b("T3B.6", "6c", "The Getaway Car",
       "Get to the car. The night is not over.",
       "TRG_T3_Car", "vehicle: the getaway car — drive it, or walk if no car asset exists",
       "The car is across the plaza. Keys in your pocket.",
       "In the car. Engine on.",
       (-2000, -1000, GROUND, 0)),
    _b("T3B.7", "6c", "The Assistant Doubts",
       "The assistant asks what you just did. Answer her.",
       "TRG_T3_Doubt", "dialogue: TIMED 10 s — she asks if this is still about Isabella",
       "The assistant: 'Is this still about Isabella? Or is it about you now?'",
       "You answer. She does not look convinced. (Design doc: ch. 5's cage scene could move after 6c — Hunter's call.)",
       (-1500, -1000, GROUND, 0)),
    # Sprint 3: the doubt does not end when the car starts. In the car
    # the assistant goes quiet — apologise, or double down. Tone-only.
    _b("T3B.7a", "6c", "The Assistant's Silence",
       "In the car, the assistant goes quiet. Apologise, or double down.",
       "TRG_T3_Silence", "dialogue: the assistant's silence — apologise, or double down",
       "In the car, the assistant goes quiet. The fundraiser is behind you. The question is not.",
       "She does not look convinced. The car drives on.",
       (-1500, -1000, GROUND, 0)),
    _b("T3B.7b", "6c", "Where the Money Goes",
       "The assistant asks where the councilman's money goes now. The research, or the city?",
       "TRG_T3_Money", "dialogue: the assistant asks where the money goes — the research, or the city",
       "The assistant: 'His money. Where does it go now? The research, or the city?'",
       "Choice recorded. The money has a destination now. So does the guilt.",
       (-1500, -500, GROUND, 0)),
    _b("T3B.8", "6c", "Car Chase",
       "Lose the tail through period Midtown.",
       "TRG_T3_Chase1", "checklist: 3 turns — lose the tail, do not crash",
       "A tail. Two cars back. Lose them.",
       "Gone. The tail is three blocks behind you, guessing.",
       (-1000, -1000, GROUND, 0)),
    _b("T3B.9", "6c", "Lose the Tail",
       "Park the car. Walk away like a donor.",
       "TRG_T3_Park", "stealth: the garage — do not be seen leaving the car",
       "The garage. Park it. Walk out like you own the place.",
       "Out. The car is someone else's problem now.",
       (-500, -1000, GROUND, 0)),
    # Sprint 3: the garage attendant saw the car. Talk him past it —
    # a donor, or a lost man asking the way. Tone-only.
    _b("T3B.9a", "6c", "The Garage Attendant",
       "The garage attendant saw the car. Talk him past it.",
       "TRG_T3_Attendant", "dialogue: the attendant saw the car — a donor, or a lost man",
       "The attendant: 'Nice car, sir.' He saw the plates. He saw you, too.",
       "Out. The car is someone else's problem now — and so is the attendant's memory of it.",
       (-500, -1000, GROUND, 0)),
    # Deepening 6 (Nov 22): T3, +1 beat — a second tail picks Rivers
    # up on foot after the garage. Lose him in the crowd, three turns.
    _b("T3B.10a", "6c", "The Second Tail",
       "A man in a grey coat picks you up on foot, out of the garage. Lose him in the crowd.",
       "TRG_T3_Tail1", "checklist: 3 turns — lose the second tail, do not be seen standing still (fail: he keeps you in sight to the third turn, restart the beat)",
       "A grey coat, two people back. He is not shopping.",
       "Gone. He is three turns behind you, guessing at a crowd.",
       (1500, 1000, GROUND, 0)),
    _b("T3B.10", "6c", "Snap-Back",
       "The portal pulls you home. S1a -> S1b, live.",
       "TRG_T3_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. Midtown rewrites itself while you watch.",
       "S1b Rivers' City. Your name is on everything now.",
       (1500, 1000, GROUND, 0)),
    _b("T3B.11", "6c", "Aftermath",
       "Walk Rivers Plaza. See what changed.",
       "TRG_T3_Aftermath", "objective: Echo cars on every street, cameras on every corner",
       "Rivers Plaza. Billboards, towers, cameras. Utopian on the surface.",
       "TRIAL 3 - COMPLETE. Quietly controlled underneath.",
       (1500, 1000, GROUND, 0)),
    _b("T3B.12", "6c", "The Cost",
       "You erased a man for funding. Say it out loud.",
       "TRG_T3_Cost", "dialogue: Rivers, alone, rationalising — the descent, in his own words",
       "It was for the research. It was for Isabella. It was for the city.",
       "You almost believe it. That is the problem.",
       (1500, 1000, GROUND, 0)),
    _b("T3B.12b", "6c", "The Plaza, Renamed",
       "Rivers Plaza. A plaque with your name on it. Read what the money bought.",
       "TRG_T3_Plaque", "objective: the plaza, renamed — a plaque with your name on it",
       "The plaque. Rivers Plaza. Your name, in brass.",
       "The plaza remembers what you chose to fund — the research, or the city that carries your name.",
       (1500, 500, GROUND, 0),
       reads_flags=("t3_fund_research", "t3_keep_city")),
    # Deepening 2 (Nov 21): the plaza after the toast — a donor wants
    # to celebrate the new name, and the plaque has a second name on
    # it. A real choice, then a pick puzzle about whose name belongs.
    _b("T3B.12c", "6c", "The Donor's Toast",
       "A donor raises a glass to Rivers Plaza. Drink with him, or walk away from the toast.",
       "TRG_T3_Toast", "dialogue: the donor's toast — raise a glass, or walk away",
       "A donor, with champagne. 'To Rivers Plaza. To the man who made it.'",
       "Choice recorded. The toast goes on with you, or without you — and the plaza keeps your name either way.",
       (1500, 500, GROUND, 0)),
    _b("T3B.12d", "6c", "The Plaque's Second Name",
       "The plaque has a second name on it, smaller. Pick the name that belongs there.",
       "TRG_T3_Plaque2", "puzzle: pick the name the plaque should carry (D.pick)",
       "Two names, one plaque. One of them belongs here. The other one was erased.",
       "The name is right. The plaza remembers the man who paid for it — and the man who was erased for it.",
       (1500, 500, GROUND, 0)),
    # Deepening 3 (Nov 21): the plaza, the morning after — a young
    # donor asks what Rivers Plaza cost, and who paid it. A real
    # choice, then a Sight close that reads it.
    _b("T3B.12e", "6c", "The Donor's Daughter",
       "A young donor asks what Rivers Plaza cost, and who paid it. Tell her, or deflect.",
       "TRG_T3_Daughter", "dialogue: the donor's daughter — tell her, or deflect",
       "A young donor, with her father's champagne. 'What did the plaza cost? Who paid for it?'",
       "Choice recorded. She knows what the plaza cost, or she keeps drinking to it.",
       (1500, 500, GROUND, 0)),
    _b("T3B.12f", "6c", "The Plaza, at Night",
       "Look at the plaza at night, through Timeline Sight. The brass, the cameras, the name.",
       "TRG_T3_PlazaNight", "sight: hold (3 s) — Timeline Sight: the plaza, at night",
       "The plaza, at night. The brass, the cameras, the name.",
       "Both versions, at once. She knows, or she does not, and the plaza keeps your name either way.",
       (1500, 1000, GROUND, 0),
       reads_flags=("t3c_told_daughter", "t3c_deflected")),
    # Deepening 4 (Nov 22): T3, +2 beats — the donor's son.
    _b("T3B.12g", "6c", "The Donor's Son",
       "The donor's son asks if the plaza was bought with a life.",
       "TRG_T3_Son", "dialogue: the donor's son — tell him, or deflect",
       "The donor's son, with his father's champagne. 'Did someone die for this plaza, or did my father just pay for it?'",
       "Choice recorded. He knows what the plaza cost, or he keeps drinking to it.",
       (1500, 500, GROUND, 0)),
    _b("T3B.12h", "6c", "The Plaza, in the Present",
       "Look at the plaza in the present, through Timeline Sight. The name on the plaque has not changed.",
       "TRG_T3_PlazaPresent", "sight: hold (3 s) — Timeline Sight: the plaza, in the present",
       "The plaza, in the present. The brass, the cameras, the name.",
       "Both versions, at once. He knows, or he does not, and the plaza keeps your name either way.",
       (1500, 1000, GROUND, 0),
       reads_flags=("t3d_told_son", "t3d_deflected")),
    # Deepening 5 (Nov 22): T3, +2 beats — the plaza's name, and the
    # plaza, years later.
    _b("T3B.12i", "6c", "The Plaza's Name",
       "The donor's son is back, and asks if the plaza's name should change.",
       "TRG_T3_PlazaName", "dialogue: the plaza's name — it stays, or the city renames it",
       "The donor's son, at the plaque. The city wants to rename the plaza, and he wants to know if the name stays.",
       "Choice recorded. The name stays, or the city renames it, and the plaque keeps the receipt either way.",
       (1500, 500, GROUND, 0)),
    _b("T3B.12j", "6c", "The Plaza, Years Later",
       "The plaza gets a second line on its plaque. Pick the line it should carry.",
       "TRG_T3_PlaqueLine", "puzzle: pick the second line the plaza's plaque should carry (D.pick)",
       "A second line, for the plaza's plaque. Three lines, one stone.",
       "The line is right. The plaza remembers the donor who paid with a life.",
       (1500, 1000, GROUND, 0),
       reads_flags=("t3e_kept_name", "t3e_renamed")),
    _b("T4B.1", "T4", "Arrival, 1960s",
       "1960s Lakemont. The Elevated extension is being built.",
       "TRG_T4_Arrival", "hold (1.5 s) — the portal folds shut",
       "1960s. The Elevated extension is going up. The rebels will use it, one day.",
       "Suits hidden. You are a surveyor now.",
       (-1500, 0, GROUND, 0)),
    _b("T4B.2", "T4", "The Survey",
       "Steal the survey. Do not be seen.",
       "TRG_T4_Survey", "stealth: the site office — the survey is on the desk",
       "The site office. The survey, on the desk. Take it.",
       "Survey in hand. The extension's route, in your pocket.",
       (1500, 0, GROUND, 0)),
    # Sprint 5 (traversal + puzzles deepening): the desk drawer — the
    # survey, the permit and the invoice are all in the drawer. Only
    # one proves the line was condemned.
    _b("T4B.2b", "T4", "The Desk Drawer",
       "Three papers in the drawer — the survey, the permit, the invoice. Pick the one that proves the line was condemned.",
       "TRG_T4_Drawer", "puzzle: pick the document that proves the line was condemned (D.pick)",
       "The drawer, open. Three papers. One of them condemns the line.",
       "The survey, in your pocket. The line is condemned, in writing.",
       (1500, 0, GROUND, 0)),
    # Sprint 3: the night watchman does his round. Cigarettes, or the
    # truth about the extension — either way, he is a person, not a lock.
    _b("T4B.2a", "T4", "The Night Watchman",
       "The night watchman does his round. Cigarettes, or the truth about the extension.",
       "TRG_T4_Watchman", "dialogue: the watchman — cigarettes, or the truth",
       "The watchman, on his round. He has not seen a surveyor tonight. He has seen you.",
       "He walks on. The office is yours.",
       (1500, 500, GROUND, 0)),
    _b("T4B.3", "T4", "Swap the Plans",
       "Swap the plans. The extension gets built wrong — and condemned.",
       "TRG_T4_Plans1", "checklist: 2 plan tubes — swap both, or the build goes ahead",
       "Two plan tubes. Swap both. One is not enough.",
       "Swapped. The extension will be built on a fault that is not there — and condemned for it.",
       (1000, 0, GROUND, 0)),
    # Sprint 3: Timeline Sight shows what the extension becomes — the
    # rebels' supply route, in a war that has not started yet. The moral
    # weight of the sabotage, shown rather than told.
    _b("T4B.3a", "T4", "The Fault Line",
       "Look at the extension the way the future will. Timeline Sight.",
       "TRG_T4_Fault", "sight: hold (3 s) — Timeline Sight: the extension as the rebels' supply route",
       "The extension, finished — trains full of supplies, running to the rebels.",
       "That is what you are erasing. Not a bridge. A lifeline, in a war that has not started yet.",
       (0, 0, GROUND, 0)),
    _b("T4B.4", "T4", "The Foreman",
       "The foreman saw you. Talk him down.",
       "TRG_T4_Foreman", "dialogue: the foreman — a bribe, a threat, or the truth",
       "The foreman: 'You are not a surveyor.'",
       "He takes the money. He forgets your face. Men like him always do.",
       (500, 0, GROUND, 0)),
    _b("T4B.4a", "T4", "The Crane Operator",
       "The crane operator asks why the survey is wrong. Warn him the line is condemned, or say nothing.",
       "TRG_T4_Crane", "dialogue: the crane operator — warn him the line is condemned, or say nothing",
       "The crane operator: 'The survey is wrong. You know it is wrong. Tell me why.'",
       "Choice recorded. He either walks away from a line that will be condemned, or he keeps working on it.",
       (500, 500, GROUND, 0)),
    _b("T4B.5", "T4", "Get Out",
       "Walk out. The site is closing for the day.",
       "TRG_T4_Out", "objective: walk the track, out the gate",
       "", "Out the gate. Nobody stops you.",
       (0, -1000, GROUND, 0)),
    _b("T4B.5a", "T4", "The Last Train",
       "Look at the extension the way the future will. The last train that will ever run it.",
       "TRG_T4_LastTrain", "sight: hold (3 s) — Timeline Sight: the last train on the extension",
       "The extension, finished — a train, full of supplies, running to the rebels.",
       "That is the last train. After tonight, there is no line for it to run on.",
       (0, -500, GROUND, 0)),
    # Deepening 6 (Nov 22): T4, +2 beats — link the crane schedule,
    # the survey and the timetable, then slip past the night foreman.
    _b("T4B.5b", "T4", "The Crane Schedule",
       "The crane schedule, the survey, the timetable. Link each paper to what it proves.",
       "TRG_T4_CraneSchedule", "puzzle: link each paper to what it proves (D.link)",
       "Three papers, on the site office desk. One of them is the lie.",
       "Linked. The survey is doctored, the schedule is real, and the last train runs tonight.",
       (0, 0, GROUND, 0)),
    _b("T4B.5c", "T4", "The Night Foreman",
       "The night foreman walks the site. Slip past his round.",
       "TRG_T4_NightForeman", "stealth: the site, at night — the night foreman walks the floodlights; seen twice and he calls the site office (fail: restart the beat)",
       "The floodlights sweep the site. The foreman walks his round.",
       "Past him. The site office is dark, and the survey is still on the desk.",
       (0, -1000, GROUND, 0)),
    _b("T4B.6", "T4", "Snap-Back",
       "The portal pulls you home. S2 -> S2a, live.",
       "TRG_T4_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. The Elevated extension is erased.",
       "S2a The Severed Line. The rebels' supply route is gone.",
       (0, -1000, GROUND, 0)),
    # Sprint 3: the report Unit 14 files — and the handoff texture into
    # ch. 11b, where Josh rides a train onto a line that is not there.
    _b("T4B.6a", "T4", "The Report",
       "File the report. The line is gone — and a train will one day run into the gap.",
       "TRG_T4_Report", "objective: file the report — the line is gone",
       "The report: the extension, condemned. File it. The Squad will want it clean.",
       "Filed. Somewhere in the future, Josh will ride a train onto a line that is not there. That is the handoff — ch. 11b, the Severed Line.",
       (0, -1000, GROUND, 0)),
    _b("T4B.7", "T4", "Aftermath",
       "The track is gone. The rebels will find out on the train.",
       "TRG_T4_Aftermath", "objective: the empty sky where the track was",
       "No track. No trains. Josh will be on that line, one day — and it will dissolve under him.",
       "TRIAL 4 - COMPLETE. No one was killed. That is not the same as harmless.",
       (0, -1000, GROUND, 0)),
    _b("T4B.7a", "T4", "The Gap",
       "Stand where the track was. The crane operator is still on the site — or he is not.",
       "TRG_T4_Gap", "objective: the gap — stand where the track was",
       "No track. The sky, where steel was.",
       "The gap is the whole edit. A lifeline, gone — and the man who operated the crane either knows why, or never will.",
       (500, -1000, GROUND, 0),
       reads_flags=("t4_warned_operator", "t4_silent_operator")),
    # Deepening 2 (Nov 21): the foreman, after the report is filed —
    # he wants to know if the men get paid for a line that no longer
    # exists. A real choice, then a Sight close that reads it.
    _b("T4B.7b", "T4", "The Foreman, Again",
       "The foreman is back, asking about the men's pay. Pay him for the survey work, or leave him unpaid.",
       "TRG_T4_Foreman2", "dialogue: the foreman, again — pay him, or leave him unpaid",
       "The foreman: 'The line is condemned. Do the men still get paid?'",
       "Choice recorded. The men are paid, or they are not — and the site remembers which.",
       (500, 500, GROUND, 0)),
    _b("T4B.7c", "T4", "The Site, in Both Versions",
       "Look at the site through Timeline Sight, one last time. The extension, and no extension.",
       "TRG_T4_SiteSight", "sight: hold (3 s) — Timeline Sight: the site, in both versions",
       "The site, through the Sight. Trains full of supplies, and an empty sky.",
       "Both versions, at once. The foreman is paid, or he is not — and the lifeline is gone either way.",
       (0, -1000, GROUND, 0),
       reads_flags=("t4b_paid_foreman", "t4b_left_foreman")),
    # Deepening 3 (Nov 21): the site, the morning after — the crane
    # operator is back, asking if the line will ever come back. A real
    # choice, then a Sight close that reads it.
    _b("T4B.7d", "T4", "The Crane Operator, Again",
       "The crane operator is back on the site. Tell him the line is condemned for good, or say nothing.",
       "TRG_T4_Operator2", "dialogue: the crane operator, again — tell him, or say nothing",
       "The crane operator, back on the site. 'Will they ever rebuild the line?'",
       "Choice recorded. He knows the line is gone for good, or he keeps waiting for a train that will never come.",
       (500, 500, GROUND, 0)),
    _b("T4B.7e", "T4", "The Site, After the Men Leave",
       "Look at the site after the men leave, through Timeline Sight. The cranes, still. The sky, where steel was.",
       "TRG_T4_SiteAfter", "sight: hold (3 s) — Timeline Sight: the site, after the men leave",
       "The site, after the men leave. The cranes, still. The sky, where steel was.",
       "Both versions, at once. He knows, or he does not, and the lifeline is gone either way.",
       (0, -1000, GROUND, 0),
       reads_flags=("t4c_told_operator", "t4c_silent_operator")),
    # Deepening 4 (Nov 22): T4, +2 beats — the foreman's son.
    _b("T4B.7f", "T4", "The Foreman's Son",
       "The foreman's son asks if his father will work the line again.",
       "TRG_T4_ForemanSon", "dialogue: the foreman's son — tell him, or say nothing",
       "The foreman's son, on the site. 'Will my father work the line again? Tell me straight.'",
       "Choice recorded. He knows the line is gone for good, or he keeps waiting for a train that will never come.",
       (500, 500, GROUND, 0)),
    _b("T4B.7g", "T4", "The Site, in the Present",
       "Look at the site in the present, through Timeline Sight. The line is gone, and the yard has not changed back.",
       "TRG_T4_SitePresent", "sight: hold (3 s) — Timeline Sight: the site, in the present",
       "The site, in the present. The cranes, still. The sky, where steel was.",
       "Both versions, at once. He knows, or he does not, and the lifeline is gone either way.",
       (0, -1000, GROUND, 0),
       reads_flags=("t4d_told_son", "t4d_silent_son")),
    # Deepening 5 (Nov 22): T4, +2 beats — the crane operator's daughter.
    _b("T4B.7h", "T4", "The Crane Operator's Daughter",
       "The crane operator's daughter asks if the line will ever come back.",
       "TRG_T4_Daughter", "dialogue: the crane operator's daughter — tell her no, or say nothing",
       "The crane operator's daughter, at the yard gate. Her father still walks to the yard every morning.",
       "Choice recorded. She knows the line is gone, or she keeps waiting for the cranes to move.",
       (500, 500, GROUND, 0)),
    _b("T4B.7i", "T4", "The Yard, in the Present",
       "Look at the yard in the present, through Timeline Sight. The cranes are still, and the gate is open.",
       "TRG_T4_YardPresent", "sight: hold (3 s) — Timeline Sight: the yard, in the present",
       "The yard, in the present. The cranes, still. The sky, where steel was.",
       "Both versions, at once. She knows, or she does not, and the lifeline is gone either way.",
       (0, -1000, GROUND, 0),
       reads_flags=("t4e_told_daughter", "t4e_silent_daughter")),
    # ---- ch. T5 Trial 5: The Judge (S2a -> S3) ----
    _b("T5B.1", "T5", "Arrival, 1980s",
       "1980s Lakemont. The courthouse, before the decree.",
       "TRG_T5_Arrival", "hold (1.5 s) — the portal folds shut",
       "1980s. A judge is about to write the ruling that blocks martial law.",
       "Suits hidden. You are a clerk now.",
       (-1500, 0, GROUND, 0)),
    _b("T5B.2", "T5", "The Archive",
       "Find the ruling in the archive. Do not be seen.",
       "TRG_T5_Archive", "stealth: the archive — the ruling is in the red box",
       "The archive. Dust, and the red box.",
       "The ruling, in your hands. It would have stopped the decree.",
       (1000, 0, GROUND, 0)),
    # Sprint 3: the judge herself is in the archive, looking for the
    # same box. She is a person, not a file — and helping her is a lie
    # either way. Moral weight before the swap.
    _b("T5B.2a", "T5", "The Judge Herself",
       "The judge is in the archive, looking for the same box. Help her, or misdirect her.",
       "TRG_T5_Judge", "dialogue: the judge — help her, or point her at the wrong shelf",
       "The judge, in the archive. She is looking for the red box. So are you.",
       "She is gone, down the aisle. The red box is still in your hands.",
       (1000, 500, GROUND, 0)),
    _b("T5B.3", "T5", "Swap the Ruling",
       "Swap the ruling for a blank. The decree goes through.",
       "TRG_T5_Swap1", "checklist: 2 files — the ruling, and the judge's notes",
       "Two files. The ruling, and her notes. Swap both.",
       "Swapped. The decree will go through, and no one will know why it did not stop.",
       (1000, -500, GROUND, 0)),
    # Sprint 3: the judge keeps a second copy in her chambers. One swap
    # is not enough — stealth depth, and the edit has to be total to work.
    _b("T5B.3a", "T5", "The Second Copy",
       "A second copy, in her chambers. Swap it too, or the decree still fails.",
       "TRG_T5_SecondCopy", "stealth: the chambers — the second copy, in her desk",
       "A second copy. In her chambers. One swap is not enough.",
       "Both copies swapped. The decree will go through, and no one will know why it did not stop.",
       (1000, -1000, GROUND, 0)),
    _b("T5B.4", "T5", "The Clerk",
       "The clerk asks what you are doing. Answer her.",
       "TRG_T5_Clerk", "dialogue: the clerk — she is doing her job, and you are not",
       "The clerk: 'That box is not yours.'",
       "You are a clerk, too. She believes you. She should not have.",
       (500, 0, GROUND, 0)),
    _b("T5B.4a", "T5", "The Docket",
       "Check the docket. What is the decree's next case?",
       "TRG_T5_Docket", "objective: the docket — the decree's next case",
       "The docket. The decree's next case, already listed.",
       "The next case is a protest permit. It will be denied now. The decree does not stop at one ruling.",
       (500, -500, GROUND, 0)),
    _b("T5B.5", "T5", "The Chambers",
       "Leave through the chambers. Do not run.",
       "TRG_T5_Chambers", "objective: walk out through the chambers",
       "", "Out. The courthouse does not know what it lost.",
       (1000, -1000, GROUND, 0)),
    _b("T5B.5a", "T5", "The Judge's Note",
       "Her handwritten note, on the desk. Take it, or leave it where she will find it.",
       "TRG_T5_Note", "dialogue: the judge's note — take it, or leave it",
       "A note, in her hand. 'The decree must not pass. The city is not a courtroom.'",
       "Choice recorded. The note is either in your pocket, or on her desk where she will find it and wonder.",
       (1000, -500, GROUND, 0)),
    # Deepening 6 (Nov 22): T5, +1 beat — the swapped decree needs the
    # judge's own seal to file cleanly. Pick the seal she actually uses.
    _b("T5B.5b", "T5", "The Judge's Seal",
       "The decree needs the judge's seal to file. Pick the seal she actually uses.",
       "TRG_T5_JudgeSeal", "puzzle: pick the seal the judge actually uses (D.pick)",
       "Three seals, in the chambers drawer. One of them is hers.",
       "Sealed. The small brass seal, worn smooth — the decree files cleanly.",
       (1000, -500, GROUND, 0)),
    _b("T5B.6", "T5", "Snap-Back",
       "The portal pulls you home. S2a -> S3, live.",
       "TRG_T5_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. Martial law is declared.",
       "S3 Martial Law. Checkpoints, curfews, the wall.",
       (-1000, 0, GROUND, 0)),
    # Sprint 3: the decree, read aloud on the courthouse steps — and the
    # handoff texture into ch. 12, where Josh is recruited because of it.
    _b("T5B.6a", "T5", "The Decree, Read Aloud",
       "The decree is read on the courthouse steps. Hear the crowd.",
       "TRG_T5_Decree", "objective: the decree, read aloud — hear the crowd",
       "On the steps, a clerk reads the decree. The crowd is quiet.",
       "Martial law, read aloud. The F.A.R. will rise because of this — and Josh will be recruited because of it. That is the handoff — ch. 12.",
       (-1000, 0, GROUND, 0)),
    _b("T5B.7", "T5", "Aftermath",
       "The decree is on every screen. You wrote it, in a way.",
       "TRG_T5_Aftermath", "objective: the screens — the President's decree, everywhere",
       "The decree, on every screen. You swapped two files, and a city changed.",
       "TRIAL 5 - COMPLETE. The F.A.R. will rise because of this. So will the wall.",
       (-1000, 0, GROUND, 0)),
    _b("T5B.7a", "T5", "The First Checkpoint",
       "The first checkpoint, on the courthouse steps. The judge's note is in your pocket — or it is not.",
       "TRG_T5_Checkpoint", "objective: the first checkpoint — martial law, on the courthouse steps",
       "A checkpoint, on the steps. The decree, already enforced.",
       "The checkpoint is the whole edit. The note you took — or left — is the only thing in the city that says what she meant.",
       (-1000, 500, GROUND, 0),
       reads_flags=("t5_took_note", "t5_left_note")),
    # Deepening 2 (Nov 21): the clerk, after the decree is read — she
    # wants to know if the ruling she filed was real. A real choice,
    # then a pick puzzle about which case the decree kills first.
    _b("T5B.7b", "T5", "The Clerk, Again",
       "The clerk is back, asking about the ruling she filed. Tell her the truth, or lie to her.",
       "TRG_T5_Clerk2", "dialogue: the clerk, again — tell her the truth, or lie",
       "The clerk: 'The ruling. Was it real? I filed it. I need to know.'",
       "Choice recorded. She knows, or she does not — and the decree goes through either way.",
       (500, 500, GROUND, 0)),
    _b("T5B.7c", "T5", "The Docket's Second Case",
       "The docket lists the decree's next case. Pick the case it kills first.",
       "TRG_T5_Docket2", "puzzle: pick the case the decree kills first (D.pick)",
       "Three cases on the docket. One of them is the protest permit.",
       "The permit. The decree does not stop at one ruling — the march is already illegal.",
       (500, -500, GROUND, 0)),
    # Deepening 3 (Nov 21): the courthouse, the morning after — the
    # judge is back in the archive, asking if the decree can be
    # undone. A real choice, then a pick puzzle about which ruling
    # she would write next.
    _b("T5B.7d", "T5", "The Judge, Again",
       "The judge is back in the archive. Tell her the ruling was swapped, or lie to her.",
       "TRG_T5_Judge2", "dialogue: the judge, again — tell her the truth, or lie",
       "The judge, back in the archive. 'Can the decree be undone? Tell me it can.'",
       "Choice recorded. She knows the ruling was swapped, or she keeps believing the law still holds.",
       (500, 500, GROUND, 0)),
    _b("T5B.7e", "T5", "The Judge's Next Ruling",
       "The judge has three rulings drafted. Pick the one she would write next.",
       "TRG_T5_Ruling2", "puzzle: pick the ruling the judge would write next (D.pick)",
       "Three rulings, drafted. One of them can stop a decree. The other two cannot.",
       "The injunction. She would try to stop it in court, while there is still a court to stop it in.",
       (500, -500, GROUND, 0),
       reads_flags=("t5c_told_judge", "t5c_lied_judge")),
    # Deepening 4 (Nov 22): T5, +2 beats — the clerk's daughter.
    _b("T5B.7f", "T5", "The Clerk's Daughter",
       "The clerk's daughter asks what her mother filed that day.",
       "TRG_T5_Daughter", "dialogue: the clerk's daughter — tell her the truth, or lie",
       "The clerk's daughter, in the archive. 'What did my mother file that day? I want to know what she signed.'",
       "Choice recorded. She knows the truth about the file, or she keeps believing the law still holds.",
       (500, 500, GROUND, 0)),
    _b("T5B.7g", "T5", "The Docket's Third Case",
       "The docket lists the decree's next case. Pick the case it kills next.",
       "TRG_T5_Docket3", "puzzle: pick the case the decree kills next (D.pick)",
       "Three cases on the docket. One of them is the march's permit.",
       "The permit. The decree does not stop at one ruling — the march is next.",
       (500, -500, GROUND, 0),
       reads_flags=("t5d_told_daughter", "t5d_lied_daughter")),
    # Deepening 5 (Nov 22): T5, +2 beats — the march, years later.
    _b("T5B.7h", "T5", "The March, Years Later",
       "A marcher from the plaza asks if the permit renewal ever came through.",
       "TRG_T5_Marcher", "dialogue: the marcher — tell her it came through, or lie",
       "A marcher, at the courthouse steps. She marched for a year, and the decree never lifted.",
       "Choice recorded. She knows the permit came through, or she keeps believing the decree still holds.",
       (500, 500, GROUND, 0)),
    _b("T5B.7i", "T5", "The Courthouse, in the Present",
       "Look at the courthouse in the present, through Timeline Sight. The march is on the docket.",
       "TRG_T5_CourthousePresent", "sight: hold (3 s) — Timeline Sight: the courthouse, in the present",
       "The courthouse, in the present. The docket, and the march's permit, renewed.",
       "Both versions, at once. She knows, or she does not, and the march happened either way.",
       (500, -500, GROUND, 0),
       reads_flags=("t5e_told_marcher", "t5e_lied_marcher")),
    # ---- ch. T6 Trial 6: The Family (S3 -> S3a) ----
    _b("T6B.1", "T6", "Arrival, 1990s",
       "1990s Lakemont. A family is about to move here.",
       "TRG_T6_Arrival", "hold (1.5 s) — the portal folds shut",
       "1990s. Josh's parents are about to move to Lakemont. Rivers wants them never to.",
       "Suits hidden. You are a postman now.",
       (-1500, 0, GROUND, 0)),
    _b("T6B.2", "T6", "The Job Letter",
       "Intercept the job letter. It is the reason they move.",
       "TRG_T6_Letter", "stealth: the post office — the letter is in the morning sort",
       "The post office. The job letter, in the morning sort.",
       "Letter in hand. The job that would have brought them here.",
       (0, -1000, GROUND, 0)),
    # Sprint 3: the postman is proud of his round — thirty years, every
    # house. Keep him talking while the letter is palmed. The cruelty is
    # the point, and he never knows it happened.
    _b("T6B.2a", "T6", "The Postman's Round",
       "The postman is proud of his round. Keep him talking while the letter is palmed.",
       "TRG_T6_Postman", "dialogue: the postman — his round, or the weather",
       "The postman, sorting the morning mail. Thirty years on this round.",
       "He walks on, proud of his round. The job letter is in your pocket.",
       (0, -500, GROUND, 0)),
    _b("T6B.3", "T6", "Swap the Letter",
       "Swap it for a rejection. They never move.",
       "TRG_T6_Swap", "hold (3 s): swap the letter — a rejection, in the same envelope",
       "The envelope. The rejection, inside. Seal it.",
       "Swapped. They will stay where they are. Josh will never be born here.",
       (0, -1000, GROUND, 0)),
    _b("T6B.4", "T6", "The Moving Van",
       "Redirect the van. It is already on the road.",
       "TRG_T6_Van", "dialogue: the driver — a wrong address, a better job, a lie",
       "The driver: 'Riverside? I have never heard of it.'",
       "He turns the van around. The furniture goes back. So does their life.",
       (-1000, 0, GROUND, 0)),
    # Sprint 3: look in the van before it turns around — a crib, a lamp,
    # a box in a child's handwriting. The edit's cost, in furniture.
    _b("T6B.4a", "T6", "The Van's Cargo",
       "Look in the van. A crib, a lamp, a box marked with a boy's name.",
       "TRG_T6_Cargo", "objective: look in the van — a family's life, packed",
       "The van, open. A crib. A lamp. A box, in a child's handwriting: Josh's room.",
       "You close the doors. You did not hurt anyone. You erased a childhood. That is worse, somehow.",
       (-1000, 500, GROUND, 0)),
    _b("T6B.4b", "T6", "The Neighbour",
       "A neighbour asks if the family is moving in. Tell her they changed their minds, or say nothing.",
       "TRG_T6_Neighbour", "dialogue: the neighbour — tell her they changed their minds, or say nothing",
       "A neighbour, with a pie. 'Are they moving in? I was going to bring this over.'",
       "Choice recorded. She either knows the family is not coming, or she waits with a pie for people who will never arrive.",
       (-1000, -500, GROUND, 0)),
    _b("T6B.5", "T6", "The House",
       "Look at the house they will never live in.",
       "TRG_T6_House", "objective: the empty house, on Josh's street",
       "The house. Empty. It will belong to someone else now.",
       "You did not hurt anyone. You erased a childhood. That is worse, somehow.",
       (1000, 0, GROUND, 0)),
    _b("T6B.5a", "T6", "The For Sale Sign",
       "The house gets a For Sale sign. It will belong to someone else now.",
       "TRG_T6_Sign", "objective: the For Sale sign — the house, on the market",
       "A sign, in the yard. For Sale.",
       "The sign is the whole edit. A house, a street, a childhood — on the market.",
       (1000, 500, GROUND, 0)),
    # Deepening 6 (Nov 22): T6, +1 beat — the family's car is coming
    # back up the street, and Unit 14 has to be gone before it turns in.
    _b("T6B.5b", "T6", "The Car, Coming Back",
       "The family's car is coming back up the street. Be gone before it turns in.",
       "TRG_T6_Street1", "checklist: 3 turns — leave the street before the car turns in (fail: the father sees you at his door, restart the beat)",
       "Headlights, at the end of the street. The father changed his mind.",
       "Gone. The car turns into the drive, and the street is empty behind it.",
       (500, 500, GROUND, 0)),
    _b("T6B.6", "T6", "Snap-Back",
       "The portal pulls you home. S3 -> S3a, live.",
       "TRG_T6_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. Josh's street rewrites itself.",
       "S3a No Home. His mom is a stranger. His room belongs to someone else.",
       (1000, 0, GROUND, 0)),
    # Sprint 3: the house, with strangers in it — a porch light comes
    # on. The handoff texture into ch. 13c, where Josh comes home to
    # that same light and his mom is a stranger.
    _b("T6B.6a", "T6", "The Stranger's Porch Light",
       "The house, with strangers in it. A porch light comes on.",
       "TRG_T6_Porch", "objective: the house, with strangers in it — a porch light comes on",
       "The house. A porch light comes on. Someone else lives here now.",
       "The light stays on. Josh will come home to that light one day, and his mom will be a stranger. That is the handoff — ch. 13c.",
       (1000, 0, GROUND, 0)),
    _b("T6B.7", "T6", "Aftermath",
       "No one was hurt. A life was still taken.",
       "TRG_T6_Aftermath", "objective: the stranger's house — Josh's house, not his",
       "The house, with strangers in it. Josh will come home to this, one day.",
       "TRIAL 6 - COMPLETE. The most personal ripple. No one was killed.",
       (1000, 0, GROUND, 0)),
    _b("T6B.7a", "T6", "The New Family",
       "Look at the house through Timeline Sight. The family who lives there now.",
       "TRG_T6_NewFamily", "sight: hold (3 s) — Timeline Sight: the family who lives in Josh's house now",
       "The house, through the Sight. A family, at dinner. Not Josh's family.",
       "They are happy here. That is the worst part — the edit worked, and someone else got the childhood.",
       (1000, -500, GROUND, 0),
       reads_flags=("t6_told_neighbour", "t6_silent_neighbour")),
    # Deepening 2 (Nov 21): the neighbour, after the sign goes up —
    # she still has the pie, and she wants to know if the family is
    # happy where they are. A real choice, then a Sight close.
    _b("T6B.7b", "T6", "The Neighbour, Again",
       "The neighbour is back, with the pie. Reassure her the family is happy where they are, or say nothing.",
       "TRG_T6_Neighbour2", "dialogue: the neighbour, again — reassure her, or say nothing",
       "The neighbour, with the pie. 'Are they happy, where they went? I made this for them.'",
       "Choice recorded. She eats the pie herself, or she keeps waiting — and the house is sold either way.",
       (-500, 0, GROUND, 0)),
    _b("T6B.7c", "T6", "The Porch Light, in Both Versions",
       "Look at the house through Timeline Sight, one last time. The porch light, in both versions.",
       "TRG_T6_PorchSight", "sight: hold (3 s) — Timeline Sight: the porch light, in both versions",
       "The house, through the Sight. A porch light on, and a porch light off.",
       "Both versions, at once. She knows, or she does not — and someone else got the childhood either way.",
       (1000, -500, GROUND, 0),
       reads_flags=("t6b_reassured", "t6b_silent2")),
    # Deepening 3 (Nov 21): the house, the morning after — the new
    # family's boy is playing in the yard, asking who lived here
    # before him. A real choice, then a Sight close that reads it.
    _b("T6B.7d", "T6", "The New Family's Boy",
       "The new family's boy is playing in the yard. Tell him about the family who almost lived here, or say nothing.",
       "TRG_T6_Boy2", "dialogue: the new family's boy — tell him, or say nothing",
       "The new family's boy, playing in the yard. 'Did anyone live here before us?'",
       "Choice recorded. He knows a family almost lived here, or he keeps playing in a yard whose story he will never hear.",
       (-500, 0, GROUND, 0)),
    _b("T6B.7e", "T6", "The House, at Dusk",
       "Look at the house at dusk, through Timeline Sight. The porch light comes on for someone else's family.",
       "TRG_T6_HouseDusk", "sight: hold (3 s) — Timeline Sight: the house, at dusk",
       "The house, at dusk. The porch light comes on for someone else's family.",
       "Both versions, at once. He knows, or he does not, and someone else got the childhood either way.",
       (1000, -500, GROUND, 0),
       reads_flags=("t6c_told_boy", "t6c_silent_boy")),
    # Deepening 4 (Nov 22): T6, +2 beats — the boy, grown.
    _b("T6B.7f", "T6", "The Boy, Grown",
       "The boy is older now, and asks who lived in the house before him.",
       "TRG_T6_Grown", "dialogue: the boy, grown — tell him, or say nothing",
       "The boy, older now, in the yard. 'Who lived in this house before us? Was it a family like mine?'",
       "Choice recorded. He knows a family lived here, or he keeps asking the walls.",
       (-500, 0, GROUND, 0)),
    _b("T6B.7g", "T6", "The House, in the Present",
       "Look at the house in the present, through Timeline Sight. The family inside has not changed.",
       "TRG_T6_HousePresent", "sight: hold (3 s) — Timeline Sight: the house, in the present",
       "The house, in the present. The porch light comes on for the family inside.",
       "Both versions, at once. He knows, or he does not, and someone else got the childhood either way.",
       (1000, -500, GROUND, 0),
       reads_flags=("t6d_told_grown", "t6d_silent_grown")),
    # Deepening 5 (Nov 22): T6, +2 beats — the new family's daughter.
    _b("T6B.7h", "T6", "The New Family's Daughter",
       "The new family's daughter asks who lived in the house before them.",
       "TRG_T6_Daughter", "dialogue: the new family's daughter — tell her, or say nothing",
       "The new family's daughter, in the yard. She found a nail where a picture hung.",
       "Choice recorded. She knows a family lived here, or she keeps asking the walls.",
       (-500, 0, GROUND, 0)),
    _b("T6B.7i", "T6", "The Porch, in the Present",
       "The new family leaves something on the porch to mark the house as theirs. Pick what they leave.",
       "TRG_T6_PorchPresent", "puzzle: pick what the new family leaves on the porch (D.pick)",
       "Three things on the porch. One of them says this house is theirs now.",
       "The plant is right. They put down roots, and the house keeps them.",
       (1000, -500, GROUND, 0),
       reads_flags=("t6e_told_daughter", "t6e_silent_daughter")),
    # ---- ch. T7 Trial 7: The Mayor (S3a -> S4) ----
    _b("T7B.1", "T7", "Arrival, City Hall",
       "City Hall, before the protest. A mayor who would negotiate.",
       "TRG_T7_Arrival", "hold (1.5 s) — the portal folds shut",
       "City Hall. A mayor is about to offer the protesters a deal.",
       "Suits hidden. You are an aide now.",
       (-2000, 0, GROUND, 0)),
    _b("T7B.2", "T7", "The Plaza",
       "Blend in on the plaza. The protest is building.",
       "TRG_T7_Plaza", "stealth: the plaza — do not stand out, do not be seen twice",
       "The plaza. People, signs, a crowd that does not know what is coming.",
       "You are in. Nobody has looked at you twice.",
       (-1500, 0, GROUND, 0)),
    # Sprint 3: a protester asks what the mayor will offer. Unit 14
    # lies to her face — either way, she walks into what he made.
    _b("T7B.2a", "T7", "The Protester",
       "A protester asks what the mayor will offer. Lie to her face.",
       "TRG_T7_Protester", "dialogue: the protester — the deal, or the truth",
       "A protester, with a sign. 'What will he offer us? Do you know?'",
       "She believes you — or she believes the march. Either way, she is walking into what you made.",
       (-1500, 500, GROUND, 0)),
    _b("T7B.3", "T7", "The Deal",
       "Find the deal. It is on the mayor's desk.",
       "TRG_T7_Deal", "dialogue: the mayor's aide — she trusts you, and she should not",
       "The aide: 'The mayor will offer them a deal. Peace, for a price.'",
       "The deal, in your hands. It would have worked.",
       (0, 500, GROUND, 0)),
    _b("T7B.4", "T7", "Burn the Deal",
       "Burn the deal. The crackdown happens instead.",
       "TRG_T7_Burn", "hold (3 s): burn the deal — the only copy",
       "The paper. The flame. The only copy.",
       "Burned. The mayor will have nothing to offer. The Guard will do the rest.",
       (0, 0, GROUND, 0)),
    # Sprint 3: the aide has a second copy of the deal in her bag. One
    # burn is not enough — the edit has to be total to work.
    _b("T7B.4a", "T7", "The Aide's Copy",
       "The aide has a second copy of the deal in her bag. Take it too.",
       "TRG_T7_Bag", "stealth: the aide's bag — the second copy, folded small",
       "Her bag. A second copy, folded small. One burn is not enough.",
       "Both copies gone. The mayor will have nothing to offer. The Guard will do the rest.",
       (0, 500, GROUND, 0)),
    _b("T7B.4b", "T7", "The Mayor's Speech",
       "The mayor's prepared speech, on his desk. Read what he was going to say.",
       "TRG_T7_Speech", "objective: the mayor's speech — read what he was going to say",
       "The speech, on his desk. 'We can do better than a crackdown.'",
       "He was going to say it. He will never get the chance. The paper burns with the deal.",
       (0, -500, GROUND, 0)),
    _b("T7B.5", "T7", "The Garage",
       "Leave through the garage. Do not run.",
       "TRG_T7_Garage", "objective: walk out through the garage",
       "", "Out. City Hall does not know what it lost.",
       (1500, -1000, GROUND, 0)),
    _b("T7B.5a", "T7", "The Aide, Crying",
       "The aide realises the deal is gone. Comfort her, or walk past.",
       "TRG_T7_Aide", "dialogue: the aide, crying — comfort her, or walk past",
       "The aide, crying. 'The deal was real. I held it. Where did it go?'",
       "Choice recorded. She either believes someone cares, or she learns that no one in this building does.",
       (1500, -500, GROUND, 0)),
    # Deepening 6 (Nov 22): T7, +1 beat — three lists on the sergeant's
    # desk, and only one of them is tonight's crackdown list.
    _b("T7B.5b", "T7", "The Guard's List",
       "Three lists on the sergeant's desk. Pick the one that is tonight's list.",
       "TRG_T7_GuardList", "puzzle: pick tonight's crackdown list (D.pick)",
       "Three lists, one desk. The crackdown has a list, and it is tonight's.",
       "The typed list, fresh ink. The names on it are the crowd on the steps.",
       (1500, -1000, GROUND, 0)),
    _b("T7B.6", "T7", "Snap-Back",
       "The portal pulls you home. S3a -> S4, live.",
       "TRG_T7_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. The crackdown happens.",
       "S4 Lockdown. The campus is sealed. The spiders patrol.",
       (0, 0, GROUND, 0)),
    # Sprint 3: the Guard boxes the crowd in, watched from the steps —
    # and the handoff texture into ch. 15, where Ava dies on comms in
    # the middle of the crackdown this edit caused.
    _b("T7B.6a", "T7", "The Crowd, Boxed In",
       "The Guard boxes the crowd in. Watch from the steps.",
       "TRG_T7_Boxed", "objective: the Guard boxes the crowd in — watch from the steps",
       "From the steps: the Guard, moving in. The crowd has nowhere to go.",
       "Boxed in. The crackdown you made. Ava will die on comms in the middle of it — ch. 15. That is the handoff.",
       (0, 0, GROUND, 0)),
    _b("T7B.7", "T7", "Aftermath",
       "The Guard boxes the crowd in. You made that happen.",
       "TRG_T7_Aftermath", "objective: the sealed campus — alarms, spiders, silence",
       "Alarms. Spiders. Silence where a crowd was.",
       "TRIAL 7 - COMPLETE. The last edit. The war is now a lockdown.",
       (0, 0, GROUND, 0)),
    _b("T7B.7a", "T7", "The Empty Podium",
       "The podium where the mayor would have spoken. Look at it through Timeline Sight.",
       "TRG_T7_Podium", "sight: hold (3 s) — Timeline Sight: the podium where the mayor would have spoken",
       "The podium, empty. A speech, never given.",
       "The podium is the whole edit. A deal, burned — and the aide you comforted, or walked past, is the only one who knows it existed.",
       (0, 500, GROUND, 0),
       reads_flags=("t7_comforted_aide", "t7_walked_past")),
    # Deepening 2 (Nov 21): the aide, after the crowd is boxed in —
    # she is still on the steps, and she wants to know if the deal
    # was ever real. A real choice, then a Sight close that reads it.
    _b("T7B.7b", "T7", "The Aide, Again",
       "The aide is still on the steps. Comfort her again, or walk past her again.",
       "TRG_T7_Aide2", "dialogue: the aide, again — comfort her, or walk past",
       "The aide, on the steps. 'The deal was real. I held it. Tell me it was real.'",
       "Choice recorded. She believes someone saw it, or she learns no one in this building did.",
       (1500, -500, GROUND, 0)),
    _b("T7B.7c", "T7", "The Podium, in Both Versions",
       "Look at the podium through Timeline Sight, one last time. The speech, and no speech.",
       "TRG_T7_PodiumSight", "sight: hold (3 s) — Timeline Sight: the podium, in both versions",
       "The podium, through the Sight. A mayor speaking, and an empty stage.",
       "Both versions, at once. She knows, or she does not — and the crackdown happened either way.",
       (0, 500, GROUND, 0),
       reads_flags=("t7b_comforted_again", "t7b_walked_again")),
    # Deepening 3 (Nov 21): City Hall, the morning after — the mayor
    # is back in his office, asking what happened to his deal. A real
    # choice, then a Sight close that reads it.
    _b("T7B.7d", "T7", "The Mayor, Again",
       "The mayor is back in his office. Tell him the deal was burned, or say nothing.",
       "TRG_T7_Mayor2", "dialogue: the mayor, again — tell him, or say nothing",
       "The mayor, back in his office. 'Where is my deal? I had a deal on my desk.'",
       "Choice recorded. He knows the deal was burned, or he keeps looking for a paper that no longer exists.",
       (0, 500, GROUND, 0)),
    _b("T7B.7e", "T7", "The Podium, at Night",
       "Look at the podium at night, through Timeline Sight. The speech, never given, in a hall that is empty now.",
       "TRG_T7_PodiumNight", "sight: hold (3 s) — Timeline Sight: the podium, at night",
       "The podium, at night. The speech, never given, in a hall that is empty now.",
       "Both versions, at once. He knows, or he does not, and the crackdown happened either way.",
       (0, 500, GROUND, 0),
       reads_flags=("t7c_told_mayor", "t7c_silent_mayor")),
    # Deepening 4 (Nov 22): T7, +2 beats — the protester, again.
    _b("T7B.7f", "T7", "The Protester, Again",
       "The protester from the plaza is back, and asks if the deal was ever real.",
       "TRG_T7_Protester2", "dialogue: the protester, again — tell her the truth, or lie",
       "The protester, back on the plaza. 'Was the deal ever real, or did the city just pay to make us go away?'",
       "Choice recorded. She knows the deal was real, or she keeps believing the march.",
       (-1500, 500, GROUND, 0)),
    _b("T7B.7g", "T7", "The Podium, in the Present",
       "Look at the podium in the present, through Timeline Sight. The deal was signed, and the city paid it.",
       "TRG_T7_PodiumPresent", "sight: hold (3 s) — Timeline Sight: the podium, in the present",
       "The podium, in the present. The speech, never given, in a hall that is empty now.",
       "Both versions, at once. She knows, or she does not, and the crackdown happened either way.",
       (0, 500, GROUND, 0),
       reads_flags=("t7d_told_protester", "t7d_lied_protester")),
    # Deepening 5 (Nov 22): T7, +2 beats — the aide, years later.
    _b("T7B.7h", "T7", "The Aide, Years Later",
       "The mayor's aide is back, and asks if the deal was ever signed.",
       "TRG_T7_AideLater", "dialogue: the aide, years later — tell her it was never signed, or lie",
       "The mayor's aide, on the plaza. She carried the papers, and she never saw the mayor's name.",
       "Choice recorded. She knows the deal was never signed, or she keeps believing the city paid it.",
       (-1500, 500, GROUND, 0)),
    _b("T7B.7i", "T7", "City Hall, in the Present",
       "Look at City Hall in the present, through Timeline Sight. The deal was never signed, and the city paid it anyway.",
       "TRG_T7_CityHallPresent", "sight: hold (3 s) — Timeline Sight: City Hall, in the present",
       "City Hall, in the present. The podium, empty, and the plaza, paid for.",
       "Both versions, at once. She knows, or she does not, and the crackdown happened either way.",
       (0, 500, GROUND, 0),
       reads_flags=("t7e_told_aide", "t7e_lied_aide")),
]
# Fail states for the deepening-6 gameplay beats (Nov 22). A fail is a
# retry, never a death (the combat_deep convention): the beat restarts
# from its own start, and the world reacts — the mark gets away, the
# watch tightens, the wrong file burns. The cost is headache (the Sight
# flares as you slip away, 0..100 like the rest of the meter) — never a
# checkpoint, because no trial promises one mid-beat; the only
# checkpoints are the chapter autosaves in game_state.AUTOSAVE_CHECKPOINTS,
# and trials_difficulty.py pins that.
FAIL_STATES = {
    "T2B.10c": {"fail": "Pick the wrong roof and the second man sees Tyler tying the arsonist up.",
                "retry_from": "T2B.10c",
                "consequence": "The second man runs to warn the landlord — the landlord's next arsonist comes sooner, and the block's memorial will carry a second name.",
                "cost": ("headache", 5)},
    "T2B.10d": {"fail": "Seen twice on the rooftops and the second man raises the alarm.",
                "retry_from": "T2B.10d",
                "consequence": "The alley is watched when you leave — Tyler has to carry the arsonist out the front, past the neighbours.",
                "cost": ("headache", 5)},
    "T3B.10a": {"fail": "The man in the grey coat keeps you in sight to the third turn.",
                "retry_from": "T3B.10a",
                "consequence": "He sees your face and the car's plates — the councilman's people know a donor was at the garage, and the plaza's cameras know his face a little earlier.",
                "cost": ("headache", 5)},
    "T4B.5b": {"fail": "Link the papers wrong and you wait at the wrong crane.",
               "retry_from": "T4B.5b",
               "consequence": "The night foreman walks the site and logs a stranger — the Squad's file on the severed line gets a footnote it should not have.",
               "cost": ("headache", 5)},
    "T4B.5c": {"fail": "Seen twice in the floodlights and the foreman calls the site office.",
               "retry_from": "T4B.5c",
               "consequence": "The survey is locked in the safe — Unit 14 files the report from memory instead, and the condemnation reads thinner.",
               "cost": ("headache", 5)},
    "T5B.5b": {"fail": "Pick the wrong seal and the filing clerk rejects the decree.",
               "retry_from": "T5B.5b",
               "consequence": "The decree files a day late — the first checkpoint goes up a day late, and the march gets one more night.",
               "cost": ("headache", 5)},
    "T6B.5b": {"fail": "The father sees you at his door before the car turns in.",
               "retry_from": "T6B.5b",
               "consequence": "The family remembers a man at the door — Josh's mom will one day describe him to a stranger, and the description will be right.",
               "cost": ("headache", 5)},
    "T7B.5b": {"fail": "Pick the wrong list and you burn last week's names.",
               "retry_from": "T7B.5b",
               "consequence": "The aide's name is on the list you left behind — she will be at the plaza when the Guard moves in.",
               "cost": ("headache", 5)},
}

# Dialogue choices for the dialogue beats. Format (tag, line, response)
# — the quest_beats.DIALOGUE shape ("tag_text_response").
DIALOGUE = {
    "T2B.3a": [
        ("ask_about_him", "Ask about the man. Who was he, and who sent him?",
         "The tenant: 'The landlord's man. He comes when the rent is late.' (Flag: tenant_named_landlord)"),
        ("warn_her", "Warn her: get off the roof, get out of the building. Tonight it burns.",
         "The tenant: 'Tonight? You know?' She runs for the stairs. (Flag: tenant_warned)"),
    ],
    "T2B.6": [
        ("save_child", "Save the child first. The building can burn.",
         "Tyler: 'The child, then. Go.' (Flag: saved_child_1978 — the micro-ripple.)"),
        ("save_building", "Stop the fire first. Thirty people live here.",
         "John: 'The can, then. Fast.' (The child is carried out after — the fire is partial either way.)"),
    ],
    "T2B.10a": [
        ("tell_them", "Tell the police everything: the landlord, the money, the Golden Lantern.",
         "Tyler: 'They will not believe all of it. They will believe enough.'"),
        ("say_nothing", "Say nothing. Let them find him tied up, and wonder.",
         "John: 'Let them wonder. The landlord will wonder more.'"),
    ],
    "T3B.2a": [
        ("pump_him", "Pump him: where does the councilman go when the speeches end?",
         "The waiter: 'The service corridor, eleven sharp. Every year.' (Flag: waiter_schedule)"),
        ("deflect", "Deflect: smile, take the champagne, say nothing useful.",
         "The waiter moves on. You will have to watch the corridor yourself. (Flag: waiter_deflected)"),
    ],
    "T3B.3": [
        ("the_kickback", "Ask about the kickback. Let him brag.",
         "The donor: 'He blocked Rivers for a kickback. He will do it again next year.'"),
        ("the_funding", "Ask about the funding. What did Rivers lose?",
         "The donor: 'Years. Rivers lost years because of that man.'"),
    ],
    "T3B.7": [
        ("still_isabella", "It is still about Isabella. It has always been about Isabella.",
         "The assistant: 'Then why does it feel like it is about you now?'"),
        ("the_city", "It is about the city now. Someone has to fix it.",
         "The assistant: 'Fix it? Or own it?'"),
    ],
    "T3B.7a": [
        ("apologise", "Apologise. 'I know what it looked like. It was still the right call.'",
         "The assistant: 'Was it? Or was it the easy one?' She does not look at you."),
        ("double_down", "Double down. 'He blocked the research. The research saves lives.'",
         "The assistant: 'So does a city that trusts you. You are spending that, too.'"),
    ],
    "T3B.9a": [
        ("the_donor", "You are a donor. The car is a loaner. Tip him, and walk out.",
         "The attendant pockets the tip. 'Nice car, sir.' He forgets the plates."),
        ("the_lost", "You are lost. Ask him the way to the plaza, and walk out the other way.",
         "The attendant points. 'Plaza is that way, sir.' You walk out the other way."),
    ],
    "T3B.12": [
        ("for_isabella", "It was for Isabella. It was always for Isabella.",
         "You say it again. It sounds thinner, this time."),
        ("for_the_city", "It was for the city. The city needed it.",
         "You say it. The city did not ask."),
    ],
    "T4B.4": [
        ("bribe", "Bribe him. Money is quiet.",
         "The foreman takes it. He forgets your face."),
        ("threat", "Threaten him. He has a family.",
         "The foreman goes pale. He will not talk. He will not sleep, either."),
        ("truth", "Tell him the truth: the extension will kill people one day.",
         "The foreman: 'Then why are you here?' You have no good answer."),
    ],
    "T4B.2a": [
        ("cigarettes", "Offer him cigarettes. Men on night rounds always take them.",
         "The watchman takes two. 'You are a surveyor, then. Survey away.'"),
        ("the_truth", "Tell him the truth: the extension will be condemned, and his round will end with it.",
         "The watchman: 'Then I will find another round. But not tonight.' He walks on."),
    ],
    "T5B.2a": [
        ("help_her", "Help her find it. You are a clerk, and clerks help.",
         "The judge: 'Thank you. The ruling matters more than you know.' It does. That is the problem."),
        ("the_shelf", "Point her at the wrong shelf. She will look there for an hour.",
         "The judge thanks you and walks to the wrong shelf. An hour, bought with a lie."),
    ],
    "T5B.4": [
        ("fellow_clerk", "You are a clerk too. She believes you.",
         "The clerk: 'Oh. Sorry. The red box, then.'"),
        ("the_judge", "The judge sent you. She nods, and lets you pass.",
         "The clerk: 'Of course. Sorry, sir.'"),
    ],
    "T6B.4": [
        ("wrong_address", "Give him a wrong address. Riverside does not exist, today.",
         "The driver: 'Riverside? I have never heard of it.' He turns around."),
        ("better_job", "Offer him a better job, elsewhere. He takes it.",
         "The driver: 'A better job? Where do I sign?' He turns around."),
    ],
    "T6B.2a": [
        ("the_round", "Ask about his round. Thirty years, and he knows every house.",
         "The postman: 'Thirty years. I know every house on it.' He does not know you just took one."),
        ("the_weather", "Talk about the weather. It is the safest lie in the world.",
         "The postman: 'Rain by noon, I reckon.' You agree. The letter is in your pocket."),
    ],
    "T7B.2a": [
        ("the_deal", "Tell her the mayor will offer a deal. It is what she wants to hear.",
         "The protester: 'Then we wait. We can wait.' She will wait for a deal that no longer exists."),
        ("the_truth", "Tell her the truth: the mayor is afraid, and afraid men do not offer.",
         "The protester: 'Then we march anyway.' She will march into a crackdown you made."),
    ],
    "T7B.3": [
        ("the_deal", "Ask about the deal. What would it have given them?",
         "The aide: 'Peace, for a price. It would have worked.'"),
        ("the_mayor", "Ask about the mayor. Is he afraid?",
         "The aide: 'He is afraid. That is why he is offering.'"),
    ],

    # Deepening (Nov 21): one real choice per trial — the flag is read
    # by the trial's post-ripple consequence beat (.b / .7a / .12b).
    "T2B.10b": [
        ("press_him", "Press him: say the landlord's name, or you walk out of here with the police anyway.",
         "The arsonist: 'The landlord. He paid me at the Golden Lantern.' (Flag: t2_pressed_name)"),
        ("let_him_go", "Let him go quiet. The name does not change what happens next.",
         "He says nothing. The landlord will hire another man. (Flag: t2_let_quiet)"),
    ],
    "T3B.7b": [
        ("fund_research", "Fund the research. That is what the money was always for.",
         "The assistant: 'The research, then. It had better be worth him.' (Flag: t3_fund_research)"),
        ("keep_city", "Keep it for the city. The plaza, the cameras, the name on the brass.",
         "The assistant: 'The city, then. You are buying it, one dead man at a time.' (Flag: t3_keep_city)"),
    ],
    "T4B.4a": [
        ("warn_him", "Warn him: the line is condemned, and his round ends with it. Get off the crane.",
         "The operator climbs down. 'Then I will find another line.' (Flag: t4_warned_operator)"),
        ("say_nothing", "Say nothing. He is a surveyor's problem, not yours.",
         "The operator goes back to the crane. He will be on it when the line is condemned. (Flag: t4_silent_operator)"),
    ],
    "T5B.5a": [
        ("take_it", "Take the note. It is the only thing in the city that says what she meant.",
         "The note, in your pocket. 'The decree must not pass.' (Flag: t5_took_note)"),
        ("leave_it", "Leave it on her desk. She will find it, and wonder who read it.",
         "The note stays. She will find it, and wonder. (Flag: t5_left_note)"),
    ],
    "T6B.4b": [
        ("tell_her", "Tell her: they changed their minds. They are not coming.",
         "The neighbour: 'Oh. I made a pie.' She takes it back inside. (Flag: t6_told_neighbour)"),
        ("say_nothing", "Say nothing. Let her wait with the pie.",
         "She waits, with the pie, for people who will never arrive. (Flag: t6_silent_neighbour)"),
    ],
    "T7B.5a": [
        ("comfort_her", "Comfort her: the deal was real, and someone saw it.",
         "The aide: 'You saw it too? Then it was real.' (Flag: t7_comforted_aide)"),
        ("walk_past", "Walk past. She is an aide's problem, not yours.",
         "You walk past. She cries alone, in City Hall. (Flag: t7_walked_past)"),
    ],

    # Deepening 2 (Nov 21): one real choice per trial, after the
    # snap-back — the flag is read by the trial's Sight close (.d / .c),
    # never by a branch. The trial still ends the same way.
    "T2B.12c": [
        ("tell_her", "Tell her the truth: the landlord paid him, and the police have him now.",
         "The tenant: 'Then he will pay. Good. The block will remember you asked.' (Flag: t2b_told_tenant)"),
        ("keep_quiet", "Keep it to yourself. Some names are safer unspoken.",
         "She nods, and goes back inside. The block will never know his name. (Flag: t2b_kept_quiet)"),
    ],
    "T3B.12c": [
        ("raise_glass", "Raise a glass with him. The plaza is yours now — own it.",
         "The donor: 'To Rivers Plaza. To the man who made it.' (Flag: t3b_raised_glass)"),
        ("walk_away", "Walk away from the toast. The plaza is not a celebration.",
         "You walk away. The toast goes on without you. (Flag: t3b_walked_away)"),
    ],
    "T4B.7b": [
        ("pay_him", "Pay him for the survey work. He earned it, even if the line is gone.",
         "The foreman: 'Paid, then. I will tell the men the line was condemned, not cursed.' (Flag: t4b_paid_foreman)"),
        ("leave_him", "Leave him unpaid. The Squad does not pay witnesses.",
         "He watches you go. The men will hear about the surveyor who did not pay. (Flag: t4b_left_foreman)"),
    ],
    "T5B.7b": [
        ("tell_her", "Tell her the truth: the ruling was swapped, and the decree is coming.",
         "The clerk: 'Then the decree is already here, and I helped file it.' (Flag: t5b_told_clerk)"),
        ("lie_to_her", "Lie to her. Say the ruling is safe in the archive.",
         "She believes you. She files the blank copy and goes home. (Flag: t5b_lied_clerk)"),
    ],
    "T6B.7b": [
        ("reassure", "Reassure her: the family is happy where they are. The pie was not wasted.",
         "The neighbour: 'Then I will eat it myself, and think of them.' (Flag: t6b_reassured)"),
        ("say_nothing", "Say nothing. Let her wait with the pie.",
         "She waits, with the pie, for people who will never arrive. (Flag: t6b_silent2)"),
    ],
    "T7B.7b": [
        ("comfort_again", "Comfort her again: the deal was real, and someone saw it.",
         "The aide: 'You saw it too? Then it was real.' (Flag: t7b_comforted_again)"),
        ("walk_past_again", "Walk past again. She is an aide's problem, not yours.",
         "You walk past. She cries alone, in City Hall. (Flag: t7b_walked_again)"),
    ],

    # Deepening 3 (Nov 21): one real choice per trial, the morning
    # after the snap-back — the flag is read by the trial's new Sight
    # close or pick puzzle (.f / .e), never by a branch. The trial
    # still ends the same way.
    "T2B.12e": [
        ("tell_her", "Tell her the truth: Rivers pulled her son out of the fire, and the landlord paid to burn the block.",
         "The mother: 'Then I owe a stranger my son. Tell him I said thank you.' (Flag: t2c_told_mother)"),
        ("keep_quiet", "Keep it to yourself. Some rescues are better anonymous.",
         "She goes back to the corner, watching her son, and never learns the stranger's name. (Flag: t2c_kept_quiet)"),
    ],
    "T3B.12e": [
        ("tell_her", "Tell her: the plaza cost a man's life, and Rivers paid it.",
         "The daughter: 'Then the name in brass is a price, not a prize. I will remember that.' (Flag: t3c_told_daughter)"),
        ("deflect", "Deflect: smile, and say the plaza cost whatever the city was willing to pay.",
         "She nods, and drinks to the plaza, and never asks what it cost again. (Flag: t3c_deflected)"),
    ],
    "T4B.7d": [
        ("tell_him", "Tell him: the line is condemned for good, and no train will ever run it.",
         "The operator: 'Then I will find another line, and another crane. A man needs a line to work.' (Flag: t4c_told_operator)"),
        ("say_nothing", "Say nothing. Let him wait for a train that will never come.",
         "He watches the empty sky, and waits, and the cranes stand still. (Flag: t4c_silent_operator)"),
    ],
    "T5B.7d": [
        ("tell_her", "Tell her the truth: the ruling was swapped, and the decree was made, not passed.",
         "The judge: 'Then the law is a forgery, and I am its clerk. I will write an injunction.' (Flag: t5c_told_judge)"),
        ("lie_to_her", "Lie to her. Say the ruling is safe in the archive, and the law still holds.",
         "She believes you, and goes back to her desk, and the decree goes through as if it were law. (Flag: t5c_lied_judge)"),
    ],
    "T6B.7d": [
        ("tell_him", "Tell him: a family almost lived here, and the house was almost theirs.",
         "The boy: 'Almost? Then where did they go? Did they not want the house?' (Flag: t6c_told_boy)"),
        ("say_nothing", "Say nothing. Let him play in a yard whose story he will never hear.",
         "He keeps playing, and the house stays a stranger's house, and the porch light comes on for him. (Flag: t6c_silent_boy)"),
    ],
    "T7B.7d": [
        ("tell_him", "Tell him: the deal was burned, and the crackdown happened instead.",
         "The mayor: 'Burned? Then I had nothing to offer, and the Guard did the rest.' (Flag: t7c_told_mayor)"),
        ("say_nothing", "Say nothing. Let him look for a paper that no longer exists.",
         "He searches his desk, and the podium stays empty, and the city locks down without him. (Flag: t7c_silent_mayor)"),
    ],
    # Trials deepening 4 (Nov 22): six morning-after dialogues — the
    # cornerstone reader, the donor's son, the foreman's son, the clerk's
    # daughter, the boy grown, the protester back. Every option sets a
    # real flag the present remembers; none changes the trial outcome.
    "T2B.12g": [
        ("tell_her", "Tell her who the tenant was.",
         "The mother: 'Then the block will remember the name the right way. I will read it aloud.' (Flag: t2d_told_mother2)"),
        ("let_stone", "Let the stone speak for itself.",
         "You say nothing, and the mother reads the name aloud again, slower. (Flag: t2d_let_stone)"),
    ],
    "T3B.12g": [
        ("tell_him", "Tell him the truth.",
         "The son: 'Then my father paid with a life, not with money. I will remember that.' (Flag: t3d_told_son)"),
        ("deflect", "Deflect.",
         "You say the plaza was bought with a gift, and he looks at the plaque like it owes him an answer. (Flag: t3d_deflected)"),
    ],
    "T4B.7f": [
        ("tell_him", "Tell him the line is gone for good.",
         "The son: 'Then the line is really gone. What will my father do now?' (Flag: t4d_told_son)"),
        ("say_nothing", "Say nothing.",
         "You say nothing, and the boy keeps watching the yard, waiting for the work to come back. (Flag: t4d_silent_son)"),
    ],
    "T5B.7f": [
        ("tell_her", "Tell her the truth.",
         "The daughter: 'Then my mother knew what it cost. I want to know what she did next.' (Flag: t5d_told_daughter)"),
        ("lie_to_her", "Lie to her.",
         "You lie to her, and she nods like she already knows it is not true. (Flag: t5d_lied_daughter)"),
    ],
    "T6B.7f": [
        ("tell_him", "Tell him.",
         "The boy: 'Then a family lived here before us. Does the house remember them?' (Flag: t6d_told_grown)"),
        ("say_nothing", "Say nothing.",
         "You say nothing, and the boy keeps asking the walls. (Flag: t6d_silent_grown)"),
    ],
    "T7B.7f": [
        ("tell_her", "Tell her the truth.",
         "The protester: 'Then the city paid it anyway. I will stay on the plaza.' (Flag: t7d_told_protester)"),
        ("lie_to_her", "Lie to her.",
         "You lie to her, and she smiles like she has heard the lie before. (Flag: t7d_lied_protester)"),
    ],
    # Trials deepening 5 (Nov 22): six morning-after dialogues — the
    # tenant's granddaughter, the plaza's name, the crane operator's
    # daughter, the marcher, the new family's daughter, the aide years
    # later. Every option sets a real flag the present remembers; none
    # changes the trial outcome.
    "T2B.12i": [
        ("tell_her", "Tell her: your grandmother warned the block, and the block lived.",
         "The granddaughter: 'Then Grandma warned the block, and the block lived. I will tell my children.' (Flag: t2e_told_granddaughter)"),
        ("let_family", "Let the family tell it their way.",
         "You say nothing, and the granddaughter goes home to ask her grandmother herself. (Flag: t2e_let_family)"),
    ],
    "T3B.12i": [
        ("keep_name", "Tell him the name stays.",
         "The son: 'Then the name stays. I will tell the city what the plaza cost.' (Flag: t3e_kept_name)"),
        ("rename", "Say the city can rename it.",
         "You say the city can rename it, and he looks at the plaque like it already has. (Flag: t3e_renamed)"),
    ],
    "T4B.7h": [
        ("tell_her", "Tell her no, the line is gone for good.",
         "The daughter: 'Then my father walks to an empty yard. I will walk with him.' (Flag: t4e_told_daughter)"),
        ("say_nothing", "Say nothing.",
         "You say nothing, and the girl keeps watching the gate, waiting for the cranes to move. (Flag: t4e_silent_daughter)"),
    ],
    "T5B.7h": [
        ("tell_her", "Tell her it came through.",
         "The marcher: 'Then the march worked, and the permit is on the docket.' (Flag: t5e_told_marcher)"),
        ("lie_to_her", "Lie to her.",
         "You lie to her, and she nods like she already knows the decree never lifted. (Flag: t5e_lied_marcher)"),
    ],
    "T6B.7h": [
        ("tell_her", "Tell her a family lived here before them.",
         "The daughter: 'Then the house remembers them, the way it will remember us.' (Flag: t6e_told_daughter)"),
        ("say_nothing", "Say nothing.",
         "You say nothing, and the girl keeps asking the walls. (Flag: t6e_silent_daughter)"),
    ],
    "T7B.7h": [
        ("tell_her", "Tell her it was never signed.",
         "The aide: 'Then the deal was never signed, and I carried papers for nothing.' (Flag: t7e_told_aide)"),
        ("lie_to_her", "Lie to her.",
         "You lie to her, and she smiles like she has heard the lie before. (Flag: t7e_lied_aide)"),
    ],
}

# Checklist beats: beat id -> [(trigger id, label), ...] in order.
CHECKLIST = {
    "T2B.3": [("TRG_T2_Roof1", "rooftop 1: the tenement roof"),
              ("TRG_T2_Roof2", "rooftop 2: the laundry roof"),
              ("TRG_T2_Roof3", "rooftop 3: the corner roof")],
    "T2B.8": [("TRG_T2_Carry1", "the stairs, carrying the child"),
              ("TRG_T2_Carry2", "the landing, carrying the child")],
    "T3B.8": [("TRG_T3_Chase1", "turn 1: the plaza"),
              ("TRG_T3_Chase2", "turn 2: the avenue"),
              ("TRG_T3_Chase3", "turn 3: the garage")],
    "T3B.10a": [("TRG_T3_Tail1", "turn 1: the fountain"),
              ("TRG_T3_Tail2", "turn 2: the newsstand"),
              ("TRG_T3_Tail3", "turn 3: the subway stairs")],
    "T6B.5b": [("TRG_T6_Street1", "turn 1: the alley"),
              ("TRG_T6_Street2", "turn 2: the corner store"),
              ("TRG_T6_Street3", "turn 3: the bus stop")],
    "T4B.3": [("TRG_T4_Plans1", "plan tube 1: the survey"),
              ("TRG_T4_Plans2", "plan tube 2: the extension")],
    "T5B.3": [("TRG_T5_Swap1", "the ruling"),
              ("TRG_T5_Swap2", "the judge's notes")],
}

# id: (kind, centre (x, y, z), size (x, y, z), beat id or None, text, extra)
TRIGGERS = {
    # Trial 2
    "TRG_T2_Arrival": ("hold", (-2000, 0, GROUND), (300, 300, 240), "T2B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T2_Tenement": ("objective", (-1500, 0, GROUND), (300, 300, 240), "T2B.2", "", {}),
    "TRG_T2_Roof1": ("objective", (-500, 0, GROUND), (240, 240, 240), "T2B.3", "", {}),
    "TRG_T2_Roof2": ("objective", (0, 0, GROUND), (240, 240, 240), "T2B.3", "", {}),
    "TRG_T2_Roof3": ("objective", (500, 0, GROUND), (240, 240, 240), "T2B.3", "", {}),
    "TRG_T2_Tenant": ("dialogue", (-500, 500, GROUND), (300, 300, 240), "T2B.3a", "", {}),
    "TRG_T2_Watch": ("stealth", (-1000, 0, GROUND), (400, 400, 240), "T2B.4", "The arsonist checks the alley", {}),
    "TRG_T2_Clues": ("puzzle", (-1500, 500, GROUND), (300, 300, 240), "T2B.5", "", {"puzzle": "T2B.5"}),
    "TRG_T2_Matchbook": ("puzzle", (-1500, 500, GROUND), (300, 300, 240), "T2B.5a", "", {"puzzle": "T2B.5a"}),
    "TRG_T2_Choose": ("dialogue", (-1500, 500, GROUND), (300, 300, 240), "T2B.6", "", {}),
    "TRG_T2_Hall": ("stealth", (-1500, 0, GROUND), (400, 400, 240), "T2B.6a", "The hall, in smoke", {}),
    "TRG_T2_Fire": ("hold", (-1500, 0, GROUND), (300, 300, 240), "T2B.7", "Pulling the alarm", {"hold": 3.0}),
    "TRG_T2_Carry1": ("objective", (-1000, 500, GROUND), (240, 240, 240), "T2B.8", "", {}),
    "TRG_T2_Carry2": ("objective", (-500, 500, GROUND), (240, 240, 240), "T2B.8", "", {}),
    "TRG_T2_Collapse": ("objective", (0, 0, GROUND), (300, 300, 240), "T2B.9", "", {}),
    "TRG_T2_End": ("combat", (0, 0, GROUND), (400, 400, 240), "T2B.10", "", {"waves": [1], "shooter": "squad"}),
    "TRG_T2_Plea": ("dialogue", (0, 0, GROUND), (300, 300, 240), "T2B.10a", "", {}),
    "TRG_T2_Shift": ("shift", (1500, 0, GROUND), (300, 300, 240), "T2B.11", "", {"to": (1500, 0, GROUND), "ripple": ("S1", "S1a")}),
    "TRG_T2_Aftermath": ("objective", (1500, 0, GROUND), (300, 300, 240), "T2B.12", "", {}),
    "TRG_T2_Boy": ("sight", (1500, 0, GROUND), (300, 300, 240), "T2B.12a", "Timeline Sight: the boy, in both versions", {"hold": 3.0}),
    # Trial 3
    "TRG_T3_Arrival": ("hold", (-2000, 0, GROUND), (300, 300, 240), "T3B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T3_Hall": ("stealth", (1500, 0, GROUND), (400, 400, 240), "T3B.2", "Blend in at the fundraiser", {}),
    "TRG_T3_Waiter": ("dialogue", (1500, 500, GROUND), (300, 300, 240), "T3B.2a", "", {}),
    "TRG_T3_Listen": ("dialogue", (1500, 500, GROUND), (300, 300, 240), "T3B.3", "", {}),
    "TRG_T3_File": ("puzzle", (1500, -500, GROUND), (300, 300, 240), "T3B.4", "", {"puzzle": "T3B.4"}),
    "TRG_T3_Ledger": ("puzzle", (1500, -500, GROUND), (300, 300, 240), "T3B.4a", "", {"puzzle": "T3B.4a"}),
    "TRG_T3_Corridor": ("stealth", (1000, 0, GROUND), (400, 400, 240), "T3B.5a", "Wait for eleven, do not be seen", {}),
    "TRG_T3_Kill": ("hold", (1000, 0, GROUND), (300, 300, 240), "T3B.5", "The corridor", {"hold": 3.0}),
    "TRG_T3_Car": ("vehicle", (-2000, -1000, GROUND), (400, 400, 240), "T3B.6", "", {"route": "getaway"}),
    "TRG_T3_Doubt": ("dialogue", (-1500, -1000, GROUND), (300, 300, 240), "T3B.7", "", {"timed": 10.0}),
    "TRG_T3_Silence": ("dialogue", (-1500, -1000, GROUND), (300, 300, 240), "T3B.7a", "", {}),
    "TRG_T3_Chase1": ("objective", (-1000, -1000, GROUND), (240, 240, 240), "T3B.8", "", {}),
    "TRG_T3_Chase2": ("objective", (0, -1000, GROUND), (240, 240, 240), "T3B.8", "", {}),
    "TRG_T3_Chase3": ("objective", (500, -1000, GROUND), (240, 240, 240), "T3B.8", "", {}),
    "TRG_T3_Park": ("stealth", (-500, -1000, GROUND), (400, 400, 240), "T3B.9", "Do not be seen leaving the car", {}),
    "TRG_T3_Attendant": ("dialogue", (-500, -1000, GROUND), (300, 300, 240), "T3B.9a", "", {}),
    "TRG_T3_Shift": ("shift", (1500, 1000, GROUND), (300, 300, 240), "T3B.10", "", {"to": (1500, 1000, GROUND), "ripple": ("S1a", "S1b")}),
    "TRG_T3_Aftermath": ("objective", (1500, 1000, GROUND), (300, 300, 240), "T3B.11", "", {}),
    "TRG_T3_Cost": ("dialogue", (1500, 1000, GROUND), (300, 300, 240), "T3B.12", "", {}),
    # Trial 4
    "TRG_T4_Arrival": ("hold", (-1500, 0, GROUND), (300, 300, 240), "T4B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T4_Survey": ("stealth", (1500, 0, GROUND), (400, 400, 240), "T4B.2", "The site office", {}),
    "TRG_T4_Drawer": ("puzzle", (1500, 0, GROUND), (300, 300, 240), "T4B.2b", "", {"puzzle": "T4B.2b"}),
    "TRG_T4_Watchman": ("dialogue", (1500, 500, GROUND), (300, 300, 240), "T4B.2a", "", {}),
    "TRG_T4_Plans1": ("objective", (1000, 0, GROUND), (240, 240, 240), "T4B.3", "", {}),
    "TRG_T4_Plans2": ("objective", (1250, 0, GROUND), (240, 240, 240), "T4B.3", "", {}),
    "TRG_T4_Fault": ("sight", (0, 0, GROUND), (300, 300, 240), "T4B.3a", "Timeline Sight: the extension, one day", {"hold": 3.0}),
    "TRG_T4_Foreman": ("dialogue", (500, 0, GROUND), (300, 300, 240), "T4B.4", "", {}),
    "TRG_T4_Out": ("objective", (0, -1000, GROUND), (300, 300, 240), "T4B.5", "", {}),
    "TRG_T4_Shift": ("shift", (0, -1000, GROUND), (300, 300, 240), "T4B.6", "", {"to": (0, -1000, GROUND), "ripple": ("S2", "S2a")}),
    "TRG_T4_Report": ("objective", (0, -1000, GROUND), (300, 300, 240), "T4B.6a", "", {}),
    "TRG_T4_Aftermath": ("objective", (0, -1000, GROUND), (300, 300, 240), "T4B.7", "", {}),
    # Trial 5
    "TRG_T5_Arrival": ("hold", (-1500, 0, GROUND), (300, 300, 240), "T5B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T5_Archive": ("stealth", (1000, 0, GROUND), (400, 400, 240), "T5B.2", "The archive", {}),
    "TRG_T5_Judge": ("dialogue", (1000, 500, GROUND), (300, 300, 240), "T5B.2a", "", {}),
    "TRG_T5_Swap1": ("objective", (1000, -500, GROUND), (240, 240, 240), "T5B.3", "", {}),
    "TRG_T5_Swap2": ("objective", (1250, -500, GROUND), (240, 240, 240), "T5B.3", "", {}),
    "TRG_T5_SecondCopy": ("stealth", (1000, -1000, GROUND), (400, 400, 240), "T5B.3a", "The second copy, in her chambers", {}),
    "TRG_T5_Clerk": ("dialogue", (500, 0, GROUND), (300, 300, 240), "T5B.4", "", {}),
    "TRG_T5_Chambers": ("objective", (1000, -1000, GROUND), (300, 300, 240), "T5B.5", "", {}),
    "TRG_T5_Shift": ("shift", (-1000, 0, GROUND), (300, 300, 240), "T5B.6", "", {"to": (-1000, 0, GROUND), "ripple": ("S2a", "S3")}),
    "TRG_T5_Decree": ("objective", (-1000, 0, GROUND), (300, 300, 240), "T5B.6a", "", {}),
    "TRG_T5_Aftermath": ("objective", (-1000, 0, GROUND), (300, 300, 240), "T5B.7", "", {}),
    # Trial 6
    "TRG_T6_Arrival": ("hold", (-1500, 0, GROUND), (300, 300, 240), "T6B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T6_Letter": ("stealth", (0, -1000, GROUND), (400, 400, 240), "T6B.2", "The post office", {}),
    "TRG_T6_Postman": ("dialogue", (0, -500, GROUND), (300, 300, 240), "T6B.2a", "", {}),
    "TRG_T6_Swap": ("hold", (0, -1000, GROUND), (300, 300, 240), "T6B.3", "Swapping the letter", {"hold": 3.0}),
    "TRG_T6_Van": ("dialogue", (-1000, 0, GROUND), (300, 300, 240), "T6B.4", "", {}),
    "TRG_T6_Cargo": ("objective", (-1000, 500, GROUND), (300, 300, 240), "T6B.4a", "", {}),
    "TRG_T6_House": ("objective", (1000, 0, GROUND), (300, 300, 240), "T6B.5", "", {}),
    "TRG_T6_Shift": ("shift", (1000, 0, GROUND), (300, 300, 240), "T6B.6", "", {"to": (1000, 0, GROUND), "ripple": ("S3", "S3a")}),
    "TRG_T6_Porch": ("objective", (1000, 0, GROUND), (300, 300, 240), "T6B.6a", "", {}),
    "TRG_T6_Aftermath": ("objective", (1000, 0, GROUND), (300, 300, 240), "T6B.7", "", {}),
    # Trial 7
    "TRG_T7_Arrival": ("hold", (-2000, 0, GROUND), (300, 300, 240), "T7B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T7_Plaza": ("stealth", (-1500, 0, GROUND), (400, 400, 240), "T7B.2", "Blend in on the plaza", {}),
    "TRG_T7_Protester": ("dialogue", (-1500, 500, GROUND), (300, 300, 240), "T7B.2a", "", {}),
    "TRG_T7_Deal": ("dialogue", (0, 500, GROUND), (300, 300, 240), "T7B.3", "", {}),
    "TRG_T7_Burn": ("hold", (0, 0, GROUND), (300, 300, 240), "T7B.4", "Burning the deal", {"hold": 3.0}),
    "TRG_T7_Bag": ("stealth", (0, 500, GROUND), (400, 400, 240), "T7B.4a", "The second copy, in her bag", {}),
    "TRG_T7_Garage": ("objective", (1500, -1000, GROUND), (300, 300, 240), "T7B.5", "", {}),
    "TRG_T7_Shift": ("shift", (0, 0, GROUND), (300, 300, 240), "T7B.6", "", {"to": (0, 0, GROUND), "ripple": ("S3a", "S4")}),
    "TRG_T7_Boxed": ("objective", (0, 0, GROUND), (300, 300, 240), "T7B.6a", "", {}),
    "TRG_T7_Aftermath": ("objective", (0, 0, GROUND), (300, 300, 240), "T7B.7", "", {}),

    # Deepening (Nov 21): +3 beats per trial — second can / landlord's
    # name / centre (T2), coat / money / plaque (T3), crane / last train /
    # gap (T4), docket / note / checkpoint (T5), neighbour / sign / new
    # family (T6), speech / aide / podium (T7). All in map bounds.
    "TRG_T2_Can2": ("stealth", (-1500, 250, GROUND), (400, 400, 240), "T2B.6b", "The second can, under the stairs", {}),
    "TRG_T2_Name": ("dialogue", (0, 500, GROUND), (300, 300, 240), "T2B.10b", "", {}),
    "TRG_T2_Centre": ("sight", (1500, 500, GROUND), (300, 300, 240), "T2B.12b", "Timeline Sight: the centre that was never built", {"hold": 3.0}),
    "TRG_T3_Coat": ("objective", (1000, 500, GROUND), (300, 300, 240), "T3B.5b", "", {}),
    "TRG_T3_Money": ("dialogue", (-1500, -500, GROUND), (300, 300, 240), "T3B.7b", "", {}),
    "TRG_T3_Plaque": ("objective", (1500, 500, GROUND), (300, 300, 240), "T3B.12b", "", {}),
    "TRG_T4_Crane": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T4B.4a", "", {}),
    "TRG_T4_LastTrain": ("sight", (0, -500, GROUND), (300, 300, 240), "T4B.5a", "Timeline Sight: the last train on the extension", {"hold": 3.0}),
    "TRG_T4_Gap": ("objective", (500, -1000, GROUND), (300, 300, 240), "T4B.7a", "", {}),
    "TRG_T5_Docket": ("objective", (500, -500, GROUND), (300, 300, 240), "T5B.4a", "", {}),
    "TRG_T5_Note": ("dialogue", (1000, -500, GROUND), (300, 300, 240), "T5B.5a", "", {}),
    "TRG_T5_Checkpoint": ("objective", (-1000, 500, GROUND), (300, 300, 240), "T5B.7a", "", {}),
    "TRG_T6_Neighbour": ("dialogue", (-1000, -500, GROUND), (300, 300, 240), "T6B.4b", "", {}),
    "TRG_T6_Sign": ("objective", (1000, 500, GROUND), (300, 300, 240), "T6B.5a", "", {}),
    "TRG_T6_NewFamily": ("sight", (1000, -500, GROUND), (300, 300, 240), "T6B.7a", "Timeline Sight: the family who lives there now", {"hold": 3.0}),
    "TRG_T7_Speech": ("objective", (0, -500, GROUND), (300, 300, 240), "T7B.4b", "", {}),
    "TRG_T7_Aide": ("dialogue", (1500, -500, GROUND), (300, 300, 240), "T7B.5a", "", {}),
    "TRG_T7_Podium": ("sight", (0, 500, GROUND), (300, 300, 240), "T7B.7a", "Timeline Sight: the podium where the mayor would have spoken", {"hold": 3.0}),

    # Deepening 2 (Nov 21): +2 beats per trial — the post-snap-back
    # reflection beats. All in map bounds; dialogue / sight / puzzle
    # kinds only, no new ripples, no new shifts.
    "TRG_T2_Window": ("dialogue", (-500, 500, GROUND), (300, 300, 240), "T2B.12c", "", {}),
    "TRG_T2_BothVersions": ("sight", (1500, 500, GROUND), (300, 300, 240), "T2B.12d", "Timeline Sight: the block, in both versions", {"hold": 3.0}),
    "TRG_T3_Toast": ("dialogue", (1500, 500, GROUND), (300, 300, 240), "T3B.12c", "", {}),
    "TRG_T3_Plaque2": ("puzzle", (1500, 500, GROUND), (300, 300, 240), "T3B.12d", "", {"puzzle": "T3B.12d"}),
    "TRG_T4_Foreman2": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T4B.7b", "", {}),
    "TRG_T4_SiteSight": ("sight", (0, -1000, GROUND), (300, 300, 240), "T4B.7c", "Timeline Sight: the site, in both versions", {"hold": 3.0}),
    "TRG_T5_Clerk2": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T5B.7b", "", {}),
    "TRG_T5_Docket2": ("puzzle", (500, -500, GROUND), (300, 300, 240), "T5B.7c", "", {"puzzle": "T5B.7c"}),
    "TRG_T6_Neighbour2": ("dialogue", (-500, 0, GROUND), (300, 300, 240), "T6B.7b", "", {}),
    "TRG_T6_PorchSight": ("sight", (1000, -500, GROUND), (300, 300, 240), "T6B.7c", "Timeline Sight: the porch light, in both versions", {"hold": 3.0}),
    "TRG_T7_Aide2": ("dialogue", (1500, -500, GROUND), (300, 300, 240), "T7B.7b", "", {}),
    "TRG_T7_PodiumSight": ("sight", (0, 500, GROUND), (300, 300, 240), "T7B.7c", "Timeline Sight: the podium, in both versions", {"hold": 3.0}),

    # Deepening 3 (Nov 21): +2 beats per trial — the morning-after
    # reflection beats. All in map bounds; dialogue / sight / puzzle
    # kinds only, no new ripples, no new shifts.
    "TRG_T2_Mother": ("dialogue", (-500, 0, GROUND), (300, 300, 240), "T2B.12e", "", {}),
    "TRG_T2_BlockName": ("puzzle", (1500, 500, GROUND), (300, 300, 240), "T2B.12f", "", {"puzzle": "T2B.12f"}),
    "TRG_T3_Daughter": ("dialogue", (1500, 500, GROUND), (300, 300, 240), "T3B.12e", "", {}),
    "TRG_T3_PlazaNight": ("sight", (1500, 1000, GROUND), (300, 300, 240), "T3B.12f", "Timeline Sight: the plaza, at night", {"hold": 3.0}),
    "TRG_T4_Operator2": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T4B.7d", "", {}),
    "TRG_T4_SiteAfter": ("sight", (0, -1000, GROUND), (300, 300, 240), "T4B.7e", "Timeline Sight: the site, after the men leave", {"hold": 3.0}),
    "TRG_T5_Judge2": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T5B.7d", "", {}),
    "TRG_T5_Ruling2": ("puzzle", (500, -500, GROUND), (300, 300, 240), "T5B.7e", "", {"puzzle": "T5B.7e"}),
    "TRG_T6_Boy2": ("dialogue", (-500, 0, GROUND), (300, 300, 240), "T6B.7d", "", {}),
    "TRG_T6_HouseDusk": ("sight", (1000, -500, GROUND), (300, 300, 240), "T6B.7e", "Timeline Sight: the house, at dusk", {"hold": 3.0}),
    "TRG_T7_Mayor2": ("dialogue", (0, 500, GROUND), (300, 300, 240), "T7B.7d", "", {}),
    "TRG_T7_PodiumNight": ("sight", (0, 500, GROUND), (300, 300, 240), "T7B.7e", "Timeline Sight: the podium, at night", {"hold": 3.0}),
    # Deepening 4 (Nov 22): 12 new triggers, one per new beat.
    "TRG_T2_Cornerstone": ("dialogue", (-500, 0, GROUND), (300, 300, 240), "T2B.12g", "", {}),
    "TRG_T2_Memorial": ("puzzle", (1500, 500, GROUND), (300, 300, 240), "T2B.12h", "", {"puzzle": "T2B.12h"}),
    "TRG_T3_Son": ("dialogue", (1500, 500, GROUND), (300, 300, 240), "T3B.12g", "", {}),
    "TRG_T3_PlazaPresent": ("sight", (1500, 1000, GROUND), (300, 300, 240), "T3B.12h", "Timeline Sight: the plaza, in the present", {"hold": 3.0}),
    "TRG_T4_ForemanSon": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T4B.7f", "", {}),
    "TRG_T4_SitePresent": ("sight", (0, -1000, GROUND), (300, 300, 240), "T4B.7g", "Timeline Sight: the site, in the present", {"hold": 3.0}),
    "TRG_T5_Daughter": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T5B.7f", "", {}),
    "TRG_T5_Docket3": ("puzzle", (500, -500, GROUND), (300, 300, 240), "T5B.7g", "", {"puzzle": "T5B.7g"}),
    "TRG_T6_Grown": ("dialogue", (-500, 0, GROUND), (300, 300, 240), "T6B.7f", "", {}),
    "TRG_T6_HousePresent": ("sight", (1000, -500, GROUND), (300, 300, 240), "T6B.7g", "Timeline Sight: the house, in the present", {"hold": 3.0}),
    "TRG_T7_Protester2": ("dialogue", (-1500, 500, GROUND), (300, 300, 240), "T7B.7f", "", {}),
    "TRG_T7_PodiumPresent": ("sight", (0, 500, GROUND), (300, 300, 240), "T7B.7g", "Timeline Sight: the podium, in the present", {"hold": 3.0}),
    # Deepening 5 (Nov 22): 12 new triggers, one per new beat.
    "TRG_T2_Granddaughter": ("dialogue", (-500, 0, GROUND), (300, 300, 240), "T2B.12i", "", {}),
    "TRG_T2_BlockPresent": ("sight", (1500, 500, GROUND), (300, 300, 240), "T2B.12j", "Timeline Sight: the block, in the present", {"hold": 3.0}),
    "TRG_T3_PlazaName": ("dialogue", (1500, 500, GROUND), (300, 300, 240), "T3B.12i", "", {}),
    "TRG_T3_PlaqueLine": ("puzzle", (1500, 1000, GROUND), (300, 300, 240), "T3B.12j", "", {"puzzle": "T3B.12j"}),
    "TRG_T4_Daughter": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T4B.7h", "", {}),
    "TRG_T4_YardPresent": ("sight", (0, -1000, GROUND), (300, 300, 240), "T4B.7i", "Timeline Sight: the yard, in the present", {"hold": 3.0}),
    "TRG_T5_Marcher": ("dialogue", (500, 500, GROUND), (300, 300, 240), "T5B.7h", "", {}),
    "TRG_T5_CourthousePresent": ("sight", (500, -500, GROUND), (300, 300, 240), "T5B.7i", "Timeline Sight: the courthouse, in the present", {"hold": 3.0}),
    "TRG_T6_Daughter": ("dialogue", (-500, 0, GROUND), (300, 300, 240), "T6B.7h", "", {}),
    "TRG_T6_PorchPresent": ("puzzle", (1000, -500, GROUND), (300, 300, 240), "T6B.7i", "", {"puzzle": "T6B.7i"}),
    "TRG_T7_AideLater": ("dialogue", (-1500, 500, GROUND), (300, 300, 240), "T7B.7h", "", {}),
    # Deepening 6 (Nov 22): 12 new triggers — one per new beat, plus the
    # 3-turn checklist triggers for the two chase beats.
    "TRG_T2_SecondMan": ("puzzle", (0, 0, GROUND), (300, 300, 240), "T2B.10c", "", {"puzzle": "T2B.10c"}),
    "TRG_T2_RoofRun": ("stealth", (-500, 0, GROUND), (400, 400, 240), "T2B.10d", "The rooftops — the second man is watching", {}),
    "TRG_T3_Tail1": ("objective", (1500, 1000, GROUND), (240, 240, 240), "T3B.10a", "", {}),
    "TRG_T3_Tail2": ("objective", (500, 1000, GROUND), (240, 240, 240), "T3B.10a", "", {}),
    "TRG_T3_Tail3": ("objective", (-500, 1000, GROUND), (240, 240, 240), "T3B.10a", "", {}),
    "TRG_T4_CraneSchedule": ("puzzle", (0, 0, GROUND), (300, 300, 240), "T4B.5b", "", {"puzzle": "T4B.5b"}),
    "TRG_T4_NightForeman": ("stealth", (0, -1000, GROUND), (400, 400, 240), "T4B.5c", "The night foreman's round — stay out of the floodlights", {}),
    "TRG_T5_JudgeSeal": ("puzzle", (1000, -500, GROUND), (300, 300, 240), "T5B.5b", "", {"puzzle": "T5B.5b"}),
    "TRG_T6_Street1": ("objective", (500, 500, GROUND), (240, 240, 240), "T6B.5b", "", {}),
    "TRG_T6_Street2": ("objective", (0, 500, GROUND), (240, 240, 240), "T6B.5b", "", {}),
    "TRG_T6_Street3": ("objective", (-500, 500, GROUND), (240, 240, 240), "T6B.5b", "", {}),
    "TRG_T7_GuardList": ("puzzle", (1500, -1000, GROUND), (300, 300, 240), "T7B.5b", "", {"puzzle": "T7B.5b"}),
    "TRG_T7_CityHallPresent": ("sight", (0, 500, GROUND), (300, 300, 240), "T7B.7i", "Timeline Sight: City Hall, in the present", {"hold": 3.0}),
}


def beat(bid):
    for b in BEATS:
        if b["id"] == bid:
            return b
    return None


def chapter_beats(chapter):
    return [b for b in BEATS if b["chapter"] == chapter]


def next_beat(chapter, done_ids):
    for b in chapter_beats(chapter):
        if b["id"] not in done_ids:
            return b
    return None
