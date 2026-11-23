"""Hub ambient life — random encounters + ambient NPCs. Pure data, no
`unreal` import.

The design doc says the hub is wide-linear, not a GTA sandbox: no
map full of icons, no repeatable activities, no filler. So the hub's
ambient life is small and story-first: eighteen encounters, each a short
conversation or moment that tells a piece of what a ripple changed,
each tied to the timeline states it exists in, each firing at most
once per state (a repeat visit in the same state has nothing new to
say — the encounter says so and walks away).

    ENCOUNTERS   id, name, district, states, NPC, where, the lines,
                 and the outcome (a flag in the shared GameState, or
                 nothing — most encounters are just a conversation).
    AMBIENT_NPCS roster: who stands where, which patrol they walk,
                 which states they exist in, and their one line.
    EncounterSession  pure: which encounters are available in this
                 state, trigger one, record it (once per state).

Encounters never give FAR trust (trust is quest-only, quests.py),
never rewrite the timeline, and never touch a fixed point. An
encounter's NPC is a hub mannequin: the four new ones (Tip Caller,
Guide, Vendor, Busker) have patrol specs in patrols.py; their
mannequins are a laptop step in hub_levels.NPCS (see Docs/qa-playtest.md).
"""
from . import patrols as PT
from . import timeline as TL

# Hub districts, from hub_levels.DISTRICTS (labels only — the geometry
# lives there, so the two can never drift except by name).
DISTRICTS = ("Riverside", "Downtown", "Harbor", "South", "GhostLab")

# id, name, district, states, npc, centre (x, y, z), lines, outcome flag or None.
ENCOUNTERS = [
    {"id": "ENC_VENDOR", "name": "The Corner Vendor", "district": "Riverside",
     "states": ["S0", "S1", "S1a", "S1b", "S5"],
     "npc": "Vendor", "centre": (-1500, 1300, 120),
     "lines": ["Vendor: \"Paper? Cigarettes? I have yesterday's Ledger.\"",
               "Vendor: \"The lab down the street? Trucks at night. Nobody asks.\""],
     "outcome": "vendor_tip", "once_per_state": True,
     "note": "He sells the Ledger and a rumour about the Riverside lab."},
    {"id": "ENC_BUSKER", "name": "The Busker", "district": "Downtown",
     "states": ["S0", "S1", "S5"],
     "npc": "Busker", "centre": (1000, 2500, 120),
     "lines": ["The busker plays the same three chords. The plaza listens, or it does not.",
               "Busker: \"Play it again? In this city, everything plays again.\""],
     "outcome": "busker_heard", "once_per_state": True,
     "note": "Music, not a quest. He is gone in the torn states — the plaza is empty then."},
    {"id": "ENC_NEWSBOY", "name": "The Paper Boy", "district": "Riverside",
     "states": ["S0", "S1"],
     "npc": "Newsboy", "centre": (-1000, 2500, 120),
     "lines": ["Paper Boy: \"Ledger! Rivers unveils the Echo! Three million orders!\"",
               "Paper Boy: \"You want the one about the robbery? That one costs extra.\""],
     "outcome": None, "once_per_state": True,
     "note": "The Ledger front page for the state, sold out loud."},
    {"id": "ENC_RATION", "name": "The Ration Line", "district": "Downtown",
     "states": ["S3", "S3a"],
     "npc": "Ration Clerk", "centre": (1500, 500, 120),
     "lines": ["The ration line moves one person at a time. Nobody talks. Everybody watches the checkpoint.",
               "Ration Clerk: \"One bag per family. Next.\""],
     "outcome": "ration_line_seen", "once_per_state": True,
     "note": "Martial law, queued. The line is the state, standing still."},
    {"id": "ENC_PROTESTER", "name": "The Old Protester", "district": "Downtown",
     "states": ["S3"],
     "npc": "Protester1", "centre": (2150, 450, 120),
     "lines": ["Old Protester: \"I marched before the wall went up. I will march after it comes down.\"",
               "Old Protester: \"You look like someone who remembers the city before.\""],
     "outcome": "old_protester_met", "once_per_state": True,
     "note": "He is at the wall in S3. In S4 the plaza is empty — he is in the Erased log's story, not a quest."},
    {"id": "ENC_SURVIVOR", "name": "The Woman at the Window", "district": "Riverside",
     "states": ["S2", "S2a"],
     "npc": "Survivor", "centre": (-2000, 2000, 120),
     "lines": ["A woman watches from a ruined window. She does not come down. She does not have to.",
               "Woman: \"My husband is in the basement. He has been in the basement for three days.\""],
     "outcome": "window_woman_seen", "once_per_state": True,
     "note": "A Fracture survivor who will not be rescued — she is waiting for her husband, not for you."},
    {"id": "ENC_GUARD_CHAT", "name": "The Tired Guard", "district": "Downtown",
     "states": ["S4"],
     "npc": "Guard", "centre": (2000, 2500, 120),
     "lines": ["The guard leans on the barrier like it is the only thing holding him up.",
               "Guard: \"The spiders do the watching now. I just stand here.\""],
     "outcome": "tired_guard_met", "once_per_state": True,
     "note": "Lockdown, from the other side of the barrier. He is tired, not cruel."},
    {"id": "ENC_RECRUITER", "name": "The Recruiter", "district": "Harbor",
     "states": ["S3", "S3a"],
     "npc": "FARContact", "centre": (-2000, -500, 120),
     "lines": ["Recruiter: \"You look like someone who has lost something to them.\"",
               "Recruiter: \"The basement is always open. The march is always coming.\""],
     "outcome": "recruiter_met", "once_per_state": True,
     "note": "A doorway into the F.A.R., not a quest. The quests are the commitment; this is the invitation."},
    {"id": "ENC_DOG", "name": "The Stray Dog", "district": "Riverside",
     "states": ["S0", "S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a", "S4", "S5"],
     "npc": "Stray Dog", "centre": (500, 1000, 120),
     "lines": ["A stray dog follows you for a block, then loses interest. It has survived every timeline so far.",
               "The dog sits. It has seen you before — in another timeline, or this one."],
     "outcome": "stray_dog", "once_per_state": True,
     "note": "The one NPC in every state. The dog does not change. That is the point."},
    {"id": "ENC_CHAPLAIN", "name": "The Chaplain", "district": "Harbor",
     "states": ["S2"],
     "npc": "Chaplain", "centre": (-1000, -2000, 120),
     "lines": ["The chaplain hands out blankets in the shelter. He does not ask who you are.",
               "Chaplain: \"I bury the dead in every timeline. The names change. The work does not.\""],
     "outcome": "chaplain_met", "once_per_state": True,
     "note": "Fracture, from the shelter. He is the only person in Lakemont who is not surprised."},
    # H11-H15 sprint: eight more encounters, each reacting to what the
    # historic saves put in the present — a Gutenberg page, a 1936 paper,
    # a rose diagram, a bus seat, a trajectory sheet. Same rules as the
    # first ten: once per state, no quest, no timeline move.
    {"id": "ENC_LIBRARIAN", "name": "The Librarian", "district": "Riverside",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Librarian", "centre": (-1200, 1800, 120),
     "lines": ["The librarian does not look up. \"We have a Gutenberg page now. It arrived a hundred years late, and nobody can explain it.\"",
               "\"And a paper from 1936, about a machine that can be any machine. The shelves keep growing backwards.\""],
     "outcome": "librarian_met", "once_per_state": True,
     "note": "The library keeps the historic saves. She files them, and does not ask where they came from."},
    {"id": "ENC_ARCHIVIST", "name": "The Archivist", "district": "Downtown",
     "states": ["S1", "S1a", "S1b"],
     "npc": "Archivist", "centre": (800, 1200, 120),
     "lines": ["The archivist taps a folder. \"Every time the world changes, the paper changes with it. I just file it.\"",
               "\"If you see a letter that was never written, bring it here. I have a drawer for those.\""],
     "outcome": "archivist_met", "once_per_state": True,
     "note": "The archive is where the micro-ripples land on paper."},
    {"id": "ENC_FERRYMAN", "name": "The Ferryman", "district": "Harbor",
     "states": ["S0", "S1", "S5"],
     "npc": "Ferryman", "centre": (-1500, -1500, 120),
     "lines": ["The ferryman counts the tide. \"The river remembers every boat, even the ones that never sailed.\"",
               "\"You look like a man who has been somewhere. The river charges the same either way.\""],
     "outcome": "ferryman_met", "once_per_state": True,
     "note": "The river is the one road the timeline cannot move."},
    {"id": "ENC_STUDENT", "name": "The Student", "district": "Downtown",
     "states": ["S0", "S1", "S5"],
     "npc": "Student", "centre": (1200, 1800, 120),
     "lines": ["The student is reading a paper about a machine that can be any machine. \"It was written in 1936,\" she says. \"Before the machine existed.\"",
               "\"My professor says it is impossible. My professor has not read it.\""],
     "outcome": "student_met", "once_per_state": True,
     "note": "She is reading Turing's paper, a hundred years early, and she knows it."},
    {"id": "ENC_NURSE", "name": "The Ward Nurse", "district": "Harbor",
     "states": ["S2", "S2a"],
     "npc": "Nurse", "centre": (-1800, -1200, 120),
     "lines": ["The nurse is washing her hands for the third time. \"The ward is quiet tonight. Quiet is good. Quiet means nobody died.\"",
               "\"There is a lamp in the window now, in the old ward. Nobody put it there. It burns anyway.\""],
     "outcome": "nurse_met", "once_per_state": True,
     "note": "Fracture, from the ward. The lamp is Nightingale's, and nobody in Lakemont knows why."},
    {"id": "ENC_SMITH", "name": "The Smith", "district": "South",
     "states": ["S0", "S1"],
     "npc": "Smith", "centre": (1800, -1800, 120),
     "lines": ["The smith wipes his hands on his apron. \"Type, they say. Little metal letters. The press will put us all out of work, or save us.\"",
               "\"Bring me a broken letter and I will cast you a new one. Metal remembers its shape.\""],
     "outcome": "smith_met", "once_per_state": True,
     "note": "He casts type, and he has heard about Mainz, and he does not believe it yet."},
    {"id": "ENC_TEACHER", "name": "The Teacher", "district": "Riverside",
     "states": ["S4", "S5"],
     "npc": "Teacher", "centre": (-800, 2200, 120),
     "lines": ["The teacher is writing on the board in careful chalk. \"A woman stayed in her seat, in Montgomery, in 1955. That is the whole lesson.\"",
               "\"And a woman counted the dead in Scutari, honestly, and the numbers changed the world. Write that down.\""],
     "outcome": "teacher_met", "once_per_state": True,
     "note": "She teaches the historic saves as history, because in her timeline they are."},
    {"id": "ENC_LISTENER", "name": "The Radio Listener", "district": "South",
     "states": ["S3", "S3a"],
     "npc": "Listener", "centre": (2200, -2200, 120),
     "lines": ["The listener has his ear to the radio, volume low. \"They say a man flew around the Earth today. The numbers were checked by hand.\"",
               "\"By a woman, they say. By hand. I like that. Machines are fine, but a hand that checks is better.\""],
     "outcome": "radio_listener_met", "once_per_state": True,
     "note": "Friendship 7, heard on the radio in the torn states — the numbers were Katherine Johnson's."},
    # H16-H20 sprint: eight more encounters, each reacting to what the
    # new historic saves put in the present — an ellipse, a fossil, a
    # finch, a prism, a lantern. Same rules as the first twenty-six:
    # once per state, no quest, no timeline move.
    {"id": "ENC_ASTRONOMER", "name": "The Astronomer", "district": "Riverside",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Astronomer", "centre": (-1000, 2000, 120),
     "lines": ["The astronomer is looking at the sky through a small brass telescope. \"Mars,\" he says. \"It does not move in a circle. It never did.\"",
               "\"A man in Prague wrote it down four hundred years ago. The heavens are not perfect circles, and the book says so.\""],
     "outcome": "astronomer_met", "once_per_state": True,
     "note": "Kepler's ellipse, read in the present sky — Mars moves on it."},
    {"id": "ENC_FOSSIL_HUNTER", "name": "The Fossil Hunter", "district": "Harbor",
     "states": ["S1", "S1a", "S1b"],
     "npc": "Fossil Hunter", "centre": (-1600, -1000, 120),
     "lines": ["The fossil hunter turns a stone over in her hands. \"The cliffs give up their dead,\" she says. \"You only have to know where to look.\"",
               "\"A woman in Lyme Regis found a sea dragon, whole. Twenty-four years old. The men missed it.\""],
     "outcome": "fossil_hunter_met", "once_per_state": True,
     "note": "Anning's plesiosaur, remembered on the shore — she found what the men missed."},
    {"id": "ENC_NATURALIST", "name": "The Naturalist", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Naturalist", "centre": (-600, 1600, 120),
     "lines": ["The naturalist is watching the finches at the feeder. \"Look at the beaks,\" he says. \"Each one fits its food. That is the whole argument.\"",
               "\"A man spent twenty years on it, then sold out the first printing in a day.\""],
     "outcome": "naturalist_met", "once_per_state": True,
     "note": "Darwin's finches, at a Lakemont feeder — the beaks are the argument."},
    {"id": "ENC_OPTICIAN", "name": "The Optician", "district": "Downtown",
     "states": ["S0", "S1", "S5"],
     "npc": "Optician", "centre": (1000, 1400, 120),
     "lines": ["The optician holds a prism up to the light. \"White light goes in,\" he says, \"and colour comes out. One law, for the apple and the Moon.\"",
               "\"A man in Cambridge wrote it down, and a friend had to talk him into printing it.\""],
     "outcome": "optician_met", "once_per_state": True,
     "note": "Newton's prism, in a shop window — one law, for Earth and sky."},
    {"id": "ENC_RIVERWOMAN", "name": "The Riverwoman", "district": "Harbor",
     "states": ["S2", "S2a", "S3", "S3a"],
     "npc": "Riverwoman", "centre": (-1200, -2200, 120),
     "lines": ["The riverwoman keeps a shuttered lantern by her door. \"The river carried them out,\" she says. \"More than seven hundred, in one night.\"",
               "\"She scouted it herself, and the boats came in on her lantern. The raid was hers.\""],
     "outcome": "riverwoman_met", "once_per_state": True,
     "note": "Tubman's lantern, kept by the river — the night the river carried them out."},
    {"id": "ENC_PRINTER2", "name": "The Second Pressman", "district": "Harbor",
     "states": ["S3", "S3a"],
     "npc": "Pressman", "centre": (-1900, -400, 120),
     "lines": ["The second pressman is setting type by hand. \"One letter at a time,\" he says. \"That is how a book is made. That is how a world is made.\"",
               "\"Gutenberg did it in Mainz. Kepler did it in Prague. Somebody has to set the type.\""],
     "outcome": "pressman2_met", "once_per_state": True,
     "note": "The press, again — from Mainz to Prague, one letter at a time."},
    {"id": "ENC_MUSEUM_GUARD", "name": "The Museum Guard", "district": "Downtown",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Guard", "centre": (1600, 1000, 120),
     "lines": ["The museum guard stands by the skeleton. \"Long neck, four flippers,\" he says. \"Dug out of a cliff by a woman who was not supposed to be looking.\"",
               "\"And a lantern, over there, from a river. People keep leaving flowers by it.\""],
     "outcome": "museum_guard_met", "once_per_state": True,
     "note": "The museum keeps the saves — the plesiosaur and the lantern, side by side."},
    {"id": "ENC_SCHOOLBOY", "name": "The Schoolboy", "district": "Downtown",
     "states": ["S0", "S1", "S5"],
     "npc": "Schoolboy", "centre": (600, 2000, 120),
     "lines": ["The schoolboy is reading a book about the planets. \"Mars goes round in an ellipse,\" he says. \"My teacher says Kepler proved it.\"",
               "\"And the Moon falls, too. It falls around the Earth, forever. My teacher says Newton proved that.\""],
     "outcome": "schoolboy_met", "once_per_state": True,
     "note": "He reads the saves as schoolwork, because in his timeline they are."},
    # H21-H25 sprint: eight more encounters, each reacting to what the
    # new historic saves put in the present — a book, a ratio, a vial,
    # a grass blade, a manuscript. Same rules as the first forty-two:
    # once per state, no quest, no timeline move, no FAR trust.
    {"id": "ENC_STARGAZER", "name": "The Stargazer", "district": "Riverside",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Stargazer", "centre": (-1400, 1800, 120),
     "lines": ["The stargazer is turning a brass astrolabe in her hands. \"The Earth moves,\" she says. \"A canon in Frombork wrote it down, and the Church took four hundred years to agree.\"",
               "\"He died the year the book came out. He held the first copy in his hands, and then he was gone.\""],
     "outcome": "stargazer_met", "once_per_state": True,
     "note": "Copernicus's book, read in the present sky — the Earth moves."},
    {"id": "ENC_SEED_KEEPER", "name": "The Seed Keeper", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Seed Keeper", "centre": (-400, 1200, 120),
     "lines": ["The seed keeper is sorting peas into two piles, tall and short. \"Three to one,\" she says. \"Count them yourself, if you do not believe me.\"",
               "\"A monk in Brno counted them in their thousands. The hidden ones are still there, in the next generation.\""],
     "outcome": "seed_keeper_met", "once_per_state": True,
     "note": "Mendel's peas, kept in a Lakemont garden — three to one."},
    {"id": "ENC_GARDEN_MONK", "name": "The Garden Monk", "district": "Riverside",
     "states": ["S3", "S3a"],
     "npc": "Monk", "centre": (-900, -600, 120),
     "lines": ["The garden monk is watering a pea bed, slowly. \"He read the paper to a room of naturalists,\" he says. \"Nobody understood it. It took thirty-five years.\"",
               "\"The notebook survived. The ratio survived. The men who ignored it did not.\""],
     "outcome": "garden_monk_met", "once_per_state": True,
     "note": "Mendel's notebook, remembered in a monastery garden — the ratio survived."},
    {"id": "ENC_LAB_ASSISTANT", "name": "The Lab Assistant", "district": "Downtown",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Lab Assistant", "centre": (1400, 800, 120),
     "lines": ["The lab assistant is labelling vials in careful handwriting. \"Fourteen days dried,\" she says. \"The weakest dose first. That is the whole trick.\"",
               "\"A boy was bitten by a rabid dog, and a chemist in Paris said: try it on him. It worked.\""],
     "outcome": "lab_assistant_met", "once_per_state": True,
     "note": "Pasteur's vial, labelled in the present — the weakest dose first."},
    {"id": "ENC_FIELD_RESEARCHER", "name": "The Field Researcher", "district": "Harbor",
     "states": ["S0", "S1", "S5"],
     "npc": "Field Researcher", "centre": (-1800, 1400, 120),
     "lines": ["The field researcher is watching the gulls over the harbor. \"A chimpanzee stripped a blade of grass,\" she says. \"That was the day only-humans-make-tools died.\"",
               "\"She named them. David Greybeard, Flo, Fifi. You do not name a thing you think is a machine.\""],
     "outcome": "field_researcher_met", "once_per_state": True,
     "note": "Goodall's field notes, watched from the harbor — the chimps make tools."},
    {"id": "ENC_BIRDWATCHER", "name": "The Birdwatcher", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Birdwatcher", "centre": (900, -1600, 120),
     "lines": ["The birdwatcher is counting robins on the lawn. \"They came back,\" she says. \"A woman wrote a book, and the spraying stopped, and the birds came back.\"",
               "\"She counted the dead ones first. Nobody wanted to hear it. She wrote it down anyway.\""],
     "outcome": "birdwatcher_met", "once_per_state": True,
     "note": "Carson's robins, counted in the present — the birds came back."},
    {"id": "ENC_BOOKBINDER", "name": "The Bookbinder", "district": "Downtown",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Bookbinder", "centre": (300, 1800, 120),
     "lines": ["The bookbinder is stitching a spine by hand. \"Two books,\" he says. \"One moved the Earth, one saved the birds. Both of them nearly burned.\"",
               "\"A book is a slow thing. It waits. The men who wanted them gone are gone. The books are still here.\""],
     "outcome": "bookbinder_met", "once_per_state": True,
     "note": "The books, bound in the present — Copernicus and Carson, side by side."},
    {"id": "ENC_CHEMIST", "name": "The Chemist", "district": "Downtown",
     "states": ["S2", "S2a", "S3", "S3a"],
     "npc": "Chemist", "centre": (1700, -1200, 120),
     "lines": ["The chemist is washing glassware, carefully. \"Weakened,\" she says. \"That is the word. You do not kill the disease. You teach the body to meet it.\"",
               "\"And the other one — the spray. It killed the insects, and the birds, and nearly everything else. Same science, different hands.\""],
     "outcome": "chemist_met", "once_per_state": True,
     "note": "Pasteur and Carson, in one laboratory — the same science, different hands."},
    # H26-H30 sprint: eight more encounters, each reacting to what the
    # new historic saves put in the present — a scroll, a tablet, a plate,
    # three vials, a photograph. Same rules as the first fifty: once per
    # state, no quest, no timeline move, no FAR trust.
    {"id": "ENC_GEOMETER", "name": "The Geometer", "district": "Riverside",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Geometer", "centre": (-1500, 900, 120),
     "lines": ["The geometer is drawing a circle in the dust with a bronze compass. \"Thirteen books,\" he says. \"A straightedge and a compass, and the whole world follows.\"",
               "\"Euclid wrote it in Alexandria, three hundred years before Christ. It is still the book they teach from.\""],
     "outcome": "geometer_met", "once_per_state": True,
     "note": "Euclid's Elements, proved in the present — thirteen books."},
    {"id": "ENC_LYRE_PLAYER", "name": "The Lyre Player", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Lyre Player", "centre": (600, 1500, 120),
     "lines": ["The lyre player is tuning a string, listening hard. \"Halve it,\" she says, \"and the note rises an octave. Number rules music.\"",
               "\"A teacher in Croton drew it in the sand — three, four, five. The squares add up. They always add up.\""],
     "outcome": "lyre_player_met", "once_per_state": True,
     "note": "Pythagoras's theorem, heard in the present — three, four, five."},
    {"id": "ENC_MOULD_WATCHER", "name": "The Mould Watcher", "district": "Downtown",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Mould Watcher", "centre": (1400, -900, 120),
     "lines": ["The mould watcher is staring at a green plate like it might move. \"He went on holiday,\" she says. \"He came back, and the plate had gone green, and the green killed the bacteria.\"",
               "\"They called it an accident. He called it a discovery. The ring was clear — nothing grew there.\""],
     "outcome": "mould_watcher_met", "once_per_state": True,
     "note": "Fleming's plate, watched in the present — the mould, and the clear ring."},
    {"id": "ENC_TRIAL_NURSE", "name": "The Trial Nurse", "district": "Harbor",
     "states": ["S0", "S1", "S5"],
     "npc": "Trial Nurse", "centre": (-1800, -1400, 120),
     "lines": ["The trial nurse is sorting consent forms, carefully. \"Nearly two million children,\" she says. \"And the trial said it worked.\"",
               "\"He grew it, killed it, and tested it. April 1955 — the day the results came out, the church bells rang.\""],
     "outcome": "trial_nurse_met", "once_per_state": True,
     "note": "Salk's trial, remembered in the present — grown, killed, tested."},
    {"id": "ENC_DARKROOM_ASSISTANT", "name": "The Darkroom Assistant", "district": "Downtown",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Darkroom Assistant", "centre": (300, -1800, 120),
     "lines": ["The darkroom assistant is holding a film up to the red light. \"An X,\" she says. \"Two strands, crossing. That is the whole secret.\"",
               "\"She took the photograph, and the men who read it did not ask her. The film is still here. She is not.\""],
     "outcome": "darkroom_assistant_met", "once_per_state": True,
     "note": "Franklin's photograph, held in the present — the X, and the helix."},
    {"id": "ENC_PROOF_READER", "name": "The Proof Reader", "district": "Downtown",
     "states": ["S2", "S2a", "S3", "S3a"],
     "npc": "Proof Reader", "centre": (1700, 1200, 120),
     "lines": ["The proof reader is checking a geometry textbook, line by line. \"Five postulates,\" he says. \"Everything else is just proving.\"",
               "\"And the other one — three, four, five. Two men, eight hundred years apart, both proving the world with a straightedge.\""],
     "outcome": "proof_reader_met", "once_per_state": True,
     "note": "Euclid and Pythagoras, read in the present — five postulates, three-four-five."},
    {"id": "ENC_VACCINE_CLERK", "name": "The Vaccine Clerk", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Vaccine Clerk", "centre": (-600, -900, 120),
     "lines": ["The vaccine clerk is filing vials by type — one, two, three. \"Three types,\" she says. \"He killed all three, and the children never got any of them.\"",
               "\"And the mould — the other one. One man found a mould that kills, one man killed a virus to save. Same century, different hands.\""],
     "outcome": "vaccine_clerk_met", "once_per_state": True,
     "note": "Salk and Fleming, filed in the present — three vials, one green plate."},
    {"id": "ENC_HELIX_READER", "name": "The Helix Reader", "district": "Harbor",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Helix Reader", "centre": (-1600, 1600, 120),
     "lines": ["The helix reader is turning a model of two strands in her hands. \"Fifty-one,\" she says. \"That was the photograph's number. Fifty-one.\"",
               "\"She measured everything. The distance between the strands, the angle of the X. The men got the prize. She got the photograph.\""],
     "outcome": "helix_reader_met", "once_per_state": True,
     "note": "Photo 51, read in the present — the X, and the helix it proves."},
    # H31-H35 sprint: eight more encounters, each reacting to what the
    # new historic saves put in the present — a notebook, a bulb, a
    # photograph, a logbook, a flight plan. Same rules as the first
    # fifty: once per state, no quest, no timeline move, no FAR trust.
    {"id": "ENC_SWITCHBOARD_OPERATOR", "name": "The Switchboard Operator", "district": "Riverside",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Switchboard Operator", "centre": (-1400, 700, 120),
     "lines": ["The switchboard operator is patching a line, listening with one ear. \"Mr. Watson, come here,\" she says. \"That was the whole call. Four words, and the world changed.\"",
               "\"He spoke into a box of wire, and his assistant heard him in the next room. Now I connect a thousand calls a day, and nobody remembers the first one.\""],
     "outcome": "switchboard_operator_met", "once_per_state": True,
     "note": "Bell's call, patched in the present — four words, and the world changed."},
    {"id": "ENC_LAMP_LIGHTER", "name": "The Lamp Lighter", "district": "Downtown",
     "states": ["S0", "S1", "S5"],
     "npc": "Lamp Lighter", "centre": (1200, -1400, 120),
     "lines": ["The lamp lighter is trimming a wick, carefully. \"Thirteen and a half hours,\" he says. \"A piece of sewing thread, burned that long. Before that, the night belonged to the gas lamps.\"",
               "\"He tried two thousand filaments. Two thousand. The one that worked was cotton, and it was already in his wife's sewing box.\""],
     "outcome": "lamp_lighter_met", "once_per_state": True,
     "note": "Edison's bulb, lit in the present — thirteen and a half hours, from a thread."},
    {"id": "ENC_GLIDER_PILOT", "name": "The Glider Pilot", "district": "Harbor",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Glider Pilot", "centre": (-1700, 1200, 120),
     "lines": ["The glider pilot is checking a wing, by hand. \"Twelve seconds,\" she says. \"That was the first flight. Twelve seconds, and a photograph, and the world was never the same.\"",
               "\"Two brothers, a bicycle shop, and a rail on a dune. They steered by moving their hips. The wind did the rest.\""],
     "outcome": "glider_pilot_met", "once_per_state": True,
     "note": "The Wrights' flight, flown in the present — twelve seconds, and the world after it."},
    {"id": "ENC_BARNSTORMER", "name": "The Barnstormer", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Barnstormer", "centre": (800, 1800, 120),
     "lines": ["The barnstormer is polishing a propeller, slowly. \"She crossed an ocean alone,\" she says. \"A leaking tank, ice on the wings, and nobody to talk to for fifteen hours.\"",
               "\"Harbour Grace to Culmore. Two thousand and twenty-six miles. She meant to land in Paris and landed in a field in Ireland, and it still counted.\""],
     "outcome": "barnstormer_met", "once_per_state": True,
     "note": "Earhart's crossing, flown in the present — 2,026 miles, alone."},
    {"id": "ENC_MOON_WATCHER", "name": "The Moon Watcher", "district": "Downtown",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Moon Watcher", "centre": (500, -2000, 120),
     "lines": ["The moon watcher has a telescope pointed up, even in daylight. \"One small step,\" he says. \"I watched it on a television in a shop window. The whole street stopped.\"",
               "\"Grey dust, no air, and a flag that never waves. He left a bootprint up there, and it is still there — nothing up there ever blows away.\""],
     "outcome": "moon_watcher_met", "once_per_state": True,
     "note": "Armstrong's step, watched in the present — one small step, and the world watching."},
    {"id": "ENC_TELEGRAPH_CLERK", "name": "The Telegraph Clerk", "district": "Downtown",
     "states": ["S2", "S2a", "S3", "S3a"],
     "npc": "Telegraph Clerk", "centre": (1800, 800, 120),
     "lines": ["The telegraph clerk is tapping a key, listening to the clicks. \"Dots and dashes,\" he says. \"That was the wire, before the voice came.\"",
               "\"And the other one — the bulb. First the voice learned to travel, then the light learned to stay. Same decade, different hands.\""],
     "outcome": "telegraph_clerk_met", "once_per_state": True,
     "note": "Bell and Edison, tapped in the present — first the voice, then the light."},
    {"id": "ENC_FLIGHT_MECHANIC", "name": "The Flight Mechanic", "district": "Harbor",
     "states": ["S0", "S1", "S5"],
     "npc": "Flight Mechanic", "centre": (-1200, -1600, 120),
     "lines": ["The flight mechanic is wiping oil off his hands. \"Wood and cloth,\" he says. \"That was the first aeroplane. A bicycle shop built it.\"",
               "\"And the red one — the Vega. One woman, one engine, one ocean. I check every bolt twice now, because of her.\""],
     "outcome": "flight_mechanic_met", "once_per_state": True,
     "note": "The Wrights and Earhart, checked in the present — wood and cloth, then red paint."},
    {"id": "ENC_ASTRONAUT_TRAINEE", "name": "The Astronaut Trainee", "district": "Riverside",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Astronaut Trainee", "centre": (-800, -600, 120),
     "lines": ["The astronaut trainee is reading a flight plan, mouthing the words. \"Tranquility Base here,\" she says. \"That was the call. The Eagle has landed.\"",
               "\"He trained for years to take one step. One step, off a ladder, into grey dust. I train for the same step, and I have never left the ground.\""],
     "outcome": "astronaut_trainee_met", "once_per_state": True,
     "note": "Armstrong's flight plan, read in the present — Tranquility Base here."},
    # H36-H40 sprint: eight more encounters, each reacting to what the
    # new historic saves put in the present — a patent, a set of plans,
    # a tape, a book, a checklist. Same rules as the first fifty: once
    # per state, no quest, no timeline move, no FAR trust.
    {"id": "ENC_DYNAMO_ENGINEER", "name": "The Dynamo Engineer", "district": "Downtown",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Dynamo Engineer", "centre": (-1500, 900, 120),
     "lines": ["The dynamo engineer is watching a motor turn, hands behind his back. \"No brushes,\" he says. \"No commutator. The field turns, and the motor follows it.\"",
               "\"He patented it on the first of May, and lectured on the sixteenth, and by July Westinghouse had bought it. The whole grid runs on that field now.\""],
     "outcome": "dynamo_engineer_met", "once_per_state": True,
     "note": "Tesla's motor, turning in the present — a field that turns, and no commutator."},
    {"id": "ENC_DIFFERENCE_ENGINEER", "name": "The Difference Engineer", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Difference Engineer", "centre": (900, 1500, 120),
     "lines": ["The difference engineer is turning a gear in his hands, slowly. \"A store, and a mill,\" he says. \"One holds the numbers, one grinds them. The cards tell them both what to do.\"",
               "\"He described it in 1837 and never built it. The drawings were enough — a hundred years later, we built it from the drawings.\""],
     "outcome": "difference_engineer_met", "once_per_state": True,
     "note": "Babbage's Engine, drawn in the present — the Store, the Mill, and the cards."},
    {"id": "ENC_TAPE_LIBRARIAN", "name": "The Tape Librarian", "district": "Downtown",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Tape Librarian", "centre": (1400, -800, 120),
     "lines": ["The tape librarian is filing reels by number, carefully. \"Call numbers,\" she says. \"Three digits, and the machine fetches the subroutine itself. Before that, we copied the code by hand.\"",
               "\"She called it A-0. The zeroth compiler. Everything since is a footnote to that tape.\""],
     "outcome": "tape_librarian_met", "once_per_state": True,
     "note": "Hopper's tape, filed in the present — A-0, and the machine that copies."},
    {"id": "ENC_FINGER_READER", "name": "The Finger Reader", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Finger Reader", "centre": (-700, 1900, 120),
     "lines": ["The finger reader is running her hand over a page of raised dots, eyes closed. \"Six dots,\" she says. \"Two columns of three. Sixty-three characters, under one fingertip.\"",
               "\"He was fifteen when he cut twelve dots down to six. Fifteen. The book came five years later, and the blind could read.\""],
     "outcome": "finger_reader_met", "once_per_state": True,
     "note": "Braille's book, read in the present — six dots, under one fingertip."},
    {"id": "ENC_FLIGHT_CONTROLLER", "name": "The Flight Controller", "district": "Harbor",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Flight Controller", "centre": (-1800, -1200, 120),
     "lines": ["The flight controller is reading a checklist aloud, ticking each line. \"June 18, 1983,\" she says. \"Seven thirty-three in the morning. The first American woman in space.\"",
               "\"Five crew, two satellites, six days. She worked the arm and deployed them both. The checklist is still in the library — I read it when I need to remember why the list matters.\""],
     "outcome": "flight_controller_met", "once_per_state": True,
     "note": "Ride's launch, called in the present — June 18, 1983, and the first American woman in space."},
    {"id": "ENC_PATENT_CLERK", "name": "The Patent Clerk", "district": "Downtown",
     "states": ["S2", "S2a", "S3", "S3a"],
     "npc": "Patent Clerk", "centre": (1700, 600, 120),
     "lines": ["The patent clerk is stamping a file, slowly. \"Three-eight-one-nine-six-eight,\" he says. \"The electro-magnetic motor. Filed in October, granted in May.\"",
               "\"And the other one — the plans. No patent at all, just drawings, because the machine was never built. Two kinds of invention: one the law could hold, one it could not.\""],
     "outcome": "patent_clerk_met", "once_per_state": True,
     "note": "Tesla and Babbage, filed in the present — a patent, and a plan nobody built."},
    {"id": "ENC_CODE_TEACHER", "name": "The Code Teacher", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Code Teacher", "centre": (600, -1900, 120),
     "lines": ["The code teacher is showing a child a deck of punched cards. \"Cards first,\" she says. \"The cards told the machine what to do, one hole at a time.\"",
               "\"And then the tape. She taught the machine to read numbers and fetch its own routines — and a hundred years later, we are still teaching machines to read.\""],
     "outcome": "code_teacher_met", "once_per_state": True,
     "note": "Hopper and Babbage, taught in the present — cards first, then English."},
    {"id": "ENC_STAR_WATCHER", "name": "The Star Watcher", "district": "Harbor",
     "states": ["S3", "S3a", "S4", "S5"],
     "npc": "Star Watcher", "centre": (-1000, 2100, 120),
     "lines": ["The star watcher has a chart spread on the pier, marked with orbits. \"She flew six days,\" he says. \"Two satellites out, one pallet caught and brought home.\"",
               "\"And the other one — the step. One bootprint in grey dust, and it is still there. An orbit, and a step. That is the whole decade, up there.\""],
     "outcome": "star_watcher_met", "once_per_state": True,
     "note": "Ride and Armstrong, watched in the present — an orbit, and a step."},
    # Hub deepening 2: eight more encounters, one per era the hub lives
    # in, each reacting to what the new quests put in the present — the
    # morning after the gala, the river, the shelter, the press, the
    # window, the library. Same rules as the first eighteen: once per
    # state, no quest, no timeline move, no FAR trust.
    {"id": "ENC_BAKER", "name": "The Baker", "district": "Riverside",
     "states": ["S0", "S1", "S5"],
     "npc": "Baker", "centre": (-1300, 1400, 120),
     "lines": ["The baker is up before the city. \"Bread is the same in every timeline,\" he says. \"The people who eat it change.\"",
               "Baker: \"The gala was last night. I made the rolls for it. They ate them like the world was not ending.\""],
     "outcome": "baker_met", "once_per_state": True,
     "note": "He baked for the gala. In S5 he bakes for a city that never had a war."},
    {"id": "ENC_FISHER", "name": "The Fisher", "district": "Harbor",
     "states": ["S0", "S1", "S5"],
     "npc": "Fisher", "centre": (200, -2600, 120),
     "lines": ["The fisher mends his net by the pier. \"The river gives what it gives,\" he says. \"The ferry takes the rest.\"",
               "Fisher: \"The ferryman lost a coin once. I found it. I gave it back. That is the whole story.\""],
     "outcome": "fisher_met", "once_per_state": True,
     "note": "He found the ferryman's coin once, and gave it back — the fare, twice over."},
    {"id": "ENC_SWEEPER", "name": "The Street Sweeper", "district": "Downtown",
     "states": ["S0", "S1", "S1a", "S1b"],
     "npc": "Sweeper", "centre": (900, 2300, 120),
     "lines": ["The sweeper pushes confetti into a pile. \"The gala was last night,\" he says. \"The city celebrates, and I clean it up.\"",
               "Sweeper: \"Three million orders. I swept up the banners anyway. Somebody has to.\""],
     "outcome": "sweeper_met", "once_per_state": True,
     "note": "He cleans up after the gala, and after every version of the city that follows."},
    {"id": "ENC_DOCTOR", "name": "The Doctor", "district": "Harbor",
     "states": ["S2", "S2a"],
     "npc": "Doctor", "centre": (-900, -1900, 120),
     "lines": ["The doctor counts medicine at the shelter door. \"Blankets and medicine,\" she says. \"The ruins still hold both.\"",
               "Doctor: \"Quiet is good. Quiet means nobody died tonight.\""],
     "outcome": "doctor_met", "once_per_state": True,
     "note": "The shelter clinic, from the door. She works with the chaplain, and she does not ask who you are."},
    {"id": "ENC_PRESSMAN", "name": "The Pressman", "district": "Harbor",
     "states": ["S3", "S3a"],
     "npc": "Pressman", "centre": (-2100, -600, 120),
     "lines": ["The pressman wipes ink off his hands. \"Ink and paper,\" he says. \"The truth, in two ingredients.\"",
               "Pressman: \"The wall comes down one page at a time. Somebody has to print them.\""],
     "outcome": "pressman_met", "once_per_state": True,
     "note": "He runs the basement press. The ink is patient, and so is he."},
    {"id": "ENC_ELDER", "name": "The Old Woman", "district": "South",
     "states": ["S4"],
     "npc": "Elder", "centre": (1500, -1500, 120),
     "lines": ["The old woman sits by the shuttered shop. \"Lockdown,\" she says. \"The city holds its breath. I have held mine before.\"",
               "Elder: \"A lamp burns in a window in Riverside. Somebody is still watching. That is enough.\""],
     "outcome": "elder_met", "once_per_state": True,
     "note": "Lockdown, from the shuttered shop. She has seen the window's lamp, and it is enough."},
    {"id": "ENC_GARDENER", "name": "The Gardener", "district": "Riverside",
     "states": ["S5"],
     "npc": "Gardener", "centre": (-900, 2100, 120),
     "lines": ["The gardener turns the soil in the Riverside plot. \"The garden grows back,\" she says. \"It always grows back.\"",
               "Gardener: \"A rose, cut that morning. The city woke up whole, and the roses did not know why.\""],
     "outcome": "gardener_met", "once_per_state": True,
     "note": "The reset city, from the garden. The roses came back, and nobody remembers the war."},
    {"id": "ENC_DRIVER", "name": "The Bus Driver", "district": "Downtown",
     "states": ["S1", "S1a", "S1b", "S2"],
     "npc": "Driver", "centre": (1400, 1600, 120),
     "lines": ["The bus driver waits at the stop, engine off. \"The last bus,\" he says. \"It leaves when it leaves.\"",
               "Driver: \"I drive the same route in every timeline. The stops change. The road does not.\""],
     "outcome": "driver_met", "once_per_state": True,
     "note": "The last bus out of the changed city. He drives the same route, whatever the timeline says."},
    # Hub deepening 3 (Nov 21, sprint 8 of the second 10): 8 more
    # ambient encounters, one per era (S0, S1, S1a, S2, S3, S3a, S4,
    # S5). Same shape as the hub-deepening-2 encounters: once per
    # state, no quest, no timeline move, no FAR trust, two lines each.
    {"id": "ENC_PAINTER", "name": "The Sign Painter", "district": "Downtown",
     "states": ["S0"],
     "npc": "Sign Painter", "centre": (1500, 2200, 120),
     "lines": ["The sign painter is gold to the elbows, and he does not care who sees.",
               "Sign Painter: \"Gold is the colour of a city that believes. Paint it any other colour and it is just cloth.\""],
     "outcome": "painter_met", "once_per_state": True,
     "note": "He paints the banners gold, the morning after the gala."},
    {"id": "ENC_MARKET_CRIER", "name": "The Market Crier", "district": "Riverside",
     "states": ["S1"],
     "npc": "Crier", "centre": (-500, 2500, 120),
     "lines": ["The crier calls the prices like a bell: bread, apples, and the day the city changed.",
               "Crier: \"Bread! Apples! The market opens at dawn, whatever the timeline did overnight!\""],
     "outcome": "crier_met", "once_per_state": True,
     "note": "He calls the market open in S1, the morning after the robbery."},
    {"id": "ENC_FERRY_SINGER", "name": "The Ferry Singer", "district": "Harbor",
     "states": ["S1a"],
     "npc": "Singer", "centre": (2500, 1500, 120),
     "lines": ["She sings while the ferry loads, an old song, and nobody tells her to stop.",
               "Singer: \"The river is the one road the timeline cannot move. That is why I sing to it.\""],
     "outcome": "singer_met", "once_per_state": True,
     "note": "She sings on the riverbank in S1a, while the ferry loads."},
    {"id": "ENC_BRIDGE_LAMP", "name": "The Bridge Lamp", "district": "Harbor",
     "states": ["S2"],
     "npc": "Bridge Keeper", "centre": (-1000, -1500, 120),
     "lines": ["The bridge lamp is the only light on the river, and the keeper is the only man who tends it.",
               "Bridge Keeper: \"For the river. And for anyone crossing it after dark. That is everybody, some nights.\""],
     "outcome": "bridge_lamp_seen", "once_per_state": True,
     "note": "The lamp, lit, in S2 — the only light on the river after the Fracture."},
    {"id": "ENC_RADIO_LISTENER", "name": "The Radio Listener", "district": "Riverside",
     "states": ["S3"],
     "npc": "Radio Listener", "centre": (-1800, 500, 120),
     "lines": ["The radio is on, low, and the listener is not saying what station it is tuned to.",
               "Radio Listener: \"Turn it down? No. In S3, a radio on low is the only news that is true.\""],
     "outcome": "radio_listener_met", "once_per_state": True,
     "note": "He listens to a radio, low, in a basement flat in S3."},
    {"id": "ENC_NIGHT_WATCH", "name": "The Night Watch", "district": "Downtown",
     "states": ["S3a"],
     "npc": "Night Watch", "centre": (2200, 0, 120),
     "lines": ["The watch walks the wall at night, and the wire hums above him, and he does not look up.",
               "Night Watch: \"I walk the wall. I hear the wire. I do not look up. Some things you do not see, you keep.\""],
     "outcome": "night_watch_met", "once_per_state": True,
     "note": "He walks the wall in S3a, under the wire, and does not look up."},
    {"id": "ENC_READER", "name": "The Reader", "district": "Riverside",
     "states": ["S4"],
     "npc": "Reader", "centre": (-2500, 1500, 120),
     "lines": ["The reader sits in the corner shop and reads by candlelight, because the power is gone and the book is not.",
               "Reader: \"The shop is open. The book is here. In S4, that is the whole city, in one room.\""],
     "outcome": "reader_met", "once_per_state": True,
     "note": "She reads by candlelight in the corner shop in S4."},
    {"id": "ENC_RETURNER", "name": "The Returner", "district": "Downtown",
     "states": ["S5"],
     "npc": "Returner", "centre": (1500, 500, 120),
     "lines": ["The returner stands in the plaza and looks at the city like a man seeing his own house for the first time.",
               "Returner: \"It is all here. The banners, the market, the bridge. I left a ruin. I came back to a city.\""],
     "outcome": "returner_met", "once_per_state": True,
     "note": "He stands in the plaza in S5 and looks at the city that came back."},

    {"id": "ENC_FLOWER_SELLER", "name": "The Flower Seller", "district": "Downtown",
     "states": ["S0"],
     "npc": "Flower Seller", "centre": (1500, 2200, 120),
     "lines": ["Flower Seller: \"Lilies for the gala, roses for the hall. The florist grows them both.\"",
               "Flower Seller: \"Buy a lily for your wife, sir. She will like it.\""],
     "outcome": "flower_seller_met", "once_per_state": True,
     "note": "She sells a single lily at the plaza in S0."},
    {"id": "ENC_DARKROOM_BOY", "name": "The Darkroom Boy", "district": "Downtown",
     "states": ["S1"],
     "npc": "Darkroom Boy", "centre": (-500, 2500, 120),
     "lines": ["Darkroom Boy: \"The photographer lets me hang the prints. The gala one is my favourite.\"",
               "Darkroom Boy: \"Do not touch the trays. The red light means the pictures are still becoming.\""],
     "outcome": "darkroom_boy_met", "once_per_state": True,
     "note": "He hangs prints in the darkroom in S1."},
    {"id": "ENC_FERRY_WIFE", "name": "The Ferryman's Wife", "district": "Harbor",
     "states": ["S1a"],
     "npc": "Ferryman's Wife", "centre": (-1000, -1500, 120),
     "lines": ["Ferryman's Wife: \"My husband ferries people across the river. I keep the lamp lit for him.\"",
               "Ferryman's Wife: \"The river is the same river. It does not care who is on the throne.\""],
     "outcome": "ferry_wife_met", "once_per_state": True,
     "note": "She keeps the harbour lamp lit in S1a."},
    {"id": "ENC_CLINIC_NURSE", "name": "The Clinic Nurse", "district": "Harbor",
     "states": ["S2"],
     "npc": "Clinic Nurse", "centre": (-1000, -1500, 120),
     "lines": ["Clinic Nurse: \"The doctor tends them. I hold the lamp. That is the whole of it.\"",
               "Clinic Nurse: \"If you are hurt, sit down. The queue is long, but it moves.\""],
     "outcome": "clinic_nurse_met", "once_per_state": True,
     "note": "She holds the lamp at the harbour clinic in S2."},
    {"id": "ENC_BAKER_BOY", "name": "The Baker's Boy", "district": "Riverside",
     "states": ["S3"],
     "npc": "Baker's Boy", "centre": (2200, 0, 120),
     "lines": ["Baker's Boy: \"The baker lets me carry the loaves. I carry them to the safe house.\"",
               "Baker's Boy: \"Do not tell the patrol. The bread is for the people upstairs.\""],
     "outcome": "baker_boy_met", "once_per_state": True,
     "note": "He carries loaves to the safe house in S3."},
    {"id": "ENC_WALL_WATCHER", "name": "The Wall Watcher", "district": "Downtown",
     "states": ["S3a"],
     "npc": "Wall Watcher", "centre": (2200, 0, 120),
     "lines": ["Wall Watcher: \"I watch the wall. Somebody has to know when it changes.\"",
               "Wall Watcher: \"The wall has not changed in a year. I watch it anyway.\""],
     "outcome": "wall_watcher_met", "once_per_state": True,
     "note": "He watches the wall in S3a."},
    {"id": "ENC_ROOFTOP_LOOKOUT", "name": "The Rooftop Lookout", "district": "Downtown",
     "states": ["S4"],
     "npc": "Rooftop Lookout", "centre": (0, 2500, 120),
     "lines": ["Rooftop Lookout: \"From up here you can see the whole city. What is left of it.\"",
               "Rooftop Lookout: \"The garden is still green. I can see it from here. That is something.\""],
     "outcome": "rooftop_lookout_met", "once_per_state": True,
     "note": "He keeps watch from a rooftop in S4."},
    {"id": "ENC_CLOCK_APPRENTICE", "name": "The Clockmaker's Apprentice", "district": "Downtown",
     "states": ["S5"],
     "npc": "Clockmaker's Apprentice", "centre": (-1600, 2200, 120),
     "lines": ["Clockmaker's Apprentice: \"The clockmaker lets me oil the gears. The clock ticks again now.\"",
               "Clockmaker's Apprentice: \"When the clock strikes, the whole square stops to listen. I like that.\""],
     "outcome": "clock_apprentice_met", "once_per_state": True,
     "note": "He oils the gears in the clock tower in S5."},

    # Hub deepening 5 (Nov 22, sprint 3 of the fifth 10): 8 more
    # encounters, one per state, once per state, no quest, no timeline
    # move, no FAR trust.
    {"id": "ENC_POST_CLERK", "name": "The Post Office Clerk", "district": "Downtown",
     "states": ["S0"],
     "npc": "Post Office Clerk", "centre": (2500, 1800, 120),
     "lines": ["Post Office Clerk: \"Letters for every door in Downtown. The postman walks them, I stamp them.\"",
               "Post Office Clerk: \"The parcel goes to the square. Do not shake it. It has been shaken enough already.\""],
     "outcome": "post_clerk_met", "once_per_state": True,
     "note": "She stamps the letters at the post office in S0."},
    {"id": "ENC_TAILOR_APPRENTICE", "name": "The Tailor's Apprentice", "district": "Riverside",
     "states": ["S1"],
     "npc": "Tailor's Apprentice", "centre": (800, -1800, 120),
     "lines": ["Tailor's Apprentice: \"The seamstress lets me pin the hems. The wedding dress is my favourite.\"",
               "Tailor's Apprentice: \"Do not touch the dress. It is not for sale. It is for a wedding that has not happened yet.\""],
     "outcome": "tailor_apprentice_met", "once_per_state": True,
     "note": "He pins hems in the tailor shop in S1."},
    {"id": "ENC_FERRY_PASSENGER", "name": "The Ferry Passenger", "district": "Harbor",
     "states": ["S1a"],
     "npc": "Ferry Passenger", "centre": (-1500, -2200, 120),
     "lines": ["Ferry Passenger: \"I cross the river every morning. The ferryman never asks where I am going.\"",
               "Ferry Passenger: \"The river is the same river. It does not care who is on the throne.\""],
     "outcome": "ferry_passenger_met", "once_per_state": True,
     "note": "She crosses the river every morning in S1a."},
    {"id": "ENC_LIGHTHOUSE_WATCHER", "name": "The Lighthouse Watcher", "district": "Harbor",
     "states": ["S2"],
     "npc": "Lighthouse Watcher", "centre": (-2800, -800, 120),
     "lines": ["Lighthouse Watcher: \"I watch the lighthouse. The lamp is dark, but the keeper keeps the oil ready.\"",
               "Lighthouse Watcher: \"The ships do not come any more. I watch for them anyway.\""],
     "outcome": "lighthouse_watcher_met", "once_per_state": True,
     "note": "He watches the dark lighthouse in S2."},
    {"id": "ENC_WALL_RUNNER", "name": "The Wall Runner", "district": "Riverside",
     "states": ["S3"],
     "npc": "Wall Runner", "centre": (2500, 500, 120),
     "lines": ["Wall Runner: \"I run the wall twice a day. The patrol has never once looked at my shoes.\"",
               "Wall Runner: \"The messages are in my head. Paper burns. Heads do not.\""],
     "outcome": "wall_runner_met", "once_per_state": True,
     "note": "He runs the wall in S3, past the patrol, twice a day."},
    {"id": "ENC_SAFEHOUSE_COOK", "name": "The Safe House Cook", "district": "Riverside",
     "states": ["S3a"],
     "npc": "Safe House Cook", "centre": (1500, -2000, 120),
     "lines": ["Safe House Cook: \"The baker sends the loaves. I make the soup. The people upstairs eat.\"",
               "Safe House Cook: \"Do not knock twice. Once is a neighbour. Twice is a patrol.\""],
     "outcome": "safehouse_cook_met", "once_per_state": True,
     "note": "She cooks for the safe house in S3a."},
    {"id": "ENC_BOOKSHOP_READER", "name": "The Bookshop Reader", "district": "Downtown",
     "states": ["S4"],
     "npc": "Bookshop Reader", "centre": (-800, 2800, 120),
     "lines": ["Bookshop Reader: \"The bookseller lets me read here. The poetry is behind the shelf, where the Squad never looked.\"",
               "Bookshop Reader: \"They burned the poetry first. I read it anyway.\""],
     "outcome": "bookshop_reader_met", "once_per_state": True,
     "note": "She reads in the bookshop in S4, behind the shelf."},
    {"id": "ENC_ROOFTOP_GARDENER", "name": "The Rooftop Gardener", "district": "Riverside",
     "states": ["S5"],
     "npc": "Rooftop Gardener", "centre": (1000, 2500, 120),
     "lines": ["Rooftop Gardener: \"The bees came back first. I plant what they like, and they do the rest.\"",
               "Rooftop Gardener: \"The roof is a garden now. The city came back, and so did the flowers.\""],
     "outcome": "rooftop_gardener_met", "once_per_state": True,
     "note": "She tends the rooftop garden in S5, beside the hives."},

    # Hub deepening 6 (Nov 22, sprint 3 of the sixth 10): 8 more
    # encounters, one per state, once per state, no quest, no timeline
    # move, no FAR trust.
    {"id": "ENC_MOURNER", "name": "The Mourner", "district": "Downtown",
     "states": ["S0"],
     "npc": "Mourner", "centre": (1700, 2400, 120),
     "lines": ["Mourner: \"I come here every week. The undertaker writes the name down, and that is the whole of it.\"",
               "Mourner: \"The Squad does not come here. Even they leave the dead alone. Most days.\""],
     "outcome": "mourner_met", "once_per_state": True,
     "note": "She visits the undertaker's parlour in S0."},
    {"id": "ENC_ICE_CARTER", "name": "The Ice Carter", "district": "Riverside",
     "states": ["S1"],
     "npc": "Ice Carter", "centre": (-500, -2400, 120),
     "lines": ["Ice Carter: \"I haul the ice from the river to the icehouse. Cold work, honest work.\"",
               "Ice Carter: \"The clinic takes the first block. The safe house takes the second. I take the third, for my own supper.\""],
     "outcome": "ice_carter_met", "once_per_state": True,
     "note": "He hauls river ice to the icehouse in S1."},
    {"id": "ENC_FERRY_CLERK", "name": "The Ferry Clerk", "district": "Harbor",
     "states": ["S1a"],
     "npc": "Ferry Clerk", "centre": (1200, -2600, 120),
     "lines": ["Ferry Clerk: \"The clock tells the ferry when to leave. When it stopped, nobody knew when to come.\"",
               "Ferry Clerk: \"The clockmaker winds it every morning now. The ferry leaves on time, and the people know it.\""],
     "outcome": "ferry_clerk_met", "once_per_state": True,
     "note": "She keeps the ferry office in S1a."},
    {"id": "ENC_RIVER_PILOT", "name": "The River Pilot", "district": "Harbor",
     "states": ["S2"],
     "npc": "River Pilot", "centre": (-2200, -1800, 120),
     "lines": ["River Pilot: \"I know the river the way the captain knows it. The curfew is on the land, not the water.\"",
               "River Pilot: \"The patrol boat has never once looked at the water. It looks at the road, and the road is empty.\""],
     "outcome": "river_pilot_met", "once_per_state": True,
     "note": "He pilots the river in S2, past the patrol boat."},
    {"id": "ENC_PRINT_RUNNER", "name": "The Print Runner", "district": "Downtown",
     "states": ["S3"],
     "npc": "Print Runner", "centre": (500, 2200, 120),
     "lines": ["Print Runner: \"I carry the paper after dark. The apprentice sets the type, and I run it to the doors.\"",
               "Print Runner: \"By morning it is on every door in Downtown. The Squad cannot collect the morning.\""],
     "outcome": "print_runner_met", "once_per_state": True,
     "note": "He runs the paper after dark in S3."},
    {"id": "ENC_SAFEHOUSE_NURSE", "name": "The Safe House Nurse", "district": "Riverside",
     "states": ["S3a"],
     "npc": "Safe House Nurse", "centre": (1500, -2000, 120),
     "lines": ["Safe House Nurse: \"The ice keeps the medicine cold. The keeper cuts it, and I keep it cold.\"",
               "Safe House Nurse: \"The people upstairs eat because the icehouse still cuts. That is the whole of the chain.\""],
     "outcome": "safehouse_nurse_met", "once_per_state": True,
     "note": "She nurses at the safe house in S3a."},
    {"id": "ENC_COLD_STORE_CLERK", "name": "The Cold Store Clerk", "district": "Riverside",
     "states": ["S4"],
     "npc": "Cold Store Clerk", "centre": (-800, -2200, 120),
     "lines": ["Cold Store Clerk: \"The cold store is the only room in Riverside the Squad never searched. They do not like the cold.\"",
               "Cold Store Clerk: \"The ice goes to the clinic first. Then the safe house. Then anybody who asks.\""],
     "outcome": "cold_store_clerk_met", "once_per_state": True,
     "note": "He keeps the cold store in S4."},
    {"id": "ENC_HARBOUR_WIDOW", "name": "The Harbour Widow", "district": "Harbor",
     "states": ["S5"],
     "npc": "Harbour Widow", "centre": (-2500, -500, 120),
     "lines": ["Harbour Widow: \"The keeper's daughter keeps the log now. The lamp is lit, and the log says so.\"",
               "Harbour Widow: \"My husband came home by that light, once. I watch it the way she watches it.\""],
     "outcome": "harbour_widow_met", "once_per_state": True,
     "note": "She watches the lighthouse lamp in S5."},
]

# Ambient NPC roster: who stands where, which patrol they walk, which
# states they exist in, and their one line when you walk up.
AMBIENT_NPCS = [
    {"name": "Vendor", "patrol": "hub_vendor", "district": "Riverside",
     "states": ["S0", "S1", "S1a", "S1b", "S5"], "line": "Paper? Cigarettes?"},
    {"name": "Busker", "patrol": "hub_busker", "district": "Downtown",
     "states": ["S0", "S1", "S5"], "line": "Same three chords. Every day."},
    {"name": "Tip Caller", "patrol": "hub_tip_caller", "district": "Riverside",
     "states": ["S0"], "line": "I saw them. I saw the car."},
    {"name": "Guide", "patrol": "hub_guide", "district": "Riverside",
     "states": ["S2", "S2a"], "line": "The sewers are the only road left."},
    {"name": "FARContact", "patrol": "hub_far_contact", "district": "Harbor",
     "states": ["S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a"],
     "line": "Keep your voice down."},
    {"name": "Printer", "patrol": "hub_printer", "district": "Harbor",
     "states": ["S0", "S1", "S1a"], "line": "Five posters. Wet glue."},
    {"name": "Commander", "patrol": "hub_commander", "district": "South",
     "states": ["S3", "S3a"], "line": "The march is coming. Be ready."},
]


def encounter(eid):
    for e in ENCOUNTERS:
        if e["id"] == eid:
            return e
    return None


def encounters_available_in(sid, done_flags=frozenset()):
    """Encounters that exist in this state and have not fired yet this state.

    `done_flags` is the set of outcome flags already recorded this
    state (the director keeps it per state; a new state clears it).
    Encounters with no outcome are available once per state by id —
    the director tracks them by id, not by flag.
    """
    out = []
    for e in ENCOUNTERS:
        if sid not in e["states"]:
            continue
        if e["outcome"] and e["outcome"] in done_flags:
            continue
        out.append(e)
    return out


class EncounterSession:
    """One encounter, played. Pure.

    `trigger(eid, flags)` returns (lines, new_flags): the lines to
    print, and the flags set with the encounter done (the outcome
    flag, plus "<id>_done" so a no-outcome encounter still fires
    once per state). Triggering the same encounter twice in one
    state returns the already-heard line instead of the full scene.
    """

    def __init__(self):
        self.done_ids = set()

    def trigger(self, eid, flags):
        e = encounter(eid)
        if e is None:
            raise ValueError("unknown encounter %r" % eid)
        flags = set(flags)
        if eid in self.done_ids:
            return ["(You have already heard this. Nothing new.)"], flags
        self.done_ids.add(eid)
        if e["outcome"]:
            flags.add(e["outcome"])
        flags.add(eid + "_done")
        return list(e["lines"]), flags

    def reset_for_state(self):
        """A ripple clears the once-per-state record."""
        self.done_ids = set()


def validate_ambient():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    ids = [e["id"] for e in ENCOUNTERS]
    if len(ids) != len(set(ids)):
        errors.append("duplicate encounter ids")
    for e in ENCOUNTERS:
        if e["district"] not in DISTRICTS:
            errors.append("%s names unknown district %s" % (e["id"], e["district"]))
        for s in e["states"]:
            if s not in TL.STATES:
                errors.append("%s names unknown state %s" % (e["id"], s))
        if not e["states"]:
            errors.append("%s has no states" % e["id"])
        if not e["lines"] or any(not l for l in e["lines"]):
            errors.append("%s has an empty line" % e["id"])
        if len(e["lines"]) < 2:
            errors.append("%s has fewer than 2 lines" % e["id"])
        x, y, _z = e["centre"]
        if not (-3000 <= x <= 3000 and -3000 <= y <= 3000):
            errors.append("%s centre %s outside the hub" % (e["id"], e["centre"]))
    for npc in AMBIENT_NPCS:
        if npc["patrol"] not in PT.PATROLS:
            errors.append("ambient NPC %s names unknown patrol %s"
                          % (npc["name"], npc["patrol"]))
        if npc["district"] not in DISTRICTS:
            errors.append("ambient NPC %s names unknown district %s"
                          % (npc["name"], npc["district"]))
        for s in npc["states"]:
            if s not in TL.STATES:
                errors.append("ambient NPC %s names unknown state %s" % (npc["name"], s))
        if not npc["line"]:
            errors.append("ambient NPC %s has no line" % npc["name"])
    # every state has at least one encounter (the hub is never empty).
    for s in TL.STATES:
        if not encounters_available_in(s):
            errors.append("no encounters available in %s" % s)
    # the stray dog is in every state; the busker is gone in the torn states.
    dog = encounter("ENC_DOG")
    if set(dog["states"]) != set(TL.STATES):
        errors.append("the stray dog is not in every state")
    busker = encounter("ENC_BUSKER")
    if any(s in busker["states"] for s in ("S2", "S3", "S4")):
        errors.append("the busker plays in a torn state")
    # session: trigger once, get the lines + flag; trigger twice, get
    # the already-heard line; a state reset lets it fire again.
    sess = EncounterSession()
    lines, flags = sess.trigger("ENC_VENDOR", set())
    if len(lines) != 2 or "vendor_tip" not in flags:
        errors.append("vendor encounter did not return its lines + flag")
    lines2, _f = sess.trigger("ENC_VENDOR", flags)
    if "already heard" not in lines2[0]:
        errors.append("a repeated encounter replayed the full scene")
    sess.reset_for_state()
    lines3, _f = sess.trigger("ENC_VENDOR", set())
    if len(lines3) != 2:
        errors.append("an encounter did not fire again after a state reset")
    try:
        sess.trigger("ENC_NOPE", set())
        errors.append("EncounterSession accepted an unknown encounter")
    except ValueError:
        pass
    return errors
