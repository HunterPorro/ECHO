"""Player time travel — the field portal rig (design doc ch. 5, ch. 13b).

Pure logic, no `unreal` import. Josh cannot travel at all until ch. 13b
("The Tether"): the F.A.R. salvaged a Death Squad car from the ch. 10
convoy, and inside it is a field portal rig. Before that he only SEES
other timelines through Timeline Sight. After it, he can GO — to the
anchor eras only, never to a free date.

Rules (design doc ch. 5, kept exactly):
    - Anchors are fixed, hand-built maps. No free choice of date.
    - Micro-ripples: small acts in an anchor change FACTS in the present
      state, not the whole state (warn a shopkeeper, leave a note, pick
      up a keycard). Tracked as flags in the shared GameState.
    - Fixed points are protected: Isabella's death, Cortaz's death, the
      Capone / Khan erasures, Ava's death. Interfering triggers a
      "paradox snap-back" and a headache spike. This keeps the story
      intact. If Hunter wants a "save Ava" branch, this is where it
      would go (design doc Q2) — it is NOT built here.
    - No rollback: travel cannot restore a previous macro state.
      Expired side quests stay lost.
    - Cost: each jump fills the headache meter (+30). Overuse causes
      blackouts (headache 100 = the director blocks travel until rest).

The script's date mismatches are NOT resolved here (design doc Q10):
Josh types "1992 Jan 1" and arrives "January 3rd 1989". The portal
puzzle in ch. 17 uses the script's own numbers and the doc flags the
mismatch as open. Do not invent a reconciled date.
"""
from . import game_state as GS

JUMP_HEADACHE = 30.0
BLACKOUT_HEADACHE = 100.0

# Anchor eras (design doc ch. 5). `map` is the level the anchor plays on;
# `unlocked_by` is the chapter that opens it (None = open from the start
# of the Josh arc, i.e. the ones Rivers already visited).
ANCHORS = {
    "A1": {"name": "2008, the alley and the bodega block", "date": "Jan 22, 2008",
           "map": "L_Trial1_Riverside2008", "chapter": "6",
           "summary": "Revisit Rivers' first crime scene; watch Rivers, Tyler and John from hiding; meet Josh's dad, alive and younger.",
           "unlocked_by": "6"},
    "A2": {"name": "2010, the bodega robbery day", "date": "Jan 22, 2010",
           "map": "L_Anchor_Bodega2010", "chapter": "13b+",
           "summary": "Witness the original robbery through Timeline Sight. Side content around the bodega.",
           "unlocked_by": "13b"},
    "A3": {"name": "The night of Isabella's robbery", "date": "year unstated",
           "map": "L_Anchor_RobberyNight", "chapter": "13b+",
           "summary": "A crowded night: the original robbers, Rivers' Death Squad ambush, and Josh, all present. Mostly observe, high risk.",
           "unlocked_by": "13b"},
    "A4": {"name": "Early-1900s Chicago", "date": "early 1900s",
           "map": "L_Anchor_Chicago1900s", "chapter": "13b+",
           "summary": "Death Squad raid aftermath: a young Capone's apartment. A real-world noir-era map.",
           "unlocked_by": "13b"},
    "A5": {"name": "1989 Miami", "date": "Jan 3, 1989",
           "map": "L_Miami1989", "chapter": "18",
           "summary": "The finale map; locked until chapter 18.",
           "unlocked_by": "17"},
    "A6": {"name": "1978 Riverside", "date": "1978",
           "map": "L_Trial2_Riverside1978", "chapter": "6b+",
           "summary": "Rivers' Trial 2 (the tenement fire). Josh can revisit it after 13b to find Rivers' journal pages and Echoes.",
           "unlocked_by": "13b"},
    "A7": {"name": "1990s Midtown", "date": "1990s",
           "map": "L_Trial3_Midtown1990s", "chapter": "6c+",
           "summary": "Rivers' Trial 3 (the councilman). Josh can revisit it after 13b.",
           "unlocked_by": "13b"},
    # Trials 4-7 anchors (trials_beats.py): the same eras Rivers edited
    # later in the campaign, revisitable after the field rig (ch. 13b).
    "A8": {"name": "1960s Elevated", "date": "1960s",
           "map": "L_Trial4_Elevated1960s", "chapter": "T4+",
           "summary": "Rivers' Trial 4 (the Elevated extension). Revisit after 13b.",
           "unlocked_by": "13b"},
    "A9": {"name": "1980s Courthouse", "date": "1980s",
           "map": "L_Trial5_Courthouse1980s", "chapter": "T5+",
           "summary": "Rivers' Trial 5 (the swapped ruling). Revisit after 13b.",
           "unlocked_by": "13b"},
    "A10": {"name": "1990s Family", "date": "1990s",
            "map": "L_Trial6_Family1990s", "chapter": "T6+",
            "summary": "Rivers' Trial 6 (the family edit). Revisit after 13b.",
            "unlocked_by": "13b"},
    "A11": {"name": "City Hall", "date": "1980s",
            "map": "L_Trial7_CityHall", "chapter": "T7+",
            "summary": "Rivers' Trial 7 (the burned peace deal). Revisit after 13b.",
            "unlocked_by": "13b"},
    # Rescue anchors (rescue_anchors.py, Hunter's Nov 21 instruction):
    # the same field rig, but these are side quests where Josh saves a
    # historic figure the Death Squad is hunting. They return to 13b.
    "R1": {"name": "Tang dynasty Chang'an", "date": "8th century",
           "map": "L_Anchor_Changan", "chapter": "R1",
           "summary": "Rescue quest: warn the court astronomer, hide him, misdirect the squad, walk him to the gate.",
           "unlocked_by": "13b"},
    "R2": {"name": "Mongolia, the steppe", "date": "1100s",
           "map": "L_Anchor_Steppe", "chapter": "R2",
           "summary": "Rescue quest: warn the camp, hide young Temujin, lead the squad away. No child is harmed; no killing is playable.",
           "unlocked_by": "13b"},
    "R3": {"name": "Early-1900s Chicago (the neighbour boy)", "date": "early 1900s",
           "map": "L_Anchor_Chicago1900s", "chapter": "R3",
           "summary": "Rescue quest: find the neighbour boy after the raid, hide him, get him to the streetcar.",
           "unlocked_by": "13b"},
    # Historic side quests (historic_beats.py, Hunter Nov 21, 2026):
    # playable past eras where Josh saves a historic figure the Death
    # Squad is trying to kill. Hunter explicitly approved these on a
    # voice call, overriding the design doc's old "visions only" rule
    # for the 1100s / 1939 — see Docs/historic-quests-plan.md.
    "H1": {"name": "105 CE, Luoyang — Cai Lun and paper", "date": "105 CE",
           "map": "L_Historic_China105", "chapter": "13b+",
           "summary": "Save Cai Lun before he presents paper to Emperor He.",
           "unlocked_by": "13b"},
    "H2": {"name": "1478, Florence — Lorenzo de' Medici", "date": "1478",
           "map": "L_Historic_Florence1478", "chapter": "13b+",
           "summary": "Save Lorenzo in the Duomo during the Pazzi conspiracy.",
           "unlocked_by": "13b"},
    "H3": {"name": "1867, Kyoto — Sakamoto Ryoma", "date": "1867",
           "map": "L_Historic_Kyoto1867", "chapter": "13b+",
           "summary": "Save Ryoma at the Omiya inn on the night of his assassination.",
           "unlocked_by": "13b"},
    "H4": {"name": "c. 2650 BCE, Saqqara — Imhotep", "date": "c. 2650 BCE",
           "map": "L_Historic_Egypt2650", "chapter": "13b+",
           "summary": "Save Imhotep before Djoser's step pyramid rises.",
           "unlocked_by": "13b"},
    "H5": {"name": "212 BCE, Syracuse — Archimedes", "date": "212 BCE",
           "map": "L_Historic_Syracuse212", "chapter": "13b+",
           "summary": "Save Archimedes from the Roman soldier in the courtyard.",
           "unlocked_by": "13b"},
    "H6": {"name": "415 CE, Alexandria — Hypatia", "date": "415 CE",
           "map": "L_Historic_Alexandria415", "chapter": "13b+",
           "summary": "Save Hypatia from the mob outside the library.",
           "unlocked_by": "13b"},
    "H7": {"name": "1503, Florence — Leonardo da Vinci", "date": "1503",
           "map": "L_Historic_Florence1503", "chapter": "13b+",
           "summary": "Save Leonardo in the workshop from the patron's man.",
           "unlocked_by": "13b"},
    "H8": {"name": "1843, London — Ada Lovelace", "date": "1843",
           "map": "L_Historic_London1843", "chapter": "13b+",
           "summary": "Save Ada Lovelace and her Notes on the Analytical Engine.",
           "unlocked_by": "13b"},
    "H9": {"name": "1898, Paris — Marie Curie", "date": "1898",
           "map": "L_Historic_Paris1898", "chapter": "13b+",
           "summary": "Save Marie Curie and her pitchblende samples in the shed.",
           "unlocked_by": "13b"},
    "H10": {"name": "1936, Cambridge — Alan Turing", "date": "1936",
            "map": "L_Historic_Cambridge1936", "chapter": "13b+",
            "summary": "Save Alan Turing and his 1936 paper at the college.",
            "unlocked_by": "13b"},
    "H11": {"name": "1455, Mainz — Johannes Gutenberg", "date": "1455",
            "map": "L_Historic_Mainz1455", "chapter": "13b+",
            "summary": "Save Gutenberg and his movable type in the press room.",
            "unlocked_by": "13b"},
    "H12": {"name": "1633, Rome — Galileo Galilei", "date": "1633",
            "map": "L_Historic_Rome1633", "chapter": "13b+",
            "summary": "Save Galileo from the Squad's man in the corridor, during the trial.",
            "unlocked_by": "13b"},
    "H13": {"name": "1854, Scutari — Florence Nightingale", "date": "1854",
            "map": "L_Historic_Scutari1854", "chapter": "13b+",
            "summary": "Save Florence Nightingale and her lamp in the ward.",
            "unlocked_by": "13b"},
    "H14": {"name": "1955, Montgomery — Rosa Parks", "date": "1955",
            "map": "L_Historic_Montgomery1955", "chapter": "13b+",
            "summary": "Save Rosa Parks from the Squad's man on the bus. Her refusal is hers.",
            "unlocked_by": "13b"},
    "H15": {"name": "1962, Langley — Katherine Johnson", "date": "1962",
            "map": "L_Historic_Langley1962", "chapter": "13b+",
            "summary": "Save Katherine Johnson and her trajectory figures at Langley.",
            "unlocked_by": "13b"},
    "H16": {"name": "1609, Prague — Johannes Kepler", "date": "1609",
            "map": "L_Historic_Prague1609", "chapter": "13b+",
            "summary": "Save Kepler and his Astronomia Nova manuscript in the study.",
            "unlocked_by": "13b"},
    "H17": {"name": "1823, Lyme Regis — Mary Anning", "date": "1823",
            "map": "L_Historic_Lyme1823", "chapter": "13b+",
            "summary": "Save Mary Anning and her first complete plesiosaur on the shore.",
            "unlocked_by": "13b"},
    "H18": {"name": "1859, Down House — Charles Darwin", "date": "1859",
            "map": "L_Historic_Downe1859", "chapter": "13b+",
            "summary": "Save Darwin and his Origin manuscript at Down House.",
            "unlocked_by": "13b"},
    "H19": {"name": "1687, Cambridge — Isaac Newton", "date": "1687",
            "map": "L_Historic_Cambridge1687", "chapter": "13b+",
            "summary": "Save Newton and his Principia manuscript at the college.",
            "unlocked_by": "13b"},
    "H20": {"name": "1863, Combahee River — Harriet Tubman", "date": "1863",
            "map": "L_Historic_Combahee1863", "chapter": "13b+",
            "summary": "Save Harriet Tubman and the Combahee landing. The raid is hers.",
            "unlocked_by": "13b"},
    "H21": {"name": "1543, Frombork — Nicolaus Copernicus", "date": "1543",
            "map": "L_Historic_Frombork1543", "chapter": "13b+",
            "summary": "Save Copernicus and his De revolutionibus manuscript in the study.",
            "unlocked_by": "13b"},
    "H22": {"name": "1865, Brno — Gregor Mendel", "date": "1865",
            "map": "L_Historic_Brno1865", "chapter": "13b+",
            "summary": "Save Mendel and his pea records in the garden.",
            "unlocked_by": "13b"},
    "H23": {"name": "1885, Paris — Louis Pasteur", "date": "1885",
            "map": "L_Historic_Paris1885", "chapter": "13b+",
            "summary": "Save Pasteur and his rabies vaccine in the laboratory.",
            "unlocked_by": "13b"},
    "H24": {"name": "1960, Gombe — Jane Goodall", "date": "1960",
            "map": "L_Historic_Gombe1960", "chapter": "13b+",
            "summary": "Save Goodall and her field notes in the clearing.",
            "unlocked_by": "13b"},
    "H25": {"name": "1962, Silver Spring — Rachel Carson", "date": "1962",
            "map": "L_Historic_SilverSpring1962", "chapter": "13b+",
            "summary": "Save Carson and her Silent Spring manuscript in the study.",
            "unlocked_by": "13b"},
    "H26": {"name": "c. 300 BCE, Alexandria — Euclid", "date": "c. 300 BCE",
            "map": "L_Historic_Alexandria300", "chapter": "13b+",
            "summary": "Save Euclid and his Elements scroll in the library.",
            "unlocked_by": "13b"},
    "H27": {"name": "c. 530 BCE, Croton — Pythagoras", "date": "c. 530 BCE",
            "map": "L_Historic_Croton530", "chapter": "13b+",
            "summary": "Save Pythagoras and his theorem tablet in the school.",
            "unlocked_by": "13b"},
    "H28": {"name": "1928, London — Alexander Fleming", "date": "1928",
            "map": "L_Historic_London1928", "chapter": "13b+",
            "summary": "Save Fleming and his penicillin plate in the laboratory.",
            "unlocked_by": "13b"},
    "H29": {"name": "1955, Pittsburgh — Jonas Salk", "date": "1955",
            "map": "L_Historic_Pittsburgh1955", "chapter": "13b+",
            "summary": "Save Salk and his polio vaccine vials in the laboratory.",
            "unlocked_by": "13b"},
    "H30": {"name": "1953, London — Rosalind Franklin", "date": "1953",
            "map": "L_Historic_London1953", "chapter": "13b+",
            "summary": "Save Franklin and her Photo 51 in the darkroom.",
            "unlocked_by": "13b"},
    "H31": {"name": "1876, Boston — Alexander Graham Bell", "date": "1876",
            "map": "L_Historic_Boston1876", "chapter": "13b+",
            "summary": "Save Bell and his telephone in the workshop.",
            "unlocked_by": "13b"},
    "H32": {"name": "1879, Menlo Park — Thomas Edison", "date": "1879",
            "map": "L_Historic_MenloPark1879", "chapter": "13b+",
            "summary": "Save Edison and his incandescent lamp in the laboratory.",
            "unlocked_by": "13b"},
    "H33": {"name": "1903, Kitty Hawk — Wilbur and Orville Wright", "date": "1903",
            "map": "L_Historic_KittyHawk1903", "chapter": "13b+",
            "summary": "Save the Wright brothers and their Flyer on the dunes.",
            "unlocked_by": "13b"},
    "H34": {"name": "1932, Harbour Grace — Amelia Earhart", "date": "1932",
            "map": "L_Historic_HarbourGrace1932", "chapter": "13b+",
            "summary": "Save Earhart and her Vega on the field.",
            "unlocked_by": "13b"},
    "H35": {"name": "1969, the Moon — Neil Armstrong", "date": "1969",
            "map": "L_Historic_Moon1969", "chapter": "13b+",
            "summary": "Save Armstrong and his Eagle on the surface.",
            "unlocked_by": "13b"},
    "H36": {"name": "1888, New York — Nikola Tesla", "date": "1888",
            "map": "L_Historic_NewYork1888", "chapter": "13b+",
            "summary": "Save Tesla and his induction motor in the workshop.",
            "unlocked_by": "13b"},
    "H37": {"name": "1837, London — Charles Babbage", "date": "1837",
            "map": "L_Historic_London1837", "chapter": "13b+",
            "summary": "Save Babbage and his Analytical Engine plans in the study.",
            "unlocked_by": "13b"},
    "H38": {"name": "1952, Philadelphia — Grace Hopper", "date": "1952",
            "map": "L_Historic_Philadelphia1952", "chapter": "13b+",
            "summary": "Save Hopper and her A-0 compiler tapes in the laboratory.",
            "unlocked_by": "13b"},
    "H39": {"name": "1829, Paris — Louis Braille", "date": "1829",
            "map": "L_Historic_Paris1829", "chapter": "13b+",
            "summary": "Save Braille and his book in the institute.",
            "unlocked_by": "13b"},
    "H40": {"name": "1983, Cape Canaveral — Sally Ride", "date": "1983",
            "map": "L_Historic_Canaveral1983", "chapter": "13b+",
            "summary": "Save Ride and her launch checklist on the pad.",
            "unlocked_by": "13b"},
}

# Fixed points (design doc ch. 5): interfering with one of these snaps
# the player back. The list is the script's key events, nothing more.
# ONE exception, Hunter-approved Nov 21, 2026: the Khan erasure is bent
# by the R2 rescue quest (rescue_anchors.py) — Josh warns the camp and
# hides the boy, never fighting the Squad at the target. The other
# fixed points stay fixed; touch_fixed_point still enforces all of them.
FIXED_POINTS = [
    "isabella_death",      # Isabella is shot in the robbery (ch. 1, S0)
    "cortaz_death",        # Cortaz is shot in Trial 1 (ch. 6)
    "capone_erasure",      # the Death Squad kills young Capone (ch. 8)
    "khan_erasure",        # the Death Squad kills Genghis Khan as a child (ch. 8)
    "ava_death",           # Ava is killed on comms in the campus (ch. 15)
    "rivers_suicide",      # Rivers shoots himself in the lab (ch. 17)
]

# Micro-ripples: small acts in an anchor that change a fact in the
# present. (anchor, act) -> (flag, present-state effect).
MICRO_RIPPLES = {
    ("A2", "warn_shopkeeper"): ("warned_shopkeeper",
                                "The shopkeeper's store is open in the present."),
    ("A2", "leave_note"): ("note_in_wall",
                           "A note you left in 2010 is still in the wall."),
    ("A2", "take_keycard"): ("keycard_2010",
                             "A 2010 keycard opens a door in S3."),
    ("A4", "copy_ledger"): ("ledger_1900s",
                            "A ledger page from 1900s Chicago is in your bag in the present."),
    ("A1", "meet_dad"): ("met_dad_young",
                         "Your dad half-remembers a stranger from 2008."),
    ("A6", "save_child"): ("saved_child_1978",
                           "A child from the 1978 fire is alive in the present."),
    # Rescue quests (rescue_anchors.py, Hunter's Nov 21 instruction).
    # The rescue always works; the ripple only sticks if Josh warned
    # the figure first (R1/R2) — R3 has no warn gate. The Khan erasure
    # is the one fixed point these quests deliberately bend, with
    # Hunter's approval; the other fixed points stay fixed.
    ("R1", "save_scholar"): ("saved_scholar_changan",
                             "The court astronomer of Chang'an is alive in the present — and history remembers him."),
    ("R2", "save_temujin"): ("saved_temujin",
                             "Young Temujin survived the steppe. History remembers a boy who was not supposed to live."),
    ("R3", "save_boy"): ("saved_chicago_boy",
                         "The neighbour boy from the Chicago raid grew up. His family is still in the city."),
    # Historic quests (historic_beats.py): saving a figure is a
    # micro-ripple — a fact in the present, never a macro state move.
    # None of these figures is a fixed point (see FIXED_POINTS above).
    ("H1", "save_cai_lun"): ("saved_cai_lun",
                             "In the present, the Lakemont library's oldest paper is dated 105 CE — and it should not exist."),
    ("H2", "save_lorenzo"): ("saved_lorenzo",
                             "In the present, Lakemont's art museum has a Medici wing. It was never built in the old timeline."),
    ("H3", "save_ryoma"): ("saved_ryoma",
                           "In the present, a letter from Ryoma is in the Lakemont archive. It arrived a hundred years late."),
    ("H4", "save_imhotep"): ("saved_imhotep",
                             "In the present, the step-pyramid plan is in the Lakemont museum. The stone remembers."),
    ("H5", "save_archimedes"): ("saved_archimedes",
                                "In the present, Archimedes' circle diagram is in the Lakemont library. Someone drew it twice."),
    ("H6", "save_hypatia"): ("saved_hypatia",
                             "In the present, the Lakemont library holds Hypatia's commentary on Euclid — a book that was burned, twice."),
    ("H7", "save_leonardo"): ("saved_leonardo",
                              "In the present, the Lakemont museum has a Leonardo sketchbook page — a flying machine, drawn in mirror writing."),
    ("H8", "save_ada"): ("saved_ada",
                         "In the present, the Lakemont library holds Ada Lovelace's Notes — the first algorithm, printed and shelved."),
    ("H9", "save_curie"): ("saved_curie",
                           "In the present, the Lakemont museum has a copy of a Curie notebook page — the originals are sealed away, and always were."),
    ("H10", "save_turing"): ("saved_turing",
                             "In the present, the Lakemont library holds Turing's 1936 paper — the machine that can be any machine."),
    ("H11", "save_gutenberg"): ("saved_gutenberg",
                                "In the present, the Lakemont library holds a Gutenberg page — printed, not copied by hand."),
    ("H12", "save_galileo"): ("saved_galileo",
                              "In the present, the Lakemont library holds Galileo's Dialogue — banned, and shelved anyway."),
    ("H13", "save_nightingale"): ("saved_nightingale",
                                  "In the present, the Lakemont library holds Nightingale's rose diagram — the deaths, counted, and counted honestly."),
    ("H14", "save_parks"): ("saved_parks",
                            "In the present, the Lakemont museum keeps a bus seat, roped off — the seat she would not give up."),
    ("H15", "save_johnson"): ("saved_johnson",
                              "In the present, the Lakemont library holds Katherine Johnson's trajectory sheet — checked by hand, flown by Glenn."),
    ("H16", "save_kepler"): ("saved_kepler",
                             "In the present, the Lakemont library holds Kepler's Astronomia Nova — Mars moves in an ellipse, and the book says so."),
    ("H17", "save_anning"): ("saved_anning",
                             "In the present, the Lakemont museum holds a plesiosaur skeleton — long neck, four flippers, dug out of a cliff."),
    ("H18", "save_darwin"): ("saved_darwin",
                             "In the present, the Lakemont library holds Darwin's Origin — first printing, 1,250 copies, sold out on the day."),
    ("H19", "save_newton"): ("saved_newton",
                             "In the present, the Lakemont library holds Newton's Principia — one law, for the apple and the Moon alike."),
    ("H20", "save_tubman"): ("saved_tubman",
                             "In the present, the Lakemont museum keeps a lantern from the Combahee — the night the river carried more than seven hundred people to freedom."),
    ("H21", "save_copernicus"): ("saved_copernicus",
                             "In the present, the Lakemont library holds Copernicus's De revolutionibus — the Earth moves, and the book says so."),
    ("H22", "save_mendel"): ("saved_mendel",
                             "In the present, the Lakemont library holds Mendel's paper — three to one, and the hidden trait, counted by hand."),
    ("H23", "save_pasteur"): ("saved_pasteur",
                             "In the present, the Lakemont library holds Pasteur's vaccine — the first rabies vaccine, and the boy lived."),
    ("H24", "save_goodall"): ("saved_goodall",
                             "In the present, the Lakemont library holds Goodall's field notes — the chimps make tools, and the notes say so."),
    ("H25", "save_carson"): ("saved_carson",
                             "In the present, the Lakemont library holds Carson's Silent Spring — the birds came back, and the book says so."),
    ("H26", "save_euclid"): ("saved_euclid",
                             "In the present, the Lakemont library holds Euclid's Elements — thirteen books, and the world proved by hand."),
    ("H27", "save_pythagoras"): ("saved_pythagoras",
                             "In the present, the Lakemont library holds Pythagoras's theorem — three, four, five, and the squares add up."),
    ("H28", "save_fleming"): ("saved_fleming",
                             "In the present, the Lakemont library holds Fleming's penicillin plate — the mould, and the ring where nothing grows."),
    ("H29", "save_salk"): ("saved_salk",
                             "In the present, the Lakemont library holds Salk's polio vaccine — grown, killed, tested, and the trial said so."),
    ("H30", "save_franklin"): ("saved_franklin",
                             "In the present, the Lakemont library holds Franklin's Photo 51 — the X, and the helix it proves."),
    ("H31", "save_bell"): ("saved_bell",
                           "In the present, the Lakemont library holds Bell's notebook — 'Mr. Watson, come here, I want you' — the first call, written down."),
    ("H32", "save_edison"): ("saved_edison",
                             "In the present, the Lakemont museum holds Edison's bulb — a cotton thread, carbonized, that burned thirteen and a half hours."),
    ("H33", "save_wrights"): ("saved_wrights",
                              "In the present, the Lakemont library holds the Wrights' photograph — twelve seconds in the air, and the world after it."),
    ("H34", "save_earhart"): ("saved_earhart",
                              "In the present, the Lakemont library holds Earhart's logbook — 2,026 miles, alone, and the field at Culmore."),
    ("H35", "save_armstrong"): ("saved_armstrong",
                                "In the present, the Lakemont library holds Armstrong's flight plan — one small step, and the Moon, and the world watching."),
    ("H36", "save_tesla"): ("saved_tesla",
                           "In the present, the Lakemont library holds Tesla's patent — 381,968, the motor that turns with no commutator."),
    ("H37", "save_babbage"): ("saved_babbage",
                             "In the present, the Lakemont library holds Babbage's plans — the Store, the Mill, and the cards that tell them what to do."),
    ("H38", "save_hopper"): ("saved_hopper",
                             "In the present, the Lakemont library holds Hopper's tape — A-0, the first compiler, and the call numbers that run it."),
    ("H39", "save_braille"): ("saved_braille",
                             "In the present, the Lakemont library holds Braille's book — six dots, and sixty-three characters, and a fingertip that reads."),
    ("H40", "save_ride"): ("saved_ride",
                           "In the present, the Lakemont library holds Ride's checklist — June 18, 1983, and the first American woman in space."),
}


def travel_unlocked(gs):
    """Has Josh got the field portal rig (ch. 13b)?"""
    return "field_rig" in gs.flags or gs.chapter in (
        "13b", "13c", "14", "15", "16", "17", "18", "19", "E")


def anchors_available(gs):
    """Anchor ids Josh can travel to right now."""
    if not travel_unlocked(gs):
        return []
    out = []
    for aid, a in ANCHORS.items():
        # A5 (1989 Miami) is locked until ch. 17 is done; A1 is the
        # Trial 1 map, always open as a revisit after 13b.
        if aid == "A5" and not gs.did_beat("J17.4"):
            continue
        out.append(aid)
    return out


def jump(gs, anchor_id):
    """Attempt a jump. Returns (ok, message). Pure: mutates gs (headache,
    flags) on success, and on a paradox snap-back."""
    if anchor_id not in ANCHORS:
        raise ValueError("unknown anchor %r (try: %s)" % (anchor_id, ", ".join(ANCHORS)))
    if not travel_unlocked(gs):
        return False, "No field rig yet. The F.A.R. salvages it in ch. 13b — until then, you can only SEE other timelines."
    if gs.headache >= BLACKOUT_HEADACHE:
        return False, "Headache 100 — blackout. Rest before you travel again."
    if anchor_id not in anchors_available(gs):
        return False, "%s is locked until ch. 17 is done." % ANCHORS[anchor_id]["name"]
    gs.add_headache(JUMP_HEADACHE)
    gs.flags.add("travelled_" + anchor_id)
    return True, "Jump: %s (%s). Headache +%.0f (now %.0f)." % (
        ANCHORS[anchor_id]["name"], ANCHORS[anchor_id]["date"],
        JUMP_HEADACHE, gs.headache)


def touch_fixed_point(gs, point):
    """Try to interfere with a fixed point. Always snaps back.
    Returns (ok=False, message) and adds a headache spike."""
    if point not in FIXED_POINTS:
        raise ValueError("unknown fixed point %r" % point)
    gs.add_headache(25.0)
    return False, ("PARADOX SNAP-BACK: %s is a fixed point. The timeline "
                   "throws you out. Headache +25 (now %.0f)." % (point, gs.headache))


def micro_ripple(gs, anchor_id, act):
    """Do a small act in an anchor. Returns (ok, message)."""
    key = (anchor_id, act)
    if key not in MICRO_RIPPLES:
        raise ValueError("no micro-ripple %r in %s" % (act, anchor_id))
    flag, effect = MICRO_RIPPLES[key]
    if flag in gs.flags:
        return True, "Already done: %s" % effect
    gs.flags.add(flag)
    return True, "Micro-ripple: %s" % effect


def validate_time_travel():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    gs = GS.GameState()
    if travel_unlocked(gs):
        errors.append("time travel unlocked at chapter P (should need ch. 13b)")
    if anchors_available(gs):
        errors.append("anchors available before the field rig")
    ok, _m = jump(gs, "A1")
    if ok:
        errors.append("jump succeeded before the field rig")
    gs.flags.add("field_rig")
    if not travel_unlocked(gs):
        errors.append("time travel still locked with the field rig flag")
    ok, _m = jump(gs, "A1")
    if not ok or gs.headache != JUMP_HEADACHE:
        errors.append("jump with the rig failed or cost the wrong headache: %s" % gs.headache)
    ok, _m = jump(gs, "A5")
    if ok:
        errors.append("1989 Miami jump succeeded before ch. 17 is done")
    gs.complete_beat("J17.4")
    if "A5" not in anchors_available(gs):
        errors.append("1989 Miami still locked after J17.4")
    ok, _m = touch_fixed_point(gs, "ava_death")
    if ok:
        errors.append("touching a fixed point (Ava's death) did not snap back")
    if gs.headache < JUMP_HEADACHE + 25.0:
        errors.append("paradox snap-back did not add headache")
    ok, _m = micro_ripple(gs, "A2", "warn_shopkeeper")
    if not ok or "warned_shopkeeper" not in gs.flags:
        errors.append("micro-ripple did not set its flag")
    try:
        micro_ripple(gs, "A2", "explode_bodega")
        errors.append("micro-ripple accepted an unknown act")
    except ValueError:
        pass
    for aid, a in ANCHORS.items():
        if a["map"] not in ("L_Trial1_Riverside2008", "L_Josh_Riverside",
                            "L_Intro_RiversHome", "L_Miami1989",
                            "L_Anchor_Bodega2010", "L_Anchor_RobberyNight",
                            "L_Anchor_Chicago1900s",
                            "L_Anchor_Changan", "L_Anchor_Steppe",
                            "L_Trial2_Riverside1978", "L_Trial3_Midtown1990s",
                            "L_Trial4_Elevated1960s", "L_Trial5_Courthouse1980s",
                            "L_Trial6_Family1990s", "L_Trial7_CityHall",
                            "L_Historic_China105", "L_Historic_Florence1478",
                            "L_Historic_Kyoto1867", "L_Historic_Egypt2650",
                            "L_Historic_Syracuse212", "L_Historic_Alexandria415",
                            "L_Historic_Florence1503", "L_Historic_London1843",
                            "L_Historic_Paris1898", "L_Historic_Cambridge1936",
                            "L_Historic_Mainz1455", "L_Historic_Rome1633",
                            "L_Historic_Scutari1854", "L_Historic_Montgomery1955",
                            "L_Historic_Langley1962", "L_Historic_Prague1609",
                            "L_Historic_Lyme1823", "L_Historic_Downe1859",
                            "L_Historic_Cambridge1687", "L_Historic_Combahee1863",
                            "L_Historic_Frombork1543", "L_Historic_Brno1865",
                            "L_Historic_Paris1885", "L_Historic_Gombe1960",
                            "L_Historic_SilverSpring1962",
                            "L_Historic_Alexandria300", "L_Historic_Croton530",
                            "L_Historic_London1928", "L_Historic_Pittsburgh1955",
                            "L_Historic_London1953",
                            "L_Historic_Boston1876", "L_Historic_MenloPark1879",
                            "L_Historic_KittyHawk1903", "L_Historic_HarbourGrace1932",
                            "L_Historic_Moon1969",
                            "L_Historic_NewYork1888", "L_Historic_London1837",
                            "L_Historic_Philadelphia1952", "L_Historic_Paris1829",
                            "L_Historic_Canaveral1983"):
            errors.append("anchor %s names unknown map %s" % (aid, a["map"]))
    return errors
