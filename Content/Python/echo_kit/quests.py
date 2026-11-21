"""Side quests: Rivers' side labs and the FAR revolution.

Pure data, no `unreal` import. A quest is a small chain of objectives that
lives in the hub (wide-linear Lakemont between chapters, design doc ch. 2).
Main chapters are linear; these are the open-world layer Hunter asked for
(Nov 20): take down Dr. Rivers' side labs, work with the FAR revolution.

Rules (design doc ch. 5, 8):
    - a quest has an `available_in` list of timeline states (timeline.py).
      When the world moves to a state not in that list, the quest is
      EXPIRED and goes into the "Erased" log - the player is told, plainly.
    - `trust` is the FAR reputation: completing FAR quests raises it.
      S3a (No Home) needs FAR trust >= 3.
    - `fixed_points` are never quest outcomes: no quest saves Isabella,
      no quest kills Rivers early.
    - rewards are story / access / gear, never a timeline rewrite.

Status values: available, active, done, erased, failed.
"""
FAR_TRUST_FOR_S3A = 3

QUESTS = [
    # ---- Side labs (take down Rivers' labs) ----
    {"id": "Q_LAB_COURIER", "chain": "Side Labs", "name": "The Courier",
     "giver": "FAR contact, Riverside", "available_in": ["S1", "S1a", "S1b", "S2"],
     "summary": "A Rivers courier runs samples between the Riverside lab and HQ. "
                "Follow him, photograph the lab door, get out.",
     "objectives": ["Follow the courier from the bodega (do not be seen)",
                    "Photograph the lab door",
                    "Get the photos to the FAR contact"],
     "reward": "FAR trust +1, lab location unlocked (Q_LAB_MEDIC)",
     "expires_note": "Erased when the world hits S2a - the courier route no longer exists."},
    {"id": "Q_LAB_MEDIC", "chain": "Side Labs", "name": "The Medic",
     "giver": "FAR contact, Riverside", "available_in": ["S1b", "S2", "S2a"],
     "summary": "The Riverside lab tests on people. A medic inside wants out - "
                "and she has the trial records.",
     "objectives": ["Reach the lab service entrance at night",
                    "Escort the medic out (stealth, no alarms)",
                    "Deliver the trial records to the FAR"],
     "reward": "FAR trust +1, the lab's trial records (story)",
     "expires_note": "Erased when the world hits S3 - the lab is walled off."},
    {"id": "Q_LAB_POWER", "chain": "Side Labs", "name": "Cut the Power",
     "giver": "FAR contact, Downtown", "available_in": ["S2", "S2a", "S3"],
     "summary": "The Downtown lab runs on a substation under the plaza. "
                "Cut it, and the lab goes dark for one night - long enough to raid it.",
     "objectives": ["Reach the substation (rooftops, no street route)",
                    "Cut the power (timed, 60 s before the backup kicks in)",
                    "Raid the lab while it is dark"],
     "reward": "FAR trust +1, lab raided (story), the Downtown lab is gone",
     "expires_note": "Erased when the world hits S4 - the lab is a ruin anyway."},
    {"id": "Q_LAB_GHOST", "chain": "Side Labs", "name": "The Ghost Lab",
     "giver": "Witmore, Harvard", "available_in": ["S2a", "S3", "S3a"],
     "summary": "Witmore heard of a lab that is not on any map - a lab that only "
                "exists in one version of the timeline. Find the seam.",
     "objectives": ["Find the seam (Timeline Sight, in the alley behind the bodega)",
                    "Step through - the lab is there, and it is not",
                    "Take the prototype, leave no trace"],
     "reward": "FAR trust +1, the prototype (story), Witmore's trust",
     "expires_note": "Never erased - it exists outside the timeline."},
    # ---- FAR revolution ----
    {"id": "Q_FAR_POSTERS", "chain": "FAR", "name": "Paper Walls",
     "giver": "FAR printer, Riverside basement", "available_in": ["S0", "S1", "S1a"],
     "summary": "Before the wall goes up, the FAR needs the city to see. "
                "Put up posters at five spots, and do not get caught.",
     "objectives": ["Collect the posters from the basement",
                    "Put up 5 posters (Downtown, Riverside, Harbor)",
                    "Meet the printer back at the basement"],
     "reward": "FAR trust +1, the protest crowd at the wall (S3) is bigger",
     "expires_note": "Erased when the world hits S1b - the wall goes up and the posters come down."},
    {"id": "Q_FAR_RADIO", "chain": "FAR", "name": "The Radio",
     "giver": "FAR operator, S3a safe house", "available_in": ["S3", "S3a"],
     "summary": "The Death Squad jams the FAR radio. Find the jammer on the "
                "roof of the wall, and the city hears the truth for one hour.",
     "objectives": ["Climb the wall (rooftops, at night)",
                    "Disable the jammer (hold, 10 s, while the patrol passes)",
                    "Broadcast for 60 s"],
     "reward": "FAR trust +2, the city hears the FAR (story)",
     "expires_note": "Never erased while S3/S3a lasts."},
    {"id": "Q_FAR_CONVOY", "chain": "FAR", "name": "The Convoy",
     "giver": "FAR commander, S3a safe house", "available_in": ["S3", "S3a"],
     "summary": "A Death Squad convoy runs supplies through Riverside every night. "
                "Ambush it - or let it pass and live to fight another day. "
                "This is the convoy from Hunter's mockup.",
     "objectives": ["Scout the convoy route (3 checkpoints)",
                    "Choose: ambush, or sabotage the road and walk away",
                    "Get the supplies (or the intel) to the safe house"],
     "reward": "FAR trust +2, convoy supplies (gear) or convoy intel (story)",
     "expires_note": "Never erased while S3/S3a lasts."},
    {"id": "Q_FAR_WALL", "chain": "FAR", "name": "The Wall",
     "giver": "FAR commander, S3a safe house", "available_in": ["S3", "S3a"],
     "summary": "The protest at the Rivers Industries wall. The crowd is unarmed. "
                "The Death Squad is on the wall. Keep the crowd alive.",
     "objectives": ["Reach the protest (through the checkpoint, without a fight)",
                    "Hold the line - keep the crowd from charging the wall",
                    "Get the injured out when the Squad opens fire"],
     "reward": "FAR trust +2, the protest survives (story)",
     "expires_note": "Never erased while S3/S3a lasts."},
    # ---- World-building (small, always available while their state lasts) ----
    {"id": "Q_WORLD_ECHO", "chain": "World", "name": "The Echoes",
     "giver": "None - found in the world", "available_in": ["S0", "S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a", "S4", "S5"],
     "summary": "Timeline Sight shows you echoes - moments from the other timeline, "
                "frozen in place. Find them. Each one is a piece of the story.",
     "objectives": ["Find 10 echoes across Lakemont (Timeline Sight)"],
     "reward": "Story. Each echo is a scene from the timeline that was.",
     "expires_note": "Never erased."},
    # ---- The design doc's seeded side content (ch. 5 / ch. 8) ----
    # These were lists in the design doc; this pass makes them playable
    # beats in the quest system. None of them rewrites the timeline.
    {"id": "Q_HUB_TWODADS", "chain": "World", "name": "Two Dads",
     "giver": "Josh's dad, the bodega (S1)", "available_in": ["S1", "S1a"],
     "summary": "In S1 your dad is alive again - the bodega is open, and he does not "
                "know you. Spend an afternoon with him before the timeline takes him back.",
     "objectives": ["Sit with Dad at the counter",
                    "Help him restock two shelves",
                    "Take a photo together at the door"],
     "reward": "Story. A photo of two dads - the one who raised you, and the one you saved.",
     "expires_note": "Erased when the world hits S1b - the bodega becomes a Rivers storefront."},
    {"id": "Q_HUB_SURVIVORS", "chain": "World", "name": "Survivors",
     "giver": "FAR contact, Riverside basement", "available_in": ["S2", "S2a"],
     "summary": "After the Fracture, people are hiding in the ruins. Find three survivors, "
                "and learn what happened to Dylan's parents.",
     "objectives": ["Find 3 survivors in the ruins",
                    "Ask about Dylan's parents",
                    "Bring supplies back to the basement"],
     "reward": "Story. Dylan's parents, and the names of the living.",
     "expires_note": "Erased when the world hits S3 - martial law empties the ruins."},
    {"id": "Q_HUB_RECRUIT", "chain": "FAR", "name": "Recruit the March",
     "giver": "FAR commander, Riverside basement", "available_in": ["S3", "S3a"],
     "summary": "The protest needs bodies. Recruit three marchers from the streets, "
                "give the speech, and meet at the wall.",
     "objectives": ["Recruit 3 marchers",
                    "Give the speech at the plaza",
                    "Meet the crowd at the wall"],
     "reward": "FAR trust +1, the protest crowd at the wall (S3) is bigger",
     "expires_note": "Erased when the world hits S4 - lockdown ends the march."},
    {"id": "Q_HUB_RESCUE", "chain": "FAR", "name": "The Boxed-In",
     "giver": "FAR leader, Riverside basement", "available_in": ["S4"],
     "summary": "Protesters are boxed in by the Death Squad at the plaza. Get them out - "
                "two at a time, quiet - and hold the line.",
     "objectives": ["Reach the boxed-in protesters",
                    "Get 2 injured protesters out",
                    "Hold the line at the plaza"],
     "reward": "FAR trust +1, the rescue is remembered in S5",
     "expires_note": "Erased when the world hits S5 - the rescue is over, and the city remembers it."},
]


def quests_available_in(sid):
    return [q for q in QUESTS if sid in q["available_in"]]


def quests_erased_when_moving(from_sid, to_sid):
    """Quests that were available in from_sid but not in to_sid."""
    before = {q["id"] for q in quests_available_in(from_sid)}
    after = {q["id"] for q in quests_available_in(to_sid)}
    return [q for q in QUESTS if q["id"] in before - after]


def far_trust(quests_done):
    """FAR trust from a list of completed quest ids."""
    trust = 0
    for q in QUESTS:
        if q["id"] in quests_done and q["chain"] in ("FAR", "Side Labs"):
            trust += 2 if q["id"] in ("Q_FAR_RADIO", "Q_FAR_CONVOY", "Q_FAR_WALL") else 1
    return trust
