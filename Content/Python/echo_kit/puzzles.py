"""Deduction puzzles — pure data + session logic, no `unreal` import.

The three puzzles whose data used to sit in the beats with no way to play
them (intro-plan.md § "What still needs Hunter's laptop"):
    R03 The Board      link 3 CCTV stills to 3 suspects, any order
    T02 The Formula    place 3 whiteboard equations in order
    S03 Choose Target  pick the right file (Cortaz) from three

How a player actually plays them in Play-In-Editor: the beat opens a
PuzzleSession and WAITS (same pattern as dialogue.py). The director
prints the items on screen and in the Output Log; the player answers
in the Output Log Python console:
    D.link("cctv_alley", "grey_coat")   # R03, one link at a time
    D.place(2)                          # T02, equation number, in order
    D.pick("cortaz")                    # S03, file id
    D.puzzle()                          # re-print the puzzle / current state
    D.hint()                            # a hint (after 2 wrong tries it is free)
A wrong answer never fails the beat — it is rejected with feedback and
counted. After 2 wrong tries the session offers a hint; after 5 wrong
tries it prints the answer's shape (not the answer) so the player is
never hard-stuck. Completing the puzzle completes the beat.

PuzzleSession is pure, so the offline validator can solve each puzzle
right and wrong and check the feedback, the hint gate, and completion.
"""
# --- puzzle data ---------------------------------------------------------
# R03: still id -> (label, correct suspect id). The news CCTV (script
# pp. 5-6): two men, armed and dangerous, tip-444-5214. The third still
# is the one that places them at the house.
BOARD_STILLS = {
    "cctv_alley": ("CCTV 1 — alley camera, 11:04 PM: a tall man in a grey coat", "grey_coat"),
    "cctv_gas": ("CCTV 2 — gas station, 11:31 PM: a short man in a dark hood", "dark_hood"),
    "cctv_store": ("CCTV 3 — storefront, 11:47 PM: a man in a cap, at the Rivers house", "cap"),
}
BOARD_SUSPECTS = {
    "grey_coat": "Suspect A — tall, grey coat, seen in the alley",
    "dark_hood": "Suspect B — short, dark hood, at the gas station",
    "cap": "Suspect C — cap, at the Rivers house",
    "driver": "Suspect D — the driver, never seen on camera (a decoy)",
}

# T02: the whiteboard equations, in the order they must be placed.
# (The script only says "frantic formula" — the equations are Rivers'
# working, written here so the puzzle has a right answer to check.)
FORMULA_EQUATIONS = [
    ("eq_speed", "t = d / v — time is distance over speed"),
    ("eq_tear", "Δt = t2 − t1 — the tear is a difference between two times"),
    ("eq_energy", "E = mc² — the ring needs mass-energy to hold the tear open"),
]

# S03: the three files on the lab's big screen. Only Cortaz is the test
# target (script p. 9-10: John Cortaz, bodega robbery, Jan 22, 2010).
TARGET_FILES = {
    "cortaz": ("John Cortaz — bodega robbery, Jan 22, 2010. Victim killed.", True),
    "hale": ("Marcus Hale — armed robbery, 2014. No murder. Wrong target.", False),
    "cole": ("Dana Cole — fraud, 2016. No violence. Wrong target.", False),
}

# J09.2: the chalkboard — Josh links 3 pieces of evidence to the cause.
# (Script pp. 13-18: the bodega, the fire, Rivers.) The "suspects" here
# are the causes Josh is testing; only one link per piece is right.
CHALK_EVIDENCE = {
    "chalk_bodega": ("Evidence 1 — the bodega: Dad alive in one timeline, dead in the other", "rivers"),
    "chalk_fire": ("Evidence 2 — the fire: a tenement that burned, then did not", "rivers"),
    "chalk_school": ("Evidence 3 — the school: a textbook that changed mid-lesson", "rivers"),
}
CHALK_CAUSES = {
    "rivers": "Cause — Dr. Rivers, editing time",
    "war": "Cause — the war itself (a decoy: the war is the effect, not the cause)",
    "josh": "Cause — Josh himself (a decoy: he remembers it, he did not cause it)",
    "chance": "Cause — chance (a decoy: nothing here is chance)",
}

# J11.1: the sewer plan — place the 3 steps in order (manhole, junction, door).
SEWER_STEPS = [
    ("step_manhole", "1. Down the manhole, behind the protest"),
    ("step_junction", "2. The junction, under the plaza"),
    ("step_door", "3. Up through the campus door, Dylan's foot in it"),
]

# J17.3: set the portal — pick the date. The script's own numbers
# (screen: "1992 Jan 1", arrival: Jan 3, 1989) do not reconcile; the
# puzzle uses the script's numbers and flags the mismatch (design Q10).
PORTAL_DATES = {
    "1992": ("1992 Jan 1 — the date on the lab screen. Correct, as written.", True),
    "1989": ("1989 Jan 3 — where you actually arrive. The screen does not say this.", False),
    "2008": ("2008 Jan 22 — Trial 1. Already done. Wrong portal.", False),
}

# T2B.5: the arsonist's clues — link 3 clues to what they prove.
# (Trials 2, ch. 6b: the 1978 tenement fire was set, not an accident.
# The clues are invented for the trial — the script never names the
# arsonist — and the targets are fictional Lakemont figures only.)
ARSON_CLUES = {
    "clue_kerosene": ("Clue 1 — a kerosene can, hidden behind the stairwell", "accelerant"),
    "clue_watch": ("Clue 2 — a watch, stopped at 2:14 AM, found in the ash", "time_set"),
    "clue_ledger": ("Clue 3 — a ledger page: the tenement was bought the week before", "motive"),
}
ARSON_PROOFS = {
    "accelerant": "Proof — the fire was set, not an accident",
    "time_set": "Proof — the fire was timed for when the building was full",
    "motive": "Proof — someone profited from the fire",
    "fault": "Proof — a wiring fault (a decoy: the wiring was new)",
}

# T3B.4: the fundraiser — pick the right file from the councilman's desk.
# Only the donation ledger proves the councilman sold the vote; the
# other files are real-looking decoys.
COUNCILMAN_FILES = {
    "donations": ("Donation ledger — the councilman's votes, bought and paid for. Correct.", True),
    "speech": ("Speech notes — the councilman's promises. Pretty words, no proof.", False),
    "guestlist": ("Guest list — who was at the fundraiser. Names, no money.", False),
}

# A2B.4: the robbery moments — link 3 flickers to what they prove.
# (Anchor A2: the 2010 robbery was planned, not random. The flickers
# are the robbery leaking backwards through Timeline Sight.)
ROBBERY_MOMENTS = {
    "flicker_door": ("Moment 1 — the door, propped open that afternoon", "cased"),
    "flicker_shelf": ("Moment 2 — the shelf, emptied of the good stock first", "cased"),
    "flicker_counter": ("Moment 3 — the counter, where your dad stood alone at closing", "timed"),
}
ROBBERY_PROOFS = {
    "cased": "Proof — the shop was cased that afternoon",
    "timed": "Proof — the robbery was timed for closing, when he was alone",
    "random": "Proof — a crime of opportunity (a decoy: nothing here was random)",
}

# A4B.5: the Capone file — pick the right file from the desk.
# Only the names ledger proves what the squad was after; the other
# files are period decoys.
CAPONE_FILES = {
    "names": ("Names ledger — the names Rivers was collecting. Correct.", True),
    "money": ("Cash book — the money. The squad left the money.", False),
    "letters": ("Personal letters — a family, not a conspiracy. Wrong file.", False),
}

# H1B.4: the paper recipe — link 3 materials to their step.
# (Historic quest H1: Cai Lun's paper, Luoyang 105 CE. The materials
# are the real steps of early papermaking, simplified for the puzzle.)
PAPER_STEPS = {
    "bark": ("Material 1 — tree bark, soaked and stripped", "soak"),
    "hemp": ("Material 2 — hemp fibres, beaten to a pulp", "beat"),
    "rag": ("Material 3 — old rags, pressed into sheets", "press"),
}
PAPER_PROOFS = {
    "soak": "Step — soak the bark, strip the fibres",
    "beat": "Step — beat the hemp into pulp",
    "press": "Step — press the pulp into sheets",
    "burn": "Step — burn the fibres (a decoy: nothing here is burned)",
}

# H3B.4: Ryoma's escape — place the 3 steps in order (back door, alley,
# river). The route is invented for the quest — the inn's layout is not
# historical — and the steps are the ones the Squad does not know.
ESCAPE_STEPS = [
    ("step_door", "1. Out the back door, while the assassins climb the stairs"),
    ("step_alley", "2. Down the alley, where the lanterns do not reach"),
    ("step_river", "3. To the river, and away in the snow"),
]

# H6B.4: Hypatia's commentaries — link each work to its subject. The
# works are real (her commentaries on Euclid, Ptolemy and Diophantus,
# as the ancient sources describe them); the link is the puzzle.
HYPATIA_WORKS = {
    "euclid": ("Work 1 — a commentary on Euclid's Elements", "geometry"),
    "ptolemy": ("Work 2 — a commentary on Ptolemy's Almagest", "astronomy"),
    "diophantus": ("Work 3 — a commentary on Diophantus' Arithmetica", "arithmetic"),
}
HYPATIA_SUBJECTS = {
    "geometry": "Subject — geometry: circles, proofs, the Elements",
    "astronomy": "Subject — astronomy: the stars, the Almagest",
    "arithmetic": "Subject — arithmetic: numbers, the Arithmetica",
    "alchemy": "Subject — alchemy (a decoy: she taught mathematics, not alchemy)",
}

# H7B.4: Leonardo's sketches — pick the sketch the Squad wants to burn.
# Only the flying machine is what they came for; the portrait and the
# hand are real Leonardo studies, and wrong answers here.
LEONARDO_SKETCHES = {
    "flying": ("Flying-machine sketch — a wing, drawn in mirror writing. Correct.", True),
    "portrait": ("Portrait study — a smile, half-painted. Wrong sketch.", False),
    "anatomy": ("Anatomy study — a hand, dissected. Wrong sketch.", False),
}

# H8B.4: Ada's program — place the 3 steps of the Bernoulli program in
# order (set the variables, loop, print the result). The steps are the
# real shape of the Notes: variables, repetition, output.
ADA_PROGRAM = [
    ("step_vars", "1. Set the variables — the numbers the Engine will work on"),
    ("step_loop", "2. Loop — repeat the operation until the count runs out"),
    ("step_output", "3. Print the result — the Bernoulli numbers, in order"),
]

# H9B.4: Marie Curie's ores — link each ore to the element it hides.
# Pitchblende holds radium (and uranium); the polonium sample and the
# uranium ore are the other two real links.
CURIE_ORES = {
    "pitchblende": ("Ore 1 — pitchblende residue, from the shed bench", "radium"),
    "polonium_ore": ("Ore 2 — the polonium sample, in its jar", "polonium"),
    "uranium_ore": ("Ore 3 — uranium ore, dark and heavy", "uranium"),
}
CURIE_ELEMENTS = {
    "radium": "Element — radium: the glow in the shed",
    "polonium": "Element — polonium: named for Poland",
    "uranium": "Element — uranium: the heavy one, in the ore",
    "lead": "Element — lead (a decoy: heavy, but not what she found)",
}

# H10B.4: Turing's tables — pick the table the Squad wants to destroy.
# Only the universal machine table is what they came for.
TURING_TABLES = {
    "universal": ("Universal-machine table — a machine that can be any machine. Correct.", True),
    "adding": ("Adding-machine table — a machine that adds. Wrong table.", False),
    "cipher": ("Cipher table — a machine that scrambles. Wrong table.", False),
}

# H11B.4: Gutenberg's press — place the 3 printing steps in order
# (set the type, ink it, pull the press). The steps are the real shape
# of movable-type printing: type, ink, impression.
PRINT_STEPS = [
    ("step_type", "1. Set the type — the letters, in the frame, backwards"),
    ("step_ink", "2. Ink the type — the balls, rolled even"),
    ("step_press", "3. Pull the press — the sheet, pressed to the type"),
]

# H12B.4: Galileo's observations — link each observation to what it
# proves. The observations are real (the Moon's mountains, Venus'
# phases, the Sun's spots, as the Sidereus Nuncius and the Dialogue
# describe them); the link is the puzzle.
GALILEO_OBSERVATIONS = {
    "moon": ("Observation 1 — the Moon, through the telescope: mountains, not a perfect sphere", "not_everything_orbits_earth"),
    "venus": ("Observation 2 — Venus, through the telescope: phases, like the Moon", "venus_orbits_sun"),
    "sunspots": ("Observation 3 — the Sun, through the telescope: spots that move", "heavens_change"),
}
GALILEO_PROOFS = {
    "not_everything_orbits_earth": "Proof — not everything orbits the Earth: the Moon has mountains of its own",
    "venus_orbits_sun": "Proof — Venus orbits the Sun: its phases only work that way",
    "heavens_change": "Proof — the heavens change: the Sun itself has spots",
    "earth_is_centre": "Proof — the Earth is the centre (a decoy: the observations say otherwise)",
}

# H13B.4: Nightingale's diagrams — pick the diagram the Squad wants to
# destroy. Only the rose (coxcomb) diagram, deaths by cause, is what
# they came for; the temperature chart and the duty roster are real
# ward paperwork, and wrong answers here.
NIGHTINGALE_DIAGRAMS = {
    "rose": ("Rose diagram — deaths by cause, drawn in colour. Correct.", True),
    "temperature": ("Temperature chart — fevers, by the week. Wrong diagram.", False),
    "roster": ("Duty roster — who is on watch. Wrong diagram.", False),
}

# H14B.4: Montgomery, December 1 — link each part to what it leads to.
# The parts are real (the refusal, the boycott, the court case); the
# link is the puzzle. The refusal is Parks', not Josh's — the puzzle
# is about what followed, not about him.
BOYCOTT_ROLES = {
    "parks": ("Part 1 — the refusal: one woman stays in her seat", "refusal"),
    "king": ("Part 2 — the boycott: 381 days, the buses empty", "boycott"),
    "naacp": ("Part 3 — the court: the law, challenged", "court"),
}
BOYCOTT_OUTCOMES = {
    "refusal": "Outcome — the refusal: one woman stays in her seat",
    "boycott": "Outcome — the boycott: 381 days, the buses empty",
    "court": "Outcome — the court: the law, struck down",
    "fare": "Outcome — the fare (a decoy: the money was never the point)",
}

# H15B.4: Katherine Johnson's trajectory — place the 3 steps in order
# (compute by hand, verify against the machine, go). The steps are the
# real shape of Friendship 7: Glenn flew on numbers she checked.
TRAJECTORY_STEPS = [
    ("step_compute", "1. Compute the trajectory — by hand, the long way"),
    ("step_verify", "2. Verify it against the machine — the numbers must agree"),
    ("step_go", "3. Go — Glenn flies on the numbers you checked"),
]

# H16B.4: Kepler's laws — link each observation of Mars to what it
# proves. The observations are real (Tycho's Mars tables, the ellipse,
# equal areas, the period-distance relation from Astronomia Nova, 1609,
# and Harmonices Mundi, 1619); the link is the puzzle.
KEPLER_OBSERVATIONS = {
    "mars_ellipse": ("Observation 1 — Mars, in Tycho's tables: the orbit is an ellipse, not a circle", "ellipses"),
    "equal_areas": ("Observation 2 — Mars, moving: it sweeps equal areas in equal times", "equal_areas"),
    "periods": ("Observation 3 — the planets: the square of the period goes with the cube of the distance", "period_distance"),
}
KEPLER_PROOFS = {
    "ellipses": "Proof — the planets move in ellipses, with the Sun at one focus",
    "equal_areas": "Proof — a planet sweeps equal areas in equal times: it hurries near the Sun",
    "period_distance": "Proof — the farther a planet, the longer its year, by the square and the cube",
    "perfect_circles": "Proof — the heavens are perfect circles (a decoy: Mars says otherwise)",
}

# H17B.4: Anning's fossils — pick the fossil the Squad wants to smash.
# Only the plesiosaur, the first complete one (December 1823), is what
# they came for; the ichthyosaur skull is from 1811, already found and
# sold, and the ammonites are in every pocket on the beach.
ANNING_FOSSILS = {
    "plesiosaur": ("Plesiosaur — a long neck, four flippers, the first complete one. Correct.", True),
    "ichthyosaur": ("Ichthyosaur skull — found in 1811, already sold. Wrong fossil.", False),
    "ammonite": ("Ammonite — coiled, common, in every pocket. Wrong fossil.", False),
}

# H18B.4: Darwin's theory — place the 3 steps in order (observe on the
# Beagle, select by breeding, publish the Origin). The steps are the
# real shape of the book: twenty years of work, published 24 November 1859.
DARWIN_STEPS = [
    ("step_observe", "1. Observe — the Beagle, the finches, the living things that vary"),
    ("step_select", "2. Select — the pigeons, the fittest breed true"),
    ("step_publish", "3. Publish — the Origin, 24 November 1859"),
]

# H19B.4: Newton's one law — link each thing he watched to what it
# proves. The observations are real (the apple, the Moon, the comet);
# the link is the puzzle: one law of gravitation, for Earth and sky.
NEWTON_OBSERVATIONS = {
    "apple": ("Observation 1 — the apple: it falls, straight down, to the Earth", "earth_and_sky_same"),
    "moon": ("Observation 2 — the Moon: it stays up, falling around the Earth, never away", "moon_falls_too"),
    "comet": ("Observation 3 — the comet: it comes back, on time, on the same path", "comets_obey"),
}
NEWTON_PROOFS = {
    "earth_and_sky_same": "Proof — the Earth pulls the apple, and the apple pulls back: one law",
    "moon_falls_too": "Proof — the Moon is falling, too: it falls around the Earth, forever",
    "comets_obey": "Proof — the comet obeys the same law, and returns on schedule",
    "separate_heavens": "Proof — the heavens run on different rules (a decoy: Newton proved they do not)",
}

# H20B.4: Tubman's landings — pick the landing the boats can use. Only
# the north bend, deep water out of sight of the guns, is what she
# scouted; the south bend is exposed and the ferry dock is watched.
TUBMAN_LANDINGS = {
    "north_bend": ("North bend — deep water, out of sight of the guns. Correct.", True),
    "south_bend": ("South bend — shallow, and the guns can see it. Wrong landing.", False),
    "ferry_dock": ("Ferry dock — watched, every night. Wrong landing.", False),
}

# H21B.4: Copernicus — link each observation of the sky to what it
# proves. The observations are real (Mars walking backwards, the Sun
# rising and setting, the seasons); the link is the puzzle: the Earth
# moves, turns, and leans around the Sun (De revolutionibus, 1543).
COPERNICUS_OBSERVATIONS = {
    "retrograde": ("Observation 1 — Mars: it walks backwards in the sky, then forwards again", "earth_moves"),
    "sunrise": ("Observation 2 — the Sun: it rises in the east and sets in the west, every day", "earth_turns"),
    "seasons": ("Observation 3 — the seasons: the Sun stands higher in summer than in winter", "earth_tilts"),
}
COPERNICUS_PROOFS = {
    "earth_moves": "Proof — the Earth moves around the Sun: that is why Mars walks backwards",
    "earth_turns": "Proof — the Earth turns, once a day: that is why the Sun rises and sets",
    "earth_tilts": "Proof — the Earth leans, as it goes around: that is why the year has seasons",
    "earth_still": "Proof — the Earth stands still at the centre (a decoy: the sky says otherwise)",
}

# H22B.4: Mendel's ratio — place the 3 steps in order (cross the peas,
# count the children, work out the ratio). The steps are the real shape
# of the paper: read to the Natural History Society of Brno in 1865,
# published 1866, ignored for thirty-five years.
MENDEL_STEPS = [
    ("step_cross", "1. Cross — the peas, tall and short, crossed by hand"),
    ("step_count", "2. Count — the children, tall and short, counted in their thousands"),
    ("step_ratio", "3. Work out — the ratio, three to one, and the hidden trait"),
]

# H23B.4: Pasteur's vials — pick the vial that is the vaccine. Only the
# cord dried fourteen days, the weakest dose, is what he gives first
# (July 6, 1885); the one-day cord is nearly full strength, and salt
# water would do nothing at all. Joseph Meister is 9 and is never a
# target — the Squad wants the vial, not the boy.
PASTEUR_VIALS = {
    "attenuated": ("The cord, dried fourteen days — the weakest dose, first. Correct.", True),
    "strong": ("The cord, dried one day — nearly full strength. Wrong vial.", False),
    "saline": ("Salt water — it would do nothing at all. Wrong vial.", False),
}

# H24B.4: Goodall's chimps — link each thing the chimps do to what it
# proves. The observations are real (termite fishing, November 4, 1960;
# grooming; meat sharing); the link is the puzzle: they make tools.
GOODALL_OBSERVATIONS = {
    "termite": ("Observation 1 — the termite mound: a chimpanzee strips a blade of grass and fishes with it", "chimps_make_tools"),
    "grooming": ("Observation 2 — the grooming: two chimpanzees sit together, picking through each other's hair", "chimps_have_bonds"),
    "sharing": ("Observation 3 — the meat: a chimpanzee shares what it caught, hand to hand", "chimps_share_food"),
}
GOODALL_PROOFS = {
    "chimps_make_tools": "Proof — chimpanzees make tools: a blade of grass, stripped, is a tool",
    "chimps_have_bonds": "Proof — chimpanzees keep their bonds: grooming is how they say it",
    "chimps_share_food": "Proof — chimpanzees share food: meat, passed hand to hand",
    "humans_only": "Proof — only humans make tools (a decoy: David Greybeard says otherwise)",
}

# H25B.4: Carson's silence — place the 3 steps in order (count the dead
# birds, trace the poison, write the book). The steps are the real shape
# of Silent Spring: published September 27, 1962.
CARSON_STEPS = [
    ("step_count", "1. Count — the dead birds, counted on the lawn"),
    ("step_trace", "2. Trace — the poison, from the sprayer to the food chain"),
    ("step_write", "3. Write — the book, Silent Spring, September 1962"),
]

# H2B.4a: the conspiracy, in pieces — link each flicker from H2B.3
# H26B.4: Euclid's axioms — link each axiom to what it proves. The
# axioms are real (the five postulates of the Elements, c. 300 BCE);
# the link is the puzzle: a straightedge and a compass prove the world.
EUCLID_AXIOMS = {
    "parallel": ("Observation 1 — the parallel lines: two lines, drawn straight, never meet", "parallel_postulate"),
    "circle": ("Observation 2 — the circle: every point on it is the same distance from the centre", "circle_axiom"),
    "right_angle": ("Observation 3 — the right angles: all of them, the same, wherever you draw them", "right_angle_axiom"),
}
EUCLID_PROOFS = {
    "parallel_postulate": "Proof — the parallel postulate: through a point, one line, and only one, never meets the given line",
    "circle_axiom": "Proof — the circle axiom: a circle is drawn by a compass, from a centre and a distance",
    "right_angle_axiom": "Proof — the right-angle axiom: all right angles are equal, wherever you draw them",
    "earth_flat": "Proof — the Earth is flat, and geometry is only drawing (a decoy: the Elements says otherwise)",
}

# H27B.4: Pythagoras's numbers — link each number to what it proves.
# The numbers are real (the 3-4-5 triangle, 9 + 16 = 25; the octave
# from halving a lyre string; the tetractys, 1 + 2 + 3 + 4 = 10);
# the link is the puzzle: number is the order of the world.
PYTHAGORAS_NUMBERS = {
    "triangle": ("Observation 1 — the triangle: three, four, five, and the squares add up", "pythagoras_theorem"),
    "lyre": ("Observation 2 — the lyre: halve the string, and the note rises an octave", "music_ratios"),
    "tetractys": ("Observation 3 — the tetractys: ten dots, one and two and three and four", "number_order"),
}
PYTHAGORAS_PROOFS = {
    "pythagoras_theorem": "Proof — the theorem: the square on the longest side equals the squares on the other two",
    "music_ratios": "Proof — number rules music: halve the string, and the note rises an octave",
    "number_order": "Proof — number is the order of the world: one and two and three and four make ten",
    "gods_only": "Proof — only the gods know numbers, and men may only guess (a decoy: the triangle says otherwise)",
}

# H28B.4: Fleming's plates — pick the plate that is the discovery. Only
# the plate gone green, with a clear ring where nothing grows, is what he
# found on his return from holiday (September 3, 1928); a clean plate is
# just staphylococcus growing thick, and plain mould grows without
# killing anything.
FLEMING_PLATES = {
    "mould": ("The plate, gone green — the mould, and a clear ring where nothing grows. Correct.", True),
    "clean": ("A clean plate — staphylococcus, growing thick. Wrong plate.", False),
    "plain_mould": ("A plate of plain mould — it grows, and nothing dies. Wrong plate.", False),
}

# H29B.4: Salk's vaccine — place the 3 steps in order (grow the virus,
# kill it with formaldehyde, test it). The steps are the real shape of
# the work: the field trial began April 1954, the results were announced
# April 12, 1955. The trial children are participants only — the Squad
# wants the vials, never a child.
SALK_STEPS = [
    ("step_grow", "1. Grow — the virus, grown in monkey kidney cells"),
    ("step_kill", "2. Kill — the virus, killed with formaldehyde"),
    ("step_test", "3. Test — the vaccine, tested on 1.8 million children"),
]

# H30B.4: Franklin's photographs — pick the photograph that is the
# discovery. Only Photo 51, the B-form pattern with an X, shows the
# double helix (taken May 2, 1952, with Raymond Gosling); the A-form
# pattern is the dry form with no X, and a blank film shows nothing.
FRANKLIN_PHOTOS = {
    "photo51": ("Photo 51 — the B-form pattern, an X of two strands. Correct.", True),
    "aform": ("An A-form pattern — the dry form, no X. Wrong photograph.", False),
    "blank": ("A blank film — exposed to nothing. Wrong photograph.", False),
}

# H31B.4: Bell's telephone — link each part to what it proves. The
# facts are real (liquid transmitter, receiver, the March 10, 1876
# notebook entry "Mr. Watson, come here, I want you"); the link is
# the puzzle: a voice becomes a current, and back into a voice.
BELL_PARTS = {
    "transmitter": ("Observation 1 — the liquid transmitter: acid and wire, carrying a voice", "voice_to_current"),
    "receiver": ("Observation 2 — the receiver: pressed to an ear, turning a current back into a voice", "current_to_voice"),
    "notebook": ("Observation 3 — the notebook: open to March 10, the first intelligible call", "first_call"),
}
BELL_PROOFS = {
    "voice_to_current": "Proof — the transmitter: a voice, turned into a current by acid and wire",
    "current_to_voice": "Proof — the receiver: a current, turned back into a voice, pressed to an ear",
    "first_call": "Proof — the notebook: March 10, 1876 — 'Mr. Watson, come here, I want you'",
    "telegraph_only": "Proof — the wire carries only dots and dashes, never a voice (a decoy: Watson heard him speak)",
}

# H36B.4: Tesla's motor — link each part to what it proves. The
# facts are real (rotating magnetic field, no commutator, US patent
# 381,968 granted May 1, 1888, AIEE lecture May 16, 1888); the link is
# the puzzle: a current becomes a turning field, and the field does work.
TESLA_PARTS = {
    "coil": ("Observation 1 — the coil: wound for a rotating field, two currents out of step", "rotating_field"),
    "rotor": ("Observation 2 — the rotor: a disk that turns, with no brushes and no commutator", "no_commutator"),
    "patent": ("Observation 3 — the patent: dated May 1, 1888 — the electro-magnetic motor", "patented"),
}
TESLA_PROOFS = {
    "rotating_field": "Proof — the coil: two currents, out of step, make a field that turns",
    "no_commutator": "Proof — the rotor: it turns because the field turns, and needs no commutator",
    "patented": "Proof — the patent: May 1, 1888 — US 381,968, the electro-magnetic motor",
    "dc_only": "Proof — the motor runs on direct current only (a decoy: the field is alternating)",
}

# H37B.4: Babbage's Engine — place the 3 steps in order (store, mill,
# cards). 1837, London: the Analytical Engine was first described in
# 1837 — a store for numbers, a mill for arithmetic, punched cards from
# the Jacquard loom to tell it what to do. It was never built.
BABBAGE_STEPS = [
    ("step_store", "1. Store — the numbers, kept on columns of wheels"),
    ("step_mill", "2. Mill — the arithmetic, ground out of the numbers"),
    ("step_cards", "3. Cards — the punched cards, telling the Mill what to do next"),
]

# H38B.4: Hopper's tapes — pick the tape that compiles. Only the A-0
# tape (1952, Philadelphia, Eckert-Mauchly, UNIVAC I) lets the machine
# call its own subroutines by three-number call signs; punch cards and
# hand-copied manuals are the old way.
HOPPER_TAPES = {
    "a0": ("The A-0 tape — call numbers, and the machine does the copying itself. Correct.", True),
    "punch": ("A deck of punch cards — hand-copied, and every copy is a chance to err. Wrong tape.", False),
    "manual": ("The manual, copied by hand — the old way, and the slow way. Wrong tape.", False),
}

# H39B.4: Braille's dots — link each dot pattern to what it reads. The
# facts are real (six-dot cell, 63 characters, invented 1824 at fifteen,
# published 1829, built on Barbier's twelve-dot night writing); the link
# is the puzzle: six dots, under one fingertip, and the blind can read.
BRAILLE_DOTS = {
    "cell": ("Observation 1 — the cell: six dots, two columns of three, under one fingertip", "six_dots"),
    "awl": ("Observation 2 — the awl: blunted, for punching the dots into heavy paper", "tool"),
    "book": ("Observation 3 — the book: words, music, and plain songs, by means of dots", "published"),
}
BRAILLE_LETTERS = {
    "six_dots": "Proof — the cell: six dots, small enough to read in one touch",
    "tool": "Proof — the awl: the dots are punched, not printed, and read by hand",
    "published": "Proof — the book: 1829 — Method of Writing Words, Music, and Plain Songs by Means of Dots",
    "twelve_dots": "Proof — twelve dots, too tall for a fingertip (a decoy: Barbier's night writing was twelve)",
}

# H40B.4: Ride's flight — place the 3 steps in order (deploy, retrieve,
# land). June 18-24, 1983, STS-7, Challenger: Anik C2 and Palapa B1
# deployed, SPAS-01 caught by the arm, landing at Edwards.
RIDE_STEPS = [
    ("step_deploy", "1. Deploy — Anik C2 and Palapa B1, out of the bay and into orbit"),
    ("step_retrieve", "2. Retrieve — the arm, reaching out to catch SPAS-01 and bring it home"),
    ("step_land", "3. Land — six days, two hours, and Edwards Air Force Base, on June 24"),
]

# H32B.4: Edison's filaments — pick the filament that lasts. Only
# carbonized cotton thread burned thirteen and a half hours (October
# 21, 1879, Menlo Park); platinum melted and cost too much, and paper
# burned out in minutes. Bamboo came later.
EDISON_FILAMENTS = {
    "cotton": ("A cotton thread, carbonized — it burns thirteen and a half hours. Correct.", True),
    "platinum": ("A platinum wire — it melts, and costs too much. Wrong filament.", False),
    "paper": ("A paper filament — it burns out in minutes. Wrong filament.", False),
}

# H33B.4: the Wrights' flight — place the 3 steps in order (launch
# down the rail, control with the hip cradle, land). December 17,
# 1903, Kitty Hawk: Orville first, 12 seconds / 120 feet; Wilbur's
# best, 59 seconds / 852 feet. John T. Daniels took the photograph.
WRIGHT_STEPS = [
    ("step_launch", "1. Launch — the Flyer, down the rail into the wind"),
    ("step_control", "2. Control — the hip cradle, warping the wings to steer"),
    ("step_land", "3. Land — twelve seconds, a hundred and twenty feet, on the sand"),
]

# H34B.4: Earhart's crossing — link each part to what it proves. The
# facts are real (red Lockheed Vega 5B, Harbour Grace May 20, 1932,
# 2,026 miles to Culmore in 14h 56m, leaky fuel tank, cracked
# manifold, ice); the link is the puzzle: alone, across an ocean.
EARHART_PARTS = {
    "vega": ("Observation 1 — the red Vega: a Lockheed, on the grass at Harbour Grace", "solo_aircraft"),
    "tank": ("Observation 2 — the fuel tank: leaking, and the manifold cracked", "hazards"),
    "plan": ("Observation 3 — the flight plan: marked Paris, 2,026 miles across the Atlantic", "crossing"),
}
EARHART_PROOFS = {
    "solo_aircraft": "Proof — the Vega: one pilot, one aeroplane, alone over the Atlantic",
    "hazards": "Proof — the hazards: a leaking tank, a cracked manifold, ice on the wings — and she flew anyway",
    "crossing": "Proof — the plan: 2,026 miles, Harbour Grace to Culmore, in fourteen hours and fifty-six minutes",
    "passenger": "Proof — she flew as a passenger, never the pilot (a decoy: 1932 was solo)",
}

# H35B.4: Armstrong's landing — place the 3 steps in order (descend,
# land, step). July 20, 1969, Apollo 11: the Eagle lands in the Sea
# of Tranquility at 4:17 PM EDT; the first step is 10:56 PM EDT.
MOON_STEPS = [
    ("step_descend", "1. Descend — the Eagle, down from orbit to the Sea of Tranquility"),
    ("step_land", "2. Land — 'Houston, Tranquility Base here. The Eagle has landed.'"),
    ("step_step", "3. Step — one small step, at 10:56 at night, onto the grey dust"),
]

# (a dagger, a letter, a bell) to what it proves. The flickers are
# H2B.3's own text; the links are the puzzle. The conspiracy is real
# (Pazzi, Duomo, April 26, 1478 — Giuliano killed, Lorenzo survived);
# the Squad joining it late is the game's invention.
CONSPIRACY_PARTS = {
    "dagger": ("Piece 1 — a dagger, under a cloak in the Duomo", "planned_in_church"),
    "letter": ("Piece 2 — a letter, sealed, passed hand to hand for months", "planned_for_months"),
    "bell": ("Piece 3 — a bell, rung at the wrong hour", "signal"),
}
CONSPIRACY_PROOFS = {
    "planned_in_church": "Proof — the killing was planned for the Mass, in the Duomo",
    "planned_for_months": "Proof — the conspiracy was planned for months, not days",
    "signal": "Proof — the bell was the signal to move",
    "coincidence": "Proof — a coincidence (a decoy: nothing here was coincidence)",
}

# H5B.4a: Archimedes' machines — link each machine to what it does.
# The machines are real (the claw that lifted ships, the mirrors, the
# water screw); the link is the puzzle.
ARCHIMEDES_MACHINES = {
    "claw": ("Machine 1 — the claw, iron arms over the harbour wall", "lifts_ships"),
    "mirror": ("Machine 2 — the mirror, bronze, angled at the sun", "burns_ships"),
    "screw": ("Machine 3 — the screw, turning in the water channel", "lifts_water"),
}
ARCHIMEDES_USES = {
    "lifts_ships": "Use — the claw lifts ships out of the water",
    "burns_ships": "Use — the mirror sets ships alight",
    "lifts_water": "Use — the screw lifts water, uphill",
    "moves_mountains": "Use — moves mountains (a decoy: he moved ships, not mountains)",
}

# A3B.4a: the night, in order — place the 3 sounds of the crowded
# night in the order they happened. The sounds are A3's own garden /
# door / siren; the order is the puzzle.
NIGHT_SOUNDS = [
    ("sound_door", "1. The door — the robbers, arriving"),
    ("sound_gate", "2. The gate latch — the Squad, watching"),
    ("sound_siren", "3. The siren, far off — the world that comes after"),
]

# T4B.2b: the desk drawer — pick the document that proves the line
# was condemned. Only the survey proves it; the permit approves the
# build and the invoice only bills for it.
DESK_DRAWER = {
    "survey": ("The survey report — the line, condemned in writing. Correct.", True),
    "permit": ("The building permit — it approves the extension. Wrong paper.", False),
    "invoice": ("The invoice — it bills for the steel. Wrong paper.", False),
}

# T3B.12d: the plaque's second name — two names, one plaque. Only
# Rivers' name belongs there; Hale's was erased with him.
PLAQUE_NAMES = {
    "plaque_rivers": ("Rivers Plaza — the name the city gave the square after the trial. Correct.", True),
    "plaque_hale": ("Councilman Hale — the man Rivers erased. His name is nowhere now.", False),
    "plaque_donor": ("The Meridian Group — the donors who funded the plaza. Wrong square.", False),
}

# T5B.7c: the docket's second case — three cases, and the decree kills
# the protest permit first.
DOCKET_CASES = {
    "docket_protest": ("The protest permit — the march the decree will ban first. Correct.", True),
    "docket_permit": ("A building permit — the new tower on the plaza. Not the decree's target.", False),
    "docket_tax": ("A tax dispute — the mayor's office, years old. Not the decree's target.", False),
}

# T2B.12f: the block's new name — three names, one cornerstone. Only
# the tenant belongs there; she warned the block, and the block lived
# because of her. The boy was saved, not the saver; the landlord paid
# to burn it.
BLOCK_NAMES = {
    "block_tenant": ("The tenant — she warned the block, and the block lived because of her. Correct.", True),
    "block_boy": ("The boy who lived — he is alive, but the block does not carry a child's name. Wrong stone.", False),
    "block_landlord": ("The landlord — he paid to burn the block. His name is nowhere now. Wrong stone.", False),
}

# T5B.7e: the judge's next ruling — three rulings drafted, and only
# one of them can stop a decree that is already being enforced.
JUDGE_RULINGS = {
    "ruling_injunction": ("An injunction against the decree — she would try to stop it in court, while there is still a court. Correct.", True),
    "ruling_appeal": ("An appeal — too slow, and the decree is already being enforced. Wrong ruling.", False),
    "ruling_resign": ("A resignation — she gives up, and the decree wins without a fight. Wrong ruling.", False),
}

# J07.1a: the textbook — link each thing that changed overnight to# T2B.12h: the memorial line — three lines, one stone. Only the
# tenant's line belongs there; she warned the block, and the block
# lived because of her. The boy was saved, not the saver; the
# landlord paid to burn it.
MEMORIAL_LINES = {
    "memorial_tenant": ("She warned the block, and the block lived. — The tenant's line, and the block remembers her. Correct.", True),
    "memorial_boy": ("The boy who watched the block. — He is alive, but the block does not carry a child's name. Wrong stone.", False),
    "memorial_landlord": ("The landlord who kept the block. — He paid to burn it. His name is nowhere now. Wrong stone.", False),
}

# T5B.7g: the docket's third case — three cases on the docket, and
# only one of them is the march's permit renewal, the decree's next
# target. The union vote is later in the year; the newspaper's
# licence is already revoked, nothing left to kill.
DOCKET_THIRD = {
    "docket_march": ("The march's permit renewal. — The decree kills the march next, and the permit is the first case. Correct.", True),
    "docket_union": ("A union vote, later in the year. — Too slow, and the decree is already being enforced. Wrong case.", False),
    "docket_paper": ("The newspaper's licence, already revoked. — Nothing left to kill. Wrong case.", False),
}

# T2B.12h: the memorial line — three lines, one stone. Only the
# tenant's line belongs there; she warned the block, and the block
# lived because of her. The boy was saved, not the saver; the
# landlord paid to burn it.
MEMORIAL_LINES = {
    "memorial_tenant": ("She warned the block, and the block lived. — The tenant's line, and the block remembers her. Correct.", True),
    "memorial_boy": ("The boy who watched the block. — He is alive, but the block does not carry a child's name. Wrong stone.", False),
    "memorial_landlord": ("The landlord who kept the block. — He paid to burn it. His name is nowhere now. Wrong stone.", False),
}

# T5B.7g: the docket's third case — three cases on the docket, and
# only one of them is the march's permit renewal, the decree's next
# target. The union vote is later in the year; the newspaper's
# licence is already revoked, nothing left to kill.
DOCKET_THIRD = {
    "docket_march": ("The march's permit renewal. — The decree kills the march next, and the permit is the first case. Correct.", True),
    "docket_union": ("A union vote, later in the year. — Too slow, and the decree is already being enforced. Wrong case.", False),
    "docket_paper": ("The newspaper's licence, already revoked. — Nothing left to kill. Wrong case.", False),
}

# T3B.12j: the plaza's second line — three lines, one stone. Only the
# donor's line belongs there; he paid with a life, and the plaza kept
# the receipt. The mayor never paid; the city paid to forget.
PLAQUE_LINES = {
    "plaque_donor": ("He paid with a life, and the plaza kept the receipt. — The donor's line, and the plaza remembers him. Correct.", True),
    "plaque_mayor": ("He signed the papers, and the plaza went up. — The mayor never paid. His name is nowhere now. Wrong stone.", False),
    "plaque_city": ("The city paid, and the plaza forgot. — The city paid to forget. Wrong stone.", False),
}

# T6B.7i: the porch — three things the new family could leave on the
# porch, and only the plant says the house is theirs now. A for-sale
# sign says they are leaving; a moving box says they never arrived.
PORCH_OBJECTS = {
    "porch_plant": ("A potted plant, by the door. — They put down roots, and the house keeps them. Correct.", True),
    "porch_sign": ("A for-sale sign, in the yard. — They are not leaving. Wrong porch.", False),
    "porch_box": ("A moving box, still taped shut. — The van already left. Wrong porch.", False),
}

# T2B.10c: the second man's roof — three roofs, one sightline. The
# laundry roof looks down the alley to the back door; the water-tank
# roof is too high to see the alley at all; the tenement roof is where
# Tyler is, tying the arsonist up.
ROOF_WATCH = {
    "roof_laundry": ("The laundry roof, across the alley — it looks straight down to the back door. Correct.", True),
    "roof_tank": ("The water-tank roof — the highest roof, and it cannot see the alley at all. Wrong roof.", False),
    "roof_tenement": ("The tenement roof — that is where Tyler is, tying the arsonist up. Wrong roof.", False),
}

# T4B.5b: the crane schedule — link each paper to what it proves. The
# schedule is real (the last train runs tonight); the survey is doctored
# (the line is sound, the paper says condemned); the timetable lists a
# train that never ran, and the sound survey is the decoy that says
# what the paper does not.
CRANE_PAPERS = {
    "paper_schedule": ("Paper 1 — the crane schedule, tonight's lifts", "schedule_real"),
    "paper_survey": ("Paper 2 — the survey, condemning the line", "survey_doctored"),
    "paper_timetable": ("Paper 3 — the timetable, a train that never ran", "timetable_decoy"),
}
CRANE_PROOFS = {
    "schedule_real": "Proof — the schedule is real, and the last train runs tonight",
    "survey_doctored": "Proof — the survey is doctored, the line is sound",
    "timetable_decoy": "Proof — the timetable lists a train that never ran (a decoy)",
    "survey_sound": "Proof — the survey says the line is sound (a decoy: the paper says condemned)",
}

# T5B.5b: the judge's seal — three seals, and only the small brass one
# is hers. The ceremonial seal has never stamped a filing; the red wax
# seal is the clerk's, not hers.
JUDGE_SEALS = {
    "seal_brass": ("The small brass seal, worn smooth — the one she actually uses. Correct.", True),
    "seal_ceremonial": ("The large ceremonial seal — it has never stamped a filing. Wrong seal.", False),
    "seal_wax": ("The red wax seal — the clerk's, not hers. Wrong seal.", False),
}

# T7B.5b: the Guard's list — three lists, and only the typed one is
# tonight's. The handwritten list is last week's names; the printed
# roster is the whole Guard, not tonight's names.
GUARD_LISTS = {
    "list_typed": ("The typed list, fresh ink — tonight's names. Correct.", True),
    "list_handwritten": ("The handwritten list — last week's names. Wrong list.", False),
    "list_roster": ("The printed roster — the whole Guard, not tonight's names. Wrong list.", False),
}

# what it proves. The photo and the textbook are J07.1 / J09.2's own
# evidence; the link is the puzzle, a warm-up for the chalkboard.
CHANGED_THINGS = {
    "photo_dad": ("Thing 1 — a photo: Dad, at the bodega, in one version", "home_changed"),
    "textbook": ("Thing 2 — a textbook: a chapter that was not there yesterday", "school_changed"),
    "newspaper": ("Thing 3 — a newspaper: a date that does not match the calendar", "day_changed"),
}
CHANGED_PROOFS = {
    "home_changed": "Proof — the timeline changed at home",
    "school_changed": "Proof — the timeline changed at school",
    "day_changed": "Proof — the timeline changed the day itself",
    "nothing_changed": "Proof — nothing changed (a decoy: everything changed)",
}

# J18.1a: the outfits — pick the outfit that does not stand out in
# 1989 Miami. Pastels blend at golden hour (J18.1's own line); the
# leather jacket and the suit both draw eyes.
MIAMI_OUTFITS = {
    "pastel": ("A pastel shirt — golden hour, pastels, nobody looks twice. Correct.", True),
    "leather": ("A leather jacket — too much, in this heat. Wrong outfit.", False),
    "suit": ("A suit — nobody wears a suit to the beach. Wrong outfit.", False),
}

# RV1B.4: the first briefing — link each Death Squad unit to its task.
# (Rivers interludes, ch. RV1: the founding is a board-room decision,
# not a playable killing. The units and tasks are invented for the
# interlude; the plan is quiet, and the decoy is the loud option.)
RIVERS_UNITS = {
    "unit_alpha": ("Unit Alpha — the flank team, waiting downstairs", "flank_west"),
    "unit_beta": ("Unit Beta — the watch team, on the street", "hold_garden"),
    "unit_medic": ("Unit Medic — the ambulance crew, out of sight", "wait_ambulance"),
}
RIVERS_UNIT_TASKS = {
    "flank_west": "Task — take the west stair, quietly",
    "hold_garden": "Task — hold the garden gate",
    "wait_ambulance": "Task — wait with the ambulance, out of sight",
    "storm_front": "Task — storm the front door (a decoy: the plan is quiet)",
}

# RV3B.5: the signal the squad is waiting for on the robbery night.
# Only the window light is the one the squad knows.
RIVERS_SIGNALS = {
    "signal_window": ("The window light — one flash, then dark. Correct.", True),
    "signal_horn": ("The car horn — too loud, the neighbours would hear. Wrong.", False),
    "signal_shout": ("A shout — the robbers would hear it first. Wrong.", False),
}

# RV5B.4: the order the crackdown runs on — a curfew is an order the
# city can hear; a sweep is a war, and a broadcast warns the people
# the crackdown is meant to catch.
RIVERS_CRACKDOWN_ORDERS = {
    "curfew_order": ("Curfew order — the city stays inside after dark. Correct.", True),
    "sweep_order": ("House-to-house sweep — a war, not an order. Wrong.", False),
    "broadcast_order": ("Broadcast the warning — the targets would hear it first. Wrong.", False),
}

# RV6B.4: the posts — match each remaining unit to its post. The
# decoy is the loud option (march down the main street, where the
# city would see them); the plan is quiet, like RV1B.4.
RIVERS_POSTS = {
    "unit_north": ("Unit North — the bridge team, holding the north span", "post_bridge"),
    "unit_yard": ("Unit Yard — the yard team, at the rail depot", "post_depot"),
    "unit_roof": ("Unit Roof — the roof team, above the plaza", "post_plaza"),
}
RIVERS_POST_TASKS = {
    "post_bridge": "Post — hold the north bridge, quietly",
    "post_depot": "Post — watch the rail depot, out of sight",
    "post_plaza": "Post — hold the plaza roof, unseen",
    "post_street": "Post — march down the main street (a decoy: the city would see them)",
}

# RV4B.4: the lab steps, one last time — portal, anchor, return.# RV7B.4: the file that must not survive — the Squad roster. The
# gala guest list is innocent names (wrong), and the Echo press
# release is already public (wrong). Only the roster is the file
# the Squad was never meant to keep.
RIVERS_FILES = {
    "file_roster": ("The Squad roster — every name, every post. Correct.", True),
    "file_gala": ("The gala guest list — innocent names, nobody's secret. Wrong.", False),
    "file_press": ("The Echo press release — already public, already printed. Wrong.", False),
}


RIVERS_LAB_STEPS = [
    ("step_portal", "1. Open the portal — hold the tear"),
    ("step_anchor", "2. Set the anchor — lock the date"),
    ("step_return", "3. Bring him back — close it behind you"),
]

# H4B.7: the step-pyramid plan — pick the right plan from Imhotep's
# table. Only the steps plan is what the Squad was after; the others
# are real-looking period decoys.
PYRAMID_PLANS = {
    "steps": ("Steps plan — a pyramid in steps, drawn in reed ink. Correct.", True),
    "tomb": ("Tomb plan — the burial chamber, deep underground. Wrong plan.", False),
    "temple": ("Temple plan — the courtyard temple. Wrong plan.", False),
}

PUZZLES = {
    "R03": {"type": "link", "beat": "R03",
            "prompt": "Link each CCTV still to the suspect in it (3 links, any order)."},
    "T02": {"type": "order", "beat": "T02",
            "prompt": "Place the 3 equations on the whiteboard, in order."},
    "S03": {"type": "pick", "beat": "S03",
            "prompt": "Pick the test target. One file is the right one."},
    "T2B.5": {"type": "link", "beat": "T2B.5",
              "prompt": "Link each clue to what it proves (3 links, any order)."},
    "T3B.4": {"type": "pick", "beat": "T3B.4",
              "prompt": "Pick the file that proves the councilman sold the vote."},
    "J09.2": {"type": "link", "beat": "J09.2",
              "prompt": "Link each piece of evidence to the cause (3 links, any order)."},
    "J11.1": {"type": "order", "beat": "J11.1",
              "prompt": "Place the 3 sewer steps in order."},
    "J17.3": {"type": "pick", "beat": "J17.3",
              "prompt": "Pick the portal date. One date is the one on the screen."},
    "A2B.4": {"type": "link", "beat": "A2B.4",
              "prompt": "Link each flicker to what it proves (3 links, any order)."},
    "A4B.5": {"type": "pick", "beat": "A4B.5",
              "prompt": "Pick the file the squad was after. One file is the right one."},
    "H1B.4": {"type": "link", "beat": "H1B.4",
              "prompt": "Link each material to its step in making paper (3 links, any order)."},
    "H3B.4": {"type": "order", "beat": "H3B.4",
              "prompt": "Place the 3 escape steps in order."},
    "H4B.7": {"type": "pick", "beat": "H4B.7",
              "prompt": "Pick the plan the squad was after. One plan is the right one."},
    "H6B.4": {"type": "link", "beat": "H6B.4",
              "prompt": "Link each commentary to its subject (3 links, any order)."},
    "H7B.4": {"type": "pick", "beat": "H7B.4",
              "prompt": "Pick the sketch the squad wants to burn. One sketch is the right one."},
    "H8B.4": {"type": "order", "beat": "H8B.4",
              "prompt": "Place the 3 program steps in order."},
    "H9B.4": {"type": "link", "beat": "H9B.4",
              "prompt": "Link each ore to the element it hides (3 links, any order)."},
    "H10B.4": {"type": "pick", "beat": "H10B.4",
               "prompt": "Pick the table the squad wants to destroy. One table is the right one."},
    "H11B.4": {"type": "order", "beat": "H11B.4",
               "prompt": "Place the 3 printing steps in order."},
    "H12B.4": {"type": "link", "beat": "H12B.4",
               "prompt": "Link each observation to what it proves (3 links, any order)."},
    "H13B.4": {"type": "pick", "beat": "H13B.4",
               "prompt": "Pick the diagram the Squad wants to destroy. One diagram is the right one."},
    "H14B.4": {"type": "link", "beat": "H14B.4",
               "prompt": "Link each part of December 1 to what it leads to (3 links, any order)."},
    "H15B.4": {"type": "order", "beat": "H15B.4",
               "prompt": "Place the 3 trajectory steps in order."},
    "H16B.4": {"type": "link", "beat": "H16B.4",
              "prompt": "Link each observation of Mars to what it proves (3 links, any order)."},
    "H17B.4": {"type": "pick", "beat": "H17B.4",
              "prompt": "Pick the fossil the Squad wants to smash. One fossil is the right one."},
    "H18B.4": {"type": "order", "beat": "H18B.4",
              "prompt": "Place the 3 steps of the theory in order."},
    "H19B.4": {"type": "link", "beat": "H19B.4",
              "prompt": "Link each observation to what it proves (3 links, any order)."},
    "H20B.4": {"type": "pick", "beat": "H20B.4",
              "prompt": "Pick the landing the boats can use. One landing is the right one."},
    "H21B.4": {"type": "link", "beat": "H21B.4",
              "prompt": "Link each observation of the sky to what it proves (3 links, any order)."},
    "H22B.4": {"type": "order", "beat": "H22B.4",
              "prompt": "Place the 3 steps of the work in order."},
    "H23B.4": {"type": "pick", "beat": "H23B.4",
              "prompt": "Pick the vial that is the vaccine. One vial is the right one."},
    "H24B.4": {"type": "link", "beat": "H24B.4",
              "prompt": "Link each thing the chimps do to what it proves (3 links, any order)."},
    "H25B.4": {"type": "order", "beat": "H25B.4",
              "prompt": "Place the 3 steps of the work in order."},
    "H26B.4": {"type": "link", "beat": "H26B.4",
              "prompt": "Link each axiom to what it proves (3 links, any order)."},
    "H27B.4": {"type": "link", "beat": "H27B.4",
              "prompt": "Link each number to what it proves (3 links, any order)."},
    "H28B.4": {"type": "pick", "beat": "H28B.4",
              "prompt": "Pick the plate that is the discovery. One plate is the right one."},
    "H29B.4": {"type": "order", "beat": "H29B.4",
              "prompt": "Place the 3 steps of the work in order."},
    "H30B.4": {"type": "pick", "beat": "H30B.4",
              "prompt": "Pick the photograph that is the discovery. One photograph is the right one."},
    "H31B.4": {"type": "link", "beat": "H31B.4",
              "prompt": "Link each part of the telephone to what it proves (3 links, any order)."},
    "H32B.4": {"type": "pick", "beat": "H32B.4",
              "prompt": "Pick the filament that lasts. One filament is the right one."},
    "H33B.4": {"type": "order", "beat": "H33B.4",
              "prompt": "Place the 3 steps of the flight in order."},
    "H34B.4": {"type": "link", "beat": "H34B.4",
              "prompt": "Link each part of the crossing to what it proves (3 links, any order)."},
    "H35B.4": {"type": "order", "beat": "H35B.4",
              "prompt": "Place the 3 steps of the landing in order."},
    "H36B.4": {"type": "link", "beat": "H36B.4",
              "prompt": "Link each part of the motor to what it proves (3 links, any order)."},
    "H37B.4": {"type": "order", "beat": "H37B.4",
              "prompt": "Place the 3 steps of the Engine in order."},
    "H38B.4": {"type": "pick", "beat": "H38B.4",
              "prompt": "Pick the tape that compiles. One tape is the right one."},
    "H39B.4": {"type": "link", "beat": "H39B.4",
              "prompt": "Link each dot pattern to what it reads (3 links, any order)."},
    "H40B.4": {"type": "order", "beat": "H40B.4",
              "prompt": "Place the 3 steps of the flight in order."},
    "H2B.4a": {"type": "link", "beat": "H2B.4a",
               "prompt": "Link each piece of the conspiracy to what it proves (3 links, any order)."},
    "H5B.4a": {"type": "link", "beat": "H5B.4a",
               "prompt": "Link each machine to what it does (3 links, any order)."},
    "A3B.4a": {"type": "order", "beat": "A3B.4a",
               "prompt": "Place the 3 sounds of the night in the order they happened."},
    "T4B.2b": {"type": "pick", "beat": "T4B.2b",
               "prompt": "Pick the document that proves the line was condemned. One paper is the right one."},
    "J07.1a": {"type": "link", "beat": "J07.1a",
               "prompt": "Link each thing that changed to what it proves (3 links, any order)."},
    "J18.1a": {"type": "pick", "beat": "J18.1a",
               "prompt": "Pick the outfit that does not stand out in 1989 Miami. One outfit blends in."},
    "RV1B.4": {"type": "link", "beat": "RV1B.4",
               "prompt": "Link each unit to its task (3 links, any order)."},
    "RV3B.5": {"type": "pick", "beat": "RV3B.5",
               "prompt": "Pick the signal the squad is waiting for. One signal is the one they know."},
    "RV4B.4": {"type": "order", "beat": "RV4B.4",
               "prompt": "Place the 3 lab steps in order."},
    "RV5B.4": {"type": "pick", "beat": "RV5B.4",
               "prompt": "Pick the order the crackdown runs on. One order is the one it runs on."},
    "RV6B.4": {"type": "link", "beat": "RV6B.4",
               "prompt": "Link each remaining unit to its post (3 links, any order)."},
    "RV7B.4": {"type": "pick", "beat": "RV7B.4",
               "prompt": "Pick the file that must not survive. One file is the roster."},
    # Trials / anchors deepening 2 (Nov 21): two pick puzzles, one per
    # trial that did not already have a post-snap-back puzzle.
    "T3B.12d": {"type": "pick", "beat": "T3B.12d",
                "prompt": "Pick the name the plaque should carry. One name belongs there."},
    "T5B.7c": {"type": "pick", "beat": "T5B.7c",
               "prompt": "Pick the case the decree kills first. One case is the protest permit."},
    # Trials deepening 3 (Nov 21): two pick puzzles — the block's new
    # name (T2, the morning after) and the judge's next ruling (T5).
    "T2B.12f": {"type": "pick", "beat": "T2B.12f",
                "prompt": "Pick the name the rebuilt block should carry on its cornerstone. One name belongs there."},
    "T5B.7e": {"type": "pick", "beat": "T5B.7e",
               "prompt": "Pick the ruling the judge would write next. One ruling can stop a decree."},
    # Trials deepening 4 (Nov 22): two pick puzzles — the memorial
    # line (T2) and the docket's third case (T5).
    "T2B.12h": {"type": "pick", "beat": "T2B.12h",
                "prompt": "Pick the line the memorial should carry. One line belongs there."},
    "T5B.7g": {"type": "pick", "beat": "T5B.7g",
               "prompt": "Pick the case the decree kills next. One case is the march's permit."},
    # Trials deepening 5 (Nov 22): two pick puzzles — the plaza's
    # second line (T3) and the porch (T6).
    # Trials deepening 6 (Nov 22): four gameplay puzzles — the second
    # man's roof (T2), the crane schedule (T4), the judge's seal (T5),
    # the Guard's list (T7).
    "T2B.10c": {"type": "pick", "beat": "T2B.10c",
                "prompt": "Pick the roof the second man is watching from. One roof has the sightline."},
    "T4B.5b": {"type": "link", "beat": "T4B.5b",
               "prompt": "Link each paper to what it proves. One of them is the lie."},
    "T5B.5b": {"type": "pick", "beat": "T5B.5b",
               "prompt": "Pick the seal the judge actually uses. One seal files the decree."},
    "T7B.5b": {"type": "pick", "beat": "T7B.5b",
               "prompt": "Pick tonight's crackdown list. One list has tonight's names."},
    "T3B.12j": {"type": "pick", "beat": "T3B.12j",
               "prompt": "Pick the second line the plaza's plaque should carry. One line belongs there."},
    "T6B.7i": {"type": "pick", "beat": "T6B.7i",
               "prompt": "Pick what the new family leaves on the porch. One thing says the house is theirs."},
}

# Per-beat datasets, so link / place / pick work for every puzzle:
# link: beat -> (items {id: (label, correct)}, options {id: label})
LINK_DATASETS = {"R03": (BOARD_STILLS, BOARD_SUSPECTS),
                 "T2B.5": (ARSON_CLUES, ARSON_PROOFS),
                 "J09.2": (CHALK_EVIDENCE, CHALK_CAUSES),
                 "A2B.4": (ROBBERY_MOMENTS, ROBBERY_PROOFS),
                 "H1B.4": (PAPER_STEPS, PAPER_PROOFS),
                 "H6B.4": (HYPATIA_WORKS, HYPATIA_SUBJECTS),
                 "H9B.4": (CURIE_ORES, CURIE_ELEMENTS),
                 "H12B.4": (GALILEO_OBSERVATIONS, GALILEO_PROOFS),
                 "H14B.4": (BOYCOTT_ROLES, BOYCOTT_OUTCOMES),
                 "H16B.4": (KEPLER_OBSERVATIONS, KEPLER_PROOFS),
                 "H19B.4": (NEWTON_OBSERVATIONS, NEWTON_PROOFS),
                 "H21B.4": (COPERNICUS_OBSERVATIONS, COPERNICUS_PROOFS),
                 "H24B.4": (GOODALL_OBSERVATIONS, GOODALL_PROOFS),
                 "H26B.4": (EUCLID_AXIOMS, EUCLID_PROOFS),
                 "H27B.4": (PYTHAGORAS_NUMBERS, PYTHAGORAS_PROOFS),
                 "H31B.4": (BELL_PARTS, BELL_PROOFS),
                 "H34B.4": (EARHART_PARTS, EARHART_PROOFS),
                 "H36B.4": (TESLA_PARTS, TESLA_PROOFS),
                 "H39B.4": (BRAILLE_DOTS, BRAILLE_LETTERS),
                 "H2B.4a": (CONSPIRACY_PARTS, CONSPIRACY_PROOFS),
                 "H5B.4a": (ARCHIMEDES_MACHINES, ARCHIMEDES_USES),
                 "J07.1a": (CHANGED_THINGS, CHANGED_PROOFS),
                 "RV1B.4": (RIVERS_UNITS, RIVERS_UNIT_TASKS),
                 "RV6B.4": (RIVERS_POSTS, RIVERS_POST_TASKS),
                 "T4B.5b": (CRANE_PAPERS, CRANE_PROOFS)}
# order: beat -> [(id, label), ...] in the right order
ORDER_DATASETS = {"T02": FORMULA_EQUATIONS, "J11.1": SEWER_STEPS, "H3B.4": ESCAPE_STEPS,
                  "H8B.4": ADA_PROGRAM, "RV4B.4": RIVERS_LAB_STEPS,
                  "H11B.4": PRINT_STEPS, "H15B.4": TRAJECTORY_STEPS,
                  "H18B.4": DARWIN_STEPS,
                  "H22B.4": MENDEL_STEPS, "H25B.4": CARSON_STEPS,
                  "H29B.4": SALK_STEPS,
                  "H33B.4": WRIGHT_STEPS, "H35B.4": MOON_STEPS,
                  "H37B.4": BABBAGE_STEPS, "H40B.4": RIDE_STEPS,
                  "A3B.4a": NIGHT_SOUNDS}
# pick: beat -> {id: (label, correct)}
PICK_DATASETS = {"S03": TARGET_FILES, "T3B.4": COUNCILMAN_FILES, "J17.3": PORTAL_DATES,
                 "A4B.5": CAPONE_FILES, "H4B.7": PYRAMID_PLANS,
                 "H7B.4": LEONARDO_SKETCHES, "H10B.4": TURING_TABLES,
                 "H13B.4": NIGHTINGALE_DIAGRAMS,
                 "H17B.4": ANNING_FOSSILS, "H20B.4": TUBMAN_LANDINGS,
                 "H23B.4": PASTEUR_VIALS,
                 "H28B.4": FLEMING_PLATES, "H30B.4": FRANKLIN_PHOTOS,
                 "H32B.4": EDISON_FILAMENTS,
                 "H38B.4": HOPPER_TAPES,
                 "T4B.2b": DESK_DRAWER, "J18.1a": MIAMI_OUTFITS,
                 "RV3B.5": RIVERS_SIGNALS, "T3B.12d": PLAQUE_NAMES,
                 "T5B.7c": DOCKET_CASES, "RV5B.4": RIVERS_CRACKDOWN_ORDERS,
                 "T2B.12f": BLOCK_NAMES, "T5B.7e": JUDGE_RULINGS,
                 "T2B.12h": MEMORIAL_LINES, "T5B.7g": DOCKET_THIRD,
                 "T3B.12j": PLAQUE_LINES, "T6B.7i": PORCH_OBJECTS,
                 "T2B.10c": ROOF_WATCH, "T5B.5b": JUDGE_SEALS,
                 "T7B.5b": GUARD_LISTS,
                 "RV7B.4": RIVERS_FILES}

HINT_AFTER_WRONG = 2
SHAPE_AFTER_WRONG = 5


class PuzzleSession:
    """One open puzzle. Pure; `beat_id` is the intro beat that opened it."""

    def __init__(self, beat_id):
        if beat_id not in PUZZLES:
            raise ValueError("no puzzle for beat %s" % beat_id)
        self.beat_id = beat_id
        self.kind = PUZZLES[beat_id]["type"]
        self.links = {}          # R03: still id -> suspect id (correct ones only)
        self.placed = []         # T02: equation ids, in placed order
        self.picked = None       # S03: file id
        self.wrong = 0
        self.done = False

    # -- presentation ------------------------------------------------------
    def present_lines(self):
        lines = ["PUZZLE (%s): %s" % (self.beat_id, PUZZLES[self.beat_id]["prompt"])]
        if self.kind == "link":
            items, options = LINK_DATASETS[self.beat_id]
            for sid, (label, _correct) in items.items():
                got = self.links.get(sid)
                lines.append("  %s — %s" % (sid, (("linked: " + options[got].split(" — ")[0]) if got else label)))
            lines.append("  Options: " + ", ".join("%s (%s)" % (k, v.split(" — ")[0]) for k, v in options.items()))
            lines.append("  Answer with D.link(\"%s\", \"%s\")" % (next(iter(items)), next(iter(options))))
        elif self.kind == "order":
            for i, (eid, label) in enumerate(ORDER_DATASETS[self.beat_id], 1):
                placed = eid in self.placed
                lines.append("  %d. %s %s" % (i, label, "(placed)" if placed else ""))
            lines.append("  Answer with D.place(1) / D.place(2) / D.place(3), in order.")
        else:
            for fid, (label, _ok) in PICK_DATASETS[self.beat_id].items():
                lines.append("  %s — %s" % (fid, label))
            lines.append("  Answer with D.pick(\"%s\")" % next(iter(PICK_DATASETS[self.beat_id])))
        if self.wrong:
            lines.append("  Wrong tries: %d" % self.wrong)
        return lines

    def hint(self):
        """A hint, free after HINT_AFTER_WRONG wrong tries, vague before."""
        if self.wrong < HINT_AFTER_WRONG:
            return "Keep looking. (%d wrong so far — a hint unlocks at %d.)" % (self.wrong, HINT_AFTER_WRONG)
        if self.kind == "link":
            items, _options = LINK_DATASETS[self.beat_id]
            missing = [s for s in items if s not in self.links]
            return "Hint: start with %s — match the evidence, not the date." % missing[0]
        if self.kind == "order":
            items = ORDER_DATASETS[self.beat_id]
            nxt = items[len(self.placed)][1]
            return "Hint: the next one is about %s." % nxt.split(". ", 1)[-1]
        return "Hint: the right one is the one the screen already says. Read it again."

    # -- answers -----------------------------------------------------------
    def link(self, still_id, suspect_id):
        """R03: returns (ok, message). Wrong links are rejected, not stored."""
        if self.kind != "link":
            raise ValueError("beat %s is not a link puzzle" % self.beat_id)
        if self.done:
            return True, "Already solved."
        items, options = LINK_DATASETS[self.beat_id]
        if still_id not in items:
            raise ValueError("unknown still %r (try: %s)" % (still_id, ", ".join(items)))
        if suspect_id not in options:
            raise ValueError("unknown suspect %r" % suspect_id)
        if still_id in self.links:
            return True, "%s is already linked." % still_id
        correct = items[still_id][1]
        if suspect_id != correct:
            self.wrong += 1
            msg = "No — that is not who is in %s." % still_id
            if self.wrong >= SHAPE_AFTER_WRONG:
                msg += " (Shape: %s belongs to %s.)" % (still_id, correct)
            return False, msg
        self.links[still_id] = suspect_id
        if len(self.links) == len(items):
            self.done = True
            return True, "All three linked."
        return True, "Linked (%d/3)." % len(self.links)

    def place(self, number):
        """T02: place equation `number` (1-based) next. Returns (ok, message)."""
        if self.kind != "order":
            raise ValueError("beat %s is not an order puzzle" % self.beat_id)
        if self.done:
            return True, "Already solved."
        items = ORDER_DATASETS[self.beat_id]
        try:
            idx = int(number) - 1
        except (TypeError, ValueError):
            raise ValueError("place() needs a number, 1..%d" % len(items))
        if not 0 <= idx < len(items):
            raise ValueError("item %r out of range (1..%d)" % (number, len(items)))
        want = items[len(self.placed)][0]
        got = items[idx][0]
        if got != want:
            self.wrong += 1
            msg = "No — %s does not go there yet." % got
            if self.wrong >= SHAPE_AFTER_WRONG:
                msg += " (Shape: the next one is %s.)" % want
            return False, msg
        self.placed.append(got)
        if len(self.placed) == len(items):
            self.done = True
            return True, "Placed, all in order."
        return True, "Placed (%d/3)." % len(self.placed)

    def pick(self, file_id):
        """S03: pick a file. Returns (ok, message). Wrong files are rejected."""
        if self.kind != "pick":
            raise ValueError("beat %s is not a pick puzzle" % self.beat_id)
        if self.done:
            return True, "Already solved."
        items = PICK_DATASETS[self.beat_id]
        if file_id not in items:
            raise ValueError("unknown file %r (try: %s)" % (file_id, ", ".join(items)))
        label, correct = items[file_id]
        if not correct:
            self.wrong += 1
            msg = "No — %s" % label.split(" — ", 1)[1] if " — " in label else "No — wrong file."
            if self.wrong >= SHAPE_AFTER_WRONG:
                msg += " (Shape: the target killed his victim.)"
            return False, msg
        self.picked = file_id
        self.done = True
        return True, "Picked: %s" % label


def open_session(beat_id):
    return PuzzleSession(beat_id)


def validate_puzzles():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    if set(PUZZLES) != {"R03", "T02", "S03", "T2B.5", "T3B.4", "J09.2", "J11.1", "J17.3",
                       "A2B.4", "A4B.5", "H1B.4", "H3B.4", "H4B.7",
                       "H6B.4", "H7B.4", "H8B.4", "H9B.4", "H10B.4",
                       "H11B.4", "H12B.4", "H13B.4", "H14B.4", "H15B.4",
                       "H16B.4", "H17B.4", "H18B.4", "H19B.4", "H20B.4",
                       "H21B.4", "H22B.4", "H23B.4", "H24B.4", "H25B.4",
                       "H26B.4", "H27B.4", "H28B.4", "H29B.4", "H30B.4",
                       "H31B.4", "H32B.4", "H33B.4", "H34B.4", "H35B.4",
                       "H36B.4", "H37B.4", "H38B.4", "H39B.4", "H40B.4",
                       "H2B.4a", "H5B.4a", "A3B.4a", "T4B.2b", "J07.1a", "J18.1a",
                       "B08a", "T2B.5a", "T3B.4a", "J11.1a", "R03a", "T02a",
                       "A2B.7b", "RV1B.4", "RV3B.5", "RV4B.4", "RV5B.4", "T3B.12d", "T5B.7c",
                       "T2B.12f", "T2B.12h", "T5B.7e", "T5B.7g", "T3B.12j", "T6B.7i", "RV6B.4", "RV7B.4",
                       "T2B.10c", "T4B.5b", "T5B.5b", "T7B.5b"}:
        errors.append("PUZZLES keys are %s, expected R03/T02/S03/T2B.5/T3B.4/J09.2/J11.1/J17.3/A2B.4/A4B.5/H1B.4/H3B.4/H4B.7/H6B.4/H7B.4/H8B.4/H9B.4/H10B.4/H11B.4/H12B.4/H13B.4/H14B.4/H15B.4/H16B.4/H17B.4/H18B.4/H19B.4/H20B.4/H21B.4/H22B.4/H23B.4/H24B.4/H25B.4/H26B.4/H27B.4/H28B.4/H29B.4/H30B.4/H31B.4/H32B.4/H33B.4/H34B.4/H35B.4/H36B.4/H37B.4/H38B.4/H39B.4/H40B.4/H2B.4a/H5B.4a/A3B.4a/T4B.2b/J07.1a/J18.1a/B08a/T2B.5a/T3B.4a/J11.1a/R03a/T02a/A2B.7b/RV1B.4/RV3B.5/RV4B.4/RV5B.4/T2B.12f/T2B.12h/T5B.7e/T5B.7g/T3B.12j/T6B.7i/RV6B.4/RV7B.4/T2B.10c/T4B.5b/T5B.5b/T7B.5b" % sorted(PUZZLES))
    for sid, (_label, correct) in BOARD_STILLS.items():
        if correct not in BOARD_SUSPECTS:
            errors.append("board still %s names unknown suspect %s" % (sid, correct))
    if len({c for _l, c in BOARD_STILLS.values()}) != len(BOARD_STILLS):
        errors.append("board stills do not map to distinct suspects")
    if len(FORMULA_EQUATIONS) != 3 or len({e for e, _l in FORMULA_EQUATIONS}) != 3:
        errors.append("formula equations are not 3 distinct ids")
    correct_files = [f for f, (_l, ok) in TARGET_FILES.items() if ok]
    if correct_files != ["cortaz"]:
        errors.append("target files have %s correct, expected only cortaz" % correct_files)
    for bid, (items, _opts) in LINK_DATASETS.items():
        if len({c for _l, c in items.values()}) != 1 and bid == "J09.2":
            pass  # chalkboard: all three pieces point at Rivers, by design
        if bid == "R03" and len({c for _l, c in items.values()}) != len(items):
            errors.append("board stills do not map to distinct suspects")
    if [f for f, (_l, ok) in PORTAL_DATES.items() if ok] != ["1992"]:
        errors.append("portal dates have the wrong correct answer (expected 1992)")
    # solve each puzzle the right way and the wrong way, offline
    s = PuzzleSession("R03")
    ok, _m = s.link("cctv_alley", "dark_hood")
    if ok or s.wrong != 1:
        errors.append("board puzzle accepted a wrong link")
    for sid, (_l, c) in BOARD_STILLS.items():
        ok, _m = s.link(sid, c)
        if not ok:
            errors.append("board puzzle rejected the right link for %s" % sid)
    if not s.done:
        errors.append("board puzzle did not complete after 3 right links")
    s = PuzzleSession("T02")
    ok, _m = s.place(3)
    if ok or s.wrong != 1:
        errors.append("formula puzzle accepted an out-of-order equation")
    for n in (1, 2, 3):
        ok, _m = s.place(n)
        if not ok:
            errors.append("formula puzzle rejected equation %d in order" % n)
    if not s.done:
        errors.append("formula puzzle did not complete after 1,2,3")
    s = PuzzleSession("S03")
    ok, _m = s.pick("hale")
    if ok or s.wrong != 1:
        errors.append("target puzzle accepted the wrong file")
    ok, _m = s.pick("cortaz")
    if not ok or not s.done:
        errors.append("target puzzle did not complete on cortaz")
    # the Josh puzzles, solved right and wrong
    s = PuzzleSession("J09.2")
    ok, _m = s.link("chalk_bodega", "war")
    if ok or s.wrong != 1:
        errors.append("chalkboard puzzle accepted a wrong link")
    for sid, (_l, c) in CHALK_EVIDENCE.items():
        ok, _m = s.link(sid, c)
        if not ok:
            errors.append("chalkboard puzzle rejected the right link for %s" % sid)
    if not s.done:
        errors.append("chalkboard puzzle did not complete after 3 right links")
    s = PuzzleSession("J11.1")
    ok, _m = s.place(3)
    if ok or s.wrong != 1:
        errors.append("sewer puzzle accepted an out-of-order step")
    for n in (1, 2, 3):
        ok, _m = s.place(n)
        if not ok:
            errors.append("sewer puzzle rejected step %d in order" % n)
    if not s.done:
        errors.append("sewer puzzle did not complete after 1,2,3")
    s = PuzzleSession("J17.3")
    ok, _m = s.pick("1989")
    if ok or s.wrong != 1:
        errors.append("portal puzzle accepted 1989 (the arrival date, not the screen date)")
    ok, _m = s.pick("1992")
    if not ok or not s.done:
        errors.append("portal puzzle did not complete on 1992")
    # the Rivers puzzles, solved right and wrong
    s = PuzzleSession("RV1B.4")
    ok, _m = s.link("unit_alpha", "storm_front")
    if ok or s.wrong != 1:
        errors.append("units puzzle accepted the loud decoy task")
    for uid, (_l, c) in RIVERS_UNITS.items():
        ok, _m = s.link(uid, c)
        if not ok:
            errors.append("units puzzle rejected the right task for %s" % uid)
    if not s.done:
        errors.append("units puzzle did not complete after 3 right links")
    s = PuzzleSession("RV3B.5")
    ok, _m = s.pick("signal_horn")
    if ok or s.wrong != 1:
        errors.append("signal puzzle accepted the horn (too loud)")
    ok, _m = s.pick("signal_window")
    if not ok or not s.done:
        errors.append("signal puzzle did not complete on the window light")
    s = PuzzleSession("RV4B.4")
    ok, _m = s.place(3)
    if ok or s.wrong != 1:
        errors.append("lab-steps puzzle accepted an out-of-order step")
    for n in (1, 2, 3):
        ok, _m = s.place(n)
        if not ok:
            errors.append("lab-steps puzzle rejected step %d in order" % n)
    if not s.done:
        errors.append("lab-steps puzzle did not complete after 1,2,3")
    s = PuzzleSession("RV5B.4")
    ok, _m = s.pick("sweep_order")
    if ok or s.wrong != 1:
        errors.append("crackdown puzzle accepted the sweep (a war, not an order)")
    ok, _m = s.pick("curfew_order")
    if not ok or not s.done:
        errors.append("crackdown puzzle did not complete on the curfew order")
    s = PuzzleSession("RV6B.4")
    ok, _m = s.link("unit_north", "post_street")
    if ok or s.wrong != 1:
        errors.append("posts puzzle accepted the loud decoy post")
    for uid, (_l, c) in RIVERS_POSTS.items():
        ok, _m = s.link(uid, c)
        if not ok:
            errors.append("posts puzzle rejected the right post for %s" % uid)
    if not s.done:
        errors.append("posts puzzle did not complete after 3 right links")
    # the Sprint 5 (traversal + puzzles deepening) puzzles, solved right and wrong    if not s.done:
        errors.append("posts puzzle did not complete after 3 right links")
    s = PuzzleSession("RV7B.4")
    ok, _m = s.pick("file_gala")
    if ok or s.wrong != 1:
        errors.append("ledger puzzle accepted the gala guest list (innocent names)")
    ok, _m = s.pick("file_roster")
    if not ok or not s.done:
        errors.append("ledger puzzle did not complete on the roster")
    # the Sprint 5 (traversal + puzzles deepening) puzzles, solved right and wrong
    s = PuzzleSession("H2B.4a")
    ok, _m = s.link("dagger", "signal")
    if ok or s.wrong != 1:
        errors.append("conspiracy puzzle accepted a wrong link")
    for sid, (_l, c) in CONSPIRACY_PARTS.items():
        ok, _m = s.link(sid, c)
        if not ok:
            errors.append("conspiracy puzzle rejected the right link for %s" % sid)
    if not s.done:
        errors.append("conspiracy puzzle did not complete after 3 right links")
    s = PuzzleSession("H5B.4a")
    ok, _m = s.link("claw", "burns_ships")
    if ok or s.wrong != 1:
        errors.append("machines puzzle accepted a wrong link")
    for sid, (_l, c) in ARCHIMEDES_MACHINES.items():
        ok, _m = s.link(sid, c)
        if not ok:
            errors.append("machines puzzle rejected the right link for %s" % sid)
    if not s.done:
        errors.append("machines puzzle did not complete after 3 right links")
    s = PuzzleSession("A3B.4a")
    ok, _m = s.place(3)
    if ok or s.wrong != 1:
        errors.append("night-sounds puzzle accepted an out-of-order sound")
    for n in (1, 2, 3):
        ok, _m = s.place(n)
        if not ok:
            errors.append("night-sounds puzzle rejected sound %d in order" % n)
    if not s.done:
        errors.append("night-sounds puzzle did not complete after 1,2,3")
    s = PuzzleSession("T4B.2b")
    ok, _m = s.pick("permit")
    if ok or s.wrong != 1:
        errors.append("desk-drawer puzzle accepted the permit (it approves the build)")
    ok, _m = s.pick("survey")
    if not ok or not s.done:
        errors.append("desk-drawer puzzle did not complete on the survey")
    s = PuzzleSession("J07.1a")
    ok, _m = s.link("photo_dad", "school_changed")
    if ok or s.wrong != 1:
        errors.append("textbook puzzle accepted a wrong link")
    for sid, (_l, c) in CHANGED_THINGS.items():
        ok, _m = s.link(sid, c)
        if not ok:
            errors.append("textbook puzzle rejected the right link for %s" % sid)
    if not s.done:
        errors.append("textbook puzzle did not complete after 3 right links")
    s = PuzzleSession("J18.1a")
    ok, _m = s.pick("suit")
    if ok or s.wrong != 1:
        errors.append("outfits puzzle accepted the suit (nobody wears a suit to the beach)")
    ok, _m = s.pick("pastel")
    if not ok or not s.done:
        errors.append("outfits puzzle did not complete on the pastel shirt")
    return errors
