"""Rivers interludes — RV1-RV4, played as Dr. Rivers (Nov 21, 2026).

Hunter keeps asking to go deeper on the current sections, and the one
perspective the game never plays is Rivers' own. The intro (ch. P, 1-5)
is Rivers, but it is a straight line: gala, robbery, funeral, lab,
Trial 1. These four interludes are the other side of the story — the
decisions Josh only ever sees the consequences of:

    RV1  "The Founder"   — after Josh ch. 8, S2: Rivers founds the
         Death Squad, gives the first order, briefs the first unit.
    RV2  "The City"      — after Josh ch. 12, S3: Rivers rules Rivers'
         City — the wall, the ruling, the protest outside it.
    RV3  "The Ambush"    — after Josh ch. 15, S0: the robbery night,
         from Rivers' side — staging the ambush in the garden, waiting.
    RV4  "The Letter"    — after Josh ch. 19, S5: the lab, before the
         finale — the final recording, the letter to Isabella, the
         field-rig notes Josh will later find.
    RV5  "The Crackdown" — after Josh ch. 16, S4: Rivers reviews the
         crackdown orders in the office — sign them, or hold them one
         more night. The wall, the broadcast, the fourth recording.
    RV6  "The Last Order" — after Josh ch. 17, S4: the portal jump
         happened, the lab is empty, and Rivers is left with the city
         and the Squad — disband them, or keep them on the streets;
         tell the city the truth, or keep the lie. The fifth recording.
    RV7  "The Ledger"    — after Josh ch. 18, S4: Miami is next and
         the ledger is still on the desk — burn the files, or keep
         the ledger. The roster of names is the one file that must
         not survive. The sixth recording.

What these are: memory interludes. Josh walks them from the lab
archive (the field rig, ch. 13b) once he has lived the Josh chapter
that echoes them — the unlock is the Josh chapter, not the rig alone.
They are observation of a past that already happened, not edits:
no timeline move, no micro-ripple, no fixed-point touch, no
gs.chapter set (Josh stays on the chapter that unlocked them).
The return shift hands back to that chapter, on its map.

What they are NOT:
    - They do not change the timeline (no S-ladder step, no ripple).
    - They do not decide any design-doc question (Q2 save
      Ava/Isabella branching is still Hunter's; RV4 ends before
      the suicide — the suicide is J19's cutscene, untouched here).
    - RV3 does not stage the shot. The shot is heard through the
      window and reported in the beat text, like Giuliano's death
      in H2 — never played, never a mechanic. Nothing here touches
      the isabella_death fixed point (the validator checks that).
    - The Death Squad's founding is a board-room decision, not a
      playable killing. No beat in this module has a combat trigger.

The choices are real, and they are read later:
    RV1B.3  give the order / hold it  -> rivers_order_given /
             rivers_order_held (RV2B.2 reads rivers_order_given)
    RV2B.2  sign the ruling / refuse -> rivers_signed_ruling /
             rivers_refused_ruling
    RV3B.4  wait in the garden / go in now -> rivers_waited /
             rivers_went_in
    RV4B.3  record the message / burn the letter ->
             rivers_recorded_message / rivers_burned_letter
    RV5B.3  sign the crackdown / delay it -> rivers_signed_crackdown /
             rivers_delayed_crackdown (RV5B.6 reads
             rivers_signed_ruling, the ruling RV2B.2 signed or refused)
    RV6B.3  disband the Squad / keep them -> rivers_disbanded_squad /
             rivers_kept_squad
    RV6B.5  tell the city the truth / keep the lie ->
             rivers_told_truth / rivers_kept_lie (RV6B.6 reads
             rivers_signed_crackdown, the order RV5B.3 signed or delayed)
    RV7B.3  burn the files / keep the ledger ->
             rivers_burned_files / rivers_kept_ledger
             (RV7B.6 reads rivers_disbanded_squad, the order RV6B.3
             gave or withheld)
The six recordings (RV1B.6 / RV2B.6 / RV4B.6 / RV5B.7 / RV6B.7 / RV7B.7) are collectibles
in this module (RECORDINGS), not in collectibles.py — they are
Rivers' own words, and the journal already has 8 of his pages.

Pure data, no `unreal` import, in the same shape as
anchors_beats.py so rivers_runtime.py can run them with the same
trigger kinds:
    objective / hold / checklist / dialogue / sight / collectible
    shift        return to the Josh chapter that unlocked the
                 interlude ({"return": True}).
    stealth      a Detection zone (combat.py)
    puzzle       a PuzzleSession (puzzles.py): D.link / D.place / D.pick
"""

GROUND = 120.0

MAP_OFFICE = "L_Rivers_Office"
# RV3 reuses the robbery-night map (Rivers' house); RV4 reuses the lab.
MAP_RV3 = "L_Anchor_RobberyNight"
MAP_RV4 = "L_Intro_Lab"

MAP_BOUNDS = {
    MAP_OFFICE: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_RV3: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_RV4: (-200.0, 2600.0, -1200.0, 1200.0, 0.0, 900.0),
}

# chapter -> (map, timeline state on entry, play as)
CHAPTERS = {
    "RV1": (MAP_OFFICE, "S2", "Rivers"),
    "RV2": (MAP_OFFICE, "S3", "Rivers"),
    "RV3": (MAP_RV3, "S0", "Rivers"),
    "RV4": (MAP_RV4, "S5", "Rivers"),
    "RV5": (MAP_OFFICE, "S4", "Rivers"),
    "RV6": (MAP_OFFICE, "S4", "Rivers"),
    "RV7": (MAP_OFFICE, "S4", "Rivers"),
}

# chapter -> Josh chapter that unlocks it (and that it returns to).
UNLOCKS = {"RV1": "8", "RV2": "12", "RV3": "15", "RV4": "19", "RV5": "16", "RV6": "17", "RV7": "18"}
RETURN_TO = dict(UNLOCKS)

# chapter -> map the return shift teleports to (the unlock chapter's map).
RETURN_MAP = {"RV1": "L_Josh_Riverside", "RV2": "L_Josh_FAR",
              "RV3": "L_Josh_Campus", "RV4": "L_Miami1989",
              "RV5": "L_Josh_Campus", "RV6": "L_Josh_Campus", "RV7": "L_Miami1989"}

MARKS = {
    MAP_OFFICE: {
        "PlayerStart": (-1800, 0, GROUND, 0),
        "Desk": (800, 0, GROUND, 0),
        "WallMap": (1200, 400, GROUND, 0),
        "Window": (-1000, 600, GROUND, 0),
        "Boardroom": (-1700, 0, GROUND, 0),
        "Terrace": (1700, 0, GROUND, 0),
        "Hallway": (0, 1000, GROUND, 0),
    },
    MAP_RV3: {
        "PlayerStart": (-1800, 600, GROUND, 0),
        "Street": (-1200, 0, GROUND, 0),
        "House": (800, 0, GROUND, 0),
        "Door": (500, 0, GROUND, 0),
        "Window": (800, 400, GROUND, 0),
        "Squad": (-600, -400, GROUND, 0),
        "Garden": (-1500, -600, GROUND, 0),
    },
    MAP_RV4: {
        "PlayerStart": (0, 0, GROUND, 0),
        "Portal": (1200, 0, GROUND, 0),
        "ControlDesk": (500, 900, GROUND, 0),
        "GlassCage": (1900, 900, GROUND, 0),
        "ServerRacks": (0, -900, GROUND, 0),
    },
}


def _b(bid, chapter, name, objective, trigger, mechanic, on_start, on_done, checkpoint,
       reads_flags=None):
    d = {"id": bid, "chapter": chapter, "map": CHAPTERS[chapter][0],
         "name": name, "objective": objective, "trigger": trigger,
         "mechanic": mechanic, "on_start": on_start, "on_done": on_done,
         "checkpoint": checkpoint}
    if reads_flags:
        d["reads_flags"] = list(reads_flags)
    return d


BEATS = [
    # ------------------------------------------------ RV1: The Founder (S2, office)
    _b("RV1B.1", "RV1", "The Office, After",
       "The office, after Trial 1. Walk to the desk.",
       "TRG_RV1_Arrival", "objective",
       "S2. The city outside is already not the city you left.",
       "The desk. The wall map. The first order, waiting to be given.",
       (-1800, 0, GROUND, 0)),
    _b("RV1B.2", "RV1", "The Wall Map",
       "Timeline Sight: the wall map of Lakemont, marked up.",
       "TRG_RV1_Wall", "sight",
       "Timeline Sight. Lakemont, marked in red — every place the timeline tore.",
       "The map is a list of what you broke. And a list of what you still could fix.",
       (1200, 400, GROUND, 0)),
    _b("RV1B.3", "RV1", "Give the Order",
       "The first unit is waiting downstairs. Give the order — or hold it.",
       "TRG_RV1_Order", "dialogue",
       "One unit. One order. The Death Squad starts with a sentence.",
       "The order is given, or it is not. Either way, you said it out loud.",
       (800, 0, GROUND, 0)),
    _b("RV1B.4", "RV1", "Three Units",
       "Match each unit to its task. Link them.",
       "TRG_RV1_Units", "puzzle",
       "Link each unit to its task (D.link).",
       "Three units, three tasks. The Squad has a shape now.",
       (800, 0, GROUND, 0)),
    _b("RV1B.5", "RV1", "The First Briefing",
       "Hold the briefing in the boardroom. Three seconds of quiet first.",
       "TRG_RV1_Briefing", "hold",
       "The briefing. Three seconds of quiet first.",
       "They know what they are now. You do not say the word 'squad'. You don't have to.",
       (-1700, 0, GROUND, 0)),
    _b("RV1B.6", "RV1", "Recording One",
       "A recording, left on the desk. Take it.",
       "TRG_RV1_Recording", "collectible",
       "A recording, left on the desk. Your own voice, from a night you don't remember.",
       "Recording one is in your pocket. In the present, Josh will find it.",
       (1200, 400, GROUND, 0)),
    _b("RV1B.7", "RV1", "Back to Josh",
       "Return to the present — chapter 8.",
       "TRG_RV1_Return", "shift",
       "The memory ends here. Back to Josh, chapter 8.",
       "RV1 complete. Back to chapter 8 on L_Josh_Riverside.",
       (-1800, 0, GROUND, 0)),
    # ------------------------------------------------ RV2: The City (S3, office)
    _b("RV2B.1", "RV2", "The City, Ruled",
       "The office, in S3. Walk to the desk.",
       "TRG_RV2_Arrival", "objective",
       "S3. The wall is up. The city is yours — and it is not a city anymore.",
       "The desk. The ruling, waiting to be signed.",
       (-1800, 0, GROUND, 0)),
    _b("RV2B.2", "RV2", "The Ruling",
       "Sign the ruling — or refuse to sign it.",
       "TRG_RV2_Ruling", "dialogue",
       "The ruling. One signature, and the wall becomes law.",
       "Signed, or refused. The wall stands either way — but you know which one you did.",
       (800, 0, GROUND, 0),
       reads_flags=["rivers_order_given"]),
    _b("RV2B.3", "RV2", "Past the Protest",
       "Cross the terrace without being seen. The protest is watching the windows.",
       "TRG_RV2_Protest", "stealth",
       "The protest is watching the windows. Cross the terrace quietly.",
       "Past them, unseen. They are shouting your name, and they do not know your face.",
       (1700, 0, GROUND, 0)),
    _b("RV2B.4", "RV2", "The Broadcast",
       "Hold the broadcast in the boardroom. Three seconds of quiet first.",
       "TRG_RV2_Broadcast", "hold",
       "The broadcast. Three seconds of quiet first.",
       "The city heard you. Whether it believed you is another question.",
       (-1700, 0, GROUND, 0)),
    _b("RV2B.5", "RV2", "The Wall, From Inside",
       "Timeline Sight: the wall, from the office side.",
       "TRG_RV2_Wall", "sight",
       "Timeline Sight. The wall, from the inside — a line you drew yourself.",
       "From this side it looks like protection. From the other side, it looks like a cage.",
       (1200, 400, GROUND, 0)),
    _b("RV2B.6", "RV2", "Recording Two",
       "A recording, left on the desk. Take it.",
       "TRG_RV2_Recording", "collectible",
       "A recording, left on the desk. Your voice, tired in a way the first one wasn't.",
       "Recording two is in your pocket. In the present, Josh will find it.",
       (1200, 400, GROUND, 0)),
    _b("RV2B.7", "RV2", "Back to Josh",
       "Return to the present — chapter 12.",
       "TRG_RV2_Return", "shift",
       "The memory ends here. Back to Josh, chapter 12.",
       "RV2 complete. Back to chapter 12 on L_Josh_FAR.",
       (-1800, 0, GROUND, 0)),
    # ------------------------------------------------ RV3: The Ambush (S0, robbery night)
    _b("RV3B.1", "RV3", "The Garden, That Night",
       "The robbery night, from your side. Walk to the garden.",
       "TRG_RV3_Arrival", "objective",
       "The night Isabella died — from your side of it. The garden, the house, the wait.",
       "The garden. The squad is in place. The robbers have not arrived yet.",
       (-1800, 600, GROUND, 0)),
    _b("RV3B.2", "RV3", "The Robbers Check the Street",
       "Stay low while the robbers check the street.",
       "TRG_RV3_Robbers", "stealth",
       "The robbers check the street. Stay low, stay still.",
       "They pass. They do not see the squad. They do not see you.",
       (-1200, 0, GROUND, 0)),
    _b("RV3B.3", "RV3", "The Squad, Arriving",
       "Timeline Sight: the squad, arriving in the garden.",
       "TRG_RV3_Squad", "sight",
       "Timeline Sight. The squad, arriving — your people, in your garden, on your order.",
       "They are here because you told them to be. That is the whole of it.",
       (-600, -400, GROUND, 0)),
    _b("RV3B.4", "RV3", "Wait, or Go In",
       "The door is about to open. Wait in the garden — or go in now.",
       "TRG_RV3_Wait", "dialogue",
       "The door. Wait, and the ambush happens as planned. Go in, and it happens with you in it.",
       "Waited, or went in. The night went on either way.",
       (500, 0, GROUND, 0)),
    _b("RV3B.5", "RV3", "The Signal",
       "Pick the signal the squad is waiting for.",
       "TRG_RV3_Signal", "puzzle",
       "Pick the signal (D.pick). One of them is the one the squad knows.",
       "The signal is set. The squad knows it. The robbers do not.",
       (500, 0, GROUND, 0)),
    _b("RV3B.6", "RV3", "The Shot, Heard",
       "Hold at the window. The shot happens — heard, never shown.",
       "TRG_RV3_Shot", "hold",
       "Hold at the window. The shot happens on the other side of the glass.",
       "The shot, heard through the window. That is all this memory shows of it — and all it ever will.",
       (800, 400, GROUND, 0)),
    _b("RV3B.7", "RV3", "Back to Josh",
       "Return to the present — chapter 15.",
       "TRG_RV3_Return", "shift",
       "The memory ends here. Back to Josh, chapter 15.",
       "RV3 complete. Back to chapter 15 on L_Josh_Campus.",
       (-1800, 600, GROUND, 0)),
    # ------------------------------------------------ RV4: The Letter (S5, lab)
    _b("RV4B.1", "RV4", "The Lab, Before the End",
       "The lab, before the finale. Walk to the portal.",
       "TRG_RV4_Arrival", "objective",
       "S5. The lab, before the end. The portal is cold. The notes are everywhere.",
       "The portal. The letter. The last thing you will ever write to her.",
       (0, 0, GROUND, 0)),
    _b("RV4B.2", "RV4", "The Portal, Cold",
       "Timeline Sight: the portal, cold and dark.",
       "TRG_RV4_Portal", "sight",
       "Timeline Sight. The portal, cold — a machine that has done everything it can do.",
       "It brought you here. It will not bring her back.",
       (1200, 0, GROUND, 0)),
    _b("RV4B.3", "RV4", "Record, or Burn",
       "Record the message for whoever finds this — or burn the letter.",
       "TRG_RV4_Letter", "dialogue",
       "The letter to Isabella. Record it, so someone hears it. Or burn it, so no one does.",
       "Recorded, or burned. Either way, you wrote it.",
       (500, 900, GROUND, 0)),
    _b("RV4B.4", "RV4", "Three Steps, Last Time",
       "Place the three lab steps in order, one last time.",
       "TRG_RV4_Steps", "puzzle",
       "Place the 3 lab steps in order (D.place).",
       "Portal, anchor, return. You could do it in your sleep by now.",
       (500, 900, GROUND, 0)),
    _b("RV4B.5", "RV4", "The Last Check",
       "Hold the last check at the glass cage. Three seconds of quiet first.",
       "TRG_RV4_Check", "hold",
       "The last check. Three seconds of quiet first.",
       "Everything is as it should be. That is the worst part.",
       (1900, 900, GROUND, 0)),
    _b("RV4B.6", "RV4", "Recording Three",
       "A recording, left by the portal. Take it.",
       "TRG_RV4_Recording", "collectible",
       "A recording, left by the portal. Your voice, calm — the calmest it has ever been.",
       "Recording three is in your pocket. In the present, Josh will find it.",
       (1200, 0, GROUND, 0)),
    _b("RV4B.7", "RV4", "Back to Josh",
       "Return to the present — chapter 19.",
       "TRG_RV4_Return", "shift",
       "The memory ends here. Back to Josh, chapter 19.",
       "RV4 complete. Back to chapter 19 on L_Miami1989.",
       (0, 0, GROUND, 0)),
    # ------------------------------------------------ RV5: The Crackdown (S4, office)
    # After Josh ch. 16: Rivers reviews the crackdown orders — sign
    # them, or hold them one more night. Same rules as RV1/RV2: a
    # board-room decision, never a playable killing; the sweep itself
    # is never staged, only the signature. RV5B.6 reads the ruling
    # RV2B.2 signed or refused; it never touches a fixed point.
    _b("RV5B.1", "RV5", "The Office, Under Curfew",
       "The office, in S4. Walk to the desk.",
       "TRG_RV5_Arrival", "objective",
       "S4. The curfew is in force. The city is quiet in the wrong way.",
       "The desk. The crackdown orders, waiting to be signed.",
       (-1800, 0, GROUND, 0)),
    _b("RV5B.2", "RV5", "The Wall Map, Again",
       "Timeline Sight: the wall map of Lakemont, marked up again.",
       "TRG_RV5_Wall", "sight",
       "Timeline Sight. The wall map, marked up again — the crackdown districts, circled in red.",
       "The map is a list of what you are about to do. It does not argue with you.",
       (1200, 400, GROUND, 0)),
    _b("RV5B.3", "RV5", "Sign the Crackdown",
       "Sign the crackdown orders — or delay them one more night.",
       "TRG_RV5_Crackdown", "dialogue",
       "The crackdown orders. One signature, and the curfew becomes a sweep.",
       "Signed, or delayed. The orders are still on the desk — but you know which one you did.",
       (800, 0, GROUND, 0)),
    _b("RV5B.4", "RV5", "The Order It Needs",
       "Pick the order the crackdown runs on.",
       "TRG_RV5_Order", "puzzle",
       "Pick the order (D.pick). One of them is the one the crackdown runs on.",
       "The order is set. The units know it. The city does not.",
       (800, 0, GROUND, 0)),
    _b("RV5B.5", "RV5", "The Broadcast, Again",
       "Hold the broadcast in the boardroom. Three seconds of quiet first.",
       "TRG_RV5_Broadcast", "hold",
       "The broadcast. Three seconds of quiet first.",
       "Curfew, sweep, silence. You said it like a weather report.",
       (-1700, 0, GROUND, 0)),
    _b("RV5B.6", "RV5", "The Orders, On the Wall",
       "Timeline Sight: the ruling, on the wall — signed, or refused.",
       "TRG_RV5_Ruling", "sight",
       "Timeline Sight. The ruling, on the wall — the one you signed, or refused to sign.",
       "Signed or not, it is up there now. The wall remembers what you did with it.",
       (1200, 400, GROUND, 0),
       reads_flags=["rivers_signed_ruling"]),
    _b("RV5B.7", "RV5", "Recording Four",
       "A recording, left on the desk. Take it.",
       "TRG_RV5_Recording", "collectible",
       "A recording, left on the desk. Your voice, flat — the flattest it has ever been.",
       "Recording four is in your pocket. In the present, Josh will find it.",
       (1200, 400, GROUND, 0)),
    _b("RV5B.8", "RV5", "Back to Josh",
       "Return to the present — chapter 16.",
       "TRG_RV5_Return", "shift",
       "The memory ends here. Back to Josh, chapter 16.",
       "RV5 complete. Back to chapter 16 on L_Josh_Campus.",
       (-1800, 0, GROUND, 0)),
    # ------------------------------------------------ RV6: The Last Order (S4, office)
    # After Josh ch. 17: the portal jump happened, the lab is empty,
    # and Rivers is left with the city and the Squad. Same rules as
    # RV1/RV2/RV5: a board-room decision, never a playable killing;
    # the disbanding is a signature, never a scene on the street.
    # RV6B.6 reads the crackdown order RV5B.3 signed or delayed.
    _b("RV6B.1", "RV6", "The Office, After the Jump",
       "The office, in S4. Walk to the desk.",
       "TRG_RV6_Arrival", "objective",
       "S4. The portal jump happened. The lab is empty, and the city is still yours.",
       "The desk. The Squad's orders, waiting for a last decision.",
       (-1800, 0, GROUND, 0)),
    _b("RV6B.2", "RV6", "The Wall Map, One More Time",
       "Timeline Sight: the wall map of Lakemont, marked up one more time.",
       "TRG_RV6_Wall", "sight",
       "Timeline Sight. The wall map, marked up one more time — the crackdown districts, circled in red.",
       "The map is a list of what you already did. It does not argue with you.",
       (1200, 400, GROUND, 0)),
    _b("RV6B.3", "RV6", "Disband the Squad",
       "Disband the Squad — or keep them on the streets.",
       "TRG_RV6_Disband", "dialogue",
       "The Squad. Disband them, and they go home. Keep them, and the streets stay quiet.",
       "Disbanded, or kept. Either way, you said it out loud.",
       (800, 0, GROUND, 0)),
    _b("RV6B.4", "RV6", "The Posts",
       "Match each remaining unit to its post. Link them.",
       "TRG_RV6_Posts", "puzzle",
       "Link each unit to its post (D.link).",
       "Three units, three posts. The Squad has a shape, even now.",
       (800, 0, GROUND, 0)),
    _b("RV6B.5", "RV6", "Tell Them the Truth",
       "Tell the city the truth about the wall — or keep the lie.",
       "TRG_RV6_Truth", "dialogue",
       "The broadcast. Tell them the truth, and the city hears it. Keep the lie, and it believes what it always believed.",
       "Told, or kept. The broadcast went out either way.",
       (-1700, 0, GROUND, 0)),
    _b("RV6B.6", "RV6", "The Crackdown, On the Wall",
       "Timeline Sight: the crackdown order, on the wall — signed, or delayed.",
       "TRG_RV6_Crackdown", "sight",
       "Timeline Sight. The crackdown order, on the wall — the one you signed, or delayed.",
       "Signed or not, it is up there now. The wall remembers what you did with it.",
       (1200, 400, GROUND, 0),
       reads_flags=["rivers_signed_crackdown"]),
    _b("RV6B.7", "RV6", "Recording Five",
       "A recording, left on the desk. Take it.",
       "TRG_RV6_Recording", "collectible",
       "A recording, left on the desk. Your voice, quiet — the quietest it has ever been.",
       "Recording five is in your pocket. In the present, Josh will find it.",
       (800, 0, GROUND, 0)),
    _b("RV6B.8", "RV6", "Back to Josh",
       "Return to the present — chapter 17.",
       "TRG_RV6_Return", "shift",
       "The memory ends here. Back to Josh, chapter 17.",
       "RV6 complete. Back to chapter 17 on L_Josh_Campus.",
       (-1800, 0, GROUND, 0)),

    # ------------------------------------------------ RV7: The Ledger (S4, office)
    # After Josh ch. 18: Miami is next, and the ledger is still on
    # the desk. Same rules as RV1/RV2/RV5/RV6: a board-room decision,
    # never a playable killing; the burning is a signature never a
    # scene on the street; the roster is a list of names, never a
    # target. RV7B.6 reads the Squad's fate RV6B.3 decided.
    _b("RV7B.1", "RV7", "The Office, Before Miami",
       "The office, in S4. Walk to the desk.",
       "TRG_RV7_Arrival", "objective",
       "S4. Miami is next. The ledger is still on the desk, and the city is still yours.",
       "The desk. The ledger, waiting for a last decision.",
       (-1800, 0, GROUND, 0)),
    _b("RV7B.2", "RV7", "The Wall Map, Last Time",
       "Timeline Sight: the wall map of Lakemont, marked up one last time.",
       "TRG_RV7_Wall", "sight",
       "Timeline Sight. The wall map, marked up one last time — the crackdown districts, circled in red.",
       "The map is a list of what you already did. It does not argue with you.",
       (1200, 400, GROUND, 0)),
    _b("RV7B.3", "RV7", "Burn the Files",
       "Burn the files — or keep the ledger.",
       "TRG_RV7_Files", "dialogue",
       "The files. Burn them, and the names are ash. Keep the ledger, and the names stay on paper.",
       "Burned, or kept. Either way, you said it out loud.",
       (800, 0, GROUND, 0)),
    _b("RV7B.4", "RV7", "The Names",
       "Pick the file that must not survive.",
       "TRG_RV7_Names", "puzzle",
       "Pick the file (D.pick). One of them is the one that must not survive.",
       "The roster is set aside. The names are the file that matters.",
       (800, 0, GROUND, 0)),
    _b("RV7B.5", "RV7", "The Window, One Last Time",
       "Hold at the window. Three seconds of quiet first.",
       "TRG_RV7_Window", "hold",
       "The window. Three seconds of quiet first.",
       "The city below, quiet in the wrong way. You look at it like a man seeing his own house for the last time.",
       (-1000, 600, GROUND, 0)),
    _b("RV7B.6", "RV7", "The Squad, On the Wall",
       "Timeline Sight: the Squad, on the wall — disbanded, or kept.",
       "TRG_RV7_Squad", "sight",
       "Timeline Sight. The Squad, on the wall — the ones you disbanded, or kept.",
       "Disbanded or not, they are up there now. The wall remembers what you did with them.",
       (1200, 400, GROUND, 0),
       reads_flags=["rivers_disbanded_squad"]),
    _b("RV7B.7", "RV7", "Recording Six",
       "A recording, left on the desk. Take it.",
       "TRG_RV7_Recording", "collectible",
       "A recording, left on the desk. Your voice, steady — the steadiest it has ever been.",
       "Recording six is in your pocket. In the present, Josh will find it.",
       (800, 0, GROUND, 0)),
    _b("RV7B.8", "RV7", "Back to Josh",
       "Return to the present — chapter 18.",
       "TRG_RV7_Return", "shift",
       "The memory ends here. Back to Josh, chapter 18.",
       "RV7 complete. Back to chapter 18 on L_Miami1989.",
       (-1800, 0, GROUND, 0)),
]

# No checklist beats in this module (objective / hold / sight /
# dialogue / puzzle / collectible / shift / stealth only).
CHECKLIST = {}

TRIGGERS = {
    "TRG_RV1_Arrival": ("objective", (-1800, 0, GROUND), (300, 300, 240), "RV1B.1", "", {}),
    "TRG_RV1_Wall": ("sight", (1200, 400, GROUND), (400, 400, 240), "RV1B.2",
                     "Timeline Sight — the wall map of Lakemont", {"hold": 3.0}),
    "TRG_RV1_Order": ("dialogue", (800, 0, GROUND), (300, 300, 240), "RV1B.3", "", {}),
    "TRG_RV1_Units": ("puzzle", (800, 0, GROUND), (300, 300, 240), "RV1B.4", "", {"puzzle": "RV1B.4"}),
    "TRG_RV1_Briefing": ("hold", (-1700, 0, GROUND), (300, 300, 240), "RV1B.5",
                         "The first briefing", {"hold": 3.0}),
    "TRG_RV1_Recording": ("collectible", (1200, 400, GROUND), (300, 300, 240), "RV1B.6", "",
                          {"mesh": "Recording1"}),
    "TRG_RV1_Return": ("shift", (-1800, 0, GROUND), (300, 300, 240), "RV1B.7", "",
                       {"to": (0, 0, GROUND), "return": True}),
    "TRG_RV2_Arrival": ("objective", (-1800, 0, GROUND), (300, 300, 240), "RV2B.1", "", {}),
    "TRG_RV2_Ruling": ("dialogue", (800, 0, GROUND), (300, 300, 240), "RV2B.2", "", {}),
    "TRG_RV2_Protest": ("stealth", (1700, 0, GROUND), (400, 400, 240), "RV2B.3",
                        "The protest watches the windows", {}),
    "TRG_RV2_Broadcast": ("hold", (-1700, 0, GROUND), (300, 300, 240), "RV2B.4",
                          "The broadcast", {"hold": 3.0}),
    "TRG_RV2_Wall": ("sight", (1200, 400, GROUND), (400, 400, 240), "RV2B.5",
                     "Timeline Sight — the wall, from inside", {"hold": 3.0}),
    "TRG_RV2_Recording": ("collectible", (1200, 400, GROUND), (300, 300, 240), "RV2B.6", "",
                          {"mesh": "Recording2"}),
    "TRG_RV2_Return": ("shift", (-1800, 0, GROUND), (300, 300, 240), "RV2B.7", "",
                       {"to": (0, 0, GROUND), "return": True}),
    "TRG_RV3_Arrival": ("objective", (-1800, 600, GROUND), (300, 300, 240), "RV3B.1", "", {}),
    "TRG_RV3_Robbers": ("stealth", (-1200, 0, GROUND), (400, 400, 240), "RV3B.2",
                        "The robbers check the street", {}),
    "TRG_RV3_Squad": ("sight", (-600, -400, GROUND), (400, 400, 240), "RV3B.3",
                      "Timeline Sight — the squad, arriving", {"hold": 3.0}),
    "TRG_RV3_Wait": ("dialogue", (500, 0, GROUND), (300, 300, 240), "RV3B.4", "", {}),
    "TRG_RV3_Signal": ("puzzle", (500, 0, GROUND), (300, 300, 240), "RV3B.5", "", {"puzzle": "RV3B.5"}),
    "TRG_RV3_Shot": ("hold", (800, 400, GROUND), (300, 300, 240), "RV3B.6",
                     "The shot, heard through the window", {"hold": 3.0}),
    "TRG_RV3_Return": ("shift", (-1800, 600, GROUND), (300, 300, 240), "RV3B.7", "",
                       {"to": (0, 0, GROUND), "return": True}),
    "TRG_RV4_Arrival": ("objective", (0, 0, GROUND), (300, 300, 240), "RV4B.1", "", {}),
    "TRG_RV4_Portal": ("sight", (1200, 0, GROUND), (400, 400, 240), "RV4B.2",
                       "Timeline Sight — the portal, cold", {"hold": 3.0}),
    "TRG_RV4_Letter": ("dialogue", (500, 900, GROUND), (300, 300, 240), "RV4B.3", "", {}),
    "TRG_RV4_Steps": ("puzzle", (500, 900, GROUND), (300, 300, 240), "RV4B.4", "", {"puzzle": "RV4B.4"}),
    "TRG_RV4_Check": ("hold", (1900, 900, GROUND), (300, 300, 240), "RV4B.5",
                      "The last check", {"hold": 3.0}),
    "TRG_RV4_Recording": ("collectible", (1200, 0, GROUND), (300, 300, 240), "RV4B.6", "",
                          {"mesh": "Recording3"}),
    "TRG_RV4_Return": ("shift", (0, 0, GROUND), (300, 300, 240), "RV4B.7", "",
                       {"to": (0, 0, GROUND), "return": True}),
    "TRG_RV5_Arrival": ("objective", (-1800, 0, GROUND), (300, 300, 240), "RV5B.1", "", {}),
    "TRG_RV5_Wall": ("sight", (1200, 400, GROUND), (400, 400, 240), "RV5B.2",
                     "Timeline Sight — the wall map, marked up again", {"hold": 3.0}),
    "TRG_RV5_Crackdown": ("dialogue", (800, 0, GROUND), (300, 300, 240), "RV5B.3", "", {}),
    "TRG_RV5_Order": ("puzzle", (800, 0, GROUND), (300, 300, 240), "RV5B.4", "", {"puzzle": "RV5B.4"}),
    "TRG_RV5_Broadcast": ("hold", (-1700, 0, GROUND), (300, 300, 240), "RV5B.5",
                          "The broadcast, again", {"hold": 3.0}),
    "TRG_RV5_Ruling": ("sight", (1200, 400, GROUND), (400, 400, 240), "RV5B.6",
                       "Timeline Sight — the ruling, on the wall", {"hold": 3.0}),
    "TRG_RV5_Recording": ("collectible", (1200, 400, GROUND), (300, 300, 240), "RV5B.7", "",
                          {"mesh": "Recording4"}),
    "TRG_RV5_Return": ("shift", (-1800, 0, GROUND), (300, 300, 240), "RV5B.8", "",
                       {"to": (0, 0, GROUND), "return": True}),
    "TRG_RV6_Arrival": ("objective", (-1800, 0, GROUND), (300, 300, 240), "RV6B.1", "", {}),
    "TRG_RV6_Wall": ("sight", (1200, 400, GROUND), (400, 400, 240), "RV6B.2",
                     "Timeline Sight — the wall map, one more time", {"hold": 3.0}),
    "TRG_RV6_Disband": ("dialogue", (800, 0, GROUND), (300, 300, 240), "RV6B.3", "", {}),
    "TRG_RV6_Posts": ("puzzle", (800, 0, GROUND), (300, 300, 240), "RV6B.4", "", {"puzzle": "RV6B.4"}),
    "TRG_RV6_Truth": ("dialogue", (-1700, 0, GROUND), (300, 300, 240), "RV6B.5", "", {}),
    "TRG_RV6_Crackdown": ("sight", (1200, 400, GROUND), (400, 400, 240), "RV6B.6",
                          "Timeline Sight — the crackdown order, on the wall", {"hold": 3.0}),
    "TRG_RV6_Recording": ("collectible", (800, 0, GROUND), (300, 300, 240), "RV6B.7", "",
                          {"mesh": "Recording5"}),
    "TRG_RV6_Return": ("shift", (-1800, 0, GROUND), (300, 300, 240), "RV6B.8", "",
                       {"to": (0, 0, GROUND), "return": True}),

    "TRG_RV7_Arrival": ("objective", (-1800, 0, GROUND), (300, 300, 240), "RV7B.1", "", {}),
    "TRG_RV7_Wall": ("sight", (1200, 400, GROUND), (400, 400, 240), "RV7B.2",
                     "Timeline Sight — the wall map, one last time", {"hold": 3.0}),
    "TRG_RV7_Files": ("dialogue", (800, 0, GROUND), (300, 300, 240), "RV7B.3", "", {}),
    "TRG_RV7_Names": ("puzzle", (800, 0, GROUND), (300, 300, 240), "RV7B.4", "", {"puzzle": "RV7B.4"}),
    "TRG_RV7_Window": ("hold", (-1000, 600, GROUND), (300, 300, 240), "RV7B.5",
                       "The window, one last time", {"hold": 3.0}),
    "TRG_RV7_Squad": ("sight", (1200, 400, GROUND), (400, 400, 240), "RV7B.6",
                      "Timeline Sight — the Squad, on the wall", {"hold": 3.0}),
    "TRG_RV7_Recording": ("collectible", (800, 0, GROUND), (300, 300, 240), "RV7B.7", "",
                          {"mesh": "Recording6"}),
    "TRG_RV7_Return": ("shift", (-1800, 0, GROUND), (300, 300, 240), "RV7B.8", "",
                       {"to": (0, 0, GROUND), "return": True}),
}

DIALOGUE = {
    "RV1B.3": [
        ("give_order", "Give the order — the Squad goes out tonight.",
         "You say it. The aide writes it down. The Death Squad exists now, because you said so."),
        ("hold_order", "Hold the order — not yet, not tonight.",
         "You hold it. The aide waits. The order stays in your mouth, unsaid — for tonight."),
    ],
    "RV2B.2": [
        ("sign", "Sign the ruling — the wall becomes law.",
         "You sign it. The wall is law now. You tell yourself it is protection."),
        ("refuse", "Refuse to sign — let the ruling wait.",
         "You refuse. The ruling waits on the desk, unsigned. The wall stands anyway."),
    ],
    "RV3B.4": [
        ("wait", "Wait in the garden — let the ambush happen as planned.",
         "You wait. The garden is quiet. The door is about to open."),
        ("go_in", "Go in now — be in the house when it happens.",
         "You go in. The house is dark, and you are in it. The door is about to open."),
    ],
    "RV4B.3": [
        ("record", "Record the message — let whoever finds this hear it.",
         "You record it. Your voice, calm. Whoever finds this will know what you were trying to do."),
        ("burn", "Burn the letter — let no one read it.",
         "You burn it. The paper curls, and the words are gone. Some things are only for her."),
    ],
    "RV5B.3": [
        ("sign_crackdown", "Sign the crackdown — the curfew becomes a sweep.",
         "You sign it. The sweep starts at dawn. You tell yourself it is order."),
        ("delay_crackdown", "Delay the crackdown — hold the orders for one more night.",
         "You delay it. The orders wait on the desk, unsigned. The city gets one more quiet night."),
    ],
    "RV6B.3": [
        ("disband", "Disband the Squad — send them home, tonight.",
         "You disband them. The Squad stops being a squad, and starts being people again."),
        ("keep_squad", "Keep them on the streets — the city still needs order.",
         "You keep them out. The streets stay quiet, because the Squad is on them."),
    ],
    "RV6B.5": [
        ("tell_truth", "Tell the city the truth — about the wall, and what it cost.",
         "You tell them. The broadcast is honest, for once, and the city hears it."),
        ("keep_lie", "Keep the lie — the city is not ready for the truth.",
         "You keep it. The broadcast says what it always says, and the city believes what it always believed."),
    ],

    "RV7B.3": [
        ("burn_files", "Burn the files — the names go up in smoke, tonight.",
         "You burn them. The paper curls, and the names are gone. Some things are only ash."),
        ("keep_ledger", "Keep the ledger — the names stay on paper, where you can find them.",
         "You keep it. The ledger stays on the desk, and the names stay in it."),
    ],
}

# beat id -> effects the director applies on completion.
#   flag: a plain shared-state flag to set. No micro-ripples (memories
#   are not edits), no fixed points (RV3B.6 reports the shot, it never
#   touches isabella_death — the validator checks that).
BEAT_EFFECTS = {
    "RV1B.6": {"flag": "rivers_recording_1"},
    "RV2B.6": {"flag": "rivers_recording_2"},
    "RV4B.6": {"flag": "rivers_recording_3"},
    "RV5B.7": {"flag": "rivers_recording_4"},
    "RV6B.7": {"flag": "rivers_recording_5"},
    "RV7B.7": {"flag": "rivers_recording_6"},
}

# The four recordings — Rivers' own words, kept in this module (see
# the module docstring: the journal already has 8 of his pages).
RECORDINGS = {
    "rivers_recording_1": ("Recording 1 — the night the Squad was founded",
                           "If you are hearing this, the order was given. I told myself it was protection. I am still telling myself that."),
    "rivers_recording_2": ("Recording 2 — the wall",
                           "The wall is up. From this side it looks like protection. I have not been to the other side. I should go to the other side."),
    "rivers_recording_3": ("Recording 3 — the last one",
                           "Isabella. I tried to fix it. I broke it worse. If Josh finds this — son, I am sorry. The machine is yours now. Do better than I did."),
    "rivers_recording_4": ("Recording 4 — the crackdown",
                           "The curfew is in force. If Josh finds this — son, I signed things I should not have signed. Do not sign them twice."),
    "rivers_recording_5": ("Recording 5 — the last order",
                           "If Josh finds this — son, I disbanded them. Or I didn't. Either way, the city is yours now. Do not sign what I signed. Do not keep what I kept."),

    "rivers_recording_6": ("Recording 6 — the ledger",
                           "If Josh finds this — son, I burned the files. Or I kept the ledger. Either way, the names are yours now. Do not use them the way I did."),
}


def beat(bid):
    """Beat dict by id, or None."""
    for b in BEATS:
        if b["id"] == bid:
            return b
    return None


def beats_for(chapter):
    """Beats of one chapter, in order."""
    return [b for b in BEATS if b["chapter"] == chapter]


def next_beat(chapter, completed):
    """First beat of `chapter` not in `completed` (a set of beat ids)."""
    for b in beats_for(chapter):
        if b["id"] not in completed:
            return b
    return None
