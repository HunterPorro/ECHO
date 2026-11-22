"""Optional anchor chapters — A2 The Robbery Day (2010), A3 The Crowded
Night (Isabella's robbery night), A4 Capone's Chicago (early-1900s, raid
aftermath). Design doc ch. 5 / ch. 8: these are the visitable anchors.
Mongolia 1100s and Germany 1939 are VISIONS ONLY in the design doc and
are deliberately NOT built here — no maps, no beats for them.

Pure data, no `unreal` import, in the same shape as trials_beats.py so
anchors_runtime.py can run them with the same trigger kinds:

    objective / hold / checklist / dialogue / sight / collectible
    shift        return to the present: the director teleports the
                 player back to L_Josh_FAR (ch. 13b) and advances the
                 shared state. No timeline ripple — anchors are
                 observation, not edits. (A2B.8 / A3B.8 / A4B.8.)
    stealth      a Detection zone (combat.py)
    puzzle       a PuzzleSession (puzzles.py): D.link / D.pick

Who plays them: Josh, as the observer. These are optional chapters
unlocked when Josh builds the field rig in ch. 13b — he walks the
moments that made him, to understand what Rivers was trying to undo.
That is why they are observation, not edits: the machine lets him
watch, and the fixed points (time_travel.FIXED_POINTS) still bite —
A3B.7 is the proof: trying to warn Isabella snaps him back with
+25 headache, the same as touching any fixed point.

Micro-ripples (time_travel.MICRO_RIPPLES), one per anchor:
    A2  warn_shopkeeper / leave_note / take_keycard
        — the note and the keycard are already in MICRO_RIPPLES;
        A2B.5 (warn) is a dialogue choice with a CHOICE_EFFECTS flag.
    A3  none — the night is a fixed point, and the chapter is built
        to teach that. Nothing Josh does here sticks.
    A4  copy_ledger — a ledger page from 1900s Chicago ends up in
        his bag in the present (flag ledger_1900s).

Treasures / Timeline Sight moments, one per anchor:
    A2  the 2010 keycard (A2B.7, collectible) — a keycard from a
        shop that no longer exists.
    A3  the sight of the squad arriving the same night (A3B.3) —
        Rivers was there, too. Josh finally sees it.
    A4  the Capone photograph (A4B.4, collectible, echo flag
        echo_chicago_photo) — an Echo, an object from an erased
        timeline, kept in the collectibles layer.

What these are NOT: they do not change the timeline (no S-ladder
step), they do not decide any design-doc question (Q2 save
Ava/Isabella branching is still Hunter's), and they do not touch a
fixed point except A3B.7, which is designed to fail.
"""

GROUND = 120.0

MAP_A2 = "L_Anchor_Bodega2010"
MAP_A3 = "L_Anchor_RobberyNight"
MAP_A4 = "L_Anchor_Chicago1900s"
# Rescue-anchor maps (rescue_anchors.py): R1 Chang'an and R2 Steppe are
# new greybox maps; R3 reuses MAP_A4 (early-1900s Chicago).
MAP_R1 = "L_Anchor_Changan"
MAP_R2 = "L_Anchor_Steppe"

MAP_BOUNDS = {
    MAP_A2: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_A3: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_A4: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_R1: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_R2: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
}

# chapter -> (map, timeline state on entry, play as, unlock)
CHAPTERS = {
    "A2": (MAP_A2, "S1", "Josh (observer)"),
    "A3": (MAP_A3, "S0", "Josh (observer)"),
    "A4": (MAP_A4, "S1", "Josh (observer)"),
}

# chapter -> Josh chapter the anchor returns to (all three return to
# ch. 13b, the field-rig chapter that unlocks them).
RETURN_TO = {"A2": "13b", "A3": "13b", "A4": "13b"}

# The present-day map the return shift teleports to.
RETURN_MAP = "L_Josh_FAR"

MARKS = {
    MAP_A2: {
        "PlayerStart": (-1800, 0, GROUND, 0),
        "Bodega": (-1000, 0, GROUND, 0),
        "Counter": (-800, 0, GROUND, 0),
        "ShelfRow": (-600, 400, GROUND, 0),
        "Wall": (-700, -400, GROUND, 0),
        "Door": (-1400, 0, GROUND, 0),
    },
    MAP_A3: {
        "PlayerStart": (-1800, 600, GROUND, 0),
        "Street": (-1200, 0, GROUND, 0),
        "House": (800, 0, GROUND, 0),
        "Door": (500, 0, GROUND, 0),
        "Window": (800, 400, GROUND, 0),
        "Squad": (-600, -400, GROUND, 0),
        "Garden": (-1500, -600, GROUND, 0),
    },
    MAP_A4: {
        "PlayerStart": (-2200, 0, GROUND, 0),
        "Street": (-1500, 0, GROUND, 0),
        "Apartment": (800, 0, GROUND, 0),
        "Desk": (1000, 300, GROUND, 0),
        "Window": (1200, -300, GROUND, 0),
        "Hallway": (0, 0, GROUND, 0),
        "Alley": (-1800, -800, GROUND, 0),
    },
    MAP_R1: {
        "PlayerStart": (-2000, 0, GROUND, 0),
        "Observatory": (-1000, 500, GROUND, 0),
        "Scroll": (-500, 1000, GROUND, 0),
        "Lantern": (500, -500, GROUND, 0),
        "Gate": (2000, 0, GROUND, 0),
    },
    MAP_R2: {
        "PlayerStart": (-2000, 0, GROUND, 0),
        "Camp": (-1500, 0, GROUND, 0),
        "Tents": (-1000, 500, GROUND, 0),
        "Trail": (1000, 1000, GROUND, 0),
        "Ridge": (1500, -1000, GROUND, 0),
    },
}


def _b(bid, chapter, name, objective, trigger, mechanic, on_start, on_done, checkpoint,
       reads_flags=None):
    d = {"id": bid, "chapter": chapter, "map": CHAPTERS[chapter][0],
         "name": name, "objective": objective, "trigger": trigger,
         "mechanic": mechanic, "on_start": on_start, "on_done": on_done,
         "checkpoint": checkpoint}
    if reads_flags:
        # A later beat that reads a flag an earlier beat's choice set
        # (Sprint 4: A2B.8 reads the A2B.7c spare-key pick). The
        # validator checks the producer comes before the reader.
        d["reads_flags"] = list(reads_flags)
    return d


BEATS = [
    # ------------------------------------------------ A2: The Robbery Day (2010)
    _b("A2B.1", "A2", "Arrival, 2010",
       "2010. The bodega, alive. Walk to the shop.",
       "TRG_A2_Arrival", "objective",
       "2010. Delancey Street. The bodega is open — your dad is behind the counter.",
       "You are standing where you stood as a kid. He cannot see you.",
       (-1800, 0, GROUND, 0)),
    _b("A2B.2", "A2", "The Bodega, Alive",
       "Watch your dad open the shop. Do not be seen by your younger self.",
       "TRG_A2_Shop", "sight",
       "Timeline Sight. The shop, before the night it ends.",
       "He stacks the shelves the same way he always did.",
       (-1000, 0, GROUND, 0)),
    _b("A2B.3", "A2", "Three Flickers",
       "Timeline Sight shows three flickers — the robbery, later tonight. Find all three.",
       "TRG_A2_Flicker1", "checklist",
       "Three flickers, in the corners of the shop. The night, leaking backwards.",
       "Three moments. A door, a shelf, a counter. The robbery, in pieces.",
       (-1000, 0, GROUND, 0)),
    _b("A2B.4", "A2", "The Moments",
       "Work out what the flickers prove. Link the moments.",
       "TRG_A2_Moments", "puzzle",
       "Link 3 moments to what they prove (D.link).",
       "The robbery was planned. Someone cased the shop that afternoon.",
       (-800, 0, GROUND, 0)),
    _b("A2B.5", "A2", "Warn the Shopkeeper",
       "Your dad is right there. Warn him, or say nothing.",
       "TRG_A2_Warn", "dialogue",
       "He looks up — straight through you. Say something, or don't.",
       "The words are out. Whether they stick is another question.",
       (-800, 0, GROUND, 0)),
    _b("A2B.6", "A2", "Leave a Note",
       "Leave a note in the wall. Something only you would find.",
       "TRG_A2_Note", "hold",
       "Hold (3 s): the note, in the wall behind the counter.",
       "The note is in the wall. In the present, the wall is still standing.",
       (-700, -400, GROUND, 0)),
    _b("A2B.7", "A2", "The Keycard",
       "Take the 2010 keycard from the counter. A shop that no longer exists.",
       "TRG_A2_Keycard", "collectible",
       "The keycard, on the counter. Take it — it is a treasure now.",
       "Keycard in your pocket. It should not exist in the present.",
       (-800, 0, GROUND, 0)),
    # ------------------------------------------- Sprint 4 (deepen): A2, +3 beats
    # A2B.7a The Afternoon, Again — one more long look at the shop alive.
    _b("A2B.7a", "A2", "The Afternoon, Again",
       "Timeline Sight: the afternoon, again — the shutter, the light, the shop alive.",
       "TRG_A2_Afternoon", "sight",
       "Timeline Sight. The afternoon, again — the shutter half-down, the light going gold.",
       "He pulls the shutter down halfway. The shop closes the way it always did — before the night.",
       (-600, 400, GROUND, 0)),
    # A2B.7b The Closing Routine — the Sprint 4 anchor puzzle: link what
    # Dad does at closing to what it proves. The robbers knew his routine.
    _b("A2B.7b", "A2", "The Closing Routine",
       "Work out what his closing routine proves. Link the moments.",
       "TRG_A2_Closing", "puzzle",
       "Link each thing he does at closing to what it proves (D.link).",
       "He did the same three things every night. The robbers knew his routine — they watched him close.",
       (-800, 0, GROUND, 0)),
    # A2B.7c The Spare Key — the Sprint 4 anchor choice: take the spare
    # key from under the mat, or leave it. The pick sets a flag the
    # return beat reads (reads_flags on A2B.8).
    _b("A2B.7c", "A2", "The Spare Key",
       "The spare key is under the mat. Take it, or leave it where he left it.",
       "TRG_A2_SpareKey", "dialogue",
       "The mat, by the door. The key is under it, where it always is.",
       "The key is decided. In the present, the shop is a ruin — and the key is still a key.",
       (-800, -300, GROUND, 0)),
    # ------------------------------------------- Deepening 2 (Nov 21): A2, +2 beats
    # A2B.7d The Neighbour at the Counter — a regular asks where Dad
    # went. A real choice (tell him, or lie), read by the Sight close.
    # A2B.7e The Shop, in the Present — the shop as it is now, through
    # the Sight, with the choice in it.
    _b("A2B.7d", "A2", "The Neighbour at the Counter",
       "A regular asks where your dad went. Tell him the truth, or lie to him.",
       "TRG_A2_Neighbour", "dialogue",
       "A regular, at the counter. 'Where is your dad? He is always here.'",
       "Choice recorded. He believes you, or he does not — and the shop is still standing, for now.",
       (-800, 300, GROUND, 0)),
    _b("A2B.7e", "A2", "The Shop, in the Present",
       "Timeline Sight: the shop as it is now — a ruin, with the counter still standing.",
       "TRG_A2_Present", "sight",
       "Timeline Sight. The shop, in the present — a ruin, and the counter, still standing.",
       "The shop is a ruin in the present. The regular knows, or he does not — and the key is still a key.",
       (-1000, 0, GROUND, 0),
       reads_flags=["a2b_told_neighbour", "a2b_lied_neighbour"]),
    # ------------------------------------------- Deepening 3 (Nov 21): A2, +2 beats
    # A2B.7f The Regular, Again — the regular from A2B.7d comes back,
    # asking about the bread and the key. A real choice, read by the
    # Sight close. A2B.7g The Counter, in the Present — the counter
    # as it is now, through the Sight, with the choice in it.
    _b("A2B.7f", "A2", "The Regular, Again",
       "The regular is back at the counter. Tell him the truth about your dad, or lie to him again.",
       "TRG_A2_Regular", "dialogue",
       "The regular, back at the counter. He wants the bread, and he wants to know where your dad went.",
       "Choice recorded. He will come back tomorrow, or he will believe the shop is fine, and the key is still a key.",
       (-800, 300, GROUND, 0)),
    _b("A2B.7g", "A2", "The Counter, in the Present",
       "Timeline Sight: the counter as it is now — a ruin, and the bread, long gone.",
       "TRG_A2_CounterPresent", "sight",
       "Timeline Sight. The counter, in the present — a ruin, and the bread, long gone.",
       "The counter is still standing, in the present. He knows, or he does not, and the shop is still a ruin either way.",
       (-1000, 0, GROUND, 0),
       reads_flags=["a2c_told_regular", "a2c_lied_regular"]),
    # Deepening 4 (Nov 22): A2, +2 beats — the shutter, down.
    _b("A2B.7h", "A2", "The Shutter, Down",
       "The regular asks about the shutter, half-down.",
       "TRG_A2_ShutterDown", "dialogue",
       "The regular, at the counter, looking at the shutter. He wants to know why it never went back up.",
       "Choice recorded. He knows your dad pulled it down for the last time, or he keeps asking.",
       (-800, 300, GROUND, 0)),
    _b("A2B.7i", "A2", "The Bodega, in the Present",
       "Timeline Sight: the bodega as it is now — a ruin, and the shutter, still half-down.",
       "TRG_A2_BodegaPresent", "sight",
       "Timeline Sight. The bodega, in the present — a ruin, and the shutter, still half-down.",
       "The bodega is still standing, in the present. He knows, or he does not, and the shop is still a ruin either way.",
       (-1000, 0, GROUND, 0),
       reads_flags=["a2d_told_shutter", "a2d_lied_shutter"]),
    # Deepening 5 (Nov 22): A2, +2 beats — the bread, still warm.
    _b("A2B.7j", "A2", "The Bread, Still Warm",
       "The regular asks if the bread is still warm.",
       "TRG_A2_LastLoaf", "dialogue",
       "The regular, at the counter, smelling the bread. It smells like the morning it happened.",
       "Choice recorded. He knows it is the last loaf, or he keeps asking for warm bread.",
       (-800, 300, GROUND, 0)),
    _b("A2B.7k", "A2", "The Shop, in the Present",
       "Timeline Sight: the shop as it is now — a ruin, and the bread, long gone.",
       "TRG_A2_ShopPresent", "sight",
       "Timeline Sight. The shop, in the present — a ruin, and the shutter, still half-down.",
       "The shop is still standing, in the present. He knows, or he does not, and the bread is long gone either way.",
       (-1000, 0, GROUND, 0),
       reads_flags=["a2e_told_loaf", "a2e_lied_loaf"]),
    # Deepening 6 (Nov 22): A2, +2 beats — the boy at the counter asks
    # if the shop will still be here tomorrow, and the counter, in the
    # present. A real choice, then a Sight close that reads it; the
    # flag gets a line in the epilogue library.
    _b("A2B.7l", "A2", "The Boy at the Counter",
       "The boy at the counter asks his dad if the shop will still be here tomorrow.",
       "TRG_A2_BoyCounter", "dialogue",
       "The boy, at the counter, stacking shelves. He wants to know if the shop will still be here tomorrow.",
       "Choice recorded. He knows the shop will still be here tomorrow, or the question stays on the counter.",
       (-1000, 0, GROUND, 0)),
    _b("A2B.7m", "A2", "The Question, on the Counter",
       "Timeline Sight: the counter as it is now — the shop is gone, and the question, still on it.",
       "TRG_A2_CounterGone", "sight",
       "Timeline Sight. The counter, in the present — the shop is gone, and the question is still on it.",
       "The counter goes on, in the present. He knows, or he does not, and the shop is gone either way.",
       (-1800, 0, GROUND, 0),
       reads_flags=["a2f_told_boy", "a2f_silent_boy"]),
    _b("A2B.8", "A2", "Return",
       "The portal pulls you home. No ripple — this was only watching.",
       "TRG_A2_Return", "shift",
       "The portal opens. Back to the present.",
       "Back in the present. The bodega is a ruin again — but you saw it alive.",
       (-1800, 0, GROUND, 0),
       # A2B.7c's pick is read here: if Josh took the spare key, it is
       # in his bag in the present; if he left it, it stayed under the
       # mat in 2010. Either way the chapter stays observation-only.
       reads_flags=["spare_key_2010", "left_spare_key"]),
    # ------------------------------------------------ A3: The Crowded Night
    _b("A3B.1", "A3", "Arrival, the Night",
       "The night Isabella died. Walk to the house.",
       "TRG_A3_Arrival", "objective",
       "The night. The house, lit. Two robbers, and a squad that should not be here.",
       "You know how this ends. Walk in anyway.",
       (-1800, 600, GROUND, 0)),
    _b("A3B.2", "A3", "Two Robbers",
       "Do not be seen. Watch where the robbers go.",
       "TRG_A3_Robbers", "stealth",
       "The robbers check the street — stay out of sight.",
       "They go in the back door. You already knew that.",
       (-1200, 0, GROUND, 0)),
    _b("A3B.3", "A3", "The Death Squad",
       "Timeline Sight: Rivers' squad arrives the same night.",
       "TRG_A3_Squad", "sight",
       "Timeline Sight. The squad, arriving while the robbery is still happening.",
       "Rivers was here. That night. Watching his own wife die.",
       (-600, -400, GROUND, 0)),
    _b("A3B.4", "A3", "Three Timelines",
       "You, the robbers, the squad — three timelines in one garden.",
       "TRG_A3_Garden", "dialogue",
       "Say it out loud, to no one. What did he see that night?",
       "Three timelines, one garden. None of them can touch the others.",
       (-1500, -600, GROUND, 0)),
    # Sprint 5 (traversal + puzzles deepening): the night, in order —
    # the door, the gate latch, the siren, placed in the order they
    # happened. The sounds are the garden's own; the order is the puzzle.
    _b("A3B.4a", "A3", "The Night, In Order",
       "Three sounds in the garden — a door, a gate latch, a siren. Place them in the order they happened.",
       "TRG_A3_Sounds", "puzzle: place the 3 sounds in order (D.place)",
       "Listen. The night happened in an order, and the order is the proof.",
       "Three sounds, in order. The robbers first, the Squad watching, the world after.",
       (-1500, -600, GROUND, 0)),
    _b("A3B.5", "A3", "The Door",
       "The robbers are at the door. Hold, and watch.",
       "TRG_A3_Door", "hold",
       "Hold (3 s): the door — the moment before it opens.",
       "The door opens. You have seen this in the script a hundred times.",
       (500, 0, GROUND, 0)),
    _b("A3B.6", "A3", "The Shot",
       "Timeline Sight: the shot. Do not look away.",
       "TRG_A3_Window", "sight",
       "Timeline Sight. The window, the shot. Do not look away.",
       "You saw it. Now you know why he built the machine.",
       (800, 400, GROUND, 0)),
    _b("A3B.7", "A3", "Try to Warn Her",
       "Try to warn her anyway. The machine will not let you.",
       "TRG_A3_Warn", "sight",
       "Timeline Sight. Reach for her — the fixed point pushes back.",
       "SNAP-BACK. The fixed point threw you out. +25 headache. Some moments cannot be edited.",
       (800, 0, GROUND, 0)),
    # ------------------------------------------- Sprint 4 (deepen): A3, +3 beats
    # A3B.6a The Garden, After — Rivers leaving, after the shot.
    _b("A3B.6a", "A3", "The Garden, After",
       "Timeline Sight: Rivers, leaving the garden after the shot.",
       "TRG_A3_GardenAfter", "sight",
       "Timeline Sight. Rivers, leaving the garden — he does not look back at the house.",
       "He walks to the squad car. He does not run. He has somewhere to be, and it is not here.",
       (-600, -400, GROUND, 0)),
    # A3B.6b Two More Flickers — the robbery night, in two more pieces:
    # the squad's open radio channel and the getaway car, left running.
    _b("A3B.6b", "A3", "Two More Flickers",
       "Timeline Sight shows two more flickers — the squad's radio, the getaway car. Find both.",
       "TRG_A3_Flicker1", "checklist",
       "Two more flickers, in the garden and the street. The night, in pieces.",
       "Two more pieces. The squad talked on an open channel, and someone left a car running.",
       (-600, -400, GROUND, 0)),
    # A3B.6c The Ambulance — it arrives too late. It was always going to.
    _b("A3B.6c", "A3", "The Ambulance",
       "The ambulance is coming. Hold, and watch it arrive too late.",
       "TRG_A3_Ambulance", "hold",
       "Hold (3 s): the ambulance, arriving too late.",
       "The ambulance arrives. The street is already empty. It was always going to be too late.",
       (-1200, -1200, GROUND, 0)),
    # ------------------------------------------- Deepening 2 (Nov 21): A3, +2 beats
    # A3B.6d The Neighbour at the Fence — she is already inside, and
    # the night does not change, whatever Josh says. A real choice
    # that cannot stick, by design: the fixed point holds.
    # A3B.6e The Street, in the Present — the street as it is now.
    _b("A3B.6d", "A3", "The Neighbour at the Fence",
       "A neighbour at the fence asks what the noise is. Warn her to stay inside, or stay silent.",
       "TRG_A3_Fence", "dialogue",
       "A neighbour, at the fence. 'What is that noise? Is everything all right over there?'",
       "Choice recorded. She is already inside, and the night does not change — it never could.",
       (-1500, -600, GROUND, 0)),
    _b("A3B.6e", "A3", "The Street, in the Present",
       "Timeline Sight: the street as it is now — quiet, and the house, still lit.",
       "TRG_A3_Present", "sight",
       "Timeline Sight. The street, in the present — quiet, and the house, still lit.",
       "The street is quiet now. She was warned, or she was not — and the night is still the night.",
       (-1200, 0, GROUND, 0),
       reads_flags=["a3b_warned_neighbour", "a3b_silent_neighbour"]),
    # ------------------------------------------- Deepening 3 (Nov 21): A3, +2 beats
    # A3B.6f The Neighbour's Light — her window is lit, and she is
    # already inside. Warn her again, or stay silent: the warning
    # cannot stick, by design, and the Sight close says so.
    # A3B.6g The House, in the Present — the house as it is now.
    _b("A3B.6f", "A3", "The Neighbour's Light",
       "The neighbour's window is lit. Warn her again to stay inside, or stay silent.",
       "TRG_A3_Light", "dialogue",
       "The neighbour's window is lit. She is already inside, and the night is already happening.",
       "Choice recorded. She stays inside, or she is already inside, and the night does not change either way.",
       (-1500, -600, GROUND, 0)),
    _b("A3B.6g", "A3", "The House, in the Present",
       "Timeline Sight: the house as it is now — quiet, and lit, and the street, empty.",
       "TRG_A3_HousePresent", "sight",
       "Timeline Sight. The house, in the present — quiet, and lit, and the street, empty.",
       "The house is still lit, in the present. She was warned, or she was not, and the night is still the night.",
       (800, 400, GROUND, 0),
       reads_flags=["a3c_warned_again", "a3c_silent_again"]),
    # Deepening 4 (Nov 22): A3, +2 beats — the porch light, a third warning.
    _b("A3B.6h", "A3", "The Neighbour's Porch Light",
       "Her porch light is on. Warn her a third time, or stay silent.",
       "TRG_A3_PorchLight", "dialogue",
       "The neighbour's porch light is on. She is already inside, and the night is already happening.",
       "Choice recorded. She stays inside, or she is already inside, and the night does not change either way.",
       (-1500, -600, GROUND, 0)),
    _b("A3B.6i", "A3", "The Garden, in the Present",
       "Timeline Sight: the garden as it is now — quiet, and the porch light, still on.",
       "TRG_A3_GardenPresent", "sight",
       "Timeline Sight. The garden, in the present — quiet, and the porch light, still on.",
       "The garden is still quiet, in the present. She was warned, or she was not, and the night is still the night.",
       (-600, -400, GROUND, 0),
       reads_flags=["a3d_warned_third", "a3d_silent_third"]),
    # Deepening 5 (Nov 22): A3, +2 beats — the fourth warning.
    _b("A3B.6j", "A3", "The Fourth Warning",
       "Warn her a fourth time, or stay silent.",
       "TRG_A3_FourthWarning", "dialogue",
       "The neighbour, at the door, holding the light. She has heard the warning three times already.",
       "Choice recorded. She locks the door, or she is already inside, and the night does not change either way.",
       (-1500, -600, GROUND, 0)),
    _b("A3B.6k", "A3", "The Street, in the Present",
       "Timeline Sight: the street as it is now — quiet, and the porch light, still on.",
       "TRG_A3_StreetPresent", "sight",
       "Timeline Sight. The street, in the present — quiet, and the porch light, still on.",
       "The street is still quiet, in the present. She was warned, or she was not, and the night is still the night.",
       (-600, -400, GROUND, 0),
       reads_flags=["a3e_warned_fourth", "a3e_silent_fourth"]),
    # Deepening 6 (Nov 22): A3, +2 beats — the fifth warning. The
    # fixed point is proved a fifth time over: the warning cannot
    # stick, the night does not change, and the return still snaps back.
    _b("A3B.6l", "A3", "The Fifth Warning",
       "The neighbour asks if tonight is the night. Warn her a fifth time, or stay silent.",
       "TRG_A3_FifthWarning", "dialogue",
       "The neighbour, at the door, holding it. She wants to know if tonight is the night it finally happens.",
       "Choice recorded. She locks the door a fifth time, or the porch light stays on, and the night does not change.",
       (-1500, -600, GROUND, 0)),
    _b("A3B.6m", "A3", "The Door, in the Present",
       "Timeline Sight: the door as it is now — the night is gone, and the lock, still on it.",
       "TRG_A3_DoorPresent", "sight",
       "Timeline Sight. The door, in the present — the night it happened is gone, and the lock is still on it.",
       "The door goes on, in the present. She locked it, or she did not, and the night did not change either way.",
       (-1200, 0, GROUND, 0),
       reads_flags=["a3f_warned_fifth", "a3f_silent_fifth"]),
    _b("A3B.8", "A3", "Return",
       "The portal pulls you home. Nothing here sticks — it never could.",
       "TRG_A3_Return", "shift",
       "The portal opens. Back to the present.",
       "Back in the present. The night is still the night. That is the point.",
       (-1800, 600, GROUND, 0)),
    # ------------------------------------------------ A4: Capone's Chicago
    _b("A4B.1", "A4", "Arrival, 1900s Chicago",
       "Early-1900s Chicago. The raid is over. Walk to the apartment.",
       "TRG_A4_Arrival", "objective",
       "Chicago, early 1900s. Coal smoke, gaslight. The Death Squad has already been here.",
       "The street is quiet after the raid. Too quiet.",
       (-2200, 0, GROUND, 0)),
    _b("A4B.2", "A4", "The Apartment",
       "Do not be seen by the neighbours. Slip in through the hallway.",
       "TRG_A4_Hallway", "stealth",
       "The neighbours are watching the street — stay out of sight.",
       "Inside. The apartment is wrecked, but no one is dead here. This time.",
       (0, 0, GROUND, 0)),
    _b("A4B.3", "A4", "The Raid, After",
       "Timeline Sight: the raid, as it happened an hour ago.",
       "TRG_A4_Raid", "sight",
       "Timeline Sight. The raid — the squad, the door, the shouting.",
       "The squad took the ledger and left the apartment standing. They were careful.",
       (800, 0, GROUND, 0)),
    _b("A4B.4", "A4", "The Photograph",
       "Take the photograph from the desk. An Echo — an object from an erased timeline.",
       "TRG_A4_Photo", "collectible",
       "The photograph, on the desk. Take it — it is an Echo now.",
       "Photograph in your pocket. A family that the timeline forgot.",
       (1000, 300, GROUND, 0)),
    _b("A4B.5", "A4", "The File",
       "Work out which file the squad was after. Pick it.",
       "TRG_A4_File", "puzzle",
       "Pick the right file (D.pick).",
       "The Capone file. Not the money — the names. Rivers was collecting names even then.",
       (1000, 300, GROUND, 0)),
    _b("A4B.6", "A4", "The Boy",
       "A neighbour boy asks what happened. Answer him, or don't.",
       "TRG_A4_Boy", "dialogue",
       "The boy is ten. He wants to know what the men in black took.",
       "He nods, like that explains it. It doesn't.",
       (0, 0, GROUND, 0)),
    _b("A4B.7", "A4", "The Ledger",
       "Copy the ledger page before you leave. It ends up in your bag, in the present.",
       "TRG_A4_Ledger", "hold",
       "Hold (3 s): the ledger page — copy it, fast.",
       "Ledger page copied. In the present, it is in your bag. A micro-ripple.",
       (1000, 300, GROUND, 0)),
    # ------------------------------------------- Sprint 4 (deepen): A4, +3 beats
    # A4B.7a The Street, After the Raid — Chicago coming back to life.
    _b("A4B.7a", "A4", "The Street, After the Raid",
       "Timeline Sight: the street, coming back to life after the raid.",
       "TRG_A4_StreetAfter", "sight",
       "Timeline Sight. The street, coming back to life after the raid — shutters lifting, one by one.",
       "Chicago goes on. It always goes on. That is the part the squad never understands.",
       (-1500, 0, GROUND, 0)),
    # A4B.7b The Landlady — she wants to know what the men in black took.
    _b("A4B.7b", "A4", "The Landlady",
       "The landlady asks what happened. Answer her, or don't.",
       "TRG_A4_Landlady", "dialogue",
       "The landlady is in the hallway, holding a broom like a weapon. She wants an answer.",
       "She lets you pass. That is all the permission this street ever gives.",
       (0, 400, GROUND, 0)),
    # A4B.7c The Name That Glows — on the copied ledger page, one name
    # glows: the neighbour boy's father. It ties the anchor to the R3
    # rescue quest (the boy in the hallway) and sticks as a micro-ripple.
    _b("A4B.7c", "A4", "The Name That Glows",
       "Timeline Sight: on the copied ledger page, one name glows.",
       "TRG_A4_GlowingName", "sight",
       "Timeline Sight. On the copied page, one name glows — the neighbour boy's father.",
       "The name is on the page now, in the present. The boy from the hallway has a father with a name.",
       (1000, 300, GROUND, 0)),
    # ------------------------------------------- Deepening 2 (Nov 21): A4, +2 beats
    # A4B.7d The Boy's Father — the boy asks about his father, and the
    # name on the copied page is the answer. A real choice, read by
    # the Sight close. The boy keeps the father he remembers either way.
    # A4B.7e The Page, in the Present — the copied page, in the present.
    _b("A4B.7d", "A4", "The Boy's Father",
       "The boy asks about his father. Tell him his father's name is on the page you copied, or say nothing.",
       "TRG_A4_Father", "dialogue",
       "The boy, in the hallway. 'My father. Do you know my father?'",
       "Choice recorded. He keeps the father he remembers — and the name stays on the page, in your bag.",
       (0, 0, GROUND, 0)),
    _b("A4B.7e", "A4", "The Page, in the Present",
       "Timeline Sight: the copied page, in the present — and the name on it, glowing still.",
       "TRG_A4_Present", "sight",
       "Timeline Sight. The copied page, in the present — and the name, glowing still.",
       "The page is in your bag, in the present. The boy knows, or he does not — and the name is still there.",
       (1000, 300, GROUND, 0),
       reads_flags=["a4b_told_boy", "a4b_silent_boy"]),
    # ------------------------------------------- Deepening 3 (Nov 21): A4, +2 beats
    # A4B.7f The Landlady, Again — she is back in the hallway, asking
    # about the boy's father. A real choice, read by the Sight close.
    # A4B.7g The Street, in the Present — the street as it is now.
    _b("A4B.7f", "A4", "The Landlady, Again",
       "The landlady is back in the hallway. Tell her about the boy's father, or say nothing.",
       "TRG_A4_Landlady2", "dialogue",
       "The landlady, back in the hallway, broom in hand. She wants to know about the boy's father.",
       "Choice recorded. She knows the names are what they wanted, or she keeps sweeping, and the page stays in your bag.",
       (0, 400, GROUND, 0)),
    _b("A4B.7g", "A4", "The Street, in the Present",
       "Timeline Sight: the street as it is now — a hundred years gone, and the shutters, still lifting.",
       "TRG_A4_StreetPresent", "sight",
       "Timeline Sight. The street, in the present — a hundred years gone, and the shutters, still lifting.",
       "The street goes on, in the present. She knows, or she does not, and the name is still on the page.",
       (-1500, 0, GROUND, 0),
       reads_flags=["a4c_told_landlady", "a4c_silent_landlady"]),
    # Deepening 4 (Nov 22): A4, +2 beats — the boy, again.
    _b("A4B.7h", "A4", "The Boy, Again",
       "The boy asks if his father is coming home.",
       "TRG_A4_BoyAgain", "dialogue",
       "The boy, in the hallway. He wants to know if his father is coming home.",
       "Choice recorded. He knows the name is on the page, or he keeps waiting at the door.",
       (0, 0, GROUND, 0)),
    _b("A4B.7i", "A4", "The Hallway, in the Present",
       "Timeline Sight: the hallway as it is now — a hundred years gone, and the boy, still waiting.",
       "TRG_A4_HallwayPresent", "sight",
       "Timeline Sight. The hallway, in the present — a hundred years gone, and the boy, still waiting.",
       "The hallway goes on, in the present. He knows, or he does not, and the name is still on the page.",
       (0, 400, GROUND, 0),
       reads_flags=["a4d_told_home", "a4d_silent_home"]),
    # Deepening 5 (Nov 22): A4, +2 beats — the page, in the present.
    _b("A4B.7j", "A4", "The Page, in the Present",
       "The boy asks if the page will bring his father home.",
       "TRG_A4_PagePresent", "dialogue",
       "The boy, in the hallway, holding the page. He wants to know if it will bring his father home.",
       "Choice recorded. He knows the page keeps his father safe, or he keeps waiting at the door.",
       (0, 0, GROUND, 0)),
    _b("A4B.7k", "A4", "The Ledger, in the Present",
       "Timeline Sight: the ledger as it is now — a hundred years gone, and the name, still on the page.",
       "TRG_A4_LedgerPresent", "sight",
       "Timeline Sight. The ledger, in the present — a hundred years gone, and the name, still on the page.",
       "The ledger goes on, in the present. He knows, or he does not, and the name is still on the page.",
       (0, 400, GROUND, 0),
       reads_flags=["a4e_told_page", "a4e_silent_page"]),
    # Deepening 6 (Nov 22): A4, +2 beats — the landlady asks if the
    # name on the page will keep her boy safe, and the name, in the present.
    _b("A4B.7l", "A4", "The Ledger's Last Page",
       "The landlady asks if the name on the page will keep her boy safe.",
       "TRG_A4_LastPage", "dialogue",
       "The landlady, back in the hallway. She wants to know if the name on the page will keep her boy safe.",
       "Choice recorded. She knows the name keeps him safe, or she keeps sweeping, and the page stays in your bag.",
       (0, 0, GROUND, 0)),
    _b("A4B.7m", "A4", "The Name, in the Present",
       "Timeline Sight: the name as it is now — a hundred years gone, and the name, still on the page.",
       "TRG_A4_NamePresent", "sight",
       "Timeline Sight. The name, in the present — a hundred years gone, and the name, still on the page.",
       "The name goes on, in the present. She knows, or she does not, and the page is still in your bag.",
       (-1500, 0, GROUND, 0),
       reads_flags=["a4f_told_safe", "a4f_silent_safe"]),
    _b("A4B.8", "A4", "Return",
       "The portal pulls you home. No ripple — this was only watching.",
       "TRG_A4_Return", "shift",
       "The portal opens. Back to the present.",
       "Back in the present. Chicago is a hundred years gone — the page is still in your bag.",
       (-2200, 0, GROUND, 0)),
]

# chapter -> districts (level builder). Each district is a box volume the
# greybox builder fills with floor / walls / props, in the same shape as
# trials_levels.DISTRICTS.
DISTRICTS = {
    MAP_A2: [
        ("Bodega", (-1400.0, -700.0, 0.0), (-400.0, 700.0, 400.0), "store"),
        ("Street", (-2000.0, -1500.0, 0.0), (-1400.0, 1500.0, 400.0), "street"),
        ("BackRoom", (-1400.0, -1500.0, 0.0), (-400.0, -700.0, 400.0), "room"),
    ],
    MAP_A3: [
        ("House", (200.0, -700.0, 0.0), (1400.0, 700.0, 400.0), "room"),
        ("Garden", (-1800.0, -900.0, 0.0), (-600.0, 900.0, 300.0), "garden"),
        ("Street", (-1800.0, -1500.0, 0.0), (200.0, -900.0, 400.0), "street"),
    ],
    MAP_A4: [
        ("Apartment", (200.0, -700.0, 0.0), (1400.0, 700.0, 400.0), "room"),
        ("Hallway", (-600.0, -500.0, 0.0), (200.0, 500.0, 400.0), "room"),
        ("Street", (-2500.0, -2000.0, 0.0), (-600.0, 2000.0, 400.0), "street"),
        ("Alley", (-2500.0, -2000.0, 0.0), (-600.0, -1200.0, 400.0), "street"),
    ],
}

# trigger id -> (kind, centre, size, beat id, prompt, extra)
TRIGGERS = {
    "TRG_A2_Arrival": ("objective", (-1000, 0, GROUND), (300, 300, 240), "A2B.1", "", {}),
    "TRG_A2_Shop": ("sight", (-1000, 0, GROUND), (400, 400, 240), "A2B.2",
                    "Timeline Sight — the bodega, alive", {"hold": 3.0}),
    "TRG_A2_Flicker1": ("objective", (-1000, 300, GROUND), (240, 240, 240), "A2B.3", "", {}),
    "TRG_A2_Flicker2": ("objective", (-800, -300, GROUND), (240, 240, 240), "A2B.3", "", {}),
    "TRG_A2_Flicker3": ("objective", (-500, 0, GROUND), (240, 240, 240), "A2B.3", "", {}),
    "TRG_A2_Moments": ("puzzle", (-800, 0, GROUND), (300, 300, 240), "A2B.4", "", {"puzzle": "A2B.4"}),
    "TRG_A2_Warn": ("dialogue", (-800, 0, GROUND), (300, 300, 240), "A2B.5", "", {}),
    "TRG_A2_Note": ("hold", (-700, -400, GROUND), (300, 300, 240), "A2B.6",
                    "Leaving the note", {"hold": 3.0}),
    "TRG_A2_Keycard": ("collectible", (-800, 0, GROUND), (300, 300, 240), "A2B.7", "",
                      {"mesh": "Keycard2010"}),
    # Sprint 4: the afternoon, the closing puzzle, the spare key.
    "TRG_A2_Afternoon": ("sight", (-600, 400, GROUND), (400, 400, 240), "A2B.7a",
                         "Timeline Sight — the afternoon, again", {"hold": 3.0}),
    "TRG_A2_Closing": ("puzzle", (-800, 0, GROUND), (300, 300, 240), "A2B.7b", "", {"puzzle": "A2B.7b"}),
    "TRG_A2_SpareKey": ("dialogue", (-800, -300, GROUND), (300, 300, 240), "A2B.7c", "", {}),
    # Deepening 2: the neighbour at the counter, the shop in the present.
    "TRG_A2_Neighbour": ("dialogue", (-800, 300, GROUND), (300, 300, 240), "A2B.7d", "", {}),
    "TRG_A2_Present": ("sight", (-1000, 0, GROUND), (400, 400, 240), "A2B.7e",
                       "Timeline Sight — the shop, in the present", {"hold": 3.0}),
    # Deepening 3: the regular, again, and the counter in the present.
    "TRG_A2_Regular": ("dialogue", (-800, 300, GROUND), (300, 300, 240), "A2B.7f", "", {}),
    "TRG_A2_CounterPresent": ("sight", (-1000, 0, GROUND), (400, 400, 240), "A2B.7g",
                              "Timeline Sight — the counter, in the present", {"hold": 3.0}),
    "TRG_A2_Return": ("shift", (-1800, 0, GROUND), (300, 300, 240), "A2B.8", "",
                      {"to": (0, 0, GROUND), "return": True}),
    "TRG_A3_Arrival": ("objective", (800, 0, GROUND), (300, 300, 240), "A3B.1", "", {}),
    "TRG_A3_Robbers": ("stealth", (-1200, 0, GROUND), (400, 400, 240), "A3B.2",
                       "The robbers check the street", {}),
    "TRG_A3_Squad": ("sight", (-600, -400, GROUND), (400, 400, 240), "A3B.3",
                     "Timeline Sight — the squad, arriving", {"hold": 3.0}),
    "TRG_A3_Garden": ("dialogue", (-1500, -600, GROUND), (300, 300, 240), "A3B.4", "", {}),
    "TRG_A3_Sounds": ("puzzle", (-1500, -600, GROUND), (300, 300, 240), "A3B.4a", "", {"puzzle": "A3B.4a"}),
    "TRG_A3_Door": ("hold", (500, 0, GROUND), (300, 300, 240), "A3B.5",
                    "The door — the moment before it opens", {"hold": 3.0}),
    "TRG_A3_Window": ("sight", (800, 400, GROUND), (400, 400, 240), "A3B.6",
                      "Timeline Sight — the window, the shot", {"hold": 3.0}),
    "TRG_A3_Warn": ("sight", (800, 0, GROUND), (400, 400, 240), "A3B.7",
                    "Timeline Sight — reach for her", {"hold": 2.0}),
    # Sprint 4: the garden after, two more flickers, the ambulance.
    "TRG_A3_GardenAfter": ("sight", (-600, -400, GROUND), (400, 400, 240), "A3B.6a",
                           "Timeline Sight — Rivers, leaving the garden", {"hold": 3.0}),
    "TRG_A3_Flicker1": ("objective", (800, 400, GROUND), (240, 240, 240), "A3B.6b", "", {}),
    "TRG_A3_Flicker2": ("objective", (-1200, 0, GROUND), (240, 240, 240), "A3B.6b", "", {}),
    "TRG_A3_Ambulance": ("hold", (-1200, -1200, GROUND), (300, 300, 240), "A3B.6c",
                         "The ambulance, arriving too late", {"hold": 3.0}),
    # Deepening 2: the neighbour at the fence, the street in the present.
    "TRG_A3_Fence": ("dialogue", (-1500, -600, GROUND), (300, 300, 240), "A3B.6d", "", {}),
    "TRG_A3_Present": ("sight", (-1200, 0, GROUND), (400, 400, 240), "A3B.6e",
                       "Timeline Sight — the street, in the present", {"hold": 3.0}),
    # Deepening 3: the neighbour's light, and the house in the present.
    "TRG_A3_Light": ("dialogue", (-1500, -600, GROUND), (300, 300, 240), "A3B.6f", "", {}),
    "TRG_A3_HousePresent": ("sight", (800, 400, GROUND), (400, 400, 240), "A3B.6g",
                            "Timeline Sight — the house, in the present", {"hold": 3.0}),
    "TRG_A3_Return": ("shift", (-1800, 600, GROUND), (300, 300, 240), "A3B.8", "",
                      {"to": (0, 0, GROUND), "return": True}),
    "TRG_A4_Arrival": ("objective", (800, 0, GROUND), (300, 300, 240), "A4B.1", "", {}),
    "TRG_A4_Hallway": ("stealth", (0, 0, GROUND), (400, 400, 240), "A4B.2",
                        "The neighbours watch the street", {}),
    "TRG_A4_Raid": ("sight", (800, 0, GROUND), (400, 400, 240), "A4B.3",
                    "Timeline Sight — the raid, an hour ago", {"hold": 3.0}),
    "TRG_A4_Photo": ("collectible", (1000, 300, GROUND), (300, 300, 240), "A4B.4", "",
                    {"mesh": "PhotoChicago"}),
    "TRG_A4_File": ("puzzle", (1000, 300, GROUND), (300, 300, 240), "A4B.5", "", {"puzzle": "A4B.5"}),
    "TRG_A4_Boy": ("dialogue", (0, 0, GROUND), (300, 300, 240), "A4B.6", "", {}),
    "TRG_A4_Ledger": ("hold", (1000, 300, GROUND), (300, 300, 240), "A4B.7",
                      "Copying the ledger page", {"hold": 3.0}),
    # Sprint 4: the street after, the landlady, the glowing name.
    "TRG_A4_StreetAfter": ("sight", (-1500, 0, GROUND), (400, 400, 240), "A4B.7a",
                           "Timeline Sight — the street, after the raid", {"hold": 3.0}),
    "TRG_A4_Landlady": ("dialogue", (0, 400, GROUND), (300, 300, 240), "A4B.7b", "", {}),
    "TRG_A4_GlowingName": ("sight", (1000, 300, GROUND), (400, 400, 240), "A4B.7c",
                           "Timeline Sight — the name that glows", {"hold": 3.0}),
    # Deepening 2: the boy's father, the page in the present.
    "TRG_A4_Father": ("dialogue", (0, 0, GROUND), (300, 300, 240), "A4B.7d", "", {}),
    "TRG_A4_Present": ("sight", (1000, 300, GROUND), (400, 400, 240), "A4B.7e",
                       "Timeline Sight — the page, in the present", {"hold": 3.0}),
    # Deepening 3: the landlady, again, and the street in the present.
    "TRG_A4_Landlady2": ("dialogue", (0, 400, GROUND), (300, 300, 240), "A4B.7f", "", {}),
    "TRG_A4_StreetPresent": ("sight", (-1500, 0, GROUND), (400, 400, 240), "A4B.7g",
                             "Timeline Sight — the street, in the present", {"hold": 3.0}),
    # Deepening 4 (Nov 22): 6 new triggers, one per new beat.
    "TRG_A2_ShutterDown": ("dialogue", (-800, 300, GROUND), (300, 300, 240), "A2B.7h", "", {}),
    "TRG_A2_BodegaPresent": ("sight", (-1000, 0, GROUND), (400, 400, 240), "A2B.7i",
                            "Timeline Sight — the bodega, in the present", {"hold": 3.0}),
    "TRG_A3_PorchLight": ("dialogue", (-1500, -600, GROUND), (300, 300, 240), "A3B.6h", "", {}),
    "TRG_A3_GardenPresent": ("sight", (-600, -400, GROUND), (400, 400, 240), "A3B.6i",
                            "Timeline Sight — the garden, in the present", {"hold": 3.0}),
    "TRG_A4_BoyAgain": ("dialogue", (0, 0, GROUND), (300, 300, 240), "A4B.7h", "", {}),
    "TRG_A4_HallwayPresent": ("sight", (0, 400, GROUND), (400, 400, 240), "A4B.7i",
                             "Timeline Sight — the hallway, in the present", {"hold": 3.0}),
    # Deepening 5 (Nov 22): 6 new triggers, one per new beat.
    "TRG_A2_LastLoaf": ("dialogue", (-800, 300, GROUND), (300, 300, 240), "A2B.7j", "", {}),
    "TRG_A2_ShopPresent": ("sight", (-1000, 0, GROUND), (400, 400, 240), "A2B.7k",
                            "Timeline Sight — the shop, in the present", {"hold": 3.0}),
    "TRG_A3_FourthWarning": ("dialogue", (-1500, -600, GROUND), (300, 300, 240), "A3B.6j", "", {}),
    "TRG_A3_StreetPresent": ("sight", (-600, -400, GROUND), (400, 400, 240), "A3B.6k",
                            "Timeline Sight — the street, in the present", {"hold": 3.0}),
    "TRG_A4_PagePresent": ("dialogue", (0, 0, GROUND), (300, 300, 240), "A4B.7j", "", {}),
    "TRG_A4_LedgerPresent": ("sight", (0, 400, GROUND), (400, 400, 240), "A4B.7k",
                             "Timeline Sight — the ledger, in the present", {"hold": 3.0}),
    # Deepening 6 (Nov 22): 6 new triggers, one per new beat.
    "TRG_A2_BoyCounter": ("dialogue", (-1000, 0, GROUND), (300, 300, 240), "A2B.7l", "", {}),
    "TRG_A2_CounterGone": ("sight", (-1800, 0, GROUND), (400, 400, 240), "A2B.7m",
                            "Timeline Sight — the question, on the counter", {"hold": 3.0}),
    "TRG_A3_FifthWarning": ("dialogue", (-1500, -600, GROUND), (300, 300, 240), "A3B.6l", "", {}),
    "TRG_A3_DoorPresent": ("sight", (-1200, 0, GROUND), (400, 400, 240), "A3B.6m",
                            "Timeline Sight — the door, in the present", {"hold": 3.0}),
    "TRG_A4_LastPage": ("dialogue", (0, 0, GROUND), (300, 300, 240), "A4B.7l", "", {}),
    "TRG_A4_NamePresent": ("sight", (-1500, 0, GROUND), (400, 400, 240), "A4B.7m",
                             "Timeline Sight — the name, in the present", {"hold": 3.0}),
    "TRG_A4_Return": ("shift", (-2200, 0, GROUND), (300, 300, 240), "A4B.8", "",
                      {"to": (0, 0, GROUND), "return": True}),
}

# beat id -> [(trigger id, label)] for checklist beats.
CHECKLIST = {
    "A2B.3": [("TRG_A2_Flicker1", "The door, later tonight"),
              ("TRG_A2_Flicker2", "The shelf, emptied"),
              ("TRG_A2_Flicker3", "The counter, where he stood")],
    # Sprint 4: the robbery night, in two more pieces.
    "A3B.6b": [("TRG_A3_Flicker1", "The squad's radio, crackling"),
               ("TRG_A3_Flicker2", "The getaway car, idling")],
}

# beat id -> [(tag, text, response), ...] — the same flat shape as
# trials_beats.DIALOGUE / quest_beats.DIALOGUE, order tag_text_response.
# The speaker / scene line lives in the beat's on_start, not here.
DIALOGUE = {
    "A2B.5": [
        ("warn", "Warn him — tell him about tonight.",
         "You say it. He looks up, straight through you — and keeps stacking shelves."),
        ("stay_silent", "Say nothing. Watch him work.",
         "You say nothing. He hums, the same tune he always hummed."),
    ],
    "A3B.4": [
        ("watch", "Just watch. Nothing here can be changed.",
         "You watch. The squad does not enter. Rivers is waiting — for what?"),
        ("leave", "Step back. There is nothing for you here.",
         "You step back into the garden. The night goes on without you."),
    ],
    "A4B.6": [
        ("truth", "Tell him the truth — they took the ledger.",
         "He nods, like that explains it. It doesn't. He goes back inside."),
        ("comfort", "Tell him it will be all right.",
         "He does not believe you. But he goes back inside anyway."),
    ],
    # Sprint 4: the spare key (a real choice — take it or leave it), and
    # the landlady (tone-only, like A4B.6).
    "A2B.7c": [
        ("take", "Take the spare key from under the mat.",
         "The key is in your pocket. In the present, it is still there — a shop that no longer exists, and a key that still opens it."),
        ("leave", "Leave the key where it is.",
         "The key stays under the mat. Some things are better left where he left them."),
    ],
    "A4B.7b": [
        ("truth", "Tell her the truth — the squad took the ledger.",
         "She nods, slowly. 'They take the paper. They always take the paper.'"),
        ("reassure", "Tell her the family will be all right.",
         "She does not believe you. But she lets you pass, which is the same thing, tonight."),
    ],
    # Deepening 2 (Nov 21): one real choice per anchor, before the
    # return — the flag is read by the anchor's Sight close (.e),
    # never by a ripple. The chapter stays observation-only.
    "A2B.7d": [
        ("tell_him", "Tell him the truth: your dad closes the shop tonight, and he does not come back.",
         "The neighbour: 'Then I will come back tomorrow, and he will be here. He is always here.' (Flag: a2b_told_neighbour)"),
        ("lie_to_him", "Lie to him. Say your dad is out back, and the shop is fine.",
         "He believes you. He buys his bread and leaves, and the shop is still standing — for now. (Flag: a2b_lied_neighbour)"),
    ],
    "A3B.6d": [
        ("warn_her", "Warn her: stay inside tonight. Do not open the door.",
         "The neighbour: 'Inside? It is a quiet street. Nothing ever happens here.' (Flag: a3b_warned_neighbour)"),
        ("stay_silent", "Stay silent. She is already inside, and the night does not change.",
         "She goes back inside. The night goes on exactly as it always did. (Flag: a3b_silent_neighbour)"),
    ],
    "A4B.7d": [
        ("tell_him", "Tell him: his father's name is on the page you copied.",
         "He nods, like that explains it. It does not. He goes back inside. (Flag: a4b_told_boy)"),
        ("say_nothing", "Say nothing. Let him keep the father he remembers.",
         "He goes back inside, and the name stays on the page, in your bag. (Flag: a4b_silent_boy)"),
    ],
    # Deepening 3 (Nov 21): one real choice per anchor, before the
    # return — the flag is read by the anchor's Sight close (.g),
    # never by a ripple. The chapter stays observation-only.
    "A2B.7f": [
        ("tell_him", "Tell him the truth: your dad closes the shop tonight, and the key in your pocket is the last thing he ever locked.",
         "The regular: 'Then I will keep the bread, and come back tomorrow anyway. He is always here.' (Flag: a2c_told_regular)"),
        ("lie_to_him", "Lie to him. Say your dad is out back, and the shop is fine, and the bread is fresh.",
         "He believes you, buys his bread, and leaves, and the shop is still standing, for now. (Flag: a2c_lied_regular)"),
    ],
    "A3B.6f": [
        ("warn_her", "Warn her again: stay inside tonight, and do not open the door to anyone.",
         "The neighbour: 'Inside? It is a quiet street. Nothing ever happens here.' (Flag: a3c_warned_again)"),
        ("stay_silent", "Stay silent. The light is on, and the night does not change, whatever you say.",
         "She goes back inside, and the light stays on, and the night goes on exactly as it always did. (Flag: a3c_silent_again)"),
    ],
    "A4B.7f": [
        ("tell_her", "Tell her: the boy's father is on the page you copied, and the squad took the ledger for the names.",
         "The landlady: 'Then the names are what they wanted. They always want the names.' (Flag: a4c_told_landlady)"),
        ("say_nothing", "Say nothing. Let her sweep the hallway, and the boy keep the father he remembers.",
         "She sweeps the hallway, and the boy goes back inside, and the name stays on the page, in your bag. (Flag: a4c_silent_landlady)"),
    ],
    # Anchors deepening 4 (Nov 22): three morning-after dialogues — the
    # shutter, the porch light, the boy again. Every option sets a real
    # flag the present remembers; none changes the anchor, and the
    # warning in A3 still cannot stick.
    "A2B.7h": [
        ("tell_him", "Tell him your dad pulled it down for the last time.",
         "The regular: 'Then it never went back up. I will remember that.' (Flag: a2d_told_shutter)"),
        ("lie_to_him", "Lie to him.",
         "You lie, and the regular says the shutter has been half-down since the night it happened. (Flag: a2d_lied_shutter)"),
    ],
    "A3B.6h": [
        ("warn_her", "Warn her a third time.",
         "The neighbour: 'Then I will lock the door, and keep the light on.' (Flag: a3d_warned_third)"),
        ("stay_silent", "Stay silent.",
         "You stay silent, and the porch light stays on. (Flag: a3d_silent_third)"),
    ],
    "A4B.7h": [
        ("tell_him", "Tell him the name is on the page.",
         "The boy: 'Then the page keeps my father safe. He is coming home.' (Flag: a4d_told_home)"),
        ("say_nothing", "Say nothing.",
         "You say nothing, and the boy keeps waiting at the door. (Flag: a4d_silent_home)"),
    ],
    # Anchors deepening 5 (Nov 22): three morning-after dialogues — the
    # last loaf, the fourth warning, the page in the present. Every
    # option sets a real flag the present remembers; none changes the
    # anchor, and the warning in A3 still cannot stick.
    "A2B.7j": [
        ("tell_him", "Tell him it is the last loaf.",
         "The regular: 'Then the bread is the last loaf, and I will remember it.' (Flag: a2e_told_loaf)"),
        ("lie_to_him", "Lie to him.",
         "You lie, and the regular says the bread has smelled warm since the morning it happened. (Flag: a2e_lied_loaf)"),
    ],
    "A3B.6j": [
        ("warn_her", "Warn her a fourth time.",
         "The neighbour: 'Then I will lock the door a fourth time, and keep the light on.' (Flag: a3e_warned_fourth)"),
        ("stay_silent", "Stay silent.",
         "You stay silent, and the porch light stays on. (Flag: a3e_silent_fourth)"),
    ],
    # Deepening 6 (Nov 22): 3 new dialogue choices, each a real flag.
    "A2B.7l": [
        ("tell_him", "Tell him yes, the shop will still be here tomorrow.",
         "The boy: 'Then it will still be here tomorrow. Good.' (Flag: a2f_told_boy)"),
        ("say_nothing", "Say nothing.",
         "You say nothing, and the boy goes back to stacking the shelves, the question still on the counter. (Flag: a2f_silent_boy)"),
    ],
    "A3B.6l": [
        ("warn_her", "Warn her a fifth time.",
         "The neighbour: 'Then I will lock the door a fifth time, and keep the light on.' (Flag: a3f_warned_fifth)"),
        ("stay_silent", "Stay silent.",
         "You stay silent, and the porch light stays on. (Flag: a3f_silent_fifth)"),
    ],
    "A4B.7l": [
        ("tell_her", "Tell her yes, the name will keep him safe.",
         "The landlady: 'Then the name keeps him safe, and I will keep sweeping.' (Flag: a4f_told_safe)"),
        ("say_nothing", "Say nothing.",
         "You say nothing, and the landlady goes back to her broom, the question still in the hallway. (Flag: a4f_silent_safe)"),
    ],
    "A4B.7j": [
        ("tell_him", "Tell him yes, the page will bring his father home.",
         "The boy: 'Then the page will bring my father home.' (Flag: a4e_told_page)"),
        ("say_nothing", "Say nothing.",
         "You say nothing, and the boy keeps waiting at the door. (Flag: a4e_silent_page)"),
    ],
}


# beat id -> effects the director applies on completion.
#   micro_ripple: (anchor, action) in time_travel.MICRO_RIPPLES —
#                 the small thing that sticks in the present.
#   flag:         a plain shared-state flag to set.
#   fixed_point:  a time_travel.FIXED_POINTS id — touching it snaps
#                 Josh back with +25 headache (A3B.7, by design).
BEAT_EFFECTS = {
    "A2B.6": {"micro_ripple": ("A2", "leave_note")},
    "A2B.7": {"micro_ripple": ("A2", "take_keycard"), "flag": "keycard_2010"},
    "A3B.7": {"fixed_point": "isabella_death"},
    "A4B.4": {"flag": "echo_chicago_photo"},
    "A4B.7": {"micro_ripple": ("A4", "copy_ledger")},
    # Sprint 4: the glowing name sticks — the copied page now names the
    # neighbour boy's father (a fact in the present, not a state move).
    "A4B.7c": {"micro_ripple": ("A4", "read_name")},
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
