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
    # ---- The design doc's remaining seeded side content (ch. 6.3) ----
    # These were lists in the design doc; this pass makes them playable
    # beats in the quest system, like the hub quests above. The two new
    # side labs (Harbor, Campus) are inventions from the doc's "side
    # labs" line, flagged as NOT Hunter-approved — fictional Lakemont
    # labs only, never real places or people. None of them rewrites
    # the timeline or touches a fixed point.
    {"id": "Q_S0_TIPLINE", "chain": "World", "name": "Tip Line",
     "giver": "News 11 tip line", "available_in": ["S0"],
     "summary": "News 11 is asking for tips on the Isabella case. Someone called in - "
                "a voice that saw the car. Follow it up.",
     "objectives": ["Call the tip line from the payphone",
                    "Meet the caller at the pier, check the alley",
                    "Give the tip to the detective"],
     "reward": "Story. The tip line, and the car nobody reported.",
     "expires_note": "Erased when the world hits S1 - the case goes cold in the new timeline."},
    {"id": "Q_S0_WITMORE", "chain": "World", "name": "Witmore's Errands",
     "giver": "Professor Witmore, Harvard", "available_in": ["S0"],
     "summary": "Witmore needs his papers before Rivers comes to Harvard - three "
                "sets, scattered across Lakemont, and a phone call to close it out.",
     "objectives": ["Collect Witmore's 3 sets of papers",
                    "Deliver them to the Harvard courier",
                    "Call Witmore"],
     "reward": "Story. Witmore's trust, before the theory is even spoken.",
     "expires_note": "Erased when the world hits S1 - Harvard forgets the errand."},
    {"id": "Q_S0_INVESTOR", "chain": "World", "name": "Investor Favors",
     "giver": "Rivers Industries board", "available_in": ["S0"],
     "summary": "Three million orders in an hour, and the investors want in. Two "
                "of them want a word with Rivers before the board meeting.",
     "objectives": ["Meet 2 investors (Downtown, the plaza)",
                    "Call the investor who will not wait",
                    "Attend the board meeting"],
     "reward": "Story. The Echo launch, from the money's side.",
     "expires_note": "Erased when the world hits S1 - the board meeting never happens."},
    {"id": "Q_S1A_FAMILIES", "chain": "World", "name": "The Saved Block",
     "giver": "The saved block, Riverside", "available_in": ["S1a"],
     "summary": "The 1978 block lives again, and its families are new to Lakemont. "
                "Meet three of them - and hear what the fire took, and what it gave back.",
     "objectives": ["Meet 3 families on the saved block",
                    "Listen to the family's story",
                    "Take a photo at the block"],
     "reward": "Story. The families Trial 2 saved, and the community center that never existed.",
     "expires_note": "Erased when the world hits S1b - the block becomes a Rivers storefront."},
    {"id": "Q_S1B_CAMERAS", "chain": "World", "name": "The Cameras",
     "giver": "FAR contact, Downtown", "available_in": ["S1b"],
     "summary": "Surveillance cameras are on every corner of the new Midtown. "
                "Somebody is watching. Find out who - photograph the cameras, trace the feed.",
     "objectives": ["Photograph 3 cameras",
                    "Trace the feed (Timeline Sight)",
                    "Report back to the FAR contact"],
     "reward": "Story. Who watches Rivers' City.",
     "expires_note": "Erased when the world hits S2 - the cameras are the least of it then."},
    {"id": "Q_S2A_LASTTRAIN", "chain": "World", "name": "The Last Train",
     "giver": "FAR contact, the Elevated", "available_in": ["S2a"],
     "summary": "The Elevated is being erased. The last civilians are still on the "
                "platform. Get them off before the line goes.",
     "objectives": ["Reach the platform",
                    "Get 2 civilians off the platform",
                    "Hold the train until they are clear"],
     "reward": "Story. The last train out of the Severed Line.",
     "expires_note": "Erased when the world hits S3 - the line is gone, and so are they."},
    {"id": "Q_S3A_PIECES", "chain": "World", "name": "Pieces of Home",
     "giver": "None - found in the world", "available_in": ["S3a"],
     "summary": "Josh's old life is fading - his house, his street, his room belong "
                "to someone else now. Recover three pieces of it before they fade.",
     "objectives": ["Find 3 pieces of your old life (Timeline Sight)",
                    "Keep the one that matters",
                    "Bring it home"],
     "reward": "Story. Three pieces of a life that no longer exists.",
     "expires_note": "Erased when the world hits S4 - the pieces fade with the state."},
    {"id": "Q_S2_SCAVENGE", "chain": "World", "name": "Scavenge Run",
     "giver": "Charlie's friend, the sewer guide", "available_in": ["S2", "S2a"],
     "summary": "The ruins have supplies, if you know where to look. The sewer guide "
                "knows. Scavenge three caches with him, and bring them back.",
     "objectives": ["Meet the guide in the ruins",
                    "Scavenge 3 supply caches",
                    "Deliver the supplies to the basement"],
     "reward": "Story. The guide, and what the ruins still hold.",
     "expires_note": "Erased when the world hits S3 - martial law empties the ruins."},
    {"id": "Q_S3_CARAVAN", "chain": "FAR", "name": "The Caravan",
     "giver": "FAR quartermaster, safe house", "available_in": ["S3", "S3a"],
     "summary": "A FAR supply caravan runs the south road every night. Intercept it - "
                "take the supplies, or let it pass and live to fight another day.",
     "objectives": ["Scout the caravan route (3 checkpoints)",
                    "Choose: take the supplies, or let it pass",
                    "Get the supplies (or the word) to the safe house"],
     "reward": "FAR trust +1, caravan supplies (gear) or the caravan's silence (story)",
     "expires_note": "Never erased while S3/S3a lasts."},
    {"id": "Q_S3_CHECKPOINT", "chain": "FAR", "name": "Past the Checkpoint",
     "giver": "FAR contact, Riverside basement", "available_in": ["S3", "S3a"],
     "summary": "The checkpoints watch everyone. Get past one - papers, patience, "
                "and a quiet walk - and reach the safe house.",
     "objectives": ["Find the papers",
                    "Pass the checkpoint",
                    "Reach the safe house"],
     "reward": "FAR trust +1, the safe house is reachable",
     "expires_note": "Never erased while S3/S3a lasts."},
    {"id": "Q_LAB_HARBOR", "chain": "Side Labs", "name": "The Harbor Lab",
     "giver": "FAR contact, Harbor", "available_in": ["S3", "S3a"],
     "summary": "A Rivers lab on the pier, quiet since the war. Cut the lock, take "
                "the samples, and leave before the patrol comes back.",
     "objectives": ["Reach the pier lab",
                    "Cut the lock",
                    "Take the samples"],
     "reward": "FAR trust +1, the harbor lab's samples (story)",
     "expires_note": "Erased when the world hits S4 - the pier is sealed.",
     "invented": True},
    {"id": "Q_LAB_CAMPUS", "chain": "Side Labs", "name": "The Campus Lab",
     "giver": "FAR contact, South District", "available_in": ["S4"],
     "summary": "The campus lab is sealed, the spiders patrol it, and the records "
                "inside name everyone the lab ever tested on. Get them out - then burn them.",
     "objectives": ["Reach the campus gate",
                    "Take 2 record samples",
                    "Burn the records"],
     "reward": "FAR trust +1, the names are out - then gone",
     "expires_note": "Erased when the world hits S5 - the campus becomes Joshua Industries.",
     "invented": True},
    # ---- Lab / FAR deepening 2 (Nov 21, sprint 2 of the second 10):
    # one new side lab, invented like Harbor and Campus — a Rivers
    # sewer lab under Riverside, never a Hunter-approved target, no
    # fixed point, no timeline move. Its chemist is fictional.
    {"id": "Q_LAB_SEWER", "chain": "Side Labs", "name": "The Sewer Lab",
     "giver": "FAR contact, Riverside basement", "available_in": ["S2a", "S3"],
     "summary": "A Rivers lab under Riverside, down the storm drain: the "
                "sewer water hides what it makes. Find the chemist, take a "
                "sample, and seal the drain behind you.",
     "objectives": ["Reach the storm drain",
                    "Find the chemist",
                    "Take a sample"],
     "reward": "FAR trust +1, the sewer lab's sample (story)",
     "expires_note": "Erased when the world hits S3a - the drain is sealed.",
     "invented": True},
    {"id": "Q_WORLD_ECHO2", "chain": "World", "name": "Erased, Again",
     "giver": "None - found in the world", "available_in": ["S3a", "S4", "S5"],
     "summary": "More echoes - moments from the timelines that were, frozen in place. "
                "Six of them, in the city that forgot them.",
     "objectives": ["Find 6 echoes across Lakemont (Timeline Sight)"],
     "reward": "Story. Six more pieces of the timeline that was.",
     "expires_note": "Never erased."},
    # ---- Hub deepening 2 (Nov 21, sprint 6 of 10): six more hub quests,
    # one per timeline era the hub lives in, each 6 beats in quest_beats.py.
    # All givers are fictional Lakemont residents; none touches a fixed
    # point, none saves Isabella, none rewrites the timeline. Each close
    # (B6) carries a hub consequence — the present remembers the quest.
    {"id": "Q_S0_GALA", "chain": "World", "name": "After the Gala",
     "giver": "Rivers Industries press officer, Downtown plaza", "available_in": ["S0"],
     "summary": "The morning after the unveiling: three million orders, a press "
                "conference, and a city that already believes. Take the press's "
                "temperature before the night takes it all back.",
     "objectives": ["Reach the plaza the morning after the gala",
                    "Collect 2 press items (a badge, an order slip)",
                    "Listen to the press conference replay"],
     "reward": "Story. The Echo launch, the morning after.",
     "expires_note": "Erased when the world hits S1 - the gala is a memory by then."},
    {"id": "Q_S1_FERRY", "chain": "World", "name": "The Ferryman's Fare",
     "giver": "The Ferryman, Harbor pier", "available_in": ["S1", "S1a"],
     "summary": "The river is the one road the timeline cannot move, and the "
                "ferryman charges the same either way. Find his lost coin, pay "
                "the fare, and cross before the Squad notices the pier.",
     "objectives": ["Reach the Harbor pier",
                    "Find the lost coin and the fare token",
                    "Cross the river"],
     "reward": "Story. The river, and the man who counts the tide.",
     "expires_note": "Erased when the world hits S1b - the pier is a Rivers storefront then."},
    {"id": "Q_S2_SHELTER", "chain": "World", "name": "The Shelter",
     "giver": "The Chaplain, Harbor shelter", "available_in": ["S2", "S2a"],
     "summary": "After the Fracture, the shelter is the only warm room in "
                "Lakemont. Bring blankets and medicine, sit with the people "
                "who are waiting, and keep the quiet.",
     "objectives": ["Reach the Harbor shelter",
                    "Scavenge 2 caches (blankets, medicine)",
                    "Sit with the shelter, and report back"],
     "reward": "Story. The shelter, and the chaplain who buries the dead in every timeline.",
     "expires_note": "Erased when the world hits S3 - martial law empties the shelter."},
    {"id": "Q_S3_PRINT", "chain": "FAR", "name": "The Underground Press",
     "giver": "FAR printer, Riverside basement", "available_in": ["S3", "S3a"],
     "summary": "The Squad jams the radio and burns the posters. The press "
                "is what is left. Ink, paper, and one hour while the "
                "checkpoint sweep passes.",
     "objectives": ["Reach the basement press",
                    "Collect ink and paper",
                    "Run the press while the sweep passes"],
     "reward": "FAR trust +1, the truth, printed (story)",
     "expires_note": "Never erased while S3/S3a lasts."},
    {"id": "Q_S4_WINDOW", "chain": "World", "name": "The Window",
     "giver": "None - found in the world", "available_in": ["S4"],
     "summary": "A woman watches from a ruined window in Riverside. She does "
                "not come down. She does not have to. Leave food, knock "
                "twice, and read the letter she leaves for you.",
     "objectives": ["Reach the ruined window in Riverside",
                    "Leave food and the letter",
                    "Wait out the guard, and read her answer"],
     "reward": "Story. The woman at the window, and the husband in the basement.",
     "expires_note": "Erased when the world hits S5 - the window is whole again, and empty."},
    {"id": "Q_S5_LIBRARY", "chain": "World", "name": "The Library Card",
     "giver": "The Librarian, Riverside library", "available_in": ["S5"],
     "summary": "The city woke up whole, and the library got its books back - "
                "including one card, in a young man's handwriting, that was "
                "never supposed to be there. Return the overdue stack, and "
                "put the card where it belongs.",
     "objectives": ["Reach the Riverside library",
                    "Find the card and the overdue stack",
                    "Reshelve the books, and report back"],
     "reward": "Story. The library, whole, and one card that remembers.",
     "expires_note": "Never erased - the reset keeps the books."},
    # ---- Hub deepening 3 (Nov 21, sprint 8 of the second 10): six
    # more hub quests, one per timeline era, each 6 beats in
    # quest_beats.py. Same shape as deepening 2, but the B5
    # dialogues are NOT tone-only: every option sets a flag the
    # present remembers (like the lab / FAR deepening 2 dialogues).
    # All givers are fictional Lakemont residents; none touches a
    # fixed point, none saves Isabella, none rewrites the timeline.
    {"id": "Q_S0_BANNERS", "chain": "World", "name": "The Banners",
     "giver": "The sign painter, Downtown plaza", "available_in": ["S0"],
     "summary": "The morning after the gala, the plaza needs its banners "
                "painted before the press conference. Gold paint, a steady "
                "hand, and a city that already believes.",
     "objectives": ["Reach the sign shop on the plaza",
                    "Collect paint and a brush",
                    "Paint the first banner"],
     "reward": "Story. The banners, painted gold, the morning after.",
     "expires_note": "Erased when the world hits S1 - the plaza is a memory by then."},
    {"id": "Q_S1_MARKET", "chain": "World", "name": "The Morning Market",
     "giver": "The stallholder, Riverside market", "available_in": ["S1", "S1a"],
     "summary": "The market opens at dawn, whatever the timeline did "
                "overnight. Bread, apples, and a stallholder who has "
                "sold in this square for thirty years.",
     "objectives": ["Reach the Riverside market",
                    "Buy bread and apples",
                    "Haggle, and report back"],
     "reward": "Story. The market, and the woman who keeps it open.",
     "expires_note": "Erased when the world hits S1b - the market square is a Rivers storefront then."},
    {"id": "Q_S2_BRIDGE", "chain": "World", "name": "The Bridge Keeper",
     "giver": "The bridge keeper, Harbor bridge", "available_in": ["S2", "S2a"],
     "summary": "After the Fracture, the bridge lamp is the only light "
                "on the river. Oil, rope, and a keeper who has lit it "
                "every night since before the war.",
     "objectives": ["Reach the Harbor bridge",
                    "Fetch lamp oil and rope",
                    "Light the bridge lamp"],
     "reward": "Story. The bridge lamp, and the keeper who lights it.",
     "expires_note": "Erased when the world hits S3 - martial law closes the bridge."},
    {"id": "Q_S3_WIRE", "chain": "FAR", "name": "The Wire",
     "giver": "FAR wire-runner, Riverside wall", "available_in": ["S3", "S3a"],
     "summary": "The Squad cuts the radio, so the FAR runs a wire along "
                "the wall instead. Wire, tape, and one quiet hour while "
                "the sweep passes below.",
     "objectives": ["Reach the wall",
                    "Collect wire and tape",
                    "Run the wire while the sweep passes"],
     "reward": "FAR trust +1, the wire, humming (story)",
     "expires_note": "Never erased while S3/S3a lasts."},
    {"id": "Q_S4_SHOP", "chain": "World", "name": "The Corner Shop",
     "giver": "The shopkeeper, Riverside corner shop", "available_in": ["S4"],
     "summary": "One shop is still open in the ruined city, and its "
                "keeper will not leave it. Candles, tinned food, and a "
                "door that stays unlocked for anyone who knocks twice.",
     "objectives": ["Reach the corner shop in Riverside",
                    "Buy candles and tinned food",
                    "Wait out the guard, and report back"],
     "reward": "Story. The corner shop, and the keeper who will not leave it.",
     "expires_note": "Erased when the world hits S5 - the shop is whole again, and ordinary."},
    {"id": "Q_S5_ARCHIVE", "chain": "World", "name": "The Archive",
     "giver": "The archivist, Riverside archive", "available_in": ["S5"],
     "summary": "The city woke up whole, and the archive got its files "
                "back - including a 1900 ledger and a 1978 file that were "
                "never supposed to survive. Reshelve them, and ask the "
                "archivist what he remembers.",
     "objectives": ["Reach the Riverside archive",
                    "Find the 1900 ledger and the 1978 file",
                    "Reshelve the archive, and report back"],
     "reward": "Story. The archive, whole, and two files that remember.",
     "expires_note": "Never erased - the reset keeps the files."},

    {"id": "Q_S0_FLOWERS", "chain": "World", "name": "The Flowers",
     "giver": "The florist, Downtown plaza", "available_in": ["S0"],
     "summary": "The morning of the gala, the florist's stall needs its "
                "order filled - white lilies and red roses - before the "
                "press crowd arrives.",
     "objectives": ["Reach the florist's stall on the plaza",
                    "Collect white lilies and red roses",
                    "Tie the bouquet, and carry it to the hall"],
     "reward": "Story. The bouquet on the gala table, and a lily pressed in the book.",
     "expires_note": "The bouquet is on the gala table in S0; a white lily is still pressed in the book in S1."},
    {"id": "Q_S1_PHOTOS", "chain": "World", "name": "The Photographs",
     "giver": "The press photographer, Downtown darkroom", "available_in": ["S1"],
     "summary": "The press photographer has two negatives - the gala and "
                "the march - and one print to develop before the patrol "
                "passes the darkroom door.",
     "objectives": ["Reach the darkroom",
                    "Collect the gala and march negatives",
                    "Develop the print, and carry it to the market"],
     "reward": "Story. The gala print, pinned at the market stall.",
     "expires_note": "The print is pinned at the market stall in S1; a copy still hangs in the darkroom in S1a."},
    {"id": "Q_S2_DOCTOR", "chain": "World", "name": "The Doctor",
     "giver": "The doctor, Harbour clinic", "available_in": ["S2"],
     "summary": "The harbour clinic is a borrowed room above the water - "
                "a cot, a lamp, and a queue that never gets shorter. "
                "Bandages, saline, and one steady hand with the lamp.",
     "objectives": ["Reach the clinic at the harbour",
                    "Collect bandages and saline",
                    "Hold the lamp while the doctor tends the wound"],
     "reward": "Story. The clinic door, left open for the next patient.",
     "expires_note": "The clinic door is open in S2; the lamp is still lit in the window in S3."},
    {"id": "Q_S3_BAKER", "chain": "FAR", "name": "The Baker",
     "giver": "FAR baker, Riverside bakery", "available_in": ["S3"],
     "summary": "The FAR baker feeds the people hiding upstairs - flour, "
                "yeast, and one quiet hour while the sweep passes the "
                "bakery. The oven has been lit since before the wall.",
     "objectives": ["Reach the bakery in Riverside",
                    "Collect flour and yeast",
                    "Knead the dough, and carry the loaves to the safe house"],
     "reward": "FAR trust +1, the loaves at the safe house (story)",
     "expires_note": "The loaves are at the safe house in S3; the bakery's oven is still warm in S3a."},
    {"id": "Q_S4_GARDENER", "chain": "World", "name": "The Gardener",
     "giver": "The gardener, Riverside garden", "available_in": ["S4"],
     "summary": "The garden is the only green thing left in the torn city "
                "- a walled plot, tended by one old man who keeps "
                "planting because the city will need a garden when it "
                "comes back. Look at what it was, through Sight.",
     "objectives": ["Reach the garden in Riverside",
                    "Collect seeds and a trowel",
                    "Use Timeline Sight on the garden - look only"],
     "reward": "Story. The garden gate, left open for the next gardener.",
     "expires_note": "The garden gate is open in S4; a seedling still grows in the window box in S5."},
    {"id": "Q_S5_CLOCK", "chain": "World", "name": "The Clock",
     "giver": "The clockmaker, Downtown clock tower", "available_in": ["S5"],
     "summary": "The clock tower has been silent since the night the wall "
                "went up. A gear, a key, and one winding - the first tick "
                "in years.",
     "objectives": ["Reach the clock tower in Downtown",
                    "Collect a gear and a key",
                    "Wind the clock, and watch the face from the square"],
     "reward": "Story. The clock face, lit, and the city keeping its time again.",
     "expires_note": "The clock face is lit in S5; the city keeps its time again."},
    # Hub deepening 5 (Nov 22, 2026, sprint 3 of the fifth 10): 6 new
    # hub quests, 6 beats each, one per timeline era, fictional
    # Lakemont givers, hub consequences. No trial content, no fixed
    # points, no rescues. Only the runner's chain is FAR (+1 trust).
    {"id": "Q_S0_POSTMAN", "chain": "World", "name": "The Postman's Round",
     "giver": "The postman, Downtown post office", "available_in": ["S0"],
     "summary": "The postman walks his round every day, even with the "
                "wall up. The letters still go to every door in Downtown.",
     "objectives": ["Reach the post office in Downtown",
                    "Collect the letters and the parcel",
                    "Walk the round, and watch the first letter arrive"],
     "reward": "Story. The round, still running, and a letter that still arrives.",
     "expires_note": "The round still runs in S1; a letter still arrives in S1."},
    {"id": "Q_S1_SEAMSTRESS", "chain": "World", "name": "The Seamstress's Dress",
     "giver": "The seamstress, Riverside tailor shop", "available_in": ["S1"],
     "summary": "The seamstress keeps a wedding dress in the window, "
                "for a wedding that never happened. She mends it still.",
     "objectives": ["Reach the tailor shop in Riverside",
                    "Collect thread and buttons",
                    "Mend the dress, and watch the sign from the street"],
     "reward": "Story. The dress, mended, and the shop's sign still hanging.",
     "expires_note": "The tailor shop's sign still hangs in S1a."},
    {"id": "Q_S2_LIGHTHOUSE", "chain": "World", "name": "The Lighthouse Lamp",
     "giver": "The lighthouse keeper, Harbor lighthouse", "available_in": ["S2"],
     "summary": "The lighthouse lamp is dark, but the keeper keeps the "
                "oil ready. The ships do not care who is on the throne.",
     "objectives": ["Reach the lighthouse in Harbor",
                    "Collect lamp oil and a wick",
                    "Ready the lamp, and watch the harbour from the cliff"],
     "reward": "Story. The lamp, ready, and the light the harbour still trusts.",
     "expires_note": "The lighthouse lamp still burns in S3."},
    {"id": "Q_S3_RUNNER", "chain": "FAR", "name": "The Runner's Route",
     "giver": "The runner, Riverside wall", "available_in": ["S3"],
     "summary": "The runner carries messages past the patrol, twice a "
                "day, along the wall. The codes are in his head.",
     "objectives": ["Reach the wall in Riverside",
                    "Collect the messages and the codes",
                    "Run the route, and watch the safe house door from the alley"],
     "reward": "Story. The route, still running, and the patrol that never looked down.",
     "expires_note": "The runner's route still runs in S3a."},
    {"id": "Q_S4_BOOKSELLER", "chain": "World", "name": "The Bookseller's Shelf",
     "giver": "The bookseller, Downtown bookshop", "available_in": ["S4"],
     "summary": "The Squad burned the books they could find, but they "
                "never found the shelf behind the shelf. The poetry is still there.",
     "objectives": ["Reach the bookshop in Downtown",
                    "Collect the books and the ledger",
                    "Hide the books, and watch the door from the square"],
     "reward": "Story. The books, hidden, and a door that stays unlocked.",
     "expires_note": "The bookshop's door stays unlocked in S5."},
    {"id": "Q_S5_BEEKEEPER", "chain": "World", "name": "The Beekeeper's Hives",
     "giver": "The beekeeper, Riverside rooftop", "available_in": ["S5"],
     "summary": "The bees came back before the people did. The hives "
                "stay on the roof, and the honey is the proof.",
     "objectives": ["Reach the rooftop in Riverside",
                    "Collect honey and wax",
                    "Tend the hives, and watch the roof from the street"],
     "reward": "Story. The beekeeper's hives, kept, and the city coming back.",
     "expires_note": "The hives stay on the roof in S5."},
    # Hub deepening 6 (Nov 22, 2026, sprint 3 of the sixth 10): 6 new
    # hub quests, 6 beats each, one per era (S0, S1a, S2, S3, S4, S5),
    # fictional Lakemont givers, hub consequences. The clockmaker here
    # is the HARBOUR clockmaker (ferry office, S1a) — a different man
    # from the square clockmaker of Q_S5_CLOCK (S5); the ferry captain
    # is likewise a different man from the ferryman of Q_S1_FERRY.
    # Only the captain's chain is FAR (+1 trust).
    {"id": "Q_S0_UNDERTAKER", "chain": "World", "name": "The Undertaker's Ledger",
     "giver": "The undertaker, Downtown parlour", "available_in": ["S0"],
     "summary": "The Squad wants the burial ledger — the names of the "
                "dead, so the dead can be uncounted. The undertaker keeps "
                "the names written, and Josh helps him keep them.",
     "objectives": ["Reach the parlour in Downtown",
                    "Collect the ledger and the shroud",
                    "Record the names, and watch the burial ground from the square"],
     "reward": "Story, and 40 scrip. The dead, still named, and a ledger the Squad did not get.",
     "expires_note": "The ledger is still kept in S1; the dead are still named."},
    {"id": "Q_S1A_CLOCKMAKER", "chain": "World", "name": "The Harbour Clock",
     "giver": "The harbour clockmaker, ferry office", "available_in": ["S1a"],
     "summary": "The ferry-office clock stopped the night the Squad took "
                "the river, and the ferry only leaves on the clock. The "
                "clockmaker winds it, and Josh helps him wind it.",
     "objectives": ["Reach the ferry office in Harbor",
                    "Collect the oil can and the key",
                    "Wind the clock, and watch the pier from the office"],
     "reward": "Story, and 30 scrip. The clock, ticking, and a ferry that still leaves on time.",
     "expires_note": "The clock still ticks in S2; the ferry still leaves on time."},
    {"id": "Q_S2_CAPTAIN", "chain": "FAR", "name": "The Captain's Crossing",
     "giver": "The ferry captain, Harbor landing", "available_in": ["S2"],
     "summary": "The captain ferries people across the river under the "
                "Squad's curfew. His manifest is the FAR's quiet network "
                "on paper, and the river is not on the Squad's map.",
     "objectives": ["Reach the landing in Harbor",
                    "Collect the manifest and the lantern",
                    "Cross the river, and watch the far bank from the pier"],
     "reward": "FAR trust +1, and 50 scrip. The crossing, still running, and the river that still carries people.",
     "expires_note": "The crossing still runs in S3."},
    {"id": "Q_S3_APPRENTICE", "chain": "World", "name": "The Apprentice's Type",
     "giver": "The print-shop apprentice, Downtown print shop", "available_in": ["S3"],
     "summary": "The Squad wants the print shop's type. The apprentice "
                "prints the FAR paper after dark, and the type is hidden "
                "where the Squad never looked.",
     "objectives": ["Reach the print shop in Downtown",
                    "Collect the type case and the ink",
                    "Set the type, and watch the press from the alley"],
     "reward": "Story, and 20 scrip. The type, hidden, and a press that still prints.",
     "expires_note": "The press still prints in S3a."},
    {"id": "Q_S4_ICEHOUSE", "chain": "World", "name": "The Icehouse Keeper",
     "giver": "The icehouse keeper, Riverside icehouse", "available_in": ["S4"],
     "summary": "The ice keeps the clinic's medicine cold and the safe "
                "house's food fresh. The Squad cut the ice deliveries, "
                "but the river still freezes.",
     "objectives": ["Reach the icehouse in Riverside",
                    "Collect the saw and the tongs",
                    "Cut the ice, and watch the icehouse from the yard"],
     "reward": "Story, and 35 scrip. The ice, cut, and a clinic that stays cold.",
     "expires_note": "The icehouse still cuts ice in S5."},
    {"id": "Q_S5_DAUGHTER", "chain": "World", "name": "The Keeper's Daughter",
     "giver": "The lighthouse keeper's daughter, Harbor cottage", "available_in": ["S5"],
     "summary": "The keeper's daughter keeps the log and trims the wick. "
                "The lamp is the harbour's promise, and the log is its "
                "memory — somebody has to write down that the light was lit.",
     "objectives": ["Reach the cottage in Harbor",
                    "Collect the logbook and the wick",
                    "Trim the wick, and watch the lamp from the cliff"],
     "reward": "Story, and 25 scrip. The log, still kept, and a lamp whose history is still written.",
     "expires_note": "The log is still kept in S5."},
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


# Historic quests (H1-H5) — beats live in historic_beats.py, not
# quest_beats.py; the _quests validator looks them up there. The
# registry is appended here so the journal / quest list shows them.
try:
    from .historic_beats import HISTORIC_QUESTS as _HISTORIC_QUESTS
except ImportError:  # top-level import (intro_validate imports quests bare)
    from historic_beats import HISTORIC_QUESTS as _HISTORIC_QUESTS
QUESTS.extend(_HISTORIC_QUESTS)
