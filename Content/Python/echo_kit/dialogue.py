"""Dialogue choice system — pure data + session logic, no `unreal` import.

Replaces the v0.1 placeholder in all three directors (intro_runtime,
trial1_runtime has no dialogue beats, quest_runtime): the FIRST option
used to be recorded automatically. Now a dialogue beat OPENS a choice
session and WAITS for a real pick.

The two dialogue formats in the repo are different shapes, so this module
normalises both into one Choice shape:
    intro DIALOGUE:  (text, response, tone)        e.g. intro_beats.DIALOGUE
    quest DIALOGUE:  (tag, text, response)         e.g. quest_beats.DIALOGUE
Normalised choice: {"id": ..., "text": ..., "response": ..., "tag": ...}
The id is the tag when the tags are unique (quest convoy: ambush /
sabotage) and "<beat>.<n>" when they are not — intro choices share a
tone tag (both P05 options are "tender"), so tone alone cannot tell
them apart. The tag is kept as the tone / branch name; the id is what
the save file records.

How a player actually picks in Play-In-Editor (UE 5.8, Python directors):
there is no UMG widget asset in this repo — a clickable widget is a
Blueprint asset and cannot be authored as text, so it is a laptop step
(see Docs/game-systems.md § "Dialogue widget (laptop)"). The usable
PIE path this module wires up is:
  1. the director prints the numbered options on screen (print_string)
     and in the Output Log, then PAUSES the beat (the player can still
     move; the beat does not complete);
  2. the player picks in the Output Log Python console:
         D.choose(1)            # by number, 1-based, as printed
         D.choose("ambush")     # by tag, for the quest convoy choice
  3. the director records the pick in the shared GameState (choices +
     dialogue_log), prints the response line, applies any effect
     (CHOICE_EFFECTS), and completes the beat.
Timed beats (P02 speech, T03 Witmore) get a deadline: if the player
does not pick in time, the session auto-picks the default (option 1)
and records timed_out=True in the dialogue log, so a replay / the
validator can tell a rushed pick from a chosen one.

ChoiceSession is pure and clock-injectable, so the offline validator
can open a session, tick it past the deadline, and check the auto-pick.
"""
import time

# Timed dialogue beats: beat id -> seconds to pick before the default fires.
# P02 is a speech beat (the crowd is waiting); T03 is Witmore pressing him.
TIMED_SECONDS = {"P02": 10.0, "T03": 15.0, "T3B.7": 10.0, "J13.3": 10.0, "JE.2": 10.0}
DEFAULT_TIMED_SECONDS = 20.0

# Effects a choice has beyond its response line. Tone-only intro choices
# have no entry here on purpose: they change what Rivers says, never a
# fixed outcome (intro_beats docstring). The convoy choice is the one
# branch in the game so far: it sets a flag the later chapters read.
CHOICE_EFFECTS = {
    ("Q_FAR_CONVOY.B2", "ambush"): {
        "flag": "convoy_ambush",
        "followup": "FAR: the supplies are ours. The Squad will come looking — be ready.",
    },
    ("Q_FAR_CONVOY.B2", "sabotage"): {
        "flag": "convoy_sabotage",
        "followup": "FAR: the convoy never arrived. Nobody knows why. That is the point.",
    },
    # Josh arc: the distraction choice (J11.3) sets which plan the F.A.R.
    # backs; the knife standoff (J13.3) is survived on any honest answer.
    # J19.2 (the Miami argument) has NO entry on purpose: the pick is
    # recorded only, and its outcome is Hunter's decision (design Q1).
    ("J11.3", "protest_now"): {
        "flag": "distraction_protest_now",
        "followup": "The protest is the distraction. Small, but loud.",
    },
    ("J11.3", "far_first"): {
        "flag": "distraction_far_first",
        "followup": "The F.A.R. backs the march. The crowd will be thousands.",
    },
    ("J13.3", "the_truth"): {
        "flag": "knife_standoff_survived",
        "followup": "The knife lowers. He believes you — for now.",
    },
    # Hub side content (quest_beats.py): the caravan choice is the
    # game's second real branch — it sets a flag the FAR reads later.
    ("Q_S3_CARAVAN.B2", "take"): {
        "flag": "caravan_took_supplies",
        "followup": "FAR: the supplies are ours. The caravan will be missed.",
    },
    ("Q_S3_CARAVAN.B2", "let_pass"): {
        "flag": "caravan_let_pass",
        "followup": "FAR: the caravan goes through. Nobody knows you were there.",
    },
    # Rescue quests (rescue_anchors.py): the warn pick sets the flag
    # the final beat reads — the micro-ripple only sticks if you warned.
    ("R1B.2", "warn"): {
        "flag": "warned_scholar",
        "followup": "The scholar believes you. The present will remember him.",
    },
    ("R2B.2", "warn"): {
        "flag": "warned_camp",
        "followup": "The camp believes you. The present will remember the boy.",
    },
    ("J13.3", "the_plan"): {
        "flag": "knife_standoff_survived",
        "followup": "The knife lowers. The plan is on.",
    },
    ("J13.3", "dylan"): {
        "flag": "knife_standoff_survived",
        "followup": "Dylan vouches for you. The knife lowers.",
    },
    # Josh deepening 2 (Sprint 8 of 10): one real choice per new
    # dialogue beat — the flag is what the present remembers, not a
    # branch. The beat still ends the same way; the epilogue lenses
    # (the_witness / the_named / the_echo) read three of these flags.
    ("J08.5a", "tell_him"): {
        "flag": "told_squad_flash",
        "followup": "The leader carries it. The Squad never forgets what one of its own said.",
    },
    ("J08.5a", "stay_cold"): {
        "flag": "stayed_cold_squad",
        "followup": "Silence. The leader files it away, and the flash stays yours alone.",
    },
    ("J11.2b", "let_ava_mark"): {
        "flag": "ava_marked_map",
        "followup": "Ava's marks are on the plan now. The map remembers her hand.",
    },
    ("J11.2b", "mark_it_yourself"): {
        "flag": "josh_marked_map",
        "followup": "Your marks are on the plan. Ava lets you have this one.",
    },
    ("J11.3a", "ava_carries"): {
        "flag": "carried_list_ava",
        "followup": "The list is in Ava's pocket. She never loses anything.",
    },
    ("J11.3a", "charlie_carries"): {
        "flag": "carried_list_charlie",
        "followup": "The list is in Charlie's pocket. Jokes are how he carries things.",
    },
    ("J11.3b", "sewer_route"): {
        "flag": "chose_sewer_route",
        "followup": "The sewers it is. Charlie notes, for the record, that he warned you.",
    },
    ("J11.3b", "roof_route"): {
        "flag": "chose_roof_route",
        "followup": "The roofs it is. Charlie grins. The plan goes over, not under.",
    },
    ("J13.1b", "ask_name"): {
        "flag": "soldier_named",
        "followup": "Marek. The memorial will need it, and now it has it.",
    },
    ("J13.1b", "save_breath"): {
        "flag": "soldier_unnamed",
        "followup": "He rests. Somebody will remember anyway — that is what the crew is for.",
    },
    ("J13.2a", "confide"): {
        "flag": "dylan_smoke_confided",
        "followup": "Dylan carries what you said in the smoke. It is his now too.",
    },
    ("J13.2a", "stay_quiet"): {
        "flag": "dylan_smoke_silent",
        "followup": "After. Dylan holds onto the word, and the smoke, and the plan.",
    },
    ("J13.3b", "give_yours"): {
        "flag": "josh_named_first",
        "followup": "Josh. The leader has your name now, and the plan has two people in it.",
    },
    ("J13.3b", "hold_back"): {
        "flag": "josh_held_name",
        "followup": "Names are earned here. Yours stays yours, for now.",
    },
    ("J16.1b", "keep_echo"): {
        "flag": "ava_echo_kept",
        "followup": "Her voice, kept. The reset world still hears it.",
    },
    ("J16.1b", "let_go"): {
        "flag": "ava_echo_let_go",
        "followup": "Once was enough. The hall is quiet, and that is the answer.",
    },
    ("J16.2a", "hum_along"): {
        "flag": "charlie_hummed",
        "followup": "The elevator music, hummed by two. The crew is still laughing.",
    },
    ("J16.2a", "stay_quiet"): {
        "flag": "charlie_silent",
        "followup": "Charlie hums for both of you. Quietly. That counts.",
    },
    ("J17.1b", "accept"): {
        "flag": "accepted_rivers_apology",
        "followup": "He heard you. The apology landed, and the lab is quieter for it.",
    },
    ("J17.1b", "refuse"): {
        "flag": "refused_rivers_apology",
        "followup": "He nods. Sorry does not bring anyone back, and he knows it.",
    },
    # Sprint 6 of the second 10 (Josh deepening 3): ten more real
    # choices — the neighbour, the guide's price, the rig, the wires,
    # the marcher, Ava's count, the stairwell, the portal, the cashier,
    # Dylan's doubt. Each sets a flag the present remembers; the
    # guide's medicine promise, the marcher's plan, and Dylan's
    # answered doubt are ending lenses (epilogue.py).
    ("J07.3a", "lie_neighbour"): {
        "flag": "lied_neighbour",
        "followup": "The neighbour goes back inside. The street flickers behind her.",
    },
    ("J07.3a", "tell_neighbour"): {
        "flag": "told_neighbour_truth",
        "followup": "She thinks you need sleep. The world changed anyway.",
    },
    ("J9B.2a", "promise_passage"): {
        "flag": "guide_promised_passage",
        "followup": "Passage. The guide will hold you to it.",
    },
    ("J9B.2a", "promise_medicine"): {
        "flag": "guide_promised_medicine",
        "followup": "Medicine, not promises. The guide remembers what you offered.",
    },
    ("J12.3a", "tell_rig"): {
        "flag": "told_leader_rig",
        "followup": "The leader knows about the rig now. The war changed shape.",
    },
    ("J12.3a", "keep_quiet"): {
        "flag": "kept_rig_quiet",
        "followup": "The rig stays your secret. For now.",
    },
    ("J13B.1b", "trust_charlie"): {
        "flag": "trusted_charlie_wires",
        "followup": "Charlie's wires hold. Mostly.",
    },
    ("J13B.1b", "trust_ava"): {
        "flag": "trusted_ava_wires",
        "followup": "Ava rewired it in half the time. Now it holds.",
    },
    ("J14.1a", "hold_line"): {
        "flag": "told_marcher_hold",
        "followup": "The crowd holds the line. You go under.",
    },
    ("J14.1a", "tell_plan"): {
        "flag": "told_marcher_plan",
        "followup": "The marcher carries the plan up top. You carry it under.",
    },
    ("J15.2a", "east_hall"): {
        "flag": "chose_east_hall",
        "followup": "East hall. Two guards. Ava walks you through.",
    },
    ("J15.2a", "west_hall"): {
        "flag": "chose_west_hall",
        "followup": "West hall. One camera, and Ava owns it.",
    },
    ("J16.3a", "joke"): {
        "flag": "charlie_stairs_joke",
        "followup": "The laugh is saved for later. The stairs are climbed now.",
    },
    ("J16.3a", "quiet"): {
        "flag": "charlie_stairs_quiet",
        "followup": "Breathe. The lab is one floor up.",
    },
    ("J17.3a", "wait_for_him"): {
        "flag": "waited_charlie_portal",
        "followup": "Charlie steps through on his own. That matters.",
    },
    ("J17.3a", "push_him_in"): {
        "flag": "pushed_charlie_portal",
        "followup": "Charlie goes through laughing. You are right behind him.",
    },
    ("J18.3a", "ask_her"): {
        "flag": "asked_cashier",
        "followup": "Three boys bought clothes. That is all she knows.",
    },
    ("J18.3a", "leave_her"): {
        "flag": "left_cashier",
        "followup": "Her shop, her quiet. You leave both alone.",
    },
    ("J19.2a", "leave_doubt"): {
        "flag": "dylan_doubt_unanswered",
        "followup": "The doubt walks with him down the hall.",
    },
    ("J19.2a", "answer_doubt"): {
        "flag": "dylan_doubt_answered",
        "followup": "We are not them. Dylan goes into the library knowing why.",
    },
    # Trials 2-3: the choices are flags the later chapters read, not
    # branches — the trial still ends the same way (the snap-back).
    # T2B.6 is the one Trial 2 dialogue beat (save the child or the
    # building); T3B.7 / T3B.12 are tone-only picks, like J19.2 — their
    # outcome is recorded, not decided here. T2B.11 (the arsonist's
    # fate) and T3B.8 (the ledger) are a combat beat and a checklist
    # beat, not dialogue — they have no CHOICE_EFFECTS entry on purpose.
    ("T2B.6", "save_child"): {
        "flag": "saved_child_1978",
        "followup": "The child lives. In S1a, someone on that block remembers a stranger in the smoke.",
    },
    ("T2B.6", "save_building"): {
        "flag": "saved_building_1978",
        "followup": "The can is stopped. The child is carried out after — the fire is partial either way.",
    },
    # Trials deepening (Nov 21): one real choice per trial — the flag
    # is read by the trial's post-ripple consequence beat, not by a
    # branch. The trial still ends the same way (the snap-back).
    ("T2B.10b", "press_him"): {
        "flag": "t2_pressed_name",
        "followup": "The landlord's name, in your pocket. In S1a, someone on that block remembers a stranger who asked.",
    },
    ("T2B.10b", "let_him_go"): {
        "flag": "t2_let_quiet",
        "followup": "Silence. The landlord will hire another man, and the block will never know his name.",
    },
    ("T3B.7b", "fund_research"): {
        "flag": "t3_fund_research",
        "followup": "The money funds the research. In S1b, the lab remembers where its funding came from.",
    },
    ("T3B.7b", "keep_city"): {
        "flag": "t3_keep_city",
        "followup": "The money buys the city. In S1b, the plaza carries your name in brass.",
    },
    ("T4B.4a", "warn_him"): {
        "flag": "t4_warned_operator",
        "followup": "The operator climbs down. In S2a, a man on that site remembers being warned.",
    },
    ("T4B.4a", "say_nothing"): {
        "flag": "t4_silent_operator",
        "followup": "Silence. In S2a, the crane stands empty — and nobody knows why.",
    },
    ("T5B.5a", "take_it"): {
        "flag": "t5_took_note",
        "followup": "The note, in your pocket. In S3, the judge's words are the only thing that says what she meant.",
    },
    ("T5B.5a", "leave_it"): {
        "flag": "t5_left_note",
        "followup": "The note stays on her desk. In S3, she finds it and wonders who read it.",
    },
    ("T6B.4b", "tell_her"): {
        "flag": "t6_told_neighbour",
        "followup": "The neighbour knows. In S3a, a pie goes back inside, uneaten.",
    },
    ("T6B.4b", "say_nothing"): {
        "flag": "t6_silent_neighbour",
        "followup": "Silence. In S3a, a neighbour waits with a pie for people who never arrive.",
    },
    ("T7B.5a", "comfort_her"): {
        "flag": "t7_comforted_aide",
        "followup": "She believes someone saw the deal. In S4, one person in City Hall knows it was real.",
    },
    ("T7B.5a", "walk_past"): {
        "flag": "t7_walked_past",
        "followup": "You walk past. In S4, the aide cries alone — and the deal is forgotten by everyone but her.",
    },
    # Trials / anchors deepening 2 (Nov 21): one real choice per trial
    # and per anchor, after the snap-back / before the return — the
    # flag is read by the chapter's Sight close, never by a branch.
    # The trial still ends the same way; the anchor stays observation.
    ("T2B.12c", "tell_her"): {
        "flag": "t2b_told_tenant",
        "followup": "The tenant knows. In S1a, the block remembers a stranger who told the truth.",
    },
    ("T2B.12c", "keep_quiet"): {
        "flag": "t2b_kept_quiet",
        "followup": "Silence. In S1a, the block never learns the landlord's name.",
    },
    ("T3B.12c", "raise_glass"): {
        "flag": "t3b_raised_glass",
        "followup": "The toast is yours. In S1b, the plaza remembers its name being celebrated.",
    },
    ("T3B.12c", "walk_away"): {
        "flag": "t3b_walked_away",
        "followup": "You walk away. In S1b, the toast goes on without the man it is for.",
    },
    ("T4B.7b", "pay_him"): {
        "flag": "t4b_paid_foreman",
        "followup": "The men are paid. In S2a, the site remembers a surveyor who paid.",
    },
    ("T4B.7b", "leave_him"): {
        "flag": "t4b_left_foreman",
        "followup": "Unpaid. In S2a, the men tell the story of the surveyor who did not pay.",
    },
    ("T5B.7b", "tell_her"): {
        "flag": "t5b_told_clerk",
        "followup": "She knows. In S3, one clerk in the courthouse knows the decree was made, not passed.",
    },
    ("T5B.7b", "lie_to_her"): {
        "flag": "t5b_lied_clerk",
        "followup": "She believes the lie. In S3, the blank copy is filed as if it were real.",
    },
    ("T6B.7b", "reassure"): {
        "flag": "t6b_reassured",
        "followup": "She eats the pie herself. In S3a, a neighbour remembers a kind lie about a family.",
    },
    ("T6B.7b", "say_nothing"): {
        "flag": "t6b_silent2",
        "followup": "Silence. In S3a, a neighbour waits with a pie for people who never arrive — twice over.",
    },
    ("T7B.7b", "comfort_again"): {
        "flag": "t7b_comforted_again",
        "followup": "She believes it again. In S4, one person in City Hall still knows the deal was real.",
    },
    ("T7B.7b", "walk_past_again"): {
        "flag": "t7b_walked_again",
        "followup": "You walk past again. In S4, the aide stops asking anyone if it was real.",
    },
    ("A2B.7d", "tell_him"): {
        "flag": "a2b_told_neighbour",
        "followup": "He will come back tomorrow, and the shop will be a ruin. The present remembers the warning, not the shop.",
    },
    ("A2B.7d", "lie_to_him"): {
        "flag": "a2b_lied_neighbour",
        "followup": "He believes the shop is fine. The present remembers the lie, not the shop.",
    },
    ("A3B.6d", "warn_her"): {
        "flag": "a3b_warned_neighbour",
        "followup": "She is already inside. The night does not change — the fixed point holds, and the warning is only words.",
    },
    ("A3B.6d", "stay_silent"): {
        "flag": "a3b_silent_neighbour",
        "followup": "Silence. The night goes on exactly as it always did — it never could have gone another way.",
    },
    ("A4B.7d", "tell_him"): {
        "flag": "a4b_told_boy",
        "followup": "He knows his father's name is on the page. In the present, the boy has a name for his father.",
    },
    ("A4B.7d", "say_nothing"): {
        "flag": "a4b_silent_boy",
        "followup": "Silence. In the present, the name stays on the page — and the boy keeps the father he remembers.",
    },
    # Trials / anchors deepening 3 (Nov 21): one real choice per trial
    # and per anchor, the morning after the snap-back / before the
    # return — the flag is read by the chapter's new Sight close or
    # pick puzzle (.f / .e / .g), never by a branch.
    ("T2B.12e", "tell_her"): {
        "flag": "t2c_told_mother",
        "followup": "She knows. In S1a, a mother on the saved block knows a stranger's name.",
    },
    ("T2B.12e", "keep_quiet"): {
        "flag": "t2c_kept_quiet",
        "followup": "Silence. In S1a, the rescue stays anonymous, and the block never learns who pulled the boy out.",
    },
    ("T3B.12e", "tell_her"): {
        "flag": "t3c_told_daughter",
        "followup": "She knows. In S1b, a donor's daughter knows the plaza was bought with a life.",
    },
    ("T3B.12e", "deflect"): {
        "flag": "t3c_deflected",
        "followup": "Deflected. In S1b, the toast goes on, and nobody asks what the brass cost.",
    },
    ("T4B.7d", "tell_him"): {
        "flag": "t4c_told_operator",
        "followup": "He knows. In S2a, a crane operator stops waiting for a train that will never come.",
    },
    ("T4B.7d", "say_nothing"): {
        "flag": "t4c_silent_operator",
        "followup": "Silence. In S2a, a man waits on an empty site for a line that is gone.",
    },
    ("T5B.7d", "tell_her"): {
        "flag": "t5c_told_judge",
        "followup": "She knows. In S3, a judge writes an injunction against a decree that was made, not passed.",
    },
    ("T5B.7d", "lie_to_her"): {
        "flag": "t5c_lied_judge",
        "followup": "She believes the lie. In S3, the decree stands as law, and the judge goes back to her desk.",
    },
    ("T6B.7d", "tell_him"): {
        "flag": "t6c_told_boy",
        "followup": "He knows. In S3a, a boy in Josh's yard knows a family almost lived in his house.",
    },
    ("T6B.7d", "say_nothing"): {
        "flag": "t6c_silent_boy",
        "followup": "Silence. In S3a, the house stays a stranger's house, and the boy never hears its story.",
    },
    ("T7B.7d", "tell_him"): {
        "flag": "t7c_told_mayor",
        "followup": "He knows. In S4, a mayor knows his deal was burned, and the crackdown was the plan all along.",
    },
    ("T7B.7d", "say_nothing"): {
        "flag": "t7c_silent_mayor",
        "followup": "Silence. In S4, the mayor keeps looking for a paper that no longer exists.",
    },
    ("A2B.7f", "tell_him"): {
        "flag": "a2c_told_regular",
        "followup": "He will come back tomorrow, and the shop will be a ruin. The present remembers the warning, not the shop.",
    },
    ("A2B.7f", "lie_to_him"): {
        "flag": "a2c_lied_regular",
        "followup": "He believes the shop is fine. The present remembers the lie, and the bread, and the regular who kept coming back.",
    },
    ("A3B.6f", "warn_her"): {
        "flag": "a3c_warned_again",
        "followup": "She is already inside, and the light stays on. The night does not change — the fixed point holds, and the warning is only words, twice over.",
    },
    ("A3B.6f", "stay_silent"): {
        "flag": "a3c_silent_again",
        "followup": "Silence. The night goes on exactly as it always did — it never could have gone another way, and now it never will.",
    },
    ("A4B.7f", "tell_her"): {
        "flag": "a4c_told_landlady",
        "followup": "She knows the names are what the squad wanted. In the present, the landlady sweeps a hallway that remembers.",
    },
    ("A4B.7f", "say_nothing"): {
        "flag": "a4c_silent_landlady",
        "followup": "Silence. In the present, the name stays on the page, and the boy keeps the father he remembers.",
    },
    # Trials / anchors deepening 4 (Nov 22): 18 new choice effects.
    ("T2B.12g", "tell_her"): {
        "flag": "t2d_told_mother2",
        "followup": "The mother says the block will remember the name the right way, and the cornerstone reads it aloud.",
    },
    ("T2B.12g", "let_stone"): {
        "flag": "t2d_let_stone",
        "followup": "The stone says the name, and the mother reads it aloud again, slower.",
    },
    ("T3B.12g", "tell_him"): {
        "flag": "t3d_told_son",
        "followup": "The son does not look away. The plaza was bought with a life, and the plaque says so.",
    },
    ("T3B.12g", "deflect"): {
        "flag": "t3d_deflected",
        "followup": "The plaque owes him an answer, and the plaza keeps it.",
    },
    ("T4B.7f", "tell_him"): {
        "flag": "t4d_told_son",
        "followup": "The line is gone for good, and the boy asks what his father will do now.",
    },
    ("T4B.7f", "say_nothing"): {
        "flag": "t4d_silent_son",
        "followup": "The yard stays quiet, and the boy keeps watching for the work to come back.",
    },
    ("T5B.7f", "tell_her"): {
        "flag": "t5d_told_daughter",
        "followup": "The file is the truth, and the daughter asks what her mother did next.",
    },
    ("T5B.7f", "lie_to_her"): {
        "flag": "t5d_lied_daughter",
        "followup": "She nods like she already knows it is not true.",
    },
    ("T6B.7f", "tell_him"): {
        "flag": "t6d_told_grown",
        "followup": "The house remembers the people who lived there, and the boy asks if it remembers him.",
    },
    ("T6B.7f", "say_nothing"): {
        "flag": "t6d_silent_grown",
        "followup": "The boy keeps asking the walls.",
    },
    ("T7B.7f", "tell_her"): {
        "flag": "t7d_told_protester",
        "followup": "The city paid it anyway, and the protester stays on the plaza.",
    },
    ("T7B.7f", "lie_to_her"): {
        "flag": "t7d_lied_protester",
        "followup": "She smiles like she has heard the lie before.",
    },
    ("A2B.7h", "tell_him"): {
        "flag": "a2d_told_shutter",
        "followup": "The shutter has never gone back up.",
    },
    ("A2B.7h", "lie_to_him"): {
        "flag": "a2d_lied_shutter",
        "followup": "The shutter has been half-down since the night it happened.",
    },
    ("A3B.6h", "warn_her"): {
        "flag": "a3d_warned_third",
        "followup": "She thanks you, and the night does not change. The warning never sticks.",
    },
    ("A3B.6h", "stay_silent"): {
        "flag": "a3d_silent_third",
        "followup": "The porch light stays on.",
    },
    ("A4B.7h", "tell_him"): {
        "flag": "a4d_told_home",
        "followup": "The page keeps his father safe, and the boy keeps the father he remembers.",
    },
    ("A4B.7h", "say_nothing"): {
        "flag": "a4d_silent_home",
        "followup": "The boy keeps waiting at the door.",
    },
    # Trials / anchors deepening 5 (Nov 22): 18 new choice effects.
    ("T2B.12i", "tell_her"): {
        "flag": "t2e_told_granddaughter",
        "followup": "The granddaughter says she will tell her children, and the block keeps the name.",
    },
    ("T2B.12i", "let_family"): {
        "flag": "t2e_let_family",
        "followup": "The family tells it their way, and the block keeps the name anyway.",
    },
    ("T3B.12i", "keep_name"): {
        "flag": "t3e_kept_name",
        "followup": "The name stays on the plaque, and the son tells the city what the plaza cost.",
    },
    ("T3B.12i", "rename"): {
        "flag": "t3e_renamed",
        "followup": "The city renames the plaza, and the plaque keeps the receipt.",
    },
    ("T4B.7h", "tell_her"): {
        "flag": "t4e_told_daughter",
        "followup": "The line is gone for good, and the girl walks to the yard with her father.",
    },
    ("T4B.7h", "say_nothing"): {
        "flag": "t4e_silent_daughter",
        "followup": "The yard stays quiet, and the girl keeps watching the gate.",
    },
    ("T5B.7h", "tell_her"): {
        "flag": "t5e_told_marcher",
        "followup": "The permit is on the docket, and the marcher knows the march worked.",
    },
    ("T5B.7h", "lie_to_her"): {
        "flag": "t5e_lied_marcher",
        "followup": "She nods like she already knows the decree never lifted.",
    },
    ("T6B.7h", "tell_her"): {
        "flag": "t6e_told_daughter",
        "followup": "The house remembers the people who lived there, and the girl asks if it remembers her.",
    },
    ("T6B.7h", "say_nothing"): {
        "flag": "t6e_silent_daughter",
        "followup": "The girl keeps asking the walls.",
    },
    ("T7B.7h", "tell_her"): {
        "flag": "t7e_told_aide",
        "followup": "The deal was never signed, and the aide knows she carried papers for nothing.",
    },
    ("T7B.7h", "lie_to_her"): {
        "flag": "t7e_lied_aide",
        "followup": "She smiles like she has heard the lie before.",
    },
    ("A2B.7j", "tell_him"): {
        "flag": "a2e_told_loaf",
        "followup": "The bread is the last loaf, and the regular remembers it.",
    },
    ("A2B.7j", "lie_to_him"): {
        "flag": "a2e_lied_loaf",
        "followup": "The bread has smelled warm since the morning it happened.",
    },
    ("A3B.6j", "warn_her"): {
        "flag": "a3e_warned_fourth",
        "followup": "She thanks you, and the night does not change. The warning never sticks.",
    },
    ("A3B.6j", "stay_silent"): {
        "flag": "a3e_silent_fourth",
        "followup": "The porch light stays on.",
    },
    ("A4B.7j", "tell_him"): {
        "flag": "a4e_told_page",
        "followup": "The page will bring his father home, and the boy keeps the father he remembers.",
    },
    ("A4B.7j", "say_nothing"): {
        "flag": "a4e_silent_page",
        "followup": "The boy keeps waiting at the door.",
    },
    # Trials / anchors deepening 6 (Nov 22): 6 new anchor choice effects.
    ("A2B.7l", "tell_him"): {
        "flag": "a2f_told_boy",
        "followup": "The boy believes the shop will still be here tomorrow, and the counter keeps the question.",
    },
    ("A2B.7l", "say_nothing"): {
        "flag": "a2f_silent_boy",
        "followup": "The question stays on the counter, and the boy goes back to stacking shelves.",
    },
    ("A3B.6l", "warn_her"): {
        "flag": "a3f_warned_fifth",
        "followup": "She locks the door a fifth time, and the warning does not stick, and the night does not change.",
    },
    ("A3B.6l", "stay_silent"): {
        "flag": "a3f_silent_fifth",
        "followup": "The porch light stays on, and the night does not change.",
    },
    ("A4B.7l", "tell_her"): {
        "flag": "a4f_told_safe",
        "followup": "The name keeps him safe, and the landlady keeps sweeping.",
    },
    ("A4B.7l", "say_nothing"): {
        "flag": "a4f_silent_safe",
        "followup": "The question stays in the hallway, and the page stays in your bag.",
    },
    # Anchors: A2B.5 warns the shopkeeper (the warned_shopkeeper
    # micro-ripple, time_travel.MICRO_RIPPLES); staying silent is a
    # tone-only pick, recorded but with no flag. A3B.4 / A4B.6 are
    # tone-only too — their outcome is recorded, not decided here.
    ("A2B.5", "warn"): {
        "flag": "warned_shopkeeper",
        "followup": "In the present, the shopkeeper's store is open. Something stuck.",
    },
    ("A2B.5", "stay_silent"): {
        "followup": "Some things you only get to watch.",
    },
    # Historic quests: the save choice is HOW, not whether — both tags
    # save the figure (the micro-ripple is applied by the final beat).
    # intervene: the Squad sees your face (flag squad_knows_josh).
    # distract: the Squad never sees you (flag squad_blind).
    ("H1B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "The Squad's man sees your face. The Squad will remember it.",
    },
    ("H1B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Ink everywhere. The Squad's man never sees you.",
    },
    ("H2B.4", "warn_lorenzo"): {
        "flag": "warned_lorenzo",
        "followup": "Lorenzo listens — and he lives. That was the job.",
    },
    ("H2B.4", "warn_giuliano"): {
        "followup": "Giuliano dies anyway — history, not the Squad, takes him.",
    },
    ("H2B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "A dagger grazes you — and the assassins see your face.",
    },
    ("H2B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "The bell rings. The assassins never see you.",
    },
    ("H3B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "You block the stairs. They see your face — and they will remember it.",
    },
    ("H3B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Smoke fills the inn. The assassins never see you.",
    },
    ("H4B.4", "speak_imhotep"): {
        "flag": "met_imhotep",
        "followup": "'Then the plan must outlive me,' he says. It will.",
    },
    ("H4B.4", "warn_overseer"): {
        "followup": "The overseer doubles the guard. Imhotep does not look up.",
    },
    ("H4B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H4B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Stone crashes. Dust fills the site. The Squad's man never sees you.",
    },
    ("H5B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "The soldier sees your face — and he hesitates.",
    },
    ("H5B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "The sun flashes off the bronze. The soldier never sees you.",
    },
    # H5B.4 has NO entry on purpose: talk to Archimedes or leave him
    # is a tone-only pick, recorded but with no flag — like J19.2.
    # Historic quests H6-H15: the same save choice — intervene (the Squad
    # sees your face) or distract (the Squad never sees you). Both save
    # the figure; the micro-ripple is applied by the final beat.
    ("H6B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "The mob sees your face — and the Squad's man sees it too.",
    },
    ("H6B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Scrolls everywhere. The Squad's man never sees you.",
    },
    ("H7B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H7B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Paint everywhere. The patron's man never sees you.",
    },
    ("H8B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "The agent sees your face — and he will remember it.",
    },
    ("H8B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Ink everywhere. The agent never sees you.",
    },
    ("H9B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H9B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Steam everywhere. The agent never sees you.",
    },
    ("H10B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H10B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Papers everywhere. The agent never sees you.",
    },
    ("H11B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H11B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Ink everywhere. The agent never sees you.",
    },
    ("H12B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H12B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Darkness everywhere. The agent never sees you.",
    },
    ("H13B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H13B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Water everywhere. The agent never sees you.",
    },
    ("H14B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H14B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Groceries everywhere. The agent never sees you.",
    },
    ("H15B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H15B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Numbers everywhere. The agent never sees you.",
    },
    # Historic quests H16-H20: the same save choice — intervene (the Squad
    # sees your face) or distract (the Squad never sees you). Both save
    # the figure; the micro-ripple is applied by the final beat.
    ("H16B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H16B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Ink everywhere. The agent never sees you.",
    },
    ("H17B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H17B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Sand everywhere. The agent never sees you.",
    },
    ("H18B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H18B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Wings everywhere. The agent never sees you.",
    },
    ("H19B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H19B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Darkness everywhere. The agent never sees you.",
    },
    ("H20B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H20B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Water everywhere. The agent never sees you.",
    },
    ("H21B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H21B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Charts everywhere. The agent never sees you.",
    },
    ("H22B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H22B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Mud everywhere. The agent never sees you.",
    },
    ("H23B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H23B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Glass everywhere. The agent never sees you.",
    },
    ("H24B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H24B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Paper everywhere. The agent never sees you.",
    },
    ("H25B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H25B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Paper everywhere. The agent never sees you.",
    },
    ("H26B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H26B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Scrolls everywhere. The agent never sees you.",
    },
    ("H27B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H27B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Sand everywhere. The agent never sees you.",
    },
    ("H28B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H28B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Glass everywhere. The agent never sees you.",
    },
    ("H29B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H29B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Paper everywhere. The agent never sees you.",
    },
    ("H30B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H30B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Chemicals everywhere. The agent never sees you.",
    },
    ("H31B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H31B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Acid and glass everywhere. The agent never sees you.",
    },
    ("H32B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H32B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Glass everywhere. The agent never sees you.",
    },
    ("H33B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H33B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Sand everywhere. The agent never sees you.",
    },
    ("H34B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H34B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Tools everywhere. The agent never sees you.",
    },
    ("H35B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H36B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H36B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Copper wire everywhere. The agent never sees you.",
    },
    ("H37B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H37B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Cards everywhere. The agent never sees you.",
    },
    ("H38B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H38B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Tape everywhere. The agent never sees you.",
    },
    ("H39B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H39B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Paper everywhere. The agent never sees you.",
    },
    ("H40B.5", "intervene"): {
        "flag": "squad_knows_josh",
        "followup": "He sees your face — and he will remember it.",
    },
    ("H40B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Cable everywhere. The agent never sees you.",
    },
    ("H35B.5", "distract"): {
        "flag": "squad_blind",
        "followup": "Grey dust everywhere. The agent never sees you.",
    },
    # Rivers interludes (rivers_beats.py): the five real choices, each
    # setting the flag the later interlude (or the epilogue) reads.
    # RV1B.3 gives the order that founds the Death Squad; RV2B.2
    # reads rivers_order_given on its beat and signs (or refuses)
    # the ruling that makes the wall law.
    ("RV1B.3", "give_order"): {
        "flag": "rivers_order_given",
        "followup": "The Squad is founded. In chapter 12, you will sign what it becomes.",
    },
    ("RV1B.3", "hold_order"): {
        "flag": "rivers_order_held",
        "followup": "The order stays unsaid — for tonight. The Squad is not founded yet.",
    },
    ("RV2B.2", "sign"): {
        "flag": "rivers_signed_ruling",
        "followup": "The wall is law now. You tell yourself it is protection.",
    },
    ("RV2B.2", "refuse"): {
        "flag": "rivers_refused_ruling",
        "followup": "The ruling waits, unsigned. The wall stands anyway.",
    },
    ("RV3B.4", "wait"): {
        "flag": "rivers_waited",
        "followup": "You wait in the garden. The ambush happens as planned.",
    },
    ("RV3B.4", "go_in"): {
        "flag": "rivers_went_in",
        "followup": "You are in the house when it happens. The door is about to open.",
    },
    ("RV4B.3", "record"): {
        "flag": "rivers_recorded_message",
        "followup": "Your voice, calm. Whoever finds this will know what you were trying to do.",
    },
    ("RV4B.3", "burn"): {
        "flag": "rivers_burned_letter",
        "followup": "The paper curls, and the words are gone. Some things are only for her.",
    },
    ("RV5B.3", "sign_crackdown"): {
        "flag": "rivers_signed_crackdown",
        "followup": "The crackdown is signed. In the epilogue, the city will remember who signed it.",
    },
    ("RV5B.3", "delay_crackdown"): {
        "flag": "rivers_delayed_crackdown",
        "followup": "The crackdown waits one more night. The orders stay on the desk, unsigned.",
    },
    ("RV6B.3", "disband"): {
        "flag": "rivers_disbanded_squad",
        "followup": "The Squad stops being a squad, and starts being people again.",
    },
    ("RV6B.3", "keep_squad"): {
        "flag": "rivers_kept_squad",
        "followup": "The streets stay quiet, because the Squad is on them.",
    },
    ("RV6B.5", "tell_truth"): {
        "flag": "rivers_told_truth",
        "followup": "The broadcast is honest, for once, and the city hears it.",
    },
    ("RV6B.5", "keep_lie"): {
        "flag": "rivers_kept_lie",
        "followup": "The broadcast says what it always says, and the city believes what it always believed.",
    },
    ("RV7B.3", "burn_files"): {
        "flag": "rivers_burned_files",
        "followup": "The files are ash. The names are gone, and so is the paper that held them.",
    },
    ("RV7B.3", "keep_ledger"): {
        "flag": "rivers_kept_ledger",
        "followup": "The ledger stays on the desk. The names stay on paper, where you can find them.",
    },
    # Lab / FAR deepening 2 (sprint 2 of the second 10): one real choice
    # per new dialogue beat — the flag is what the present remembers,
    # not a branch. Each beat still ends the same way. The RECRUIT and
    # RESCUE second options are trust-gated (TRUST_GATED_CHOICES below):
    # the gated option is hidden until the player's FAR trust reaches
    # the threshold, so the effect can only ever fire when earned.
    ("Q_HUB_RECRUIT.B5", "carry"): {
        "flag": "recruit_carried_banner",
        "followup": "The banner is yours. The march follows it.",
    },
    ("Q_HUB_RECRUIT.B5", "speak"): {
        "flag": "recruit_spoke_for_march",
        "followup": "The megaphone is yours. The march has a voice now.",
    },
    ("Q_HUB_RESCUE.B5", "stay"): {
        "flag": "rescue_stayed_with_medic",
        "followup": "You carry together. That is the whole job.",
    },
    ("Q_HUB_RESCUE.B5", "lead"): {
        "flag": "rescue_led_the_line",
        "followup": "You lead the line. The Squad sees you — and the line holds anyway.",
    },
    ("Q_S3_CARAVAN.B5", "second_run"): {
        "flag": "caravan_second_run",
        "followup": "The second run is ours. The caravan will be missed twice.",
    },
    ("Q_S3_CARAVAN.B5", "report_route"): {
        "flag": "caravan_route_reported",
        "followup": "The route is written down. The road is worth more than the run.",
    },
    ("Q_S3_CHECKPOINT.B5", "bribe"): {
        "flag": "checkpoint_bribed",
        "followup": "He takes it, and looks away. The checkpoint is open, for tonight.",
    },
    ("Q_S3_CHECKPOINT.B5", "talk"): {
        "flag": "checkpoint_talked_through",
        "followup": "He talks, and waves you through like an old friend.",
    },
    ("Q_LAB_SEWER.B3", "ask"): {
        "flag": "sewer_chemist_told",
        "followup": "He tells you what the lab makes. It is worse than the smell.",
    },
    ("Q_LAB_SEWER.B3", "warn"): {
        "flag": "sewer_chemist_warned",
        "followup": "He nods. He will not be here — and neither will the sample.",
    },
    # Hub deepening 3 (Nov 21, sprint 8 of the second 10): every new
    # B5 dialogue has 2 real options, each setting a flag the present
    # remembers. The WIRE B3 on_done already claims FAR trust +1,
    # so the B5 effects here are story flags only (no double trust).
    ("Q_S0_BANNERS.B5", "ask_colour"): {
        "flag": "banners_asked_colour",
        "followup": "He tells you why the banners are gold: a city that believes.",
    },
    ("Q_S0_BANNERS.B5", "thank"): {
        "flag": "banners_thanked_painter",
        "followup": "He nods. Nobody thanks the man who paints the banners.",
    },
    ("Q_S1_MARKET.B5", "haggle"): {
        "flag": "market_haggled",
        "followup": "She laughs. Yesterday's bread, today's price — that is the haggle.",
    },
    ("Q_S1_MARKET.B5", "pay_full"): {
        "flag": "market_paid_full",
        "followup": "She nods. Then the market stays open — that is the whole deal.",
    },
    ("Q_S2_BRIDGE.B5", "ask_lamp"): {
        "flag": "bridge_asked_lamp",
        "followup": "He tells you who the lamp is for: the river, and anyone crossing it after dark.",
    },
    ("Q_S2_BRIDGE.B5", "help"): {
        "flag": "bridge_carried_oil",
        "followup": "He hands you the can. Careful — the steps are older than both of us.",
    },
    ("Q_S3_WIRE.B5", "run_it"): {
        "flag": "wire_ran_it",
        "followup": "She hands you the wire. Quiet feet — the sweep hears everything.",
    },
    ("Q_S3_WIRE.B5", "watch"): {
        "flag": "wire_watched_street",
        "followup": "She nods. A wire is only as safe as its watcher.",
    },
    ("Q_S4_SHOP.B5", "buy"): {
        "flag": "shop_bought_candles",
        "followup": "She rings it up. Then the shop stays open one more night.",
    },
    ("Q_S4_SHOP.B5", "promise"): {
        "flag": "shop_promised_return",
        "followup": "She holds you to it: come back whole, and she will still be here.",
    },
    ("Q_S5_ARCHIVE.B5", "ask_ledger"): {
        "flag": "archive_asked_ledger",
        "followup": "He tells you the ledger remembers the city before the wall.",
    },
    ("Q_S5_ARCHIVE.B5", "ask_file"): {
        "flag": "archive_asked_file",
        "followup": "He tells you the file remembers a fire, and a boy saved from it.",
    },

    ("Q_S0_FLOWERS.B5", "ask_lilies"): {
        "flag": "flowers_asked_lilies",
        "followup": "She tells you the lilies were Isabella's, and she kept growing them after she was gone.",
    },
    ("Q_S0_FLOWERS.B5", "ask_roses"): {
        "flag": "flowers_asked_roses",
        "followup": "She tells you the roses are for the hall — a gala needs roses, even one that ends the way this one does.",
    },
    ("Q_S1_PHOTOS.B5", "ask_gala"): {
        "flag": "photos_asked_gala",
        "followup": "He tells you the gala photo is the last picture of the city before the wall.",
    },
    ("Q_S1_PHOTOS.B5", "ask_march"): {
        "flag": "photos_asked_march",
        "followup": "He tells you the march negative stays in the drawer until the city is ready for it.",
    },
    ("Q_S2_DOCTOR.B5", "ask_stay"): {
        "flag": "doctor_asked_stay",
        "followup": "She tells you she stays because nobody else will.",
    },
    ("Q_S2_DOCTOR.B5", "ask_supplies"): {
        "flag": "doctor_asked_supplies",
        "followup": "She tells you the supplies come from people who give a little and pretend it is nothing.",
    },
    ("Q_S3_BAKER.B5", "ask_bread"): {
        "flag": "baker_asked_bread",
        "followup": "He tells you the bread is for the people hiding upstairs.",
    },
    ("Q_S3_BAKER.B5", "ask_oven"): {
        "flag": "baker_asked_oven",
        "followup": "He tells you the oven has been lit since before the wall, and he keeps it lit because a dark bakery has given up.",
    },
    ("Q_S4_GARDENER.B5", "ask_plant"): {
        "flag": "gardener_asked_plant",
        "followup": "He tells you he plants because the city will need a garden when it comes back.",
    },
    ("Q_S4_GARDENER.B5", "ask_boy"): {
        "flag": "gardener_asked_boy",
        "followup": "He tells you the boy was his son, and he plants the rows still because they remember him.",
    },
    ("Q_S5_CLOCK.B5", "ask_clock"): {
        "flag": "clock_asked_clock",
        "followup": "He tells you the clock is the city's memory — it stopped the night the wall went up, and it starts again today.",
    },
    ("Q_S5_CLOCK.B5", "ask_hands"): {
        "flag": "clock_asked_hands",
        "followup": "He tells you he straightened the hands himself, and they point to the hour now.",
    },

    # Hub deepening 5 (Nov 22, sprint 3 of the fifth 10): twelve
    # effects, one per option of the six new hub B5 dialogues. Every
    # flag is a memory the present carries — none changes a trial
    # outcome, a ripple, or a fixed point.
    ("Q_S0_POSTMAN.B5", "ask_letters"): {
        "flag": "postman_asked_letters",
        "followup": "He tells you the letters go to every door in Downtown, and he has walked the round for twenty years.",
    },
    ("Q_S0_POSTMAN.B5", "ask_route"): {
        "flag": "postman_asked_route",
        "followup": "He tells you the route is the same route — north street, the square, the post office steps.",
    },
    ("Q_S1_SEAMSTRESS.B5", "ask_dress"): {
        "flag": "seamstress_asked_dress",
        "followup": "She tells you the dress was for a wedding that never happened, and she keeps it ready anyway.",
    },
    ("Q_S1_SEAMSTRESS.B5", "ask_thread"): {
        "flag": "seamstress_asked_thread",
        "followup": "She tells you thread is thread — you pull it through, and the cloth holds.",
    },
    ("Q_S2_LIGHTHOUSE.B5", "ask_lamp"): {
        "flag": "lighthouse_asked_lamp",
        "followup": "He tells you the lamp burns because somebody has to keep it burning.",
    },
    ("Q_S2_LIGHTHOUSE.B5", "ask_sea"): {
        "flag": "lighthouse_asked_sea",
        "followup": "He tells you the sea is the same sea, and the light is the only promise the harbour ever kept.",
    },
    ("Q_S3_RUNNER.B5", "ask_route"): {
        "flag": "runner_asked_route",
        "followup": "He tells you the route is the wall, the alley, the safe house door — twice a day.",
    },
    ("Q_S3_RUNNER.B5", "ask_codes"): {
        "flag": "runner_asked_codes",
        "followup": "He tells you the codes are in his head, because paper burns.",
    },
    ("Q_S4_BOOKSELLER.B5", "ask_books"): {
        "flag": "bookseller_asked_books",
        "followup": "He tells you the books are still here — the Squad never found the shelf behind the shelf.",
    },
    ("Q_S4_BOOKSELLER.B5", "ask_burned"): {
        "flag": "bookseller_asked_burned",
        "followup": "He tells you they burned the poetry first, and that is how you know what they are afraid of.",
    },
    ("Q_S5_BEEKEEPER.B5", "ask_bees"): {
        "flag": "beekeeper_asked_bees",
        "followup": "She tells you the bees came back before the people did.",
    },
    # Hub deepening 6 (Nov 22, sprint 3 of the sixth 10): twelve
    # effects, one per option of the six new hub B5 dialogues. Every
    # flag is a memory the present carries — none changes a trial
    # outcome, a ripple, or a fixed point.
    ("Q_S0_UNDERTAKER.B5", "ask_dead"): {
        "flag": "undertaker_asked_dead",
        "followup": "He tells you the dead are still the dead, and the ground they are buried in cannot be burned.",
    },
    ("Q_S0_UNDERTAKER.B5", "ask_ledger"): {
        "flag": "undertaker_asked_ledger",
        "followup": "He tells you the ledger is the names, and while it is written the dead are still counted.",
    },
    ("Q_S1A_CLOCKMAKER.B5", "ask_clock"): {
        "flag": "clockmaker_asked_clock",
        "followup": "He tells you the clock stopped the night they took the river, and a ferry with no clock is no ferry at all.",
    },
    ("Q_S1A_CLOCKMAKER.B5", "ask_ferry"): {
        "flag": "clockmaker_asked_ferry",
        "followup": "He tells you the ferry leaves on the clock, and when the clock ticks the people know when to come.",
    },
    ("Q_S2_CAPTAIN.B5", "ask_river"): {
        "flag": "captain_asked_river",
        "followup": "He tells you the river is the same river, and it asks only whether you can row.",
    },
    ("Q_S2_CAPTAIN.B5", "ask_curfew"): {
        "flag": "captain_asked_curfew",
        "followup": "He tells you the curfew is a line on a map, and the river is not on their map.",
    },
    ("Q_S3_APPRENTICE.B5", "ask_type"): {
        "flag": "apprentice_asked_type",
        "followup": "He tells you the type is the letters, and hidden letters can still say anything.",
    },
    ("Q_S3_APPRENTICE.B5", "ask_paper"): {
        "flag": "apprentice_asked_paper",
        "followup": "He tells you the paper goes out after dark, and by morning it is on every door in Downtown.",
    },
    ("Q_S4_ICEHOUSE.B5", "ask_ice"): {
        "flag": "icehouse_asked_ice",
        "followup": "He tells you ice is time, and the clinic's medicine rides on it.",
    },
    ("Q_S4_ICEHOUSE.B5", "ask_cold"): {
        "flag": "icehouse_asked_cold",
        "followup": "He tells you the cold is the only thing they cannot tax.",
    },
    ("Q_S5_DAUGHTER.B5", "ask_lamp"): {
        "flag": "daughter_asked_lamp",
        "followup": "She tells you the lamp is her father's promise, and she keeps the log beside it.",
    },
    ("Q_S5_DAUGHTER.B5", "ask_father"): {
        "flag": "daughter_asked_father",
        "followup": "She tells you her father kept the oil ready, and she keeps the log ready.",
    },
    ("Q_S5_BEEKEEPER.B5", "ask_honey"): {
        "flag": "beekeeper_asked_honey",
        "followup": "She tells you honey is the city, kept in a jar.",
    },

    # Sprint 5 of the third 10 (Josh deepening 4): twenty effects, one
    # per option of the ten new Josh dialogue beats. Every flag is a
    # memory the present carries — none changes a trial outcome, a
    # ripple, or a fixed point. The three lens flags sit on the second
    # option of their beats (deepening-3 safeguard, kept).
    ("J07.4a", "tell_truth"): {
        "flag": "told_survivor_truth",
        "followup": "The man stays in the doorway. He believes you, because you did not lie to him.",
    },
    ("J07.4a", "lie"): {
        "flag": "lied_survivor",
        "followup": "The man steps out into the street. You hope the lie holds.",
    },
    ("J09.4a", "tell_history"): {
        "flag": "told_ava_old_history",
        "followup": "Ava stares at the page. The book is wrong, or the world is.",
    },
    ("J09.4a", "keep_it"): {
        "flag": "kept_old_history",
        "followup": "Ava closes the book, unconvinced. She will ask again.",
    },
    ("J9B.3a", "take_letter"): {
        "flag": "took_survivor_letter",
        "followup": "The letter is in your pocket. Across the district, someone is waiting for it.",
    },
    ("J9B.3a", "leave_letter"): {
        "flag": "left_survivor_letter",
        "followup": "The letter stays with its writer. Some letters are better lost.",
    },
    ("J10.8a", "help_medic"): {
        "flag": "helped_medic_driver",
        "followup": "Your hands are where the medic put them. The driver is still breathing.",
    },
    ("J10.8a", "stay_rivers"): {
        "flag": "stayed_with_rivers",
        "followup": "Rivers first. The driver is strong, and the medic knows it.",
    },
    ("J12.3b", "swear_plan"): {
        "flag": "swore_on_plan",
        "followup": "The plan is all we have. The leader lets it stand.",
    },
    ("J12.3b", "swear_ava"): {
        "flag": "swore_on_ava",
        "followup": "You swore on a person, not a plan. That counts for more.",
    },
    ("J13B.2a", "dont_wait"): {
        "flag": "said_dont_wait",
        "followup": "Do not wait up. The rig hums, and the past waits.",
    },
    ("J13B.2a", "promise_return"): {
        "flag": "promised_to_return",
        "followup": "You promised. Ava holds you to it.",
    },
    ("J14.4a", "go_now"): {
        "flag": "went_now",
        "followup": "A minute is all you need, if you move like you mean it.",
    },
    ("J14.4a", "wait_patrol"): {
        "flag": "waited_patrol",
        "followup": "The patrol passes. Then you walk in like you belong.",
    },
    ("J18.3b", "keep_cash"): {
        "flag": "kept_tip_cash",
        "followup": "The jar was empty when she looked. That is all she knows.",
    },
    ("J18.3b", "return_cash"): {
        "flag": "returned_tip_cash",
        "followup": "You put it back. Maybe you three are not the trouble she thought.",
    },
    ("J19.1a", "ask_lockers"): {
        "flag": "asked_locker_kid",
        "followup": "The kid by the lockers knows everybody. Start there.",
    },
    ("J19.1a", "ask_teacher"): {
        "flag": "asked_teacher",
        "followup": "The teacher has taught Rivers since he was eleven. She will know.",
    },
    ("JE.1b", "tell_truth"): {
        "flag": "told_mom_truth",
        "followup": "Mom holds your face. She can take it. She has taken worse.",
    },
    ("JE.1b", "say_school"): {
        "flag": "told_mom_school",
        "followup": "School. That is what you always say, and it is what she believes.",
    },
    # Sprint 5 of the fourth 10 (Josh deepening 5): twenty effects,
    # one per option of the ten new Josh dialogue beats. Every flag is
    # a memory the present carries — none changes a trial outcome, a
    # ripple, or a fixed point. The three lens flags sit on the second
    # option of their beats (deepening-3 safeguard, kept).
    ("J07.5a", "knock"): {
        "flag": "knocked_neighbour_door",
        "followup": "The neighbour presses her hand to the door. She believes you, because you answered.",
    },
    ("J07.5a", "pass_by"): {
        "flag": "passed_neighbour_door",
        "followup": "The knock fades down the street. She keeps looking alone.",
    },
    ("J08.6a", "ask_hands"): {
        "flag": "asked_rivers_hands",
        "followup": "The leader does not look at you. What hands do. What they have always done.",
    },
    ("J08.6a", "stay_silent"): {
        "flag": "stayed_silent_rivers",
        "followup": "The leader nods, once. Silence is an answer too, in this unit.",
    },
    ("J09.4b", "tell_radio"): {
        "flag": "told_radio_broadcast",
        "followup": "Charlie stares at the radio. The radio is wrong, or the world is.",
    },
    ("J09.4b", "keep_radio"): {
        "flag": "kept_radio_quiet",
        "followup": "Charlie watches you turn the dial. You heard something, and he saw your face.",
    },
    ("J9B.3b", "carry_list"): {
        "flag": "carried_shelter_list",
        "followup": "The survivor presses the list into your hand. They will know the handwriting.",
    },
    ("J9B.3b", "leave_list"): {
        "flag": "left_shelter_list",
        "followup": "The survivor folds the list away again. Some lists are better carried by the people who wrote them.",
    },
    ("J10.8b", "ask_name"): {
        "flag": "asked_driver_name",
        "followup": "The medic does not look up. Vic. His name is Vic. Remember it.",
    },
    ("J10.8b", "let_stranger"): {
        "flag": "let_driver_stranger",
        "followup": "The medic nods. Then he is just the driver. That is easier, and it is not.",
    },
    ("J11.2c", "name_spot"): {
        "flag": "named_weak_spot",
        "followup": "Ava nods. A named weak spot is a strong spot.",
    },
    ("J11.2c", "trust_plan"): {
        "flag": "trusted_plan_blind",
        "followup": "Ava folds the map. She trusts you more than the map.",
    },
    ("J12.3c", "leave_light"): {
        "flag": "left_warehouse_light",
        "followup": "The leader smiles, tired. Then we are a lighthouse. Let them come.",
    },
    ("J12.3c", "kill_light"): {
        "flag": "killed_warehouse_light",
        "followup": "The leader pulls the chain. Dark it is. The snow will hide the rest.",
    },
    ("J13.3c", "share_coffee"): {
        "flag": "shared_guard_coffee",
        "followup": "Charlie pours, careful. To the wall, then. And to not freezing.",
    },
    ("J13.3c", "keep_watch"): {
        "flag": "kept_watch_coffee",
        "followup": "Charlie nods, and drinks alone. Then I owe you a warm night, Josh.",
    },
    ("J14.4b", "go_first"): {
        "flag": "went_first_manhole",
        "followup": "Dylan grips your shoulder. Then go. We are right behind you.",
    },
    ("J14.4b", "send_charlie"): {
        "flag": "sent_charlie_first",
        "followup": "Charlie grins, and drops in. Quieter. Remember you said that.",
    },
    ("J17.2b", "tell_date"): {
        "flag": "told_dylan_date_wrong",
        "followup": "Dylan stares at the dial. Then we jump into the wrong year together.",
    },
    ("J17.2b", "keep_date"): {
        "flag": "kept_date_quiet",
        "followup": "Dylan watches you, and says nothing back. The portal hums, and waits.",
    },
    ("J09.4c", "trust_river"): {
        "flag": "trusted_river",
        "followup": "Charlie nods at the water. The river is ours now.",
    },
    ("J09.4c", "fear_river"): {
        "flag": "feared_river_trap",
        "followup": "Charlie watches the river, and does not trust it.",
    },
    ("J12.3d", "wind_clock"): {
        "flag": "wound_clock_forward",
        "followup": "The ferry leaves on time. The people know when to come.",
    },
    ("J12.3d", "let_stop"): {
        "flag": "let_clock_stop",
        "followup": "The ferry leaves when it leaves. No one will know.",
    },
    ("J13B.2b", "for_her"): {
        "flag": "saved_bell_for_her",
        "followup": "Ava holds the wire a moment longer. It was worth it.",
    },
    ("J13B.2b", "for_war"): {
        "flag": "saved_bell_for_war",
        "followup": "Ava nods, slowly. A weapon, not a voice.",
    },
    ("J13B.2c", "light_point"): {
        "flag": "told_dylan_light",
        "followup": "Dylan smiles at the lamp. A promise, kept lit.",
    },
    ("J13B.2c", "light_dark"): {
        "flag": "kept_light_dark",
        "followup": "Dylan looks at the dark beyond the lamp.",
    },
    ("J13B.2d", "sky_everyone"): {
        "flag": "told_charlie_sky",
        "followup": "Charlie looks up. The sky, for everyone.",
    },
    ("J13B.2d", "squad_flies"): {
        "flag": "admitted_squad_flies",
        "followup": "Charlie stops sketching. Wings, for both sides.",
    },
    ("J13B.2e", "promise_count"): {
        "flag": "promised_count_dead",
        "followup": "Charlie breathes out. The names stay counted.",
    },
    ("J13B.2e", "let_keep"): {
        "flag": "let_squad_keep_ledger",
        "followup": "Charlie looks away. The dead stay uncounted.",
    },
    ("J13C.3a", "fly_with"): {
        "flag": "would_fly_with_her",
        "followup": "Ava smiles. A crew crosses together.",
    },
    ("J13C.3a", "fly_alone"): {
        "flag": "let_her_fly_alone",
        "followup": "Ava looks at the sky. Alone, and crossed.",
    },
    ("J13C.3b", "step_point"): {
        "flag": "told_dylan_step",
        "followup": "Dylan grins. The step was everything.",
    },
    ("J13C.3b", "no_need"): {
        "flag": "told_dylan_no_need",
        "followup": "Dylan looks down. Saved nothing, only watched.",
    },
    ("J13C.3c", "take_scrip"): {
        "flag": "took_scrip",
        "followup": "The leader presses it into your hand. Spend it on staying alive.",
    },
    ("J13C.3c", "refuse_scrip"): {
        "flag": "refused_scrip",
        "followup": "The leader pockets it again. The safe house eats anyway.",
    },
    ("J13C.3d", "set_far"): {
        "flag": "set_far_type",
        "followup": "Dylan folds the proof. The town reads ours.",
    },
    ("J13C.3d", "set_squad"): {
        "flag": "set_squad_type",
        "followup": "Dylan nods, slowly. Hidden in their words.",
    },
    ("J13C.3e", "leave_ice"): {
        "flag": "left_ice_keeper",
        "followup": "Charlie nods. The keeper keeps the cold.",
    },
    ("J13C.3e", "take_ice"): {
        "flag": "took_ice_short_keeper",
        "followup": "Charlie looks at his hands. The keeper is short.",
    },
    ("J18.3c", "lamp_lit"): {
        "flag": "told_daughter_lamp_lit",
        "followup": "Charlie smiles. The lamp was lit.",
    },
    ("J18.3c", "lamp_dark"): {
        "flag": "told_daughter_lamp_dark",
        "followup": "Charlie goes quiet. The log is a lie she kept anyway.",
    },


}


# Trust-gated choices: (beat, tag) -> minimum FAR trust to be offered.
# The gated option is always the SECOND option, never the only one, so
# a low-trust player still gets a real choice. The directors offer
# available_choices(beat, raw, order, gs.far_trust) through
# open_session(..., far_trust=gs.far_trust); the offline validator
# checks both sides of the gate. The C++ side mirrors this table in
# UEchoSaveGame::GetTrustGateThreshold (see Docs/cpp-director-hooks.md).
TRUST_GATED_CHOICES = {
    ("Q_HUB_RECRUIT.B5", "speak"): 2,
    ("Q_HUB_RESCUE.B5", "lead"): 3,
}


def available_choices(beat_id, raw, order, far_trust=0):
    """normalize_choices, minus the trust-gated options the player has
    not earned yet. Never returns an empty list: the gated option is
    never the first one."""
    choices = normalize_choices(beat_id, raw, order)
    out = [c for c in choices
           if (beat_id, c["tag"]) not in TRUST_GATED_CHOICES
           or far_trust >= TRUST_GATED_CHOICES[(beat_id, c["tag"])]]
    if not out:
        raise ValueError("%s has no available choices at FAR trust %s" % (beat_id, far_trust))
    return out


def normalize_choices(beat_id, raw, order):
    """Raw DIALOGUE tuples -> list of normalised choice dicts.

    order="text_response_tag" for intro_beats.DIALOGUE,
    order="tag_text_response" for quest_beats.DIALOGUE.
    Raises ValueError on a malformed entry (the validator checks this).
    """
    if not raw:
        raise ValueError("%s has no dialogue choices" % beat_id)
    out = []
    for i, entry in enumerate(raw):
        if not isinstance(entry, (tuple, list)) or len(entry) != 3:
            raise ValueError("%s choice %d is not a 3-tuple: %r" % (beat_id, i, entry))
        if order == "text_response_tag":
            text, response, tag = entry
        elif order == "tag_text_response":
            tag, text, response = entry
        else:
            raise ValueError("unknown dialogue order %r" % order)
        if not text or not response or not tag:
            raise ValueError("%s choice %d has an empty field: %r" % (beat_id, i, entry))
        out.append({"id": str(tag), "tag": str(tag), "text": str(text),
                    "response": str(response), "index": i + 1})
    tags = [c["tag"] for c in out]
    if len(set(tags)) != len(tags):
        # Tone tags repeat (both P05 options are "tender"): fall back to
        # a per-option id so the save can tell the picks apart.
        for c in out:
            c["id"] = "%s.%d" % (beat_id, c["index"])
    return out


def effect_for(beat_id, tag):
    """Choice effect dict, or {} for a tone-only choice."""
    return dict(CHOICE_EFFECTS.get((beat_id, str(tag)), {}))


class ChoiceSession:
    """One open dialogue prompt. Pure; `now_fn` is injectable for tests."""

    def __init__(self, beat_id, choices, timed_seconds=None, default_index=0, now_fn=None):
        self.beat_id = beat_id
        self.choices = list(choices)
        self.timed_seconds = timed_seconds
        self.default_index = default_index
        self._now = now_fn or time.monotonic
        self.opened_at = self._now()
        self.picked = None
        self.timed_out = False
        self.closed = False

    @property
    def deadline(self):
        if self.timed_seconds is None:
            return None
        return self.opened_at + self.timed_seconds

    def seconds_left(self):
        if self.timed_seconds is None:
            return None
        return max(0.0, self.deadline - self._now())

    def present_lines(self):
        """On-screen / log lines, in the order the director prints them."""
        lines = ["CHOICE (%s):" % self.beat_id]
        for c in self.choices:
            lines.append("  %d. %s" % (c["index"], c["text"]))
        if self.timed_seconds is not None:
            lines.append("  Pick in %ds (D.choose(1) / D.choose(2) ...), or it defaults to 1." % int(self.timed_seconds))
        else:
            lines.append("  Pick with D.choose(1) / D.choose(2) ...")
        return lines

    def pick(self, which):
        """Pick by 1-based number, 0-based index, or tag. Returns the choice dict."""
        if self.closed:
            raise ValueError("choice session for %s is already closed" % self.beat_id)
        choice = None
        if isinstance(which, str):
            for c in self.choices:
                if which in (c["id"], c["tag"], c["text"]):
                    choice = c
                    break
            if choice is None:
                raise ValueError("no choice %r in %s (ids: %s)" % (
                    which, self.beat_id, [c["id"] for c in self.choices]))
        else:
            idx = int(which)
            if idx >= 1 and idx <= len(self.choices):
                choice = self.choices[idx - 1]
            elif 0 <= idx < len(self.choices):
                choice = self.choices[idx]
            else:
                raise ValueError("choice %r out of range for %s (1..%d)" % (
                    which, self.beat_id, len(self.choices)))
        self.picked = choice
        self.closed = True
        return choice

    def tick(self, dt=None):
        """Advance the timer. Returns the auto-picked choice on timeout, else None.

        `dt` is accepted for the directors' tick signature but the deadline
        is wall-clock (monotonic), so a paused editor does not eat the timer.
        """
        if self.closed or self.timed_seconds is None:
            return None
        if self._now() >= self.deadline:
            self.timed_out = True
            self.picked = self.choices[self.default_index]
            self.closed = True
            return self.picked
        return None


def open_session(beat_id, raw, order, far_trust=0, now_fn=None):
    """Build a ChoiceSession from a DIALOGUE entry. Timed beats get a deadline.

    The offered list is available_choices, not normalize_choices: a
    trust-gated option the player has not earned yet is hidden from
    the session entirely (it cannot be picked by index, and the
    session never shows it). Callers that know the save pass
    far_trust=gs.far_trust; the default 0 is the low-trust list,
    which always still offers a real choice (the gated option is
    never the first one)."""
    choices = available_choices(beat_id, raw, order, far_trust)
    timed = TIMED_SECONDS.get(beat_id)
    return ChoiceSession(beat_id, choices, timed_seconds=timed, now_fn=now_fn)


def record_choice(gs, beat_id, choice, timed_out=False):
    """Record a pick in the shared GameState. The save records the choice
    ID (unique per option); the effect is looked up by tag. Returns the
    effect dict."""
    gs.complete_beat(beat_id, choice["id"])
    try:
        gs.record_choice(beat_id, choice["id"], timed_out=timed_out)
    except AttributeError:
        pass  # older save objects without a dialogue log: choices dict still holds it
    effect = effect_for(beat_id, choice["tag"])
    if effect.get("flag"):
        gs.flags.add(effect["flag"])
    return effect


def validate_dialogue(intro_dialogue, quest_dialogue, josh_dialogue=None, trials_dialogue=None,
                      anchors_dialogue=None, trial1_dialogue=None, historic_dialogue=None,
                      rescue_dialogue=None, rivers_dialogue=None):
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    for bid, raw in intro_dialogue.items():
        try:
            normalize_choices(bid, raw, "text_response_tag")
        except ValueError as exc:
            errors.append(str(exc))
    for bid, raw in quest_dialogue.items():
        try:
            normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            errors.append(str(exc))
    for bid, raw in (josh_dialogue or {}).items():
        try:
            normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            errors.append(str(exc))
    for bid, raw in (trials_dialogue or {}).items():
        try:
            normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            errors.append(str(exc))
    for bid, raw in (anchors_dialogue or {}).items():
        try:
            normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            errors.append(str(exc))
    for bid, raw in (trial1_dialogue or {}).items():
        try:
            normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            errors.append(str(exc))
    for bid, raw in (historic_dialogue or {}).items():
        try:
            normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            errors.append(str(exc))
    for bid, raw in (rescue_dialogue or {}).items():
        try:
            normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            errors.append(str(exc))
    for bid, raw in (rivers_dialogue or {}).items():
        try:
            normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            errors.append(str(exc))
    for (bid, tag) in CHOICE_EFFECTS:
        raw = (quest_dialogue.get(bid) or intro_dialogue.get(bid)
               or (josh_dialogue or {}).get(bid) or (trials_dialogue or {}).get(bid)
               or (anchors_dialogue or {}).get(bid) or (trial1_dialogue or {}).get(bid)
               or (historic_dialogue or {}).get(bid) or (rescue_dialogue or {}).get(bid)
               or (rivers_dialogue or {}).get(bid))
        if raw is None:
            errors.append("CHOICE_EFFECTS names unknown beat %s" % bid)
            continue
        order = ("tag_text_response" if bid in quest_dialogue or bid in (josh_dialogue or {})
                 or bid in (trials_dialogue or {}) or bid in (anchors_dialogue or {})
                 or bid in (trial1_dialogue or {}) or bid in (historic_dialogue or {})
                 or bid in (rescue_dialogue or {}) or bid in (rivers_dialogue or {})
                 else "text_response_tag")
    # Trust-gated choices: the gated tag must be a real option on the
    # beat, never the first one (a low-trust player must still get a
    # choice), and the threshold must be a reachable FAR trust.
    for (bid, tag), need in TRUST_GATED_CHOICES.items():
        raw = (quest_dialogue.get(bid) or intro_dialogue.get(bid)
               or (josh_dialogue or {}).get(bid) or (trials_dialogue or {}).get(bid)
               or (anchors_dialogue or {}).get(bid) or (trial1_dialogue or {}).get(bid)
               or (historic_dialogue or {}).get(bid) or (rescue_dialogue or {}).get(bid)
               or (rivers_dialogue or {}).get(bid))
        if raw is None:
            errors.append("TRUST_GATED_CHOICES names unknown beat %s" % bid)
            continue
        order = ("tag_text_response" if bid in quest_dialogue or bid in (josh_dialogue or {})
                 or bid in (trials_dialogue or {}) or bid in (anchors_dialogue or {})
                 or bid in (trial1_dialogue or {}) or bid in (historic_dialogue or {})
                 or bid in (rescue_dialogue or {}) or bid in (rivers_dialogue or {})
                 else "text_response_tag")
        try:
            tags = [c["tag"] for c in normalize_choices(bid, raw, order)]
        except ValueError as exc:
            errors.append(str(exc))
            continue
        if tag not in tags:
            errors.append("TRUST_GATED_CHOICES %s/%s has no such choice" % (bid, tag))
        elif tags.index(tag) == 0:
            errors.append("TRUST_GATED_CHOICES %s/%s is the first option — a low-trust player would get no choice" % (bid, tag))
        if not isinstance(need, int) or need < 1:
            errors.append("TRUST_GATED_CHOICES %s/%s threshold %r is not a reachable trust" % (bid, tag, need))
        if (bid, tag) not in CHOICE_EFFECTS:
            errors.append("TRUST_GATED_CHOICES %s/%s has no choice effect" % (bid, tag))
    return errors
