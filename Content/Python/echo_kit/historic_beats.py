"""Historic time-travel side quests — H1-H5 (Hunter, Nov 21, 2026, voice call).

Hunter asked for the game to be longer, with playable time travel into
the past where Josh can save historic figures the Death Squad is trying
to kill — e.g. ancient China — with ripples back in the present. He
approved it explicitly ("Yeah, no, I definitely want to do it. Go
right ahead with that. Build, build, build.").

This OVERRIDES the design doc's old rule that Mongolia 1100s / Germany
1939 were visions only. The override is Hunter's, and it is recorded
here, not silently applied: the old rule is quoted in
Docs/historic-quests-plan.md and marked superseded by his Nov 21 call.

The five quests (all optional, unlocked by the field rig in ch. 13b,
played as Josh, each ~30-45 minutes):

    H1  105 CE, Luoyang — Cai Lun, paper. The Squad tries to kill him
        before he presents paper to Emperor He. Save him, and paper
        survives differently: the Lakemont library's oldest paper is
        dated 105 CE.
    H2  1478, Florence — Lorenzo de' Medici. The Pazzi conspiracy in
        the Duomo; the Squad is backing the assassins. Save Lorenzo.
        (Giuliano dies anyway — history, not the Squad, takes him;
        that death is reported, never staged or playable.)
    H3  1867, Kyoto — Sakamoto Ryoma. The night of his assassination
        at the Omiya inn; the Squad is with the assassins. Save him.
    H4  c. 2650 BCE, Saqqara — Imhotep. The Squad tries to kill the
        architect before Djoser's step pyramid rises. Save him.
    H5  212 BCE, Syracuse — Archimedes. A Roman soldier, egged on by
        a Squad agent, is about to kill him over his circles. Save him.

The rules, kept from the anchors (anchors_beats.py):
    - A historic figure is NOT a fixed point. Saving one is allowed:
      it makes a MICRO-RIPPLE (time_travel.MICRO_RIPPLES), a fact that
      changes in the present, never a macro state move. No quest moves
      the S-ladder, none sets gs.chapter (Josh stays on 13b), and the
      return shift hands back to ch. 13b on L_Josh_FAR.
    - The fixed points still bite: isabella_death, cortaz_death,
      capone_erasure, khan_erasure, ava_death, rivers_suicide. None of
      the five figures is in FIXED_POINTS (the validator checks that).
    - The Khan child killing stays a non-playable flash (J08.4) — no
      historic quest touches it, and no quest targets a child.
    - No school gunfight is playable, here or anywhere.
    - Each quest has ONE real save choice (dialogue, beat .5): intervene
      directly — the Squad sees your face (flag squad_knows_josh) — or
      distract them and slip away unseen (flag squad_blind). Both save
      the figure; the choice is how, and what the Squad learns about you.
    - The figures are real historical adults, depicted respectfully:
      the quests are about the attempt on them, which the player
      prevents. What is invented here is the Squad's involvement and
      Josh's presence — flagged as invented in the plan doc, never
      presented as history.

Pure data, no `unreal` import, in the same shape as anchors_beats.py
so historic_runtime.py can run them with the same trigger kinds:
    objective / hold / checklist / dialogue / sight / collectible
    shift        return to the present ({"return": True}).
    stealth      a Detection zone (combat.py)
    puzzle       a PuzzleSession (puzzles.py): D.link / D.place / D.pick

Quest registry (HISTORIC_QUESTS) is the same shape as quests.py QUESTS
so it can be appended to quests.py in one step. It lives HERE, not in
quests.py, because the NPC-AI tranche is editing quests.py in the same
working tree (Nov 21) — appending there now would collide with its
in-flight work. See Docs/historic-quests-plan.md § "Registration".
"""

GROUND = 120.0

MAP_H1 = "L_Historic_China105"
MAP_H2 = "L_Historic_Florence1478"
MAP_H3 = "L_Historic_Kyoto1867"
MAP_H4 = "L_Historic_Egypt2650"
MAP_H5 = "L_Historic_Syracuse212"

MAP_BOUNDS = {
    MAP_H1: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_H2: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_H3: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_H4: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_H5: (-2500.0, 2500.0, -2000.0, 2000.0, 0.0, 900.0),
}

# chapter -> (map, timeline state on entry, play as, unlock)
# The entry state is S3, the present Josh travels FROM — the era is the
# map, not a state the player arrives in (same convention as anchors).
CHAPTERS = {
    "H1": (MAP_H1, "S3", "Josh"),
    "H2": (MAP_H2, "S3", "Josh"),
    "H3": (MAP_H3, "S3", "Josh"),
    "H4": (MAP_H4, "S3", "Josh"),
    "H5": (MAP_H5, "S3", "Josh"),
}

# chapter -> Josh chapter the quest returns to (all five return to
# ch. 13b, the field-rig chapter that unlocks them).
RETURN_TO = {"H1": "13b", "H2": "13b", "H3": "13b", "H4": "13b", "H5": "13b"}

# The present-day map the return shift teleports to.
RETURN_MAP = "L_Josh_FAR"

# chapter -> (figure, year, place, what the Squad is trying to erase)
FIGURES = {
    "H1": ("Cai Lun", "105 CE", "Luoyang, Han China",
           "paper — the Squad wants the presentation to Emperor He to never happen"),
    "H2": ("Lorenzo de' Medici", "1478", "Florence",
           "the Medici — the Squad is backing the Pazzi assassins in the Duomo"),
    "H3": ("Sakamoto Ryoma", "1867", "Kyoto",
           "the restoration — the Squad is with the assassins at the Omiya inn"),
    "H4": ("Imhotep", "c. 2650 BCE", "Saqqara, Egypt",
           "the step pyramid — the Squad wants the architect dead before it rises"),
    "H5": ("Archimedes", "212 BCE", "Syracuse",
           "the circles — a Roman soldier, egged on by a Squad agent, is about to kill him"),
}

MARKS = {
    MAP_H1: {
        "PlayerStart": (-2200, 0, GROUND, 0),
        "Workshop": (800, 0, GROUND, 0),
        "Vats": (1000, 300, GROUND, 0),
        "Courtyard": (-200, 0, GROUND, 0),
        "Gate": (-1800, 0, GROUND, 0),
    },
    MAP_H2: {
        "PlayerStart": (-2200, 0, GROUND, 0),
        "Duomo": (800, 0, GROUND, 0),
        "Sacristy": (1200, 400, GROUND, 0),
        "Piazza": (-200, 0, GROUND, 0),
        "Alley": (-1800, -800, GROUND, 0),
    },
    MAP_H3: {
        "PlayerStart": (-2200, 0, GROUND, 0),
        "Inn": (800, 0, GROUND, 0),
        "BackDoor": (1200, -400, GROUND, 0),
        "Street": (-200, 0, GROUND, 0),
        "Lantern": (-1800, 600, GROUND, 0),
    },
    MAP_H4: {
        "PlayerStart": (-2200, 0, GROUND, 0),
        "Site": (800, 0, GROUND, 0),
        "Ramp": (1200, 300, GROUND, 0),
        "Camp": (-200, 0, GROUND, 0),
        "Nile": (-1800, 800, GROUND, 0),
    },
    MAP_H5: {
        "PlayerStart": (-2200, 0, GROUND, 0),
        "Courtyard": (800, 0, GROUND, 0),
        "Sand": (1000, 300, GROUND, 0),
        "Street": (-200, 0, GROUND, 0),
        "Wall": (-1800, 0, GROUND, 0),
    },
}


def _b(bid, chapter, name, objective, trigger, mechanic, on_start, on_done, checkpoint):
    return {"id": bid, "chapter": chapter, "map": CHAPTERS[chapter][0],
            "name": name, "objective": objective, "trigger": trigger,
            "mechanic": mechanic, "on_start": on_start, "on_done": on_done,
            "checkpoint": checkpoint}


BEATS = [
    # ------------------------------------------------ H1: Cai Lun, Luoyang 105 CE
    _b("H1B.1", "H1", "Arrival, Luoyang 105",
       "105 CE. Luoyang. Walk to the paper workshop.",
       "TRG_H1_Arrival", "objective",
       "Luoyang, 105 CE. Paper does not exist yet — not in this city, not anywhere.",
       "The workshop is ahead. Cai Lun is inside, and so is the Squad's man.",
       (-2200, 0, GROUND, 0)),
    _b("H1B.2", "H1", "The Workshop",
       "Timeline Sight: the paper, drying on the frames.",
       "TRG_H1_Workshop", "sight",
       "Timeline Sight. Bark, hemp, rags — turned into something that holds words.",
       "He is about to show it to an emperor. The Squad wants that to never happen.",
       (800, 0, GROUND, 0)),
    _b("H1B.3", "H1", "Three Steps",
       "Timeline Sight shows three flickers — the steps of making paper. Find all three.",
       "TRG_H1_Flicker1", "checklist",
       "Three flickers, in the corners of the workshop. The recipe, leaking backwards.",
       "Three steps. Bark, hemp, rag. Paper is a recipe, and recipes can be stolen.",
       (800, 0, GROUND, 0)),
    _b("H1B.4", "H1", "The Recipe",
       "Work out which material goes to which step. Link them.",
       "TRG_H1_Recipe", "puzzle",
       "Link each material to its step (D.link).",
       "The recipe is real. The Squad's man does not know it — that is his weakness.",
       (1000, 300, GROUND, 0)),
    _b("H1B.5", "H1", "Intervene or Distract",
       "The Squad's man moves toward Cai Lun. Stop him — directly, or by distraction.",
       "TRG_H1_Choice", "dialogue",
       "He has a knife under his sleeve. You have seconds. How do you stop him?",
       "It worked. Cai Lun is alive — and the question is what the Squad saw.",
       (800, 0, GROUND, 0)),
    _b("H1B.6", "H1", "The Assassin",
       "Do not be seen. Watch where the Squad's man goes.",
       "TRG_H1_Assassin", "stealth",
       "The Squad's man checks the courtyard — stay out of sight.",
       "He leaves through the gate, empty-handed. He will report that the job failed.",
       (-200, 0, GROUND, 0)),
    _b("H1B.7", "H1", "The Presentation",
       "Hold the paper up as Cai Lun presents it. Do not drop it.",
       "TRG_H1_Presentation", "hold",
       "Hold (3 s): the paper, in the light, while the court watches.",
       "The paper holds. An emperor nods. Somewhere, a library gains a century.",
       (1000, 300, GROUND, 0)),
    # ------------------------------------------- Sprint 4 (deepen): H1, +2 beats
    # H1B.7a The Sample Sheet — take a sheet from the drying frame while
    # the Squad's man is led away. H1B.7b The Inkstone — the Sprint 4
    # H1 choice: give Cai Lun your inkstone, or keep it.
    _b("H1B.7a", "H1", "The Sample Sheet",
       "Take a sample sheet from the drying frame, while the Squad's man is led away.",
       "TRG_H1_Sample", "hold",
       "Hold (3 s): a sample sheet, from the drying frame — while the Squad's man is led away.",
       "The sheet is in your pocket. In the present, the library has a sample of the first paper.",
       (600, -300, GROUND, 0)),
    _b("H1B.7b", "H1", "The Inkstone",
       "Cai Lun signs the presentation. Give him your inkstone, or keep it.",
       "TRG_H1_Inkstone", "dialogue",
       "He reaches for a brush. Your inkstone is in your pocket — worn smooth on one side.",
       "The presentation is signed. What you gave, or kept, is in the present now.",
       (800, 0, GROUND, 0)),
    _b("H1B.8", "H1", "Return",
       "The portal pulls you home. Paper survives — a micro-ripple, not a rewrite.",
       "TRG_H1_Return", "shift",
       "The portal opens. Back to the present.",
       "Back in the present. The Lakemont library's oldest paper is dated 105 CE.",
       (-2200, 0, GROUND, 0)),
    # ------------------------------------------------ H2: Lorenzo de' Medici, Florence 1478
    _b("H2B.1", "H2", "Arrival, Florence 1478",
       "1478. Florence. Walk to the Duomo.",
       "TRG_H2_Arrival", "objective",
       "Florence, 1478. Easter Sunday. The Duomo is full, and the Pazzi are inside it.",
       "The Duomo is ahead. Lorenzo is inside — and so are the assassins.",
       (-2200, 0, GROUND, 0)),
    _b("H2B.2", "H2", "The Duomo",
       "Timeline Sight: the Mass, and the daggers under the cloaks.",
       "TRG_H2_Duomo", "sight",
       "Timeline Sight. A Mass, a bell, and men who are not praying.",
       "The Squad is not here to pray. They are here to make sure the daggers land.",
       (800, 0, GROUND, 0)),
    _b("H2B.3", "H2", "The Conspirators",
       "Timeline Sight shows three flickers — the conspiracy, in pieces. Find all three.",
       "TRG_H2_Flicker1", "checklist",
       "Three flickers, in the Duomo. A dagger, a letter, a bell.",
       "Three pieces. The conspiracy was planned for months — and the Squad joined it late.",
       (800, 0, GROUND, 0)),
    _b("H2B.4", "H2", "Two Brothers",
       "Lorenzo and Giuliano are both here. Warn one of them — you cannot warn both.",
       "TRG_H2_Warn", "dialogue",
       "Two brothers, one warning. Choose who hears it.",
       "The warning lands. History takes the other one anyway — that was never the Squad's doing.",
       (800, 0, GROUND, 0)),
    _b("H2B.5", "H2", "Intervene or Distract",
       "The assassins move. Stop them — directly, or by distraction.",
       "TRG_H2_Choice", "dialogue",
       "The daggers are out. You have seconds. How do you stop them?",
       "Lorenzo is alive, bleeding but alive, in the sacristy. The crowd is screaming.",
       (800, 0, GROUND, 0)),
    _b("H2B.6", "H2", "The Sacristy",
       "Do not be seen. Watch where the assassins go.",
       "TRG_H2_Assassin", "stealth",
       "The assassins check the sacristy door — stay out of sight.",
       "They flee into the piazza. Lorenzo lives. That is the whole job.",
       (1200, 400, GROUND, 0)),
    _b("H2B.7", "H2", "The Medici Coin",
       "Take the coin from the floor. An Echo — an object from an erased timeline.",
       "TRG_H2_Coin", "collectible",
       "The coin, on the Duomo floor. Take it — it is an Echo now.",
       "Coin in your pocket. A Florence that the timeline forgot.",
       (800, 0, GROUND, 0)),
    # ------------------------------------------- Sprint 4 (deepen): H2, +2 beats
    # H2B.7a The Piazza, After — the crowd thinning, the Squad's men
    # melting into it. H2B.7b The Bells — ring the Duomo bells, the
    # signal that Lorenzo lives.
    _b("H2B.7a", "H2", "The Piazza, After",
       "Timeline Sight: the piazza, after — the crowd thinning, the Squad's men melting into it.",
       "TRG_H2_PiazzaAfter", "sight",
       "Timeline Sight. The piazza, after — the crowd thinning, the Squad's men melting into it.",
       "The assassins are gone. The piazza keeps its dead and its living, and does not know which is which yet.",
       (-200, 0, GROUND, 0)),
    _b("H2B.7b", "H2", "The Bells",
       "Ring the Duomo bells — the signal that Lorenzo lives.",
       "TRG_H2_Bells", "hold",
       "Hold (3 s): ring the Duomo bells — the signal that Lorenzo lives.",
       "The bells ring. In the present, the museum rings one on Easter, and nobody knows why.",
       (1200, 400, GROUND, 0)),
    _b("H2B.8", "H2", "Return",
       "The portal pulls you home. Lorenzo lives — a micro-ripple, not a rewrite.",
       "TRG_H2_Return", "shift",
       "The portal opens. Back to the present.",
       "Back in the present. Lakemont's art museum has a Medici wing it never had before.",
       (-2200, 0, GROUND, 0)),
    # ------------------------------------------------ H3: Sakamoto Ryoma, Kyoto 1867
    _b("H3B.1", "H3", "Arrival, Kyoto 1867",
       "1867. Kyoto. Walk to the Omiya inn.",
       "TRG_H3_Arrival", "objective",
       "Kyoto, 1867. Snow, lanterns, and an inn where a man is about to die.",
       "The inn is ahead. Ryoma is inside — and so are the assassins.",
       (-2200, 0, GROUND, 0)),
    _b("H3B.2", "H3", "The Inn",
       "Timeline Sight: Ryoma at the table, writing the future.",
       "TRG_H3_Inn", "sight",
       "Timeline Sight. Ryoma, writing letters about a Japan that does not exist yet.",
       "The letters are the reason the Squad is here. A future, written down, is a target.",
       (800, 0, GROUND, 0)),
    _b("H3B.3", "H3", "Three Flickers",
       "Timeline Sight shows three flickers — the night, in pieces. Find all three.",
       "TRG_H3_Flicker1", "checklist",
       "Three flickers, in the inn. A sword, a letter, a lantern.",
       "Three pieces. The assassins come at night, through the back, when the lanterns are low.",
       (800, 0, GROUND, 0)),
    _b("H3B.4", "H3", "The Escape",
       "Work out Ryoma's escape route. Place the steps in order.",
       "TRG_H3_Escape", "puzzle",
       "Place the 3 escape steps in order (D.place).",
       "The route is real: back door, alley, river. The Squad does not know the alley.",
       (1200, -400, GROUND, 0)),
    _b("H3B.5", "H3", "Intervene or Distract",
       "The assassins move toward the stairs. Stop them — directly, or by distraction.",
       "TRG_H3_Choice", "dialogue",
       "Footsteps on the stairs. You have seconds. How do you stop them?",
       "It worked. Ryoma is out the back door — and the question is what the Squad saw.",
       (800, 0, GROUND, 0)),
    _b("H3B.6", "H3", "The Assassins",
       "Do not be seen. Watch where the assassins go.",
       "TRG_H3_Assassins", "stealth",
       "The assassins check the street — stay out of sight.",
       "They leave through the front, empty-handed. The inn keeps its guest.",
       (-200, 0, GROUND, 0)),
    _b("H3B.7", "H3", "Hold the Door",
       "Hold the back door while Ryoma slips out. Do not let go.",
       "TRG_H3_Door", "hold",
       "Hold (3 s): the back door — Ryoma is on the other side of it.",
       "The door holds. Ryoma is gone into the snow. The letters go with him.",
       (1200, -400, GROUND, 0)),
    # ------------------------------------------- Sprint 4 (deepen): H3, +2 beats
    # H3B.7a The Snow — the assassins searching the street in the snow.
    # H3B.7b The Letter — the Sprint 4 H3 choice: copy Ryoma's letter,
    # or leave it where he wrote it.
    _b("H3B.7a", "H3", "The Snow",
       "Timeline Sight: the snow street — the assassins searching house by house, finding nothing.",
       "TRG_H3_Snow", "sight",
       "Timeline Sight. The snow street — the assassins searching house by house, and finding nothing.",
       "They search the street in the snow. Ryoma is already gone, and the snow covers his tracks.",
       (-200, 0, GROUND, 0)),
    _b("H3B.7b", "H3", "The Letter",
       "Ryoma's letter is on the table. Copy it, or leave it where he wrote it.",
       "TRG_H3_Letter", "dialogue",
       "The letter, half-written, on the table. The ink is still wet.",
       "The letter is decided. In the present, the archive holds what you carried — or what you left.",
       (800, 0, GROUND, 0)),
    _b("H3B.8", "H3", "Return",
       "The portal pulls you home. Ryoma lives — a micro-ripple, not a rewrite.",
       "TRG_H3_Return", "shift",
       "The portal opens. Back to the present.",
       "Back in the present. A letter from Ryoma is in the Lakemont archive.",
       (-2200, 0, GROUND, 0)),
    # ------------------------------------------------ H4: Imhotep, Saqqara c. 2650 BCE
    _b("H4B.1", "H4", "Arrival, Saqqara",
       "c. 2650 BCE. Saqqara. Walk to the building site.",
       "TRG_H4_Arrival", "objective",
       "Saqqara, before the pyramid. Stone, dust, and a building that has never existed before.",
       "The site is ahead. Imhotep is there — and so is the Squad's man.",
       (-2200, 0, GROUND, 0)),
    _b("H4B.2", "H4", "The Site",
       "Timeline Sight: the pyramid, rising in steps no one has built before.",
       "TRG_H4_Site", "sight",
       "Timeline Sight. A pyramid, in steps. Nobody has ever stacked stone like this.",
       "The Squad wants the architect dead before the first step is finished.",
       (800, 0, GROUND, 0)),
    _b("H4B.3", "H4", "Three Flickers",
       "Timeline Sight shows three flickers — the build, in pieces. Find all three.",
       "TRG_H4_Flicker1", "checklist",
       "Three flickers, on the site. A limestone block, a reed plan, a copper chisel.",
       "Three pieces. The plan is a reed drawing — and the Squad wants the man who drew it.",
       (800, 0, GROUND, 0)),
    _b("H4B.4", "H4", "The Architect",
       "Imhotep is at the ramp. Speak to him, or warn the overseer instead.",
       "TRG_H4_Architect", "dialogue",
       "The architect does not look up from his plan. The overseer is watching the gate.",
       "He hears you. Or the overseer does. Either way, the guard doubles.",
       (800, 0, GROUND, 0)),
    _b("H4B.5", "H4", "Intervene or Distract",
       "The Squad's man moves toward the ramp. Stop him — directly, or by distraction.",
       "TRG_H4_Choice", "dialogue",
       "A copper blade, in the dust. You have seconds. How do you stop him?",
       "It worked. Imhotep is alive, still drawing — and the question is what the Squad saw.",
       (800, 0, GROUND, 0)),
    _b("H4B.6", "H4", "The Blade",
       "Do not be seen. Watch where the Squad's man goes.",
       "TRG_H4_Blade", "stealth",
       "The Squad's man checks the camp — stay out of sight.",
       "He leaves toward the Nile, empty-handed. The site keeps its architect.",
       (-200, 0, GROUND, 0)),
    _b("H4B.7", "H4", "The Plan",
       "Work out which plan the Squad was after. Pick it.",
       "TRG_H4_Plan", "puzzle",
       "Pick the right plan (D.pick).",
       "The step plan. Not the tomb, not the temple — the steps. That is what they wanted to erase.",
       (1200, 300, GROUND, 0)),
    # ------------------------------------------- Sprint 4 (deepen): H4, +2 beats
    # H4B.7a The Workers — the doubled guard marching the Squad's man
    # off the site. H4B.7b The Chisel — pick up the copper chisel he
    # dropped.
    _b("H4B.7a", "H4", "The Workers",
       "Timeline Sight: the work gang, at the ramp — the doubled guard marching the Squad's man off the site.",
       "TRG_H4_Workers", "sight",
       "Timeline Sight. The work gang, at the ramp — the overseer's doubled guard marching the Squad's man off the site.",
       "The guard marches him to the Nile road. The workers go back to the stone, as if nothing happened. Something did.",
       (600, -300, GROUND, 0)),
    _b("H4B.7b", "H4", "The Chisel",
       "Pick up the copper chisel the Squad's man dropped.",
       "TRG_H4_Chisel", "hold",
       "Hold (3 s): the copper chisel, dropped in the dust.",
       "The chisel is in your pocket. In the present, it is in the Lakemont museum, labelled wrong.",
       (1200, 300, GROUND, 0)),
    _b("H4B.8", "H4", "Return",
       "The portal pulls you home. Imhotep lives — a micro-ripple, not a rewrite.",
       "TRG_H4_Return", "shift",
       "The portal opens. Back to the present.",
       "Back in the present. The step-pyramid plan is in the Lakemont museum.",
       (-2200, 0, GROUND, 0)),
    # ------------------------------------------------ H5: Archimedes, Syracuse 212 BCE
    _b("H5B.1", "H5", "Arrival, Syracuse 212 BCE",
       "212 BCE. Syracuse. Walk to the courtyard.",
       "TRG_H5_Arrival", "objective",
       "Syracuse, 212 BCE. The city has fallen. A soldier is walking toward an old man.",
       "The courtyard is ahead. Archimedes is in it — and so is the soldier.",
       (-2200, 0, GROUND, 0)),
    _b("H5B.2", "H5", "The Courtyard",
       "Timeline Sight: Archimedes, drawing circles in the sand.",
       "TRG_H5_Courtyard", "sight",
       "Timeline Sight. An old man, drawing circles, while his city burns.",
       "The Squad's agent is beside the soldier, talking. The soldier is listening.",
       (800, 0, GROUND, 0)),
    _b("H5B.3", "H5", "Three Flickers",
       "Timeline Sight shows three flickers — the morning, in pieces. Find all three.",
       "TRG_H5_Flicker1", "checklist",
       "Three flickers, in the courtyard. A circle, a lever, a mirror.",
       "Three pieces. The soldier comes at noon, when the sun is high and the mirrors are bright.",
       (800, 0, GROUND, 0)),
    _b("H5B.4", "H5", "The Circles",
       "Archimedes does not look up. Speak to him, or leave him to his circles.",
       "TRG_H5_Circles", "dialogue",
       "'Do not disturb my circles.' He says it without looking up. He is right, and he is wrong.",
       "He nods, once, without looking up. That is all the thanks you get. It is enough.",
       (1000, 300, GROUND, 0)),
    _b("H5B.5", "H5", "Intervene or Distract",
       "The soldier raises his sword. Stop him — directly, or by distraction.",
       "TRG_H5_Choice", "dialogue",
       "The sword is up. You have seconds. How do you stop him?",
       "It worked. Archimedes is alive, still drawing — and the question is what the Squad saw.",
       (800, 0, GROUND, 0)),
    _b("H5B.6", "H5", "The Soldier",
       "Do not be seen. Watch where the soldier goes.",
       "TRG_H5_Soldier", "stealth",
       "The soldier checks the street — stay out of sight.",
       "He leaves toward the wall, sword down. The courtyard keeps its old man.",
       (-200, 0, GROUND, 0)),
    _b("H5B.7", "H5", "The Mirror",
       "Take the bronze mirror from the courtyard. An Echo — an object from an erased timeline.",
       "TRG_H5_Mirror", "collectible",
       "The mirror, on the ground. Take it — it is an Echo now.",
       "Mirror in your pocket. A Syracuse that the timeline forgot.",
       (800, 0, GROUND, 0)),
    # ------------------------------------------- Sprint 4 (deepen): H5, +2 beats
    # H5B.7a The City, After — the soldier reporting a failure to the
    # Squad agent. H5B.7b The Rubbing — the Sprint 4 H5 choice: take a
    # rubbing of the circles, or leave them untouched.
    _b("H5B.7a", "H5", "The City, After",
       "Timeline Sight: the street, after — the soldier reporting to the Squad agent, and the agent shaking his head.",
       "TRG_H5_CityAfter", "sight",
       "Timeline Sight. The street, after — the soldier reporting to the Squad agent, and the agent shaking his head.",
       "The soldier reports a failure. The agent does not shout. That is worse — it means he is already planning the next one.",
       (-200, 0, GROUND, 0)),
    _b("H5B.7b", "H5", "The Rubbing",
       "The circles are in the sand. Take a rubbing of them, or leave them untouched.",
       "TRG_H5_Rubbing", "dialogue",
       "The circles, in the sand, unbroken. Paper and charcoal, or nothing at all.",
       "The circles are decided. In the present, the library holds what you carried — or what you left.",
       (1000, 300, GROUND, 0)),
    _b("H5B.8", "H5", "Return",
       "The portal pulls you home. Archimedes lives — a micro-ripple, not a rewrite.",
       "TRG_H5_Return", "shift",
       "The portal opens. Back to the present.",
       "Back in the present. Archimedes' circle diagram is in the Lakemont library.",
       (-2200, 0, GROUND, 0)),
]

# chapter -> districts (level builder). Same shape as anchors_beats.DISTRICTS.
DISTRICTS = {
    MAP_H1: [
        ("Workshop", (200.0, -700.0, 0.0), (1400.0, 700.0, 400.0), "room"),
        ("Courtyard", (-600.0, -900.0, 0.0), (200.0, 900.0, 300.0), "garden"),
        ("Street", (-2500.0, -2000.0, 0.0), (-600.0, 2000.0, 400.0), "street"),
    ],
    MAP_H2: [
        ("Duomo", (200.0, -700.0, 0.0), (1400.0, 700.0, 400.0), "room"),
        ("Piazza", (-600.0, -900.0, 0.0), (200.0, 900.0, 300.0), "garden"),
        ("Street", (-2500.0, -2000.0, 0.0), (-600.0, 2000.0, 400.0), "street"),
    ],
    MAP_H3: [
        ("Inn", (200.0, -700.0, 0.0), (1400.0, 700.0, 400.0), "room"),
        ("Alley", (-600.0, -900.0, 0.0), (200.0, 900.0, 300.0), "garden"),
        ("Street", (-2500.0, -2000.0, 0.0), (-600.0, 2000.0, 400.0), "street"),
    ],
    MAP_H4: [
        ("Site", (200.0, -700.0, 0.0), (1400.0, 700.0, 400.0), "room"),
        ("Camp", (-600.0, -900.0, 0.0), (200.0, 900.0, 300.0), "garden"),
        ("Street", (-2500.0, -2000.0, 0.0), (-600.0, 2000.0, 400.0), "street"),
    ],
    MAP_H5: [
        ("Courtyard", (200.0, -700.0, 0.0), (1400.0, 700.0, 400.0), "room"),
        ("Garden", (-600.0, -900.0, 0.0), (200.0, 900.0, 300.0), "garden"),
        ("Street", (-2500.0, -2000.0, 0.0), (-600.0, 2000.0, 400.0), "street"),
    ],
}

# trigger id -> (kind, centre, size, beat id, prompt, extra)
TRIGGERS = {
    "TRG_H1_Arrival": ("objective", (800, 0, GROUND), (300, 300, 240), "H1B.1", "", {}),
    "TRG_H1_Workshop": ("sight", (800, 0, GROUND), (400, 400, 240), "H1B.2",
                        "Timeline Sight — the paper, drying", {"hold": 3.0}),
    "TRG_H1_Flicker1": ("objective", (1000, 300, GROUND), (240, 240, 240), "H1B.3", "", {}),
    "TRG_H1_Flicker2": ("objective", (600, -300, GROUND), (240, 240, 240), "H1B.3", "", {}),
    "TRG_H1_Flicker3": ("objective", (1200, 0, GROUND), (240, 240, 240), "H1B.3", "", {}),
    "TRG_H1_Recipe": ("puzzle", (1000, 300, GROUND), (300, 300, 240), "H1B.4", "", {"puzzle": "H1B.4"}),
    "TRG_H1_Choice": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H1B.5", "", {}),
    "TRG_H1_Assassin": ("stealth", (-200, 0, GROUND), (400, 400, 240), "H1B.6",
                        "The Squad's man checks the courtyard", {}),
    "TRG_H1_Presentation": ("hold", (1000, 300, GROUND), (300, 300, 240), "H1B.7",
                            "The paper, in the light", {"hold": 3.0}),
    # Sprint 4: the sample sheet, the inkstone.
    "TRG_H1_Sample": ("hold", (600, -300, GROUND), (300, 300, 240), "H1B.7a",
                      "A sample sheet, from the drying frame", {"hold": 3.0}),
    "TRG_H1_Inkstone": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H1B.7b", "", {}),
    "TRG_H1_Return": ("shift", (-2200, 0, GROUND), (300, 300, 240), "H1B.8", "",
                      {"to": (0, 0, GROUND), "return": True}),
    "TRG_H2_Arrival": ("objective", (800, 0, GROUND), (300, 300, 240), "H2B.1", "", {}),
    "TRG_H2_Duomo": ("sight", (800, 0, GROUND), (400, 400, 240), "H2B.2",
                     "Timeline Sight — the Mass, and the daggers", {"hold": 3.0}),
    "TRG_H2_Flicker1": ("objective", (1000, 300, GROUND), (240, 240, 240), "H2B.3", "", {}),
    "TRG_H2_Flicker2": ("objective", (600, -300, GROUND), (240, 240, 240), "H2B.3", "", {}),
    "TRG_H2_Flicker3": ("objective", (1200, 0, GROUND), (240, 240, 240), "H2B.3", "", {}),
    "TRG_H2_Warn": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H2B.4", "", {}),
    "TRG_H2_Choice": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H2B.5", "", {}),
    "TRG_H2_Assassin": ("stealth", (1200, 400, GROUND), (400, 400, 240), "H2B.6",
                        "The assassins check the sacristy door", {}),
    "TRG_H2_Coin": ("collectible", (800, 0, GROUND), (300, 300, 240), "H2B.7", "",
                    {"mesh": "MediciCoin"}),
    # Sprint 4: the piazza after, the bells.
    "TRG_H2_PiazzaAfter": ("sight", (-200, 0, GROUND), (400, 400, 240), "H2B.7a",
                           "Timeline Sight — the piazza, after", {"hold": 3.0}),
    "TRG_H2_Bells": ("hold", (1200, 400, GROUND), (300, 300, 240), "H2B.7b",
                     "Ring the Duomo bells", {"hold": 3.0}),
    "TRG_H2_Return": ("shift", (-2200, 0, GROUND), (300, 300, 240), "H2B.8", "",
                      {"to": (0, 0, GROUND), "return": True}),
    "TRG_H3_Arrival": ("objective", (800, 0, GROUND), (300, 300, 240), "H3B.1", "", {}),
    "TRG_H3_Inn": ("sight", (800, 0, GROUND), (400, 400, 240), "H3B.2",
                   "Timeline Sight — Ryoma, writing the future", {"hold": 3.0}),
    "TRG_H3_Flicker1": ("objective", (1000, 300, GROUND), (240, 240, 240), "H3B.3", "", {}),
    "TRG_H3_Flicker2": ("objective", (600, -300, GROUND), (240, 240, 240), "H3B.3", "", {}),
    "TRG_H3_Flicker3": ("objective", (1200, 0, GROUND), (240, 240, 240), "H3B.3", "", {}),
    "TRG_H3_Escape": ("puzzle", (1200, -400, GROUND), (300, 300, 240), "H3B.4", "", {"puzzle": "H3B.4"}),
    "TRG_H3_Choice": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H3B.5", "", {}),
    "TRG_H3_Assassins": ("stealth", (-200, 0, GROUND), (400, 400, 240), "H3B.6",
                         "The assassins check the street", {}),
    "TRG_H3_Door": ("hold", (1200, -400, GROUND), (300, 300, 240), "H3B.7",
                    "The back door — Ryoma is on the other side", {"hold": 3.0}),
    # Sprint 4: the snow, the letter.
    "TRG_H3_Snow": ("sight", (-200, 0, GROUND), (400, 400, 240), "H3B.7a",
                    "Timeline Sight — the snow street", {"hold": 3.0}),
    "TRG_H3_Letter": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H3B.7b", "", {}),
    "TRG_H3_Return": ("shift", (-2200, 0, GROUND), (300, 300, 240), "H3B.8", "",
                      {"to": (0, 0, GROUND), "return": True}),
    "TRG_H4_Arrival": ("objective", (800, 0, GROUND), (300, 300, 240), "H4B.1", "", {}),
    "TRG_H4_Site": ("sight", (800, 0, GROUND), (400, 400, 240), "H4B.2",
                    "Timeline Sight — the pyramid, rising in steps", {"hold": 3.0}),
    "TRG_H4_Flicker1": ("objective", (1000, 300, GROUND), (240, 240, 240), "H4B.3", "", {}),
    "TRG_H4_Flicker2": ("objective", (600, -300, GROUND), (240, 240, 240), "H4B.3", "", {}),
    "TRG_H4_Flicker3": ("objective", (1200, 0, GROUND), (240, 240, 240), "H4B.3", "", {}),
    "TRG_H4_Architect": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H4B.4", "", {}),
    "TRG_H4_Choice": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H4B.5", "", {}),
    "TRG_H4_Blade": ("stealth", (-200, 0, GROUND), (400, 400, 240), "H4B.6",
                     "The Squad's man checks the camp", {}),
    "TRG_H4_Plan": ("puzzle", (1200, 300, GROUND), (300, 300, 240), "H4B.7", "", {"puzzle": "H4B.7"}),
    # Sprint 4: the workers, the chisel.
    "TRG_H4_Workers": ("sight", (600, -300, GROUND), (400, 400, 240), "H4B.7a",
                       "Timeline Sight — the work gang, at the ramp", {"hold": 3.0}),
    "TRG_H4_Chisel": ("hold", (1200, 300, GROUND), (300, 300, 240), "H4B.7b",
                      "The copper chisel, dropped in the dust", {"hold": 3.0}),
    "TRG_H4_Return": ("shift", (-2200, 0, GROUND), (300, 300, 240), "H4B.8", "",
                      {"to": (0, 0, GROUND), "return": True}),
    "TRG_H5_Arrival": ("objective", (800, 0, GROUND), (300, 300, 240), "H5B.1", "", {}),
    "TRG_H5_Courtyard": ("sight", (800, 0, GROUND), (400, 400, 240), "H5B.2",
                         "Timeline Sight — the circles, in the sand", {"hold": 3.0}),
    "TRG_H5_Flicker1": ("objective", (1000, 300, GROUND), (240, 240, 240), "H5B.3", "", {}),
    "TRG_H5_Flicker2": ("objective", (600, -300, GROUND), (240, 240, 240), "H5B.3", "", {}),
    "TRG_H5_Flicker3": ("objective", (1200, 0, GROUND), (240, 240, 240), "H5B.3", "", {}),
    "TRG_H5_Circles": ("dialogue", (1000, 300, GROUND), (300, 300, 240), "H5B.4", "", {}),
    "TRG_H5_Choice": ("dialogue", (800, 0, GROUND), (300, 300, 240), "H5B.5", "", {}),
    "TRG_H5_Soldier": ("stealth", (-200, 0, GROUND), (400, 400, 240), "H5B.6",
                       "The soldier checks the street", {}),
    "TRG_H5_Mirror": ("collectible", (800, 0, GROUND), (300, 300, 240), "H5B.7", "",
                      {"mesh": "BronzeMirror"}),
    # Sprint 4: the city after, the rubbing.
    "TRG_H5_CityAfter": ("sight", (-200, 0, GROUND), (400, 400, 240), "H5B.7a",
                         "Timeline Sight — the street, after", {"hold": 3.0}),
    "TRG_H5_Rubbing": ("dialogue", (1000, 300, GROUND), (300, 300, 240), "H5B.7b", "", {}),
    "TRG_H5_Return": ("shift", (-2200, 0, GROUND), (300, 300, 240), "H5B.8", "",
                      {"to": (0, 0, GROUND), "return": True}),
}

# beat id -> [(trigger id, label)] for checklist beats.
CHECKLIST = {
    "H1B.3": [("TRG_H1_Flicker1", "The bark, soaking"),
              ("TRG_H1_Flicker2", "The hemp, beaten"),
              ("TRG_H1_Flicker3", "The rag, pressed")],
    "H2B.3": [("TRG_H2_Flicker1", "A dagger, under a cloak"),
              ("TRG_H2_Flicker2", "A letter, naming the day"),
              ("TRG_H2_Flicker3", "A bell, that will not ring")],
    "H3B.3": [("TRG_H3_Flicker1", "A sword, by the stairs"),
              ("TRG_H3_Flicker2", "A letter, half-written"),
              ("TRG_H3_Flicker3", "A lantern, burning low")],
    "H4B.3": [("TRG_H4_Flicker1", "A limestone block, cut"),
              ("TRG_H4_Flicker2", "A reed plan, drawn"),
              ("TRG_H4_Flicker3", "A copper chisel, worn")],
    "H5B.3": [("TRG_H5_Flicker1", "A circle, in the sand"),
              ("TRG_H5_Flicker2", "A lever, by the wall"),
              ("TRG_H5_Flicker3", "A mirror, catching the sun")],
}

# beat id -> [(tag, text, response), ...] — flat (tag, text, response),
# same shape as anchors_beats.DIALOGUE / trials_beats.DIALOGUE.
DIALOGUE = {
    "H1B.5": [
        ("intervene", "Step in front of Cai Lun — face the Squad's man.",
         "You step between them. He sees your face — and he will remember it."),
        ("distract", "Knock over the ink and the vats — make a mess, not a fight.",
         "Ink everywhere. The court is shouting. Cai Lun slips away in the confusion."),
    ],
    "H2B.4": [
        ("warn_lorenzo", "Warn Lorenzo — he is the one the Squad wants.",
         "You warn him. He listens — and he lives. That was the job."),
        ("warn_giuliano", "Warn Giuliano — he is standing closer.",
         "You warn him. He nods — and history takes him anyway. That was never the Squad's doing."),
    ],
    "H2B.5": [
        ("intervene", "Step between Lorenzo and the daggers.",
         "You step in. A dagger grazes you — and the assassins see your face."),
        ("distract", "Shout fire and pull the bell rope — scatter the crowd.",
         "The bell rings. The crowd surges. Lorenzo is pulled into the sacristy."),
    ],
    "H3B.5": [
        ("intervene", "Block the stairs — face the assassins.",
         "You block the stairs. They see your face — and they will remember it."),
        ("distract", "Knock over the lanterns — smoke and shouting, not a fight.",
         "Smoke fills the inn. Ryoma slips out the back in the confusion."),
    ],
    "H4B.4": [
        ("speak_imhotep", "Speak to Imhotep — tell him someone wants him dead.",
         "He looks up from his plan, once. 'Then the plan must outlive me,' he says."),
        ("warn_overseer", "Warn the overseer — double the guard at the gate.",
         "The overseer doubles the guard. Imhotep does not look up. The guard is enough."),
    ],
    "H4B.5": [
        ("intervene", "Step between Imhotep and the blade.",
         "You step in. He sees your face — and he will remember it."),
        ("distract", "Tip the limestone block — a crash, a dust cloud, no fight.",
         "Stone crashes. Dust fills the site. Imhotep walks away in the confusion."),
    ],
    "H5B.4": [
        ("talk_circles", "Speak to him — tell him the soldier is coming.",
         "'Do not disturb my circles,' he says. Then, quieter: 'Thank you.'"),
        ("leave_him", "Say nothing. Let him finish his circles.",
         "You say nothing. He draws, and the sand holds his circles a little longer."),
    ],
    "H5B.5": [
        ("intervene", "Step between Archimedes and the sword.",
         "You step in. The soldier sees your face — and he hesitates."),
        ("distract", "Throw the mirror — catch the sun in the soldier's eyes.",
         "The sun flashes off the bronze. The soldier blinks — and the moment passes."),
    ],
    # Sprint 4: the three missing smaller choices — H1's inkstone, H3's
    # letter, H5's rubbing. (H2 and H4 already had one each: H2B.4, H4B.4.)
    "H1B.7b": [
        ("give", "Give Cai Lun your inkstone — he signs the presentation with it.",
         "He signs with your inkstone. In the present, it sits in the Lakemont library."),
        ("keep", "Keep the inkstone. He has his own.",
         "He signs with his own brush. The inkstone stays yours — and stays out of history."),
    ],
    "H3B.7b": [
        ("copy", "Copy Ryoma's letter — take the copy with you.",
         "The copy is in your pocket. In the present, the archive has two letters from Ryoma, not one."),
        ("leave", "Leave the letter where it is. It is his, not yours.",
         "The letter stays on the table. Some futures you carry, and some you leave where they were written."),
    ],
    "H5B.7b": [
        ("rub", "Take a rubbing of the circles — press paper to the sand.",
         "The rubbing is in your pocket. In the present, the library has Archimedes' circles, drawn twice."),
        ("leave", "Leave the circles untouched. They are his.",
         "The circles stay in the sand. The tide of history will take them — but not today, and not by you."),
    ],
}


# beat id -> effects the director applies on completion.
#   micro_ripple: (anchor, action) in time_travel.MICRO_RIPPLES.
#   flag:         a plain shared-state flag to set.
BEAT_EFFECTS = {
    "H1B.8": {"micro_ripple": ("H1", "save_cai_lun")},
    "H2B.7": {"flag": "echo_medici_coin"},
    "H2B.8": {"micro_ripple": ("H2", "save_lorenzo")},
    "H3B.8": {"micro_ripple": ("H3", "save_ryoma")},
    "H4B.8": {"micro_ripple": ("H4", "save_imhotep")},
    "H5B.7": {"flag": "echo_archimedes_mirror"},
    "H5B.8": {"micro_ripple": ("H5", "save_archimedes")},
    # Sprint 4: the new hold beats stick small facts in the present.
    # The three new dialogue choices set their flags through
    # dialogue.CHOICE_EFFECTS (deepen4.py), not here.
    "H1B.7a": {"micro_ripple": ("H1", "take_sample")},
    "H2B.7b": {"micro_ripple": ("H2", "ring_bells")},
    "H4B.7b": {"micro_ripple": ("H4", "keep_chisel")},
}


# ------------------------------------------------------------------ Quest registry
# Same shape as quests.py QUESTS, so it can be appended there in one
# step once the NPC-AI tranche's in-flight quests.py edit lands.
# (See the module docstring — do NOT edit quests.py from this pass.)
HISTORIC_QUESTS = [
    {"id": "Q_HIST_CHINA", "chain": "Historic", "name": "Paper, 105 CE",
     "giver": "Field rig, ch. 13b — Luoyang, Han China", "available_in": ["S3", "S3a", "S4"],
     "summary": "The Death Squad wants Cai Lun dead before he shows paper to Emperor He. "
                "Go back to Luoyang, 105 CE, and save him.",
     "objectives": ["Learn the paper recipe (3 steps)",
                    "Stop the Squad's man — intervene, or distract him",
                    "See the presentation through"],
     "reward": "Micro-ripple: the Lakemont library's oldest paper is dated 105 CE",
     "expires_note": "Never erased — the past is outside the timeline."},
    {"id": "Q_HIST_FLORENCE", "chain": "Historic", "name": "The Duomo, 1478",
     "giver": "Field rig, ch. 13b — Florence", "available_in": ["S3", "S3a", "S4"],
     "summary": "The Pazzi conspiracy, Easter Sunday, with the Death Squad backing the "
                "assassins. Save Lorenzo de' Medici in the Duomo.",
     "objectives": ["Read the conspiracy (3 flickers)",
                    "Warn one brother — you cannot warn both",
                    "Get Lorenzo to the sacristy alive"],
     "reward": "Micro-ripple: Lakemont's art museum has a Medici wing",
     "expires_note": "Never erased — the past is outside the timeline."},
    {"id": "Q_HIST_KYOTO", "chain": "Historic", "name": "The Inn, 1867",
     "giver": "Field rig, ch. 13b — Kyoto", "available_in": ["S3", "S3a", "S4"],
     "summary": "Sakamoto Ryoma is about to be assassinated at the Omiya inn, and the "
                "Death Squad is with the assassins. Get him out the back door.",
     "objectives": ["Work out the escape route (3 steps, in order)",
                    "Stop the assassins on the stairs",
                    "Hold the back door while Ryoma slips out"],
     "reward": "Micro-ripple: a letter from Ryoma is in the Lakemont archive",
     "expires_note": "Never erased — the past is outside the timeline."},
    {"id": "Q_HIST_EGYPT", "chain": "Historic", "name": "The First Pyramid",
     "giver": "Field rig, ch. 13b — Saqqara", "available_in": ["S3", "S3a", "S4"],
     "summary": "The Death Squad wants Imhotep dead before Djoser's step pyramid rises. "
                "Save the architect at Saqqara.",
     "objectives": ["Speak to Imhotep, or warn the overseer",
                    "Stop the Squad's man at the ramp",
                    "Pick the plan they were after"],
     "reward": "Micro-ripple: the step-pyramid plan is in the Lakemont museum",
     "expires_note": "Never erased — the past is outside the timeline."},
    {"id": "Q_HIST_SYRACUSE", "chain": "Historic", "name": "The Circles, 212 BCE",
     "giver": "Field rig, ch. 13b — Syracuse", "available_in": ["S3", "S3a", "S4"],
     "summary": "A Roman soldier, egged on by a Squad agent, is about to kill Archimedes "
                "over his circles. Save him in the courtyard.",
     "objectives": ["Read the morning (3 flickers)",
                    "Stop the soldier — intervene, or distract him",
                    "Take the bronze mirror (Echo)"],
     "reward": "Micro-ripple: Archimedes' circle diagram is in the Lakemont library",
     "expires_note": "Never erased — the past is outside the timeline."},
]

# ------------------------------------------------------------------ Patrols
# Squad agents / locals who walk while the quest runs. Kept here (not
# in patrols.py) because the NPC-AI tranche owns patrols.py right now;
# historic_runtime.py builds PT.Patrol objects from these specs directly.
# Waypoints reuse trigger centres, so patrols and beats cannot drift.
HISTORIC_PATROLS = {
    "historic_h1_agent": {"mode": "pingpong", "speed": 100.0, "pause": 2.0,
                          "waypoints": [(-200, 0, 120), (800, 0, 120)]},
    "historic_h1_cailun": {"mode": "loop", "speed": 60.0, "pause": 3.0,
                           "waypoints": [(800, 0, 120), (1000, 300, 120), (600, -300, 120)]},
    "historic_h2_assassin": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                             "waypoints": [(800, 0, 120), (1200, 400, 120)]},
    "historic_h2_lorenzo": {"mode": "loop", "speed": 70.0, "pause": 2.0,
                            "waypoints": [(800, 0, 120), (1000, 300, 120)]},
    "historic_h3_assassin": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                             "waypoints": [(800, 0, 120), (-200, 0, 120)]},
    "historic_h3_ryoma": {"mode": "loop", "speed": 60.0, "pause": 3.0,
                          "waypoints": [(800, 0, 120), (1200, -400, 120)]},
    "historic_h4_agent": {"mode": "pingpong", "speed": 100.0, "pause": 2.0,
                          "waypoints": [(-200, 0, 120), (800, 0, 120)]},
    "historic_h4_imhotep": {"mode": "loop", "speed": 60.0, "pause": 3.0,
                            "waypoints": [(800, 0, 120), (1200, 300, 120), (600, -300, 120)]},
    "historic_h5_soldier": {"mode": "pingpong", "speed": 100.0, "pause": 2.0,
                            "waypoints": [(800, 0, 120), (-200, 0, 120)]},
    "historic_h5_archimedes": {"mode": "loop", "speed": 50.0, "pause": 4.0,
                               "waypoints": [(1000, 300, 120), (800, 0, 120)]},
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
