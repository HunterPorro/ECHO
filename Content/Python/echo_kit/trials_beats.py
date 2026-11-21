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


def _b(bid, chapter, name, objective, trigger, mechanic, on_start, on_done, checkpoint):
    return {"id": bid, "chapter": chapter, "map": CHAPTERS[chapter][0],
            "name": name, "objective": objective, "trigger": trigger,
            "mechanic": mechanic, "on_start": on_start, "on_done": on_done,
            "checkpoint": checkpoint}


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
    _b("T2B.6", "6b", "Stop the Ignition",
       "Stop him lighting it. Choose: save the child first, or the building?",
       "TRG_T2_Choose", "dialogue: the child in the back room, or the can in the hall",
       "A child, asleep in the back room. The can, in the hall.",
       "Choice recorded. What you save is what the ripple remembers.",
       (-1500, 500, GROUND, 0)),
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
    _b("T3B.5", "6c", "The Kill",
       "Follow him to the service corridor. End it, quietly.",
       "TRG_T3_Kill", "hold (3 s): the corridor — staged, quiet, fixed outcome",
       "The corridor. No cameras. No witnesses.",
       "It is done. Quiet. The fundraiser goes on, downstairs.",
       (1000, 0, GROUND, 0)),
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
    # ---- ch. T4 Trial 4: The Elevated (S2 -> S2a) ----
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
    _b("T4B.3", "T4", "Swap the Plans",
       "Swap the plans. The extension gets built wrong — and condemned.",
       "TRG_T4_Plans1", "checklist: 2 plan tubes — swap both, or the build goes ahead",
       "Two plan tubes. Swap both. One is not enough.",
       "Swapped. The extension will be built on a fault that is not there — and condemned for it.",
       (1000, 0, GROUND, 0)),
    _b("T4B.4", "T4", "The Foreman",
       "The foreman saw you. Talk him down.",
       "TRG_T4_Foreman", "dialogue: the foreman — a bribe, a threat, or the truth",
       "The foreman: 'You are not a surveyor.'",
       "He takes the money. He forgets your face. Men like him always do.",
       (500, 0, GROUND, 0)),
    _b("T4B.5", "T4", "Get Out",
       "Walk out. The site is closing for the day.",
       "TRG_T4_Out", "objective: walk the track, out the gate",
       "", "Out the gate. Nobody stops you.",
       (0, -1000, GROUND, 0)),
    _b("T4B.6", "T4", "Snap-Back",
       "The portal pulls you home. S2 -> S2a, live.",
       "TRG_T4_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. The Elevated extension is erased.",
       "S2a The Severed Line. The rebels' supply route is gone.",
       (0, -1000, GROUND, 0)),
    _b("T4B.7", "T4", "Aftermath",
       "The track is gone. The rebels will find out on the train.",
       "TRG_T4_Aftermath", "objective: the empty sky where the track was",
       "No track. No trains. Josh will be on that line, one day — and it will dissolve under him.",
       "TRIAL 4 - COMPLETE. No one was killed. That is not the same as harmless.",
       (0, -1000, GROUND, 0)),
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
    _b("T5B.3", "T5", "Swap the Ruling",
       "Swap the ruling for a blank. The decree goes through.",
       "TRG_T5_Swap1", "checklist: 2 files — the ruling, and the judge's notes",
       "Two files. The ruling, and her notes. Swap both.",
       "Swapped. The decree will go through, and no one will know why it did not stop.",
       (1000, -500, GROUND, 0)),
    _b("T5B.4", "T5", "The Clerk",
       "The clerk asks what you are doing. Answer her.",
       "TRG_T5_Clerk", "dialogue: the clerk — she is doing her job, and you are not",
       "The clerk: 'That box is not yours.'",
       "You are a clerk, too. She believes you. She should not have.",
       (500, 0, GROUND, 0)),
    _b("T5B.5", "T5", "The Chambers",
       "Leave through the chambers. Do not run.",
       "TRG_T5_Chambers", "objective: walk out through the chambers",
       "", "Out. The courthouse does not know what it lost.",
       (1000, -1000, GROUND, 0)),
    _b("T5B.6", "T5", "Snap-Back",
       "The portal pulls you home. S2a -> S3, live.",
       "TRG_T5_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. Martial law is declared.",
       "S3 Martial Law. Checkpoints, curfews, the wall.",
       (-1000, 0, GROUND, 0)),
    _b("T5B.7", "T5", "Aftermath",
       "The decree is on every screen. You wrote it, in a way.",
       "TRG_T5_Aftermath", "objective: the screens — the President's decree, everywhere",
       "The decree, on every screen. You swapped two files, and a city changed.",
       "TRIAL 5 - COMPLETE. The F.A.R. will rise because of this. So will the wall.",
       (-1000, 0, GROUND, 0)),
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
    _b("T6B.5", "T6", "The House",
       "Look at the house they will never live in.",
       "TRG_T6_House", "objective: the empty house, on Josh's street",
       "The house. Empty. It will belong to someone else now.",
       "You did not hurt anyone. You erased a childhood. That is worse, somehow.",
       (1000, 0, GROUND, 0)),
    _b("T6B.6", "T6", "Snap-Back",
       "The portal pulls you home. S3 -> S3a, live.",
       "TRG_T6_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. Josh's street rewrites itself.",
       "S3a No Home. His mom is a stranger. His room belongs to someone else.",
       (1000, 0, GROUND, 0)),
    _b("T6B.7", "T6", "Aftermath",
       "No one was hurt. A life was still taken.",
       "TRG_T6_Aftermath", "objective: the stranger's house — Josh's house, not his",
       "The house, with strangers in it. Josh will come home to this, one day.",
       "TRIAL 6 - COMPLETE. The most personal ripple. No one was killed.",
       (1000, 0, GROUND, 0)),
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
    _b("T7B.5", "T7", "The Garage",
       "Leave through the garage. Do not run.",
       "TRG_T7_Garage", "objective: walk out through the garage",
       "", "Out. City Hall does not know what it lost.",
       (1500, -1000, GROUND, 0)),
    _b("T7B.6", "T7", "Snap-Back",
       "The portal pulls you home. S3a -> S4, live.",
       "TRG_T7_Shift", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. The crackdown happens.",
       "S4 Lockdown. The campus is sealed. The spiders patrol.",
       (0, 0, GROUND, 0)),
    _b("T7B.7", "T7", "Aftermath",
       "The Guard boxes the crowd in. You made that happen.",
       "TRG_T7_Aftermath", "objective: the sealed campus — alarms, spiders, silence",
       "Alarms. Spiders. Silence where a crowd was.",
       "TRIAL 7 - COMPLETE. The last edit. The war is now a lockdown.",
       (0, 0, GROUND, 0)),
]

# Dialogue choices for the dialogue beats. Format (tag, line, response)
# — the quest_beats.DIALOGUE shape ("tag_text_response").
DIALOGUE = {
    "T2B.6": [
        ("save_child", "Save the child first. The building can burn.",
         "Tyler: 'The child, then. Go.' (Flag: saved_child_1978 — the micro-ripple.)"),
        ("save_building", "Stop the fire first. Thirty people live here.",
         "John: 'The can, then. Fast.' (The child is carried out after — the fire is partial either way.)"),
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
    "T7B.3": [
        ("the_deal", "Ask about the deal. What would it have given them?",
         "The aide: 'Peace, for a price. It would have worked.'"),
        ("the_mayor", "Ask about the mayor. Is he afraid?",
         "The aide: 'He is afraid. That is why he is offering.'"),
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
    "TRG_T2_Watch": ("stealth", (-1000, 0, GROUND), (400, 400, 240), "T2B.4", "The arsonist checks the alley", {}),
    "TRG_T2_Clues": ("puzzle", (-1500, 500, GROUND), (300, 300, 240), "T2B.5", "", {"puzzle": "T2B.5"}),
    "TRG_T2_Choose": ("dialogue", (-1500, 500, GROUND), (300, 300, 240), "T2B.6", "", {}),
    "TRG_T2_Fire": ("hold", (-1500, 0, GROUND), (300, 300, 240), "T2B.7", "Pulling the alarm", {"hold": 3.0}),
    "TRG_T2_Carry1": ("objective", (-1000, 500, GROUND), (240, 240, 240), "T2B.8", "", {}),
    "TRG_T2_Carry2": ("objective", (-500, 500, GROUND), (240, 240, 240), "T2B.8", "", {}),
    "TRG_T2_Collapse": ("objective", (0, 0, GROUND), (300, 300, 240), "T2B.9", "", {}),
    "TRG_T2_End": ("combat", (0, 0, GROUND), (400, 400, 240), "T2B.10", "", {"waves": [1], "shooter": "squad"}),
    "TRG_T2_Shift": ("shift", (1500, 0, GROUND), (300, 300, 240), "T2B.11", "", {"to": (1500, 0, GROUND), "ripple": ("S1", "S1a")}),
    "TRG_T2_Aftermath": ("objective", (1500, 0, GROUND), (300, 300, 240), "T2B.12", "", {}),
    # Trial 3
    "TRG_T3_Arrival": ("hold", (-2000, 0, GROUND), (300, 300, 240), "T3B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T3_Hall": ("stealth", (1500, 0, GROUND), (400, 400, 240), "T3B.2", "Blend in at the fundraiser", {}),
    "TRG_T3_Listen": ("dialogue", (1500, 500, GROUND), (300, 300, 240), "T3B.3", "", {}),
    "TRG_T3_File": ("puzzle", (1500, -500, GROUND), (300, 300, 240), "T3B.4", "", {"puzzle": "T3B.4"}),
    "TRG_T3_Kill": ("hold", (1000, 0, GROUND), (300, 300, 240), "T3B.5", "The corridor", {"hold": 3.0}),
    "TRG_T3_Car": ("vehicle", (-2000, -1000, GROUND), (400, 400, 240), "T3B.6", "", {"route": "getaway"}),
    "TRG_T3_Doubt": ("dialogue", (-1500, -1000, GROUND), (300, 300, 240), "T3B.7", "", {"timed": 10.0}),
    "TRG_T3_Chase1": ("objective", (-1000, -1000, GROUND), (240, 240, 240), "T3B.8", "", {}),
    "TRG_T3_Chase2": ("objective", (0, -1000, GROUND), (240, 240, 240), "T3B.8", "", {}),
    "TRG_T3_Chase3": ("objective", (500, -1000, GROUND), (240, 240, 240), "T3B.8", "", {}),
    "TRG_T3_Park": ("stealth", (-500, -1000, GROUND), (400, 400, 240), "T3B.9", "Do not be seen leaving the car", {}),
    "TRG_T3_Shift": ("shift", (1500, 1000, GROUND), (300, 300, 240), "T3B.10", "", {"to": (1500, 1000, GROUND), "ripple": ("S1a", "S1b")}),
    "TRG_T3_Aftermath": ("objective", (1500, 1000, GROUND), (300, 300, 240), "T3B.11", "", {}),
    "TRG_T3_Cost": ("dialogue", (1500, 1000, GROUND), (300, 300, 240), "T3B.12", "", {}),
    # Trial 4
    "TRG_T4_Arrival": ("hold", (-1500, 0, GROUND), (300, 300, 240), "T4B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T4_Survey": ("stealth", (1500, 0, GROUND), (400, 400, 240), "T4B.2", "The site office", {}),
    "TRG_T4_Plans1": ("objective", (1000, 0, GROUND), (240, 240, 240), "T4B.3", "", {}),
    "TRG_T4_Plans2": ("objective", (1250, 0, GROUND), (240, 240, 240), "T4B.3", "", {}),
    "TRG_T4_Foreman": ("dialogue", (500, 0, GROUND), (300, 300, 240), "T4B.4", "", {}),
    "TRG_T4_Out": ("objective", (0, -1000, GROUND), (300, 300, 240), "T4B.5", "", {}),
    "TRG_T4_Shift": ("shift", (0, -1000, GROUND), (300, 300, 240), "T4B.6", "", {"to": (0, -1000, GROUND), "ripple": ("S2", "S2a")}),
    "TRG_T4_Aftermath": ("objective", (0, -1000, GROUND), (300, 300, 240), "T4B.7", "", {}),
    # Trial 5
    "TRG_T5_Arrival": ("hold", (-1500, 0, GROUND), (300, 300, 240), "T5B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T5_Archive": ("stealth", (1000, 0, GROUND), (400, 400, 240), "T5B.2", "The archive", {}),
    "TRG_T5_Swap1": ("objective", (1000, -500, GROUND), (240, 240, 240), "T5B.3", "", {}),
    "TRG_T5_Swap2": ("objective", (1250, -500, GROUND), (240, 240, 240), "T5B.3", "", {}),
    "TRG_T5_Clerk": ("dialogue", (500, 0, GROUND), (300, 300, 240), "T5B.4", "", {}),
    "TRG_T5_Chambers": ("objective", (1000, -1000, GROUND), (300, 300, 240), "T5B.5", "", {}),
    "TRG_T5_Shift": ("shift", (-1000, 0, GROUND), (300, 300, 240), "T5B.6", "", {"to": (-1000, 0, GROUND), "ripple": ("S2a", "S3")}),
    "TRG_T5_Aftermath": ("objective", (-1000, 0, GROUND), (300, 300, 240), "T5B.7", "", {}),
    # Trial 6
    "TRG_T6_Arrival": ("hold", (-1500, 0, GROUND), (300, 300, 240), "T6B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T6_Letter": ("stealth", (0, -1000, GROUND), (400, 400, 240), "T6B.2", "The post office", {}),
    "TRG_T6_Swap": ("hold", (0, -1000, GROUND), (300, 300, 240), "T6B.3", "Swapping the letter", {"hold": 3.0}),
    "TRG_T6_Van": ("dialogue", (-1000, 0, GROUND), (300, 300, 240), "T6B.4", "", {}),
    "TRG_T6_House": ("objective", (1000, 0, GROUND), (300, 300, 240), "T6B.5", "", {}),
    "TRG_T6_Shift": ("shift", (1000, 0, GROUND), (300, 300, 240), "T6B.6", "", {"to": (1000, 0, GROUND), "ripple": ("S3", "S3a")}),
    "TRG_T6_Aftermath": ("objective", (1000, 0, GROUND), (300, 300, 240), "T6B.7", "", {}),
    # Trial 7
    "TRG_T7_Arrival": ("hold", (-2000, 0, GROUND), (300, 300, 240), "T7B.1", "Hiding the suits", {"hold": 1.5}),
    "TRG_T7_Plaza": ("stealth", (-1500, 0, GROUND), (400, 400, 240), "T7B.2", "Blend in on the plaza", {}),
    "TRG_T7_Deal": ("dialogue", (0, 500, GROUND), (300, 300, 240), "T7B.3", "", {}),
    "TRG_T7_Burn": ("hold", (0, 0, GROUND), (300, 300, 240), "T7B.4", "Burning the deal", {"hold": 3.0}),
    "TRG_T7_Garage": ("objective", (1500, -1000, GROUND), (300, 300, 240), "T7B.5", "", {}),
    "TRG_T7_Shift": ("shift", (0, 0, GROUND), (300, 300, 240), "T7B.6", "", {"to": (0, 0, GROUND), "ripple": ("S3a", "S4")}),
    "TRG_T7_Aftermath": ("objective", (0, 0, GROUND), (300, 300, 240), "T7B.7", "", {}),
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
