"""Exploration / collectibles / companion layer for the hub and the
anchor / Josh maps (design doc ch. 5, ch. 8, ch. 10.2).

Pure data + pure sessions, no `unreal` import. Four layers, all
optional, all found by playing rather than by following the main
objective line:

    Echoes        objects from erased timelines, visible only with
                  Timeline Sight (hold 3 s). 12 of them: two per
                  anchor map, three on L_Josh_Riverside, three in
                  1989 Miami. Finding one records flag echo_<id>.
                  (The hub's own echoes are the Q_WORLD_ECHO quest —
                  this layer is the rest of the world, not a duplicate.)
    Ledger pages  the Lakemont Ledger front page for each timeline
                  state — ten states, ten front pages. The paper
                  rewrites itself when the timeline does, and the old
                  front page stays in your bag. Reading one records
                  flag ledger_<state>.
    Journals      eight pages of Rivers' journals, hidden one per era
                  (A1 2008, A2 2010, A3 the night, A4 Chicago, A6 1978,
                  A7 1990s, the hub, 1989 Miami). Each is locked until
                  its anchor / chapter is open. Reading one records
                  flag journal_<n>.
    Conversations companion walk-and-talks (Dylan, Charlie, Ava, FAR
                  leader), 12 of them, that react to place and state:
                  the same companion says different things in S1 and
                  in S4, and a conversation expires when its state
                  passes — talk to them before the ripple, or the line
                  is gone. A finished conversation records flag
                  talked_<id> and goes in the Erased log if its state
                  is later erased.

Use from the editor console (Hunter's laptop):
    from echo_kit import collectibles as CX
    CX.find_echo(gs, "echo_bodega_menu")     # (True, text) or (False, reason)
    CX.read_ledger(gs, "S1a")
    CX.read_journal(gs, "rivers_journal_2")
    CX.conversations_for(gs)                 # what is available right now
    s = CX.open_conversation("dylan_bodega")
    s.next_line()                            # ("Dylan", "...")
    s.finish(gs)                             # records talked_dylan_bodega

Nothing here decides a design-doc question: the journals are Rivers'
own words as the design doc seeds them (he was collecting names, he
was trying to undo one night), and no conversation offers a branch
that saves Ava or Isabella — that is still Hunter's Q2.
"""
from . import anchors_beats as AB
from . import josh_beats as JB
from . import quest_beats as QB
from . import timeline as TL
from . import trials_beats as TRB

GROUND = 120.0

# Map -> bounds, for the validator. Trial 1 has no MAP_BOUNDS of its
# own; the gala/ripple bounds in visual_design.py are the source.
MAP_BOUNDS = {}
MAP_BOUNDS.update(AB.MAP_BOUNDS)
MAP_BOUNDS.update(JB.MAP_BOUNDS)
MAP_BOUNDS.update(QB.MAP_BOUNDS)
MAP_BOUNDS.update(TRB.MAP_BOUNDS)
MAP_BOUNDS["L_Trial1_Riverside2008"] = (-2850.0, 2350.0, -1500.0, 4200.0, 0.0, 900.0)

COMPANIONS = ("Dylan", "Charlie", "Ava", "FAR leader")

# ------------------------------------------------------------------ Echoes
# id, name, map, centre, states visible in, text.
ECHOES = [
    ("echo_bodega_menu", "A menu from the bodega, 2010", AB.MAP_A2, (-600, 400, GROUND),
     ["S1"], "A laminated menu. The prices are in pencil. Your dad's handwriting."),
    ("echo_counter_bell", "The counter bell", AB.MAP_A2, (-800, 0, GROUND),
     ["S1"], "The bell your dad rang when a regular came in. It rings in no timeline now."),
    ("echo_house_key", "A house key, still warm", AB.MAP_A3, (800, 400, GROUND),
     ["S0"], "Isabella's key. Warm, as if someone just held it. No one has, in years."),
    ("echo_garden_rose", "A rose, cut that morning", AB.MAP_A3, (-1500, -600, GROUND),
     ["S0"], "A rose from the garden, cut the morning of the night. It has not wilted."),
    ("echo_train_ticket", "A train ticket, Chicago 1907", AB.MAP_A4, (-1500, 0, GROUND),
     ["S1"], "A third-class ticket, Chicago to Lakemont. One way. The name is smudged out."),
    ("echo_raid_glove", "A black glove, left behind", AB.MAP_A4, (800, 0, GROUND),
     ["S1"], "A Death Squad glove, dropped in the raid. The squad never leaves things behind — except here."),
    ("echo_school_note", "A note, passed in class", JB.MAP_RIVERSIDE, (1500, 1500, GROUND),
     ["S2", "S2a"], "A folded note in Ava's handwriting: 'meet me after school'. The school is a ruin now."),
    ("echo_bodega_sign", "The Lucky Star sign, unbroken", JB.MAP_RIVERSIDE, (-500, 2000, GROUND),
     ["S2"], "The bodega sign, whole and lit. In this state the shop is rubble — the sign remembers."),
    ("echo_far_band", "A FAR armband, clean", JB.MAP_RIVERSIDE, (0, 1500, GROUND),
     ["S3", "S3a"], "A red armband, clean and new. The one Dylan wore the day he joined."),
    ("echo_miami_ticket", "A bus ticket, Miami 1989", JB.MAP_MIAMI, (-2000, 500, GROUND),
     ["S5"], "A bus ticket to Miami High, January 1989. The date is the day everything reset."),
    ("echo_library_card", "A library card, young Rivers", JB.MAP_MIAMI, (2500, -500, GROUND),
     ["S5"], "A library card in a young man's handwriting. The name is Rivers. He has not met her yet."),
    ("echo_aviator", "Aviator sunglasses, 1989", JB.MAP_MIAMI, (-1000, -1000, GROUND),
     ["S5"], "Aviators, left on a bench outside the school. Somebody's whole summer, in one object."),
]

# ------------------------------------------------------------------ Ledger pages
# state -> (headline, text, map, centre). Ten states, ten front pages.
LEDGER_PAGES = {
    "S0": ("RIVERS UNVEILS ECHO: 'THE CAR THAT THINKS'", "The Lakemont Ledger, front page. Dr. Rivers unveils the Echo at the gala. The city celebrates. Nobody knows what happens that night.", QB.MAP_HUB, (-1500, 1000, GROUND)),
    "S1": ("BODEGA OWNER SAVED — 'A MIRACLE ON DELANCEY'", "The Ledger, front page. The bodega owner who should have died in 2010 is alive. The city calls it a miracle. Josh knows what it cost.", QB.MAP_HUB, (-1500, 1000, GROUND)),
    "S1a": ("SAVED BLOCK: RIVERSIDE REOPENS", "The Ledger, front page. The block that burned in 1978 stands, and the city does not know why. A photograph shows a tenement that should be ash.", QB.MAP_HUB, (-1500, 1000, GROUND)),
    "S1b": ("RIVERS INDUSTRIES TO REBUILD RIVERSIDE", "The Ledger, front page. Rivers Industries announces a rebuild of Riverside. The logo is everywhere now. The city likes it.", QB.MAP_HUB, (-1500, 1000, GROUND)),
    "S2": ("WAR COMES TO LAKEMONT: THE FRACTURE", "The Ledger, front page. The city is split. The Death Squad patrols Delancey. The paper prints the casualty list in small type.", JB.MAP_RIVERSIDE, (1500, 1500, GROUND)),
    "S2a": ("THE ELEVATED IS GONE", "The Ledger, front page. The Elevated extension was never built. The paper runs a photograph of an empty skyline and calls it progress.", JB.MAP_RIVERSIDE, (1500, 1500, GROUND)),
    "S3": ("MARTIAL LAW DECLARED", "The Ledger, front page. Martial law. The paper prints the decree in full and the protest photographs in none.", JB.MAP_RIVERSIDE, (0, 1500, GROUND)),
    "S3a": ("NO HOME: THE FAMILIES WHO NEVER CAME", "The Ledger, front page. Families who never moved to Lakemont. An empty house on every street. The paper does not ask why.", JB.MAP_RIVERSIDE, (0, 1500, GROUND)),
    "S4": ("LOCKDOWN: THE CITY HOLDS ITS BREATH", "The Ledger, front page. Lockdown. The last free paper in Lakemont prints one line: 'We are still here.'", JB.MAP_RIVERSIDE, (-500, 2000, GROUND)),
    "S5": ("A NEW MORNING IN LAKEMONT", "The Ledger, front page. The city wakes up whole. Nobody remembers the war. Somebody, somewhere, remembers everything.", JB.MAP_MIAMI, (-2000, 500, GROUND)),
}

# ------------------------------------------------------------------ Journals
# id, anchor/chapter that unlocks it, map, centre, text.
JOURNALS = [
    ("rivers_journal_1", "A1", "L_Trial1_Riverside2008", (1000, 800, GROUND),
     "Rivers, 2008: 'The machine works. I went back and I saved him. One life. That is all I wanted. Why does it feel like a debt?'"),
    ("rivers_journal_2", "A2", AB.MAP_A2, (-700, -400, GROUND),
     "Rivers, 2010: 'I watched the bodega today. Not to change it — to remember it. The boy at the counter. He has his father's hands.'"),
    ("rivers_journal_3", "A3", AB.MAP_A3, (800, 0, GROUND),
     "Rivers, the night: 'I was there. I stood in the garden while it happened and I did nothing. The machine was not ready. That is the only excuse I have, and it is not one.'"),
    ("rivers_journal_4", "A4", AB.MAP_A4, (1000, 300, GROUND),
     "Rivers, Chicago: 'Capone kept names. I keep names. A ledger is a kind of memory — the kind that survives the people in it.'"),
    ("rivers_journal_5", "A6", TRB.MAP_T2, (-1500, 0, GROUND),
     "Rivers, 1978: 'We saved thirty people and the fire still happened. The machine gives you a smaller tragedy and calls it a victory.'"),
    ("rivers_journal_6", "A7", TRB.MAP_T3, (1500, 0, GROUND),
     "Rivers, 1990s: 'The councilman blocked my funding for three years. I erased him in an afternoon. That is when I should have stopped.'"),
    ("rivers_journal_7", "13b", QB.MAP_HUB, (-2800, -2500, GROUND),
     "Rivers, the ghost lab: 'The assistant asked me what the machine is for. I said: to undo one night. She did not ask which night. She knew.'"),
    ("rivers_journal_8", "E", JB.MAP_MIAMI, (2500, -500, GROUND),
     "Rivers, 1989: 'I am seventeen again and I do not know her yet. That is the gift and the punishment. Start over. Do it right this time.'"),
]

# ------------------------------------------------------------------ Historic layer
# (historic_beats.py, Hunter Nov 21, 2026.) Five Echoes and five field
# notes, one per historic quest — kept in SEPARATE lists so the base
# counts (12 Echoes / 8 journals) that the validator pins do not move.
# An Echo here is an object from the era Josh saved; a field note is
# what Josh writes down after the quest, in the present.
HISTORIC_ECHOES = [
    ("echo_paper_sheet", "A sheet of paper, 105 CE", "L_Historic_China105", (1000, 300, GROUND),
     ["S3"], "A sheet of paper, still damp. The first sheet, or close enough to it."),
    ("echo_pazzi_dagger", "A dagger, dropped in the Duomo", "L_Historic_Florence1478", (1200, 400, GROUND),
     ["S3"], "A dagger, dropped on the Duomo floor. It never reached Lorenzo."),
    ("echo_ryoma_letter", "A letter, half-written, Kyoto", "L_Historic_Kyoto1867", (800, 0, GROUND),
     ["S3"], "A letter about a Japan that does not exist yet. It got written, this time."),
    ("echo_reed_plan", "A reed plan, Saqqara", "L_Historic_Egypt2650", (1200, 300, GROUND),
     ["S3"], "A plan drawn in reed ink: a pyramid, in steps. The first one ever drawn."),
    ("echo_sand_circle", "A circle, drawn in sand", "L_Historic_Syracuse212", (1000, 300, GROUND),
     ["S3"], "A circle in the sand, unbroken. The soldier's boot never landed in it."),
    ("echo_hypatia_scroll", "A scroll, Euclid's Elements", "L_Historic_Alexandria415", (1000, 300, GROUND),
     ["S3"], "A scroll, on Euclid — Hypatia's commentary, copied by a student who stayed."),
    ("echo_leonardo_sketch", "A sketch, a flying machine", "L_Historic_Florence1503", (1000, 300, GROUND),
     ["S3"], "A sketch, a wing, drawn in mirror writing. It never flew — but it was drawn."),
    ("echo_ada_notes", "Notes, on the Analytical Engine", "L_Historic_London1843", (1000, 300, GROUND),
     ["S3"], "Notes in the margin — the first algorithm, written before the machine existed."),
    ("echo_curie_notebook", "A notebook page, Paris", "L_Historic_Paris1898", (1000, 300, GROUND),
     ["S3"], "A notebook page, in her hand. It is a copy — the originals are too dangerous to touch."),
    ("echo_turing_paper", "A paper, On Computable Numbers", "L_Historic_Cambridge1936", (1000, 300, GROUND),
     ["S3"], "A paper, on a machine that can be any machine. The ink is still fresh."),
    ("echo_gutenberg_page", "A printed page, Mainz", "L_Historic_Mainz1455", (1000, 300, GROUND),
     ["S3"], "A page, printed — the letters are even, the ink is black, and no hand wrote it."),
    ("echo_galileo_dialogue", "A book, the Dialogue", "L_Historic_Rome1633", (1000, 300, GROUND),
     ["S3"], "A book, banned and read anyway. The Earth moves, in print."),
    ("echo_nightingale_rose", "A rose diagram, Scutari", "L_Historic_Scutari1854", (1000, 300, GROUND),
     ["S3"], "A rose, drawn in colour — the deaths, counted by cause, honestly."),
    ("echo_parks_transfer", "A bus transfer, Montgomery", "L_Historic_Montgomery1955", (1000, 300, GROUND),
     ["S3"], "A transfer, punched. The seat it came with is empty no longer."),
    ("echo_johnson_sheet", "A trajectory sheet, Langley", "L_Historic_Langley1962", (1000, 300, GROUND),
     ["S3"], "A sheet, of numbers in pencil. Checked by hand. Flown, around the Earth."),
    ("echo_kepler_ellipse", "An ellipse, drawn in chalk", "L_Historic_Prague1609", (1000, 300, GROUND),
     ["S3"], "An ellipse, in chalk. Mars moves on it, and the heavens are not perfect circles."),
    ("echo_anning_fossil", "A fossil, from the cliff", "L_Historic_Lyme1823", (1000, 300, GROUND),
     ["S3"], "A fossil, from the cliff — a long neck, four flippers, the first complete one."),
    ("echo_darwin_finch", "A finch, stuffed", "L_Historic_Downe1859", (1000, 300, GROUND),
     ["S3"], "A finch, stuffed. Its beak is the whole argument, in miniature."),
    ("echo_newton_prism", "A prism, from the sill", "L_Historic_Cambridge1687", (1000, 300, GROUND),
     ["S3"], "A prism, from the sill. White light goes in, and colour comes out."),
    ("echo_tubman_lantern", "A lantern, shuttered", "L_Historic_Combahee1863", (1000, 300, GROUND),
     ["S3"], "A lantern, shuttered. It signalled the boats, and the river carried them out."),
    ("echo_copernicus_book", "A book, De revolutionibus, Frombork", "L_Historic_Frombork1543", (1000, 300, GROUND),
     ["S3"], "A book, printed — the Earth moves, and it says so in print."),
    ("echo_mendel_peas", "A pea pod, split open, Brno", "L_Historic_Brno1865", (1000, 300, GROUND),
     ["S3"], "A pea pod, split open. Tall and short, three to one — the hidden trait, counted by hand."),
    ("echo_pasteur_vial", "A vial, of weakened rabies, Paris", "L_Historic_Paris1885", (1000, 300, GROUND),
     ["S3"], "A vial, of weakened rabies. Dried fourteen days, and a boy lived because of it."),
    ("echo_goodall_grass", "A blade of grass, stripped, Gombe", "L_Historic_Gombe1960", (1000, 300, GROUND),
     ["S3"], "A blade of grass, stripped. A chimpanzee's tool — the first one ever seen."),
    ("echo_carson_feather", "A robin's feather, Silver Spring", "L_Historic_SilverSpring1962", (1000, 300, GROUND),
     ["S3"], "A feather, from a robin. The birds came back — the book said they would."),
    ("echo_euclid_scroll", "A scroll, the Elements, Alexandria", "L_Historic_Alexandria300", (1000, 300, GROUND),
     ["S3"], "A scroll, the Elements — thirteen books, and the world proved by hand."),
    ("echo_pythagoras_tablet", "A tablet, the theorem, Croton", "L_Historic_Croton530", (1000, 300, GROUND),
     ["S3"], "A tablet, the theorem — three, four, five, and the squares add up."),
    ("echo_fleming_plate", "A petri dish, green, London", "L_Historic_London1928", (1000, 300, GROUND),
     ["S3"], "A petri dish, gone green — the mould, and the ring where nothing grows."),
    ("echo_salk_vial", "A vial, the vaccine, Pittsburgh", "L_Historic_Pittsburgh1955", (1000, 300, GROUND),
     ["S3"], "A vial, the vaccine — grown, killed, tested, and the trial said so."),
    ("echo_franklin_photo", "A photograph, Photo 51, London", "L_Historic_London1953", (1000, 300, GROUND),
     ["S3"], "A photograph, Photo 51 — the X, and the helix it proves."),
    ("echo_bell_receiver", "A receiver, pressed to an ear, Boston", "L_Historic_Boston1876", (1000, 300, GROUND),
     ["S3"], "A receiver, pressed to an ear. The first call came through it — 'Mr. Watson, come here, I want you.'"),
    ("echo_edison_bulb", "A bulb, still warm, Menlo Park", "L_Historic_MenloPark1879", (1000, 300, GROUND),
     ["S3"], "A bulb, still warm. A cotton thread, carbonized, burned thirteen and a half hours in it."),
    ("echo_wright_flyer", "A photograph, twelve seconds, Kitty Hawk", "L_Historic_KittyHawk1903", (1000, 300, GROUND),
     ["S3"], "A photograph, twelve seconds in the air. The Flyer is on the rail, and then it is not."),
    ("echo_earhart_vega", "A red Vega, on the grass, Harbour Grace", "L_Historic_HarbourGrace1932", (1000, 300, GROUND),
     ["S3"], "A red Vega, on the grass. One pilot, one aeroplane, 2,026 miles of ocean ahead of it."),
    ("echo_armstrong_boot", "A bootprint, in grey dust, the Moon", "L_Historic_Moon1969", (1000, 300, GROUND),
     ["S3"], "A bootprint, in grey dust. The first step — one small step, and the world watching."),
    ("echo_tesla_patent", "A patent, 381,968, New York", "L_Historic_NewYork1888", (1000, 300, GROUND),
     ["S3"], "A patent, dated May 1, 1888 — the electro-magnetic motor, and the field that turns."),
    ("echo_babbage_plan", "A plan, the Engine, London", "L_Historic_London1837", (1000, 300, GROUND),
     ["S3"], "A plan, for a machine that eats its own tail — the Store, the Mill, and the cards."),
    ("echo_hopper_tape", "A tape, A-0, Philadelphia", "L_Historic_Philadelphia1952", (1000, 300, GROUND),
     ["S3"], "A tape, of call numbers — the first compiler, and the machine that does the copying."),
    ("echo_braille_book", "A book, by means of dots, Paris", "L_Historic_Paris1829", (1000, 300, GROUND),
     ["S3"], "A book, by means of dots — six dots, and sixty-three characters, and a fingertip that reads."),
    ("echo_ride_checklist", "A checklist, STS-7, Cape Canaveral", "L_Historic_Canaveral1983", (1000, 300, GROUND),
     ["S3"], "A checklist, for the launch — June 18, 1983, and the first American woman in space."),
]

# id, historic chapter that unlocks it, map, centre, text.
HISTORIC_NOTES = [
    ("historic_note_1", "H1", "L_Historic_China105", (800, 0, GROUND),
     "Josh, Luoyang: 'Paper. He held it up and an emperor nodded. The Squad wanted the world to stay illiterate. It didn't.'"),
    ("historic_note_2", "H2", "L_Historic_Florence1478", (800, 0, GROUND),
     "Josh, Florence: 'Giuliano died anyway. History took him, not the Squad. I keep thinking about which deaths are mine to stop.'"),
    ("historic_note_3", "H3", "L_Historic_Kyoto1867", (800, 0, GROUND),
     "Josh, Kyoto: 'Ryoma slipped out the back in the snow. The letters went with him. Some futures are worth a door held shut.'"),
    ("historic_note_4", "H4", "L_Historic_Egypt2650", (800, 0, GROUND),
     "Josh, Saqqara: 'He said the plan must outlive him. It did. It outlived all of us, by four thousand years.'"),
    ("historic_note_5", "H5", "L_Historic_Syracuse212", (800, 0, GROUND),
     "Josh, Syracuse: 'Do not disturb my circles. He was right. Some things are worth standing in front of a sword for.'"),
    ("historic_note_6", "H6", "L_Historic_Alexandria415", (800, 0, GROUND),
     "Josh, Alexandria: 'She taught geometry while the city burned around her. The mob wanted her dead for knowing things. She kept teaching.'"),
    ("historic_note_7", "H7", "L_Historic_Florence1503", (800, 0, GROUND),
     "Josh, Florence: 'He draws everything — wings, hands, smiles. The Squad wanted one sketch burned. They got paint on their shoes instead.'"),
    ("historic_note_8", "H8", "L_Historic_London1843", (800, 0, GROUND),
     "Josh, London: 'She wrote a program for a machine that did not exist yet. The first algorithm, and the Squad could not even read it.'"),
    ("historic_note_9", "H9", "L_Historic_Paris1898", (800, 0, GROUND),
     "Josh, Paris: 'She stirs pitchblende in a shed and finds a new element. The Squad wanted the glow gone. The glow stayed.'"),
    ("historic_note_10", "H10", "L_Historic_Cambridge1936", (800, 0, GROUND),
     "Josh, Cambridge: 'A machine that can be any machine. He wrote it down in 1936, and the Squad wanted the paper. The paper won.'"),
    ("historic_note_11", "H11", "L_Historic_Mainz1455", (800, 0, GROUND),
     "Josh, Mainz: 'He set the type backwards, and the words came out forwards. The Squad wanted the press. The press won.'"),
    ("historic_note_12", "H12", "L_Historic_Rome1633", (800, 0, GROUND),
     "Josh, Rome: 'An old man, on trial for saying the Earth moves. It moves. The trial could not stop it.'"),
    ("historic_note_13", "H13", "L_Historic_Scutari1854", (800, 0, GROUND),
     "Josh, Scutari: 'She counted the dead honestly, and the counting changed everything. The lamp never went out.'"),
    ("historic_note_14", "H14", "L_Historic_Montgomery1955", (800, 0, GROUND),
     "Josh, Montgomery: 'She stayed in her seat. That was her choice, not mine. I only stopped the man who wanted to stop her.'"),
    ("historic_note_15", "H15", "L_Historic_Langley1962", (800, 0, GROUND),
     "Josh, Langley: 'She checked the numbers by hand, and a man flew on them. The machine agreed with her. It always did.'"),
    ("historic_note_16", "H16", "L_Historic_Prague1609", (800, 0, GROUND),
     "Josh, Prague: 'He spent years on Mars, and the answer was an ellipse. The heavens are not perfect circles, and the book says so.'"),
    ("historic_note_17", "H17", "L_Historic_Lyme1823", (800, 0, GROUND),
     "Josh, Lyme Regis: 'She reads stone like a book, and the cliff gave her a sea dragon. Twenty-four years old, and she found what the men missed.'"),
    ("historic_note_18", "H18", "L_Historic_Downe1859", (800, 0, GROUND),
     "Josh, Down House: 'Twenty years he waited to publish, and the first printing sold out in a day. The finches were right all along.'"),
    ("historic_note_19", "H19", "L_Historic_Cambridge1687", (800, 0, GROUND),
     "Josh, Cambridge: 'One law, for the apple and the Moon. Halley had to talk him into printing it, and the world has run on it ever since.'"),
    ("historic_note_20", "H20", "L_Historic_Combahee1863", (800, 0, GROUND),
     "Josh, Combahee: 'She scouted the river herself, and the boats came in on her lantern. The raid was hers. I only stopped the man who wanted to stop her.'"),
    ("historic_note_21", "H21", "L_Historic_Frombork1543", (800, 0, GROUND),
     "Josh, Frombork: 'He moved the Earth and put the Sun at the centre, and the Squad wanted the book. The book won.'"),
    ("historic_note_22", "H22", "L_Historic_Brno1865", (800, 0, GROUND),
     "Josh, Brno: 'He counted peas in their thousands, and the answer was three to one. The Squad wanted the notebook. The notebook won.'"),
    ("historic_note_23", "H23", "L_Historic_Paris1885", (800, 0, GROUND),
     "Josh, Paris: 'He held a needle no one had ever tried, and a boy lived. The Squad wanted the vial. The vial won.'"),
    ("historic_note_24", "H24", "L_Historic_Gombe1960", (800, 0, GROUND),
     "Josh, Gombe: 'A chimpanzee fished for termites with a blade of grass, and the world had to admit only humans do not make tools. The Squad wanted the notes. The notes won.'"),
    ("historic_note_25", "H25", "L_Historic_SilverSpring1962", (800, 0, GROUND),
     "Josh, Silver Spring: 'She counted the dead birds and wrote the book anyway, and the chemical companies called her a hysterical woman. The Squad wanted the manuscript. The manuscript won.'"),
    ("historic_note_26", "H26", "L_Historic_Alexandria300", (800, 0, GROUND),
     "Josh, Alexandria: 'He proved the world with a straightedge and a compass, and the Squad wanted the scroll. The scroll won.'"),
    ("historic_note_27", "H27", "L_Historic_Croton530", (800, 0, GROUND),
     "Josh, Croton: 'He drew a triangle in the sand and proved the world is numbers, and the Squad wanted the tablet. The tablet won.'"),
    ("historic_note_28", "H28", "L_Historic_London1928", (800, 0, GROUND),
     "Josh, London: 'He came back from holiday and the plate had gone green, and the green killed the bacteria. The Squad wanted the plate. The plate won.'"),
    ("historic_note_29", "H29", "L_Historic_Pittsburgh1955", (800, 0, GROUND),
     "Josh, Pittsburgh: 'He grew the virus, killed it, and tested it on nearly two million children, and the trial said it worked. The Squad wanted the vials. The vials won.'"),
    ("historic_note_30", "H30", "L_Historic_London1953", (800, 0, GROUND),
     "Josh, London: 'She took the photograph that showed the double helix, and the men who read it did not ask her. The Squad wanted the film. The film won.'"),
    ("historic_note_31", "H31", "L_Historic_Boston1876", (800, 0, GROUND),
     "Josh, Boston: 'He spoke into a box of wire, and his assistant heard him in the next room. The Squad wanted the call. The call won.'"),
    ("historic_note_32", "H32", "L_Historic_MenloPark1879", (800, 0, GROUND),
     "Josh, Menlo Park: 'He tried two thousand filaments, and a piece of sewing thread was the one. The Squad wanted the bulb. The bulb won.'"),
    ("historic_note_33", "H33", "L_Historic_KittyHawk1903", (800, 0, GROUND),
     "Josh, Kitty Hawk: 'Twelve seconds, a hundred and twenty feet, and a photograph. The Squad wanted the Flyer. The Flyer won.'"),
    ("historic_note_34", "H34", "L_Historic_HarbourGrace1932", (800, 0, GROUND),
     "Josh, Harbour Grace: 'She flew an ocean alone, with a leaking tank and ice on the wings. The Squad wanted the Vega. The Vega won.'"),
    ("historic_note_35", "H35", "L_Historic_Moon1969", (800, 0, GROUND),
     "Josh, the Moon: 'He stepped off the ladder and into grey dust, and the whole world was watching. The Squad wanted the Eagle. The Eagle won.'"),
    ("historic_note_36", "H36", "L_Historic_NewYork1888", (800, 0, GROUND),
     "Josh, New York: 'He wound a coil and the field turned, and the motor needed no commutator. The Squad wanted the patent. The patent won.'"),
    ("historic_note_37", "H37", "L_Historic_London1837", (800, 0, GROUND),
     "Josh, London: 'He drew a machine that could do any sum, and the cards told it what to do. The Squad wanted the plans. The plans won.'"),
    ("historic_note_38", "H38", "L_Historic_Philadelphia1952", (800, 0, GROUND),
     "Josh, Philadelphia: 'She taught the machine to do its own copying, and the copying stopped being the work. The Squad wanted the tape. The tape won.'"),
    ("historic_note_39", "H39", "L_Historic_Paris1829", (800, 0, GROUND),
     "Josh, Paris: 'He was fifteen, and he cut twelve dots down to six, and the blind could read. The Squad wanted the book. The book won.'"),
    ("historic_note_40", "H40", "L_Historic_Canaveral1983", (800, 0, GROUND),
     "Josh, Cape Canaveral: 'She flew with four men and a checklist, and came home with the first step taken. The Squad wanted the launch. The launch won.'"),
]


def find_historic_echo(gs, echo_id):
    """Record a historic Echo as found. Returns (ok, text or reason)."""
    for eid, _name, _map, _c, states, text in HISTORIC_ECHOES:
        if eid != echo_id:
            continue
        if "echo_%s" % echo_id in gs.flags:
            return False, "Already found: %s" % echo_id
        if gs.timeline_sid not in states:
            return False, "That Echo is not visible in %s." % gs.timeline_sid
        gs.flags.add("echo_%s" % echo_id)
        return True, text
    return False, "No historic Echo called %s." % echo_id


def read_historic_note(gs, nid):
    """Record a historic field note as read. Locked until its quest is
    complete (flag historic_<chapter>_complete)."""
    for entry in HISTORIC_NOTES:
        if entry[0] != nid:
            continue
        _nid, chapter, _map, _c, text = entry
        if "historic_%s_complete" % chapter.lower() not in gs.flags:
            return False, "That note is locked — finish %s first." % chapter
        if "note_%s" % nid in gs.flags:
            return False, "Already read: %s." % nid
        gs.flags.add("note_%s" % nid)
        return True, text
    return False, "No historic note called %s." % nid


def validate_historic_collectibles():
    """Offline checks for the historic Echoes / field notes."""
    from . import historic_beats as HB
    errors = []

    def _hb_in_bounds(map_name, centre):
        b = HB.MAP_BOUNDS.get(map_name)
        if b is None:
            return False
        return b[0] <= centre[0] <= b[1] and b[2] <= centre[1] <= b[3]

    seen = set()
    for eid, name, map_name, centre, states, text in HISTORIC_ECHOES:
        if eid in seen:
            errors.append("historic echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in HB.MAP_BOUNDS:
            errors.append("historic echo %s names unknown map %s" % (eid, map_name))
        elif not _hb_in_bounds(map_name, centre):
            errors.append("historic echo %s centre %s outside %s" % (eid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("historic echo %s names unknown state %s" % (eid, s))
        if not name or not text:
            errors.append("historic echo %s has empty name/text" % eid)
    if len(HISTORIC_ECHOES) != 40:
        errors.append("historic echoes are %d, expected 40" % len(HISTORIC_ECHOES))
    seen = set()
    for nid, chapter, map_name, centre, text in HISTORIC_NOTES:
        if nid in seen:
            errors.append("historic note %s listed twice" % nid)
        seen.add(nid)
        if chapter not in HB.CHAPTERS:
            errors.append("historic note %s names unknown chapter %s" % (nid, chapter))
        if map_name not in HB.MAP_BOUNDS:
            errors.append("historic note %s names unknown map %s" % (nid, map_name))
        elif not _hb_in_bounds(map_name, centre):
            errors.append("historic note %s centre %s outside %s" % (nid, centre, map_name))
        if not text:
            errors.append("historic note %s has empty text" % nid)
    if len(HISTORIC_NOTES) != 40:
        errors.append("historic notes are %d, expected 40" % len(HISTORIC_NOTES))
    return errors


# ------------------------------------------------------------------ Sprint 4 layer
# (deepen4, Nov 21, 2026.) Six more Echoes (two per anchor map, one
# per historic map visited in the new beats), three of Josh's field
# notes (one per anchor — the historic quests already have theirs),
# and six companion walk-and-talks that react to the new micro-ripples
# in the present-day hub. Kept in SEPARATE lists so the base counts
# (12 Echoes / 8 journals / 10 Ledger pages) do not move; the
# conversations are appended to CONVERSATIONS at import, like the hub
# ones, so conversations_for() and the Journal see them.
DEEPEN4_ECHOES = [
    ("echo_bodega_receipt", "A receipt, 2010", AB.MAP_A2, (-600, 400, GROUND),
     ["S1"], "A receipt for a delivery that never arrived — the shop closed before it came."),
    ("echo_isabella_earring", "An earring, lost in the garden", AB.MAP_A3, (-1500, -600, GROUND),
     ["S0"], "An earring, lost in the garden the night she died. It should have been found years ago."),
    ("echo_chicago_ticket_stub", "A streetcar ticket, Chicago", AB.MAP_A4, (-1500, 0, GROUND),
     ["S1"], "A streetcar ticket, punched twice. The neighbour boy's ride home, the night of the raid."),
    ("echo_luoyang_inkstone", "An inkstone, Luoyang", "L_Historic_China105", (800, 0, GROUND),
     ["S3"], "An inkstone, worn smooth on one side. Someone signed a presentation with it."),
    ("echo_kyoto_lantern", "A paper lantern, Kyoto", "L_Historic_Kyoto1867", (-1800, 600, GROUND),
     ["S3"], "A paper lantern, still burning low. It burned all night, and nobody put it out."),
    ("echo_syracuse_lever", "A lever, Syracuse", "L_Historic_Syracuse212", (1000, 300, GROUND),
     ["S3"], "A wooden lever, by the wall. Archimedes drew it in the sand, then built it."),
]

# id, anchor that unlocks it, map, centre, text.
ANCHOR_NOTES = [
    ("anchor_note_a2", "A2", AB.MAP_A2, (-1000, 0, GROUND),
     "Josh, 2010: 'I watched my dad close the shop. The shutter, the till, the key under the mat. The robbers knew his routine. He never had a chance — and he never knew it.'"),
    ("anchor_note_a3", "A3", AB.MAP_A3, (800, 0, GROUND),
     "Josh, the night: 'Rivers was in the garden. He watched it happen and did nothing, because the machine was not ready. I understand him now. I hate that I understand him.'"),
    ("anchor_note_a4", "A4", AB.MAP_A4, (1000, 300, GROUND),
     "Josh, Chicago: 'The squad took the ledger and left the apartment standing. They were careful. Careful is worse than cruel — cruel you can fight. Careful you can only watch.'"),
]

# id, companion, map, centre, states available in, expires after state,
# prompt, lines [(speaker, text)] — same shape as CONVERSATIONS. All
# six react to a Sprint 4 micro-ripple in the present-day hub, so they
# live in S3/S3a/S4, after the field rig is built.
DEEPEN4_CONVERSATIONS = [
    ("dylan_paper", "Dylan", QB.MAP_HUB, (-1500, 1000, GROUND), ["S3", "S3a"], "S4",
     "Walk with Dylan past the library.",
     [("Dylan", "The library's oldest paper is dated 105 CE. It should not exist."),
      ("Josh", "It exists because someone held it up in the light, two thousand years ago."),
      ("Dylan", "You did that. Say it out loud sometime — it helps.")]),
    ("charlie_medici", "Charlie", QB.MAP_HUB, (2470, 300, GROUND), ["S3"], "S3a",
     "Walk with Charlie past the museum.",
     [("Charlie", "The museum has a Medici wing now. And a bell they ring on Easter."),
      ("Josh", "Lorenzo lived. The bell is the receipt."),
      ("Charlie", "A receipt for a life. I will take that deal every time.")]),
    ("ava_ryoma", "Ava", QB.MAP_HUB, (0, 1500, GROUND), ["S3", "S3a"], "S4",
     "Walk with Ava past the archive.",
     [("Ava", "The archive has two letters from Ryoma now. Two. Same handwriting, same night."),
      ("Josh", "One is the original. One is the copy I carried out in the snow."),
      ("Ava", "History doubled him. You doubled him. Remember that when it gets hard.")]),
    ("far_imhotep", "FAR leader", QB.MAP_HUB, (0, 0, GROUND), ["S3"], "S3a",
     "Walk with the FAR leader past the museum.",
     [("FAR leader", "The step-pyramid plan is in the museum. And a chisel, labelled wrong."),
      ("Josh", "Imhotep lived. The plan outlived him by four thousand years."),
      ("FAR leader", "Then build like that. Build something that outlives the people trying to stop it.")]),
    ("dylan_archimedes", "Dylan", QB.MAP_HUB, (-1500, 1000, GROUND), ["S3", "S3a"], "S4",
     "Walk with Dylan past the library.",
     [("Dylan", "The library has Archimedes' circles now. Drawn twice. Same hand, two thousand years apart."),
      ("Josh", "Once in the sand, once on paper. The sand one is gone. The paper one is ours."),
      ("Dylan", "Drawn twice means remembered twice. That is the whole job, isn't it.")]),
    ("charlie_bodega_key", "Charlie", QB.MAP_HUB, (-1500, 900, GROUND), ["S3"], "S3a",
     "Walk with Charlie past the bodega.",
     [("Charlie", "The bodega is a ruin. But the wall still has your note in it, and the key still fits."),
      ("Josh", "2010. He closed the shop the same way every night. The robbers knew his routine."),
      ("Charlie", "Then we change the routine. That is what you do now — you change routines.")]),
]


def find_deepen4_echo(gs, echo_id):
    """Record a Sprint 4 Echo as found. Returns (ok, text or reason)."""
    for eid, _name, _map, _c, states, text in DEEPEN4_ECHOES:
        if eid != echo_id:
            continue
        if "echo_%s" % echo_id in gs.flags:
            return False, "Already found: %s" % echo_id
        if gs.timeline_sid not in states:
            return False, "That Echo is not visible in %s." % gs.timeline_sid
        gs.flags.add("echo_%s" % echo_id)
        return True, text
    return False, "No Sprint 4 Echo called %s." % echo_id


def read_anchor_note(gs, nid):
    """Record an anchor field note as read. Locked until its anchor is
    complete (flag anchor_<a>_complete)."""
    for entry in ANCHOR_NOTES:
        if entry[0] != nid:
            continue
        _nid, anchor, _map, _c, text = entry
        if "anchor_%s_complete" % anchor.lower() not in gs.flags:
            return False, "That note is locked — finish %s first." % anchor
        if "note_%s" % nid in gs.flags:
            return False, "Already read: %s." % nid
        gs.flags.add("note_%s" % nid)
        return True, text
    return False, "No anchor note called %s." % nid


def validate_deepen4_collectibles():
    """Offline checks for the Sprint 4 Echoes / anchor notes /
    conversations. Returns a list of error strings (empty = ok)."""
    from . import historic_beats as HB
    errors = []

    def _in_bounds(map_name, centre):
        b = MAP_BOUNDS.get(map_name) or HB.MAP_BOUNDS.get(map_name)
        if b is None:
            return False
        return b[0] <= centre[0] <= b[1] and b[2] <= centre[1] <= b[3]

    seen = set()
    for eid, name, map_name, centre, states, text in DEEPEN4_ECHOES:
        if eid in seen:
            errors.append("deepen4 echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in MAP_BOUNDS and map_name not in HB.MAP_BOUNDS:
            errors.append("deepen4 echo %s names unknown map %s" % (eid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("deepen4 echo %s centre %s outside %s" % (eid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("deepen4 echo %s names unknown state %s" % (eid, s))
        if not name or not text:
            errors.append("deepen4 echo %s has empty name/text" % eid)
    if len(DEEPEN4_ECHOES) != 6:
        errors.append("deepen4 echoes are %d, expected 6" % len(DEEPEN4_ECHOES))
    seen = set()
    for nid, anchor, map_name, centre, text in ANCHOR_NOTES:
        if nid in seen:
            errors.append("anchor note %s listed twice" % nid)
        seen.add(nid)
        if anchor not in AB.CHAPTERS:
            errors.append("anchor note %s names unknown anchor %s" % (nid, anchor))
        if map_name not in MAP_BOUNDS:
            errors.append("anchor note %s names unknown map %s" % (nid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("anchor note %s centre %s outside %s" % (nid, centre, map_name))
        if not text:
            errors.append("anchor note %s has empty text" % nid)
    if len(ANCHOR_NOTES) != 3:
        errors.append("anchor notes are %d, expected 3" % len(ANCHOR_NOTES))
    seen = set()
    for conv in DEEPEN4_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("deepen4 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("deepen4 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("deepen4 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("deepen4 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("deepen4 conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("deepen4 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("deepen4 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("deepen4 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("deepen4 conversation %s line from unknown speaker %s" % (cid, speaker))
    if len(DEEPEN4_CONVERSATIONS) != 6:
        errors.append("deepen4 conversations are %d, expected 6" % len(DEEPEN4_CONVERSATIONS))
    return errors


# ------------------------------------------------------------------ Detail pass 4 layer
# (Nov 21, 2026.) Four more Echoes, two of Josh's field notes, and
# eight companion walk-and-talks that react to the new pass-4
# dressing — the fictional signage, the blue ceramic tile, the lush
# lawns, the FAR radio, the payphone. Kept in SEPARATE lists so the
# base counts (12 Echoes / 8 journals / 10 Ledger pages) do not move;
# the conversations are appended to CONVERSATIONS at import, like the
# hub and deepen4 ones, so conversations_for() and the Journal see
# them. Every line references a dressing item or model placement from
# graphics_detail4.py, so the world and the words cannot drift.
DETAIL4_ECHOES = [
    ("echo_deli_receipt", "A receipt, Lucky Star Deli", QB.MAP_HUB, (-1400, 900, GROUND),
     ["S1"], "A receipt from the Lucky Star Deli, 2010. Two coffees, one sandwich. Somebody's lunch, the day before everything changed."),
    ("echo_dance_ticket", "A dance ticket, Miami High 1989", JB.MAP_MIAMI, (2000, 1500, GROUND),
     ["S5"], "A ticket to the spring dance, Miami High, 1989. Somebody kept it in a library book for ten years."),
    ("echo_radio_dial", "A radio dial card", JB.MAP_FAR, (500, 500, GROUND),
     ["S3"], "A card with the FAR radio frequencies, written in pencil. The handwriting is Charlie's. The dial still works."),
    ("echo_blue_tile", "A blue ceramic tile", JB.MAP_MIAMI, (2000, -500, GROUND),
     ["S5"], "One blue ceramic tile, pried loose from the Miami High bathroom floor. Genuinely blue — the pattern tile in the gala was never this blue."),
]

# id, chapter that unlocks it, map, centre, text (Josh's field notes).
DETAIL4_JOURNALS = [
    ("detail4_journal_1", "7", QB.MAP_HUB, (-1500, 1000, GROUND),
     "Josh, ch. 7: 'The deli sign is still up. Lucky Star Deli, same menu board, same prices in pencil. The city changed around it and the sign did not notice.'"),
    ("detail4_journal_2", "18", JB.MAP_MIAMI, (2500, -500, GROUND),
     "Josh, ch. 18: 'The dance poster is still on the wall. Spring dance, 1989. He is seventeen and he does not know her yet, and the poster knows it before he does.'"),
]

# id, companion, map, centre, states available in, expires after state,
# prompt, lines [(speaker, text)] — same shape as CONVERSATIONS.
DETAIL4_CONVERSATIONS = [
    ("d4_deli_sign", "Dylan", QB.MAP_HUB, (-1400, 900, GROUND), ["S1"], "S1a",
     "Walk with Dylan past the Lucky Star Deli.",
     [("Dylan", "The deli menu board still lists the same sandwiches. Same prices, in pencil."),
      ("Josh", "My dad used to eat here. Before the night. Before all of it."),
      ("Dylan", "Then the sign stays. Whatever else we change, the sign stays.")]),
    ("d4_payphone", "Dylan", QB.MAP_HUB, (-500, 2500, GROUND), ["S2"], "S2a",
     "Walk with Dylan past the payphone.",
     [("Dylan", "The payphone still works. I checked. Nobody calls anybody anymore, but it works."),
      ("Josh", "Who would you call?"),
      ("Dylan", "Nobody. That is the point — in this city, the phone that works is the one nobody uses.")]),
    ("d4_far_poster", "Charlie", QB.MAP_HUB, (2000, 2000, GROUND), ["S3"], "S3a",
     "Walk with Charlie past the FAR poster wall.",
     [("Charlie", "We pasted these up in one night. Five hundred posters, and the wall held them all."),
      ("Josh", "The squad tears them down by morning."),
      ("Charlie", "They do. And we paste them up again by night. That is the whole war, Josh.")]),
    ("d4_sewer_arrow", "Charlie", JB.MAP_SEWERS, (-1000, 500, GROUND), ["S3"], "S3a",
     "Walk with Charlie through the sewers.",
     [("Charlie", "The arrow is still there. Somebody painted it in a hurry and it still points the right way."),
      ("Josh", "FAR painted it?"),
      ("Charlie", "Somebody did. In a sewer, an arrow is a promise.")]),
    ("d4_radio_far", "FAR leader", JB.MAP_FAR, (500, 500, GROUND), ["S3"], "S3a",
     "Walk with the FAR leader by the radio.",
     [("FAR leader", "The radio is older than the revolution. It still picks up the Ledger's frequency."),
      ("Josh", "Does anybody listen?"),
      ("FAR leader", "Everybody listens. Nobody admits it. That is how a city survives martial law.")]),
    ("d4_dance_poster", "Ava", JB.MAP_MIAMI, (2000, 1500, GROUND), ["S5"], "S5",
     "Walk with Ava past the gym dance poster.",
     [("Ava", "Spring dance, 1989. Somebody kept this poster up for ten years."),
      ("Josh", "He is in there. Seventeen. He does not know me yet."),
      ("Ava", "He will. And when he does, ask him to dance. Properly, this time.")]),
    ("d4_library_books", "Ava", JB.MAP_MIAMI, (2500, -500, GROUND), ["S5"], "S5",
     "Walk with Ava in the library.",
     [("Ava", "The bookshelf is full of books nobody read. Except one — the library card says Rivers."),
      ("Josh", "He read. That is the whole point of him, isn't it. He read."),
      ("Ava", "Then let's make sure he keeps reading. That is the plan now.")]),
    ("d4_park_regrowth", "Dylan", JB.MAP_RIVERSIDE, (1500, 2000, GROUND), ["S5"], "S5",
     "Walk with Dylan through the regrown park.",
     [("Dylan", "Look at this. Grass. Real grass, not the dry stuff. The park grew back."),
      ("Josh", "Ten years. The city forgot the war and the grass remembered the rain."),
      ("Dylan", "That is the ending, Josh. Not a speech. Grass.")]),
]


def find_detail4_echo(gs, echo_id):
    """Record a detail-pass-4 Echo as found. Returns (ok, text or reason)."""
    for eid, _name, _map, _c, states, text in DETAIL4_ECHOES:
        if eid != echo_id:
            continue
        if "echo_%s" % echo_id in gs.flags:
            return False, "Already found: %s" % echo_id
        if gs.timeline_sid not in states:
            return False, "That Echo is not visible in %s." % gs.timeline_sid
        gs.flags.add("echo_%s" % echo_id)
        return True, text
    return False, "No detail-pass-4 Echo called %s." % echo_id


def validate_detail4_collectibles():
    """Offline checks for the detail-pass-4 Echoes / field notes /
    conversations. Returns a list of error strings (empty = ok)."""
    errors = []
    seen = set()
    for eid, name, map_name, centre, states, text in DETAIL4_ECHOES:
        if eid in seen:
            errors.append("detail4 echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in MAP_BOUNDS:
            errors.append("detail4 echo %s names unknown map %s" % (eid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("detail4 echo %s centre %s outside %s" % (eid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("detail4 echo %s names unknown state %s" % (eid, s))
        if not name or not text:
            errors.append("detail4 echo %s has empty name/text" % eid)
    if len(DETAIL4_ECHOES) != 4:
        errors.append("detail4 echoes are %d, expected 4" % len(DETAIL4_ECHOES))
    seen = set()
    for jid, unlock, map_name, centre, text in DETAIL4_JOURNALS:
        if jid in seen:
            errors.append("detail4 journal %s listed twice" % jid)
        seen.add(jid)
        if map_name not in MAP_BOUNDS:
            errors.append("detail4 journal %s names unknown map %s" % (jid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("detail4 journal %s centre %s outside %s" % (jid, centre, map_name))
        if unlock not in ("7", "18"):
            errors.append("detail4 journal %s unlocks on unknown chapter %s" % (jid, unlock))
        if not text:
            errors.append("detail4 journal %s has empty text" % jid)
    if len(DETAIL4_JOURNALS) != 2:
        errors.append("detail4 journals are %d, expected 2" % len(DETAIL4_JOURNALS))
    seen = set()
    for conv in DETAIL4_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("detail4 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("detail4 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("detail4 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("detail4 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("detail4 conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("detail4 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("detail4 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("detail4 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("detail4 conversation %s line from unknown speaker %s" % (cid, speaker))
    if len(DETAIL4_CONVERSATIONS) != 8:
        errors.append("detail4 conversations are %d, expected 8" % len(DETAIL4_CONVERSATIONS))
    return errors


# ------------------------------------------------------------------ Conversations
# id, companion, map, centre, states available in, expires after state,
# prompt, lines [(speaker, text)].
CONVERSATIONS = [
    ("dylan_bodega", "Dylan", QB.MAP_HUB, (-1500, 900, GROUND), ["S1"], "S1a",
     "Walk with Dylan past the bodega.",
     [("Dylan", "My dad used to buy cigarettes here. Before the night. Before all of it."),
      ("Josh", "He is still in there, you know. In 2010. Stacking shelves."),
      ("Dylan", "Then let's make sure 2010 stays a good year for somebody.")]),
    ("dylan_sewers", "Dylan", JB.MAP_SEWERS, (-1500, 0, GROUND), ["S3"], "S3a",
     "Walk with Dylan through the sewers.",
     [("Dylan", "You ever think about how we got here? Sewers. Again."),
      ("Josh", "Every plan we have starts in a sewer. That cannot be a coincidence."),
      ("Dylan", "Next time, I pick the plan. It starts on a beach.")]),
    ("dylan_miami", "Dylan", JB.MAP_MIAMI, (-2000, 500, GROUND), ["S5"], "S5",
     "Walk with Dylan outside Miami High.",
     [("Dylan", "1989. Palm trees. No Death Squad. I could get used to this."),
      ("Josh", "Do not get used to it. That is how you lose it."),
      ("Dylan", "Relax. I am just saying — the weather is better here.")]),
    ("charlie_wall", "Charlie", QB.MAP_HUB, (2470, 300, GROUND), ["S3"], "S3a",
     "Walk with Charlie along the wall.",
     [("Charlie", "They put the wall up in a week. A week. That is how fast a city can change."),
      ("Josh", "And how fast can it change back?"),
      ("Charlie", "That is the question, isn't it. Ask me again after the march.")]),
    ("charlie_far", "Charlie", JB.MAP_FAR, (0, 0, GROUND), ["S3"], "S3a",
     "Walk with Charlie in the FAR warehouse.",
     [("Charlie", "The warehouse was a furniture depot. Now it is a revolution. Same shelves."),
      ("Josh", "You make it sound easy."),
      ("Charlie", "It is not easy. It is just necessary. There is a difference.")]),
    ("charlie_campus", "Charlie", JB.MAP_CAMPUS, (2500, 0, GROUND), ["S4"], "S4",
     "Walk with Charlie through the campus lab.",
     [("Charlie", "The spider is in there. I can hear it."),
      ("Josh", "Then we do this fast, and we do it together."),
      ("Charlie", "Together. That is the whole plan, Josh. It always was.")]),
    ("ava_riverside", "Ava", JB.MAP_RIVERSIDE, (1500, 1500, GROUND), ["S2"], "S2a",
     "Walk with Ava through Riverside.",
     [("Ava", "I used to walk this street to school. It looks the same. It is not the same."),
      ("Josh", "What do you remember?"),
      ("Ava", "Everything. That is the problem with remembering — you cannot un-remember.")]),
    ("ava_far", "Ava", JB.MAP_FAR, (0, -1400, GROUND), ["S3"], "S3a",
     "Walk with Ava in the FAR warehouse.",
     [("Ava", "If this goes wrong, I want you to know — I chose this. Nobody made me."),
      ("Josh", "It is not going wrong."),
      ("Ava", "Say that again when we are on the other side of the wall.")]),
    ("ava_miami", "Ava", JB.MAP_MIAMI, (2500, -500, GROUND), ["S5"], "S5",
     "Walk with Ava outside the library.",
     [("Ava", "1989. He is in there, and he does not know me yet."),
      ("Josh", "He will. That is the whole point."),
      ("Ava", "Then let's go introduce ourselves. Properly, this time.")]),
    ("far_intro", "FAR leader", JB.MAP_FAR, (0, 0, GROUND), ["S2"], "S2a",
     "Walk with the FAR leader in the warehouse.",
     [("FAR leader", "You are the boy who remembers. We have been waiting for you."),
      ("Josh", "Waiting for what?"),
      ("FAR leader", "For somebody who knows what the city used to be. That is rarer than a gun.")]),
    ("far_bridge", "FAR leader", JB.MAP_FAR, (-1500, -1000, GROUND), ["S3"], "S3a",
     "Walk with the FAR leader on the bridge.",
     [("FAR leader", "The bridge is the only way across. They know it. We know it. That is the whole war."),
      ("Josh", "Then we take the bridge."),
      ("FAR leader", "We take it together, or we do not take it at all.")]),
    ("far_final", "FAR leader", JB.MAP_FAR, (0, 0, GROUND), ["S4"], "S4",
     "Walk with the FAR leader before the rescue.",
     [("FAR leader", "The boxed-in protesters have twelve hours. Maybe less."),
      ("Josh", "Then we have twelve hours."),
      ("FAR leader", "No. We have one boy who remembers, and twelve hours. That is more than we had yesterday.")]),
]


def _in_bounds(map_name, centre):
    b = MAP_BOUNDS.get(map_name)
    if b is None:
        return False
    return b[0] <= centre[0] <= b[1] and b[2] <= centre[1] <= b[3]


def echo_at(map_name, state):
    """Echoes visible on `map_name` in `state` (Timeline Sight only)."""
    return [e for e in ECHOES if e[2] == map_name and state in e[4]]


# Hub life (hub_life.py), merged Nov 21: 12 more walk-and-talks, 5 hub
# Echoes, 3 of Josh's field notes. HL_ ids, no collisions with the base
# 12 Echoes / 8 journals / 12 conversations.
try:
    from .hub_life import HUB_CONVERSATIONS as _HUB_CONVERSATIONS
    from .hub_life import HUB_ECHOES, HUB_JOURNALS
except ImportError:  # top-level import
    from hub_life import HUB_CONVERSATIONS as _HUB_CONVERSATIONS
    from hub_life import HUB_ECHOES, HUB_JOURNALS
CONVERSATIONS.extend(_HUB_CONVERSATIONS)

# Sprint 4 (deepen4): 6 more walk-and-talks reacting to the new
# micro-ripples. Same pattern as the hub ones above.
CONVERSATIONS.extend(DEEPEN4_CONVERSATIONS)

# Detail pass 4: 8 more walk-and-talks reacting to the new dressing.
CONVERSATIONS.extend(DETAIL4_CONVERSATIONS)


# Hub deepening 2 (Nov 21, sprint 6 of 10): 4 more hub Echoes, 4 more
# of Josh's field notes, 4 more walk-and-talks — one per new hub quest,
# reacting to what the quest put in the present. Same shapes as the
# hub-life lists above; HUB2_ ids, no collisions. Echoes are found
# with Timeline Sight (find_echo searches this list too); journals
# are locked until their chapter is reached (journal() searches it
# too); conversations expire when their state passes.
HUB2_ECHOES = [
    ("echo_hb2_gala_ticket", "A gala ticket, unused", QB.MAP_HUB, (-1500, 1000, GROUND),
     ["S0"], "A gala ticket, unused. Somebody bought a seat and never sat in it."),
    ("echo_hb2_ferry_coin", "A ferry coin, worn smooth", QB.MAP_HUB, (200, -2600, GROUND),
     ["S1"], "A ferry coin, worn smooth by a thousand crossings. The ferryman lost it once."),
    ("echo_hb2_press_plate", "A press plate, inked", QB.MAP_HUB, (-2100, -600, GROUND),
     ["S3"], "A press plate, inked and warm. The truth, in reverse, waiting for paper."),
    ("echo_hb2_library_book", "A library book, returned", QB.MAP_HUB, (-1200, 1800, GROUND),
     ["S5"], "A library book, returned three years late. The card inside is in a young man's handwriting."),
]

HUB2_JOURNALS = [
    ("hb2_journal_ferry", "7", QB.MAP_HUB, (0, -2500, GROUND),
     "Josh, ch. 7: 'The ferryman charges the same either way. The river is the one road the timeline cannot move, and that is either a comfort or a warning.'"),
    ("hb2_journal_shelter", "12", QB.MAP_HUB, (-1000, -2000, GROUND),
     "Josh, ch. 12: 'The shelter is the only warm room in Lakemont. I sat with them. Nobody talked. That was the whole job, some nights.'"),
    ("hb2_journal_window", "13b", QB.MAP_HUB, (-2000, 2000, GROUND),
     "Josh, ch. 13b: 'She will not come down. Her husband is in the basement. She is waiting, not hiding — and a lamp burns in her window now.'"),
    ("hb2_journal_library", "E", QB.MAP_HUB, (-1200, 1800, GROUND),
     "Josh, ch. E: 'The library is whole. The card is in a young man's handwriting, and he has not met her yet. Start over. Do it right this time.'"),
]

HUB2_CONVERSATIONS = [
    ("hb2_conv_dylan_ferry", "Dylan", QB.MAP_HUB, (200, -2600, GROUND), ["S1"], "S1a",
     "Walk with Dylan to the ferry pier.",
     [("Dylan", "The river is the one road they cannot move. My dad used to say that about Delancey."),
      ("Josh", "The ferryman charges the same either way."),
      ("Dylan", "Then let's pay it. Some roads are worth the fare.")]),
    ("hb2_conv_charlie_press", "Charlie", QB.MAP_HUB, (-2100, -600, GROUND), ["S3"], "S3a",
     "Walk with Charlie to the basement press.",
     [("Charlie", "Ink and paper. That is the whole revolution, when the radio is jammed."),
      ("Josh", "The wall comes down one page at a time?"),
      ("Charlie", "One page at a time. Somebody has to print them.")]),
    ("hb2_conv_ava_window", "Ava", QB.MAP_HUB, (-2000, 2000, GROUND), ["S4"], "S4",
     "Walk with Ava past the ruined window.",
     [("Ava", "She will not come down. I understand that. Waiting is a kind of fighting."),
      ("Josh", "Her husband is in the basement."),
      ("Ava", "Then we leave food, and we keep leaving it. That is the plan.")]),
    ("hb2_conv_far_library", "FAR leader", QB.MAP_HUB, (-1200, 1800, GROUND), ["S5"], "S5",
     "Walk with the FAR leader in the reset library.",
     [("FAR leader", "The city woke up whole. Nobody remembers the war. Somebody has to."),
      ("Josh", "The books came back. The card came back."),
      ("FAR leader", "Then read it. A whole library is no good unread.")]),
]
CONVERSATIONS.extend(HUB2_CONVERSATIONS)

# ---------------------------------------------------------------- Hub deep 3
# Sprint 8 of the second 10 (Nov 21): 12 more hub collectibles tied to
# the new quests — 4 Echoes, 4 field notes, 4 walk-and-talks. Same
# shape as the HUB2 lists. Conversation states avoid S1 (the
# _collectibles S1 conversation list is pinned exactly).
# id, name, map, centre, states visible in, text.
HUB3_ECHOES = [
    ("echo_gold_banner", "A scrap of gold banner", QB.MAP_HUB, (1000, 2500, GROUND),
     ["S1"], "A scrap of gold banner from the plaza, painted the morning after the gala."),
    ("echo_market_coin", "A market coin", QB.MAP_HUB, (-500, 2500, GROUND),
     ["S1a"], "A coin, worn smooth, from a market that opens at dawn in every timeline."),
    ("echo_bridge_lamp", "A bridge lamp wick", QB.MAP_HUB, (-1000, -1500, GROUND),
     ["S3"], "A lamp wick, trimmed by hand. The bridge lamp still burns in S3."),
    ("echo_shop_candle", "A candle stub from the corner shop", QB.MAP_HUB, (-2500, 1500, GROUND),
     ["S5"], "A candle stub. The corner shop is whole in S5, and its door stays unlocked."),
]
# id, unlock, map, centre, text.
HUB3_JOURNALS = [
    ("hub3_note_sign", "P", QB.MAP_HUB, (1500, 2200, GROUND),
     "Field note — the sign painter: the banners were gold, the morning after the gala. The city believed, for one night."),
    ("hub3_note_market", "7", QB.MAP_HUB, (-500, 2500, GROUND),
     "Field note — the stallholder: thirty years in the same square. The timeline did not move her."),
    ("hub3_note_bridge", "12", QB.MAP_HUB, (-1000, -1500, GROUND),
     "Field note — the bridge keeper: he has lit the lamp every night since before the war. The war did not stop him."),
    ("hub3_note_archive", "E", QB.MAP_HUB, (-1600, 2200, GROUND),
     "Field note — the archivist: the 1900 ledger remembers the city before the wall. Nobody else does."),
]
# id, companion, map, centre, states, expires, prompt, lines.
HUB3_CONVERSATIONS = [
    ("hub3_talk_painter", "Dylan", QB.MAP_HUB, (1500, 2200, GROUND), ["S0"], "S0",
     "Ask Dylan what he thinks of the banners.",
     [("Dylan", "Gold is a choice. The city chose to believe, for one night."),
      ("Josh", "One night is enough, sometimes."),
      ("Dylan", "It has to be. It is all the gala gave us.")]),
    ("hub3_talk_stallholder", "Charlie", QB.MAP_HUB, (-500, 2500, GROUND), ["S1a"], "S1a",
     "Ask Charlie about the market.",
     [("Charlie", "She has sold here for thirty years. The timeline did not move her."),
      ("Josh", "Thirty years. That is longer than the war."),
      ("Charlie", "That is the point. The market outlasted it.")]),
    ("hub3_talk_keeper", "Ava", QB.MAP_HUB, (-1000, -1500, GROUND), ["S2a"], "S2a",
     "Ask Ava about the bridge lamp.",
     [("Ava", "He lights it every night. Before the war, after the war. It does not matter."),
      ("Josh", "It matters to the river."),
      ("Ava", "It matters to everyone crossing it after dark.")]),
    ("hub3_talk_archivist", "FAR leader", QB.MAP_HUB, (-1600, 2200, GROUND), ["S5"], "S5",
     "Ask the FAR leader about the archive.",
     [("FAR leader", "The archive remembers what the city forgot. That is why the Squad never found it."),
      ("Josh", "And the 1978 file?"),
      ("FAR leader", "A boy, saved from a fire. That is all it says. That is enough.")]),
]
CONVERSATIONS.extend(HUB3_CONVERSATIONS)

# --- Hub deepening 4 (Nov 22, 2026, sprint 7 of the third 10): 12 new
# collectibles — 4 Echoes, 4 field notes, 4 walk-and-talks. Echoes and
# journals live on the hub map; walk-and-talks are conversations.
# Field notes unlock per chapter (P / 7 / 12 / E), like the HUB3 notes.
HUB4_ECHOES = [
    ("echo_hub4_lily", "White Lily", QB.MAP_HUB, (1700, 2300, GROUND), ["S1"],
     "A white lily, pressed flat in a book — left over from the gala bouquet."),
    ("echo_hub4_photo", "Gala Photo", QB.MAP_HUB, (-400, 2600, GROUND), ["S1a"],
     "A print of the gala hall, the night before everything changed."),
    ("echo_hub4_bandage", "Clinic Bandage", QB.MAP_HUB, (-1200, -1600, GROUND), ["S3"],
     "A clean bandage, folded and waiting — the clinic never runs out of hope."),
    ("echo_hub4_key", "Clock Key", QB.MAP_HUB, (-1700, 2300, GROUND), ["S5"],
     "A brass key, warm from the clockmaker's pocket — it winds the city."),
]
HUB4_JOURNALS = [
    ("journal_hub4_lily", "P", QB.MAP_HUB, (1700, 2300, GROUND),
     "Josh's field note — the florist grows Isabella's lilies still."),
    ("journal_hub4_photo", "7", QB.MAP_HUB, (-400, 2600, GROUND),
     "Josh's field note — the gala photo is the last picture before the wall."),
    ("journal_hub4_bandage", "12", QB.MAP_HUB, (-1200, -1600, GROUND),
     "Josh's field note — the clinic stays open because one doctor stays."),
    ("journal_hub4_key", "E", QB.MAP_HUB, (-1700, 2300, GROUND),
     "Josh's field note — the clock ticks again, and the city keeps its time."),
]
# id, companion, map, centre, states, expires, prompt, lines.
HUB4_CONVERSATIONS = [
    ("conv_hub4_florist", "Dylan", QB.MAP_HUB, (1600, 2300, GROUND), ["S0"], "S0",
     "Ask Dylan about the florist.",
     [("Dylan", "The lilies were Isabella's."),
      ("Josh", "She bought them every Friday?"),
      ("Dylan", "Every Friday. The florist kept growing them after she was gone.")]),
    ("conv_hub4_photographer", "Charlie", QB.MAP_HUB, (-400, 2600, GROUND), ["S1a"], "S1a",
     "Ask Charlie about the photographer.",
     [("Charlie", "The gala photo is the last one before the wall."),
      ("Josh", "And the march negative?"),
      ("Charlie", "That one stays in the drawer until the city is ready for it.")]),
    ("conv_hub4_doctor", "Ava", QB.MAP_HUB, (-900, -1600, GROUND), ["S2a"], "S2a",
     "Ask Ava about the doctor.",
     [("Ava", "She stays because nobody else will."),
      ("Josh", "The harbour has no hospital?"),
      ("Ava", "It has her. That is not enough, but it is what there is.")]),
    ("conv_hub4_clockmaker", "FAR leader", QB.MAP_HUB, (-1700, 2200, GROUND), ["S5"], "S5",
     "Ask the FAR leader about the clockmaker.",
     [("FAR leader", "The clock ticks again."),
      ("Josh", "After all those years?"),
      ("FAR leader", "A city that keeps its time is a city that is alive.")]),
]
CONVERSATIONS.extend(HUB4_CONVERSATIONS)

# --- Hub deepening 5 (Nov 22, 2026, sprint 3 of the fifth 10): 12 new
# collectibles — 4 Echoes, 4 field notes, 4 walk-and-talks. Echoes and
# journals live on the hub map; walk-and-talks are conversations.
# Field notes unlock per chapter (P / 7 / 12 / E), like the HUB4 notes.
HUB5_ECHOES = [
    ("echo_hub5_letter", "Postman's Letter", QB.MAP_HUB, (2500, 1900, GROUND), ["S1"],
     "A letter, never delivered — addressed to a house that is gone, in a hand that is still steady."),
    ("echo_hub5_thimble", "Tailor's Thimble", QB.MAP_HUB, (900, -1700, GROUND), ["S1a"],
     "A thimble, worn smooth — the seamstress sews with it still, even when there is nothing left to mend."),
    ("echo_hub5_lens", "Lighthouse Lens", QB.MAP_HUB, (-2700, -900, GROUND), ["S3"],
     "A lens from the lighthouse lamp — cold glass that once threw light across the whole harbour."),
    ("echo_hub5_honey", "Honey Jar", QB.MAP_HUB, (1100, 2600, GROUND), ["S5"],
     "A jar of honey, sealed and labelled in a careful hand — the first harvest of the city that came back."),
]
HUB5_JOURNALS = [
    ("journal_hub5_letter", "P", QB.MAP_HUB, (2500, 1900, GROUND),
     "Josh's field note — the postman walks his round still, and the doors still open for him."),
    ("journal_hub5_thimble", "7", QB.MAP_HUB, (900, -1700, GROUND),
     "Josh's field note — the seamstress keeps the wedding dress ready, for a wedding that has not happened yet."),
    ("journal_hub5_lens", "12", QB.MAP_HUB, (-2700, -900, GROUND),
     "Josh's field note — the lighthouse lamp is dark, but the keeper keeps the oil ready."),
    ("journal_hub5_honey", "E", QB.MAP_HUB, (1100, 2600, GROUND),
     "Josh's field note — the bees came back first. The honey is the proof."),
]
# id, companion, map, centre, states, expires, prompt, lines.
HUB5_CONVERSATIONS = [
    ("conv_hub5_postman", "Dylan", QB.MAP_HUB, (2600, 1900, GROUND), ["S0"], "S0",
     "Ask Dylan about the postman.",
     [("Dylan", "The postman walks the same round every day."),
      ("Josh", "Even now?"),
      ("Dylan", "Especially now. The letters are the only thing the city still delivers on time.")]),
    ("conv_hub5_seamstress", "Charlie", QB.MAP_HUB, (900, -1700, GROUND), ["S1a"], "S1a",
     "Ask Charlie about the seamstress.",
     [("Charlie", "The wedding dress is still in the window."),
      ("Josh", "Nobody bought it?"),
      ("Charlie", "She is not selling it. She is keeping it ready.")]),
    ("conv_hub5_lighthouse", "Ava", QB.MAP_HUB, (-2700, -900, GROUND), ["S2a"], "S2a",
     "Ask Ava about the lighthouse keeper.",
     [("Ava", "He keeps the lamp ready, even dark."),
      ("Josh", "Why?"),
      ("Ava", "Because the ships do not care who is on the throne. They care about the light.")]),
    ("conv_hub5_beekeeper", "FAR leader", QB.MAP_HUB, (1100, 2500, GROUND), ["S5"], "S5",
     "Ask the FAR leader about the beekeeper.",
     [("FAR leader", "The bees came back first."),
      ("Josh", "Before the people?"),
      ("FAR leader", "Before the people. That is how we knew the city was coming back.")]),
]

# --- Hub deepening 6 (Nov 22, 2026, sprint 3 of the sixth 10): 12 new
# collectibles — 4 Echoes, 4 field notes, 4 walk-and-talks. Echoes and
# journals live on the hub map; walk-and-talks are conversations.
# Field notes unlock per chapter (P / 7 / 12 / E), like the HUB5 notes.
HUB6_ECHOES = [
    ("echo_hub6_ledger", "Undertaker's Ledger", QB.MAP_HUB, (1700, 2400, GROUND), ["S1"],
     "A ledger, kept in a careful hand — every burial, every name, written down so the dead stay counted."),
    ("echo_hub6_key", "Clockmaker's Key", QB.MAP_HUB, (-1200, -2600, GROUND), ["S2"],
     "A brass key, worn smooth — the key that winds the ferry-office clock, and the ferry with it."),
    ("echo_hub6_manifest", "Captain's Manifest", QB.MAP_HUB, (-2200, -1800, GROUND), ["S3"],
     "A manifest, folded small — the names of everyone the captain carried across the river under curfew."),
    ("echo_hub6_logbook", "Daughter's Logbook", QB.MAP_HUB, (-2500, -500, GROUND), ["S5"],
     "A logbook, kept in a young hand — every night the lamp was lit, written down beside her father's name."),
]
HUB6_JOURNALS = [
    ("journal_hub6_ledger", "P", QB.MAP_HUB, (1700, 2400, GROUND),
     "Josh's field note — the undertaker keeps the ledger, and the dead are still named."),
    ("journal_hub6_key", "7", QB.MAP_HUB, (-1200, -2600, GROUND),
     "Josh's field note — the ferry-office clock ticks again, and the ferry leaves on time."),
    ("journal_hub6_manifest", "12", QB.MAP_HUB, (-2200, -1800, GROUND),
     "Josh's field note — the captain's crossing still runs, and the river still carries people."),
    ("journal_hub6_logbook", "E", QB.MAP_HUB, (-2500, -500, GROUND),
     "Josh's field note — the keeper's daughter keeps the log, and the lamp's history is still written."),
]

# ------------------------------------------------------------------ Josh deepening 6
# (sprint 3 of the seventh 10.) One field note per new Josh beat —
# what Josh writes down after the conversation, in the present.
# Unlock is the beat's chapter; centre is the beat's checkpoint.
JOSH6_JOURNALS = [
    ("journal_josh6_captain", "9", JB.MAP_RIVERSIDE, (1500, 1500, GROUND),
     "Josh's field note — Charlie asked about the captain's river. It is not on their map. I trust the river."),
    ("journal_josh6_clock", "12", JB.MAP_FAR, (0, 0, GROUND),
     "Josh's field note — the clockmaker sent his key. The harbour clock is the ferry's clock. I wound it."),
    ("journal_josh6_bell", "13b", JB.MAP_FAR, (1500, -1000, GROUND),
     "Josh's field note — Ava asked what the telephone was for. I said her mother's voice. I hope that was the truth."),
    ("journal_josh6_edison", "13b", JB.MAP_FAR, (1500, -1000, GROUND),
     "Josh's field note — Dylan asked what the light bulb was for. I said the light is the point. The dark is still out there."),
    ("journal_josh6_wright", "13b", JB.MAP_FAR, (1500, -1000, GROUND),
     "Josh's field note — Charlie asked if the Squad will fly too. I said the sky belongs to everyone. I hope I believe it."),
    ("journal_josh6_ledger", "13b", JB.MAP_FAR, (1500, -1000, GROUND),
     "Josh's field note — Charlie brought word from Downtown: the undertaker's ledger. The dead will be counted. I promised."),
    ("journal_josh6_earhart", "13c", JB.MAP_RIVERSIDE, (-2000, -1000, GROUND),
     "Josh's field note — Ava asked if I would have flown with Earhart. I said no one should cross an ocean alone."),
    ("journal_josh6_armstrong", "13c", JB.MAP_RIVERSIDE, (-2000, -1000, GROUND),
     "Josh's field note — Dylan asked what the moon landing was. I said the step was the point. One small step."),
    ("journal_josh6_scrip", "13c", JB.MAP_RIVERSIDE, (-2000, -1000, GROUND),
     "Josh's field note — FAR pays in scrip now. I took it. Bandages and food. The safe house eats either way."),
    ("journal_josh6_type", "13c", JB.MAP_RIVERSIDE, (-2000, -1000, GROUND),
     "Josh's field note — the apprentice sets the Squad's posters by day and ours by night. I would set ours."),
    ("journal_josh6_ice", "13c", JB.MAP_RIVERSIDE, (-2000, -1000, GROUND),
     "Josh's field note — Charlie told me about the icehouse keeper. Ice is the only cold the Squad cannot ration."),
    ("journal_josh6_lamp", "18", JB.MAP_MIAMI, (-500, 500, GROUND),
     "Josh's field note — Charlie told me about the keeper's daughter and her log. The lamp was lit. I believe her."),
]
# id, companion, map, centre, states, expires, prompt, lines.
HUB6_CONVERSATIONS = [
    ("conv_hub6_undertaker", "Dylan", QB.MAP_HUB, (1700, 2400, GROUND), ["S0"], "S0",
     "Ask Dylan about the undertaker.",
     [("Dylan", "The undertaker writes every name down."),
      ("Josh", "Even the ones the Squad wants forgotten?"),
      ("Dylan", "Especially those. That is the whole point of the ledger.")]),
    ("conv_hub6_clockmaker", "Charlie", QB.MAP_HUB, (-1200, -2600, GROUND), ["S1a"], "S1a",
     "Ask Charlie about the clockmaker.",
     [("Charlie", "The ferry-office clock stopped the night they took the river."),
      ("Josh", "And now?"),
      ("Charlie", "Now it ticks. The ferry leaves on time, and the people know when to come.")]),
    ("conv_hub6_captain", "Ava", QB.MAP_HUB, (-2200, -1800, GROUND), ["S2a"], "S2a",
     "Ask Ava about the ferry captain.",
     [("Ava", "He carries people across the river under curfew."),
      ("Josh", "Does the Squad know?"),
      ("Ava", "The river is not on their map. That is why it works.")]),
    ("conv_hub6_daughter", "FAR leader", QB.MAP_HUB, (-2500, -500, GROUND), ["S5"], "S5",
     "Ask the FAR leader about the keeper's daughter.",
     [("FAR leader", "She keeps the log her father started."),
      ("Josh", "The lamp and the record?"),
      ("FAR leader", "Together. The light, and the proof the light was lit.")]),
]
CONVERSATIONS.extend(HUB5_CONVERSATIONS)
CONVERSATIONS.extend(HUB6_CONVERSATIONS)



# Josh deepening 2 (Sprint 8 of 10): 6 more walk-and-talks, one per
# new dialogue beat, reacting to what the choice put in the present.
# Same shapes as the hub2 lists above; JOSH2_ ids, no collisions.
# Ava's two are before ch. 15 (she is gone after the fixed point);
# Charlie's and Dylan's carry the crew through the lab.
JOSH2_CONVERSATIONS = [
    ("josh2_conv_ava_sewers", "Ava", JB.MAP_SEWERS, (-1500, 0, GROUND), ["S2"], "S3",
     "Walk with Ava past the planning room.",
     [("Ava", "My marks are on the plan now. If this goes wrong, it goes wrong with my name on it."),
      ("Josh", "It will not go wrong."),
      ("Ava", "Then say that again when we are on the other side of the wall.")]),
    ("josh2_conv_charlie_roof", "Charlie", JB.MAP_SEWERS, (0, 0, GROUND), ["S2"], "S3",
     "Walk with Charlie past the sewer junction.",
     [("Charlie", "The roofs. I am just saying — the roofs do not flood."),
      ("Josh", "The sewers are the plan."),
      ("Charlie", "Fine. But when it floods, I get to say I told you so. In writing.")]),
    ("josh2_conv_dylan_smoke", "Dylan", JB.MAP_FAR, (0, 0, GROUND), ["S3"], "S3a",
     "Walk with Dylan in the FAR warehouse.",
     [("Dylan", "What you said in the smoke — I am still carrying it."),
      ("Josh", "Then carry it with me. It is lighter that way."),
      ("Dylan", "After. We are getting to after, Josh. I can feel it.")]),
    ("josh2_conv_far_leader", "FAR leader", JB.MAP_FAR, (500, 500, GROUND), ["S3"], "S3a",
     "Walk with the FAR leader by the hatch.",
     [("FAR leader", "You gave me your name. That is not nothing, in a war where nobody has one."),
      ("Josh", "Then use it. I am not hiding anymore."),
      ("FAR leader", "Good. The plan needs a name on it. It has one now.")]),
    ("josh2_conv_charlie_elevator", "Charlie", JB.MAP_CAMPUS, (1000, 0, GROUND), ["S4"], "S4",
     "Walk with Charlie by the glass elevator.",
     [("Charlie", "The elevator music. It is terrible, and I am going to miss it."),
      ("Josh", "Hum it, then. One more time, before the doors open."),
      ("Charlie", "See? Even the elevator cannot stop us now.")]),
    ("josh2_conv_dylan_lab", "Dylan", JB.MAP_CAMPUS, (2500, 0, GROUND), ["S4"], "S4",
     "Walk with Dylan outside the lab.",
     [("Dylan", "He apologised. A man like that, apologising — I did not expect it."),
      ("Josh", "Neither did I. That is why I said what I said."),
      ("Dylan", "Then whatever happens in there — we heard him. That counts for something.")]),
]
CONVERSATIONS.extend(JOSH2_CONVERSATIONS)


# -- Josh deepening 3 (Sprint 6 of the second 10): six more
# walk-and-talks, one per new Josh dialogue beat — the neighbour,
# the guide's price, the warehouse after, the crossed wires, the
# stairwell joke, Dylan's doubt. All with the existing companions
# (Dylan, Charlie, Ava), all inside existing chapters and states,
# none touching a fixed point.
JOSH3_CONVERSATIONS = [
    ("josh3_conv_dylan_corner", "Dylan", JB.MAP_RIVERSIDE, (-500, 2000, GROUND), ["S2"], "S3",
     "Walk with Dylan on the corner, after the neighbour.",
     [("Dylan", "The neighbour saw you. She thinks you need sleep."),
      ("Josh", "She is not wrong. I have not slept since the world changed."),
      ("Dylan", "Then sleep after. The billboard is not going anywhere. Probably.")]),
    ("josh3_conv_charlie_market", "Charlie", JB.MAP_RIVERSIDE, (-1000, 1000, GROUND), ["S2"], "S3",
     "Walk with Charlie past the market, after the guide's price.",
     [("Charlie", "The guide wants medicine. We are promising medicine. We do not have medicine."),
      ("Josh", "We have a clinic. The FAR has a clinic. That counts."),
      ("Charlie", "Then it counts. But if he asks me for a bandage, I am hiding behind you.")]),
    ("josh3_conv_dylan_warehouse", "Dylan", JB.MAP_FAR, (0, 0, GROUND), ["S3"], "S3a",
     "Walk with Dylan in the warehouse, after the test.",
     [("Dylan", "You told her about the rig. Or you did not. Either way, she knows something."),
      ("Josh", "She knows what I told her. That is enough."),
      ("Dylan", "It is. For now. Secrets keep, until they do not.")]),
    ("josh3_conv_ava_rig", "Ava", JB.MAP_FAR, (1500, -1000, GROUND), ["S3"], "S3a",
     "Walk with Ava by the rig, after the crossed wires.",
     [("Ava", "My wires hold. His wires hold. The rig hums either way."),
      ("Josh", "Then why did you rewire them?"),
      ("Ava", "Because mine hold better. And because he needed to see me do it.")]),
    ("josh3_conv_charlie_stairs", "Charlie", JB.MAP_CAMPUS, (2000, 0, GROUND), ["S4"], "S4",
     "Walk with Charlie on the stairs, after the joke.",
     [("Charlie", "Race you to the lab. Loser buys the victory dinner. I am still winning, by the way."),
      ("Josh", "You are out of breath. That is not winning."),
      ("Charlie", "Out of breath, still winning. That is the whole trick.")]),
    ("josh3_conv_dylan_miami", "Dylan", JB.MAP_MIAMI, (2000, 0, GROUND), ["S5"], "S5",
     "Walk with Dylan at Miami High, after the doubt.",
     [("Dylan", "We are not them. I keep saying it, and it keeps being true."),
      ("Josh", "Then say it again in the library. He needs to hear it too."),
      ("Dylan", "He will. And if he does not, we are still not them.")]),
]
CONVERSATIONS.extend(JOSH3_CONVERSATIONS)


# -- Josh deepening 4 (Sprint 5 of the third 10): six more
# walk-and-talks, one per new Josh dialogue beat — the survivor,
# the letter, the first jump, the door, the school, mom's question.
# All with the existing companions (Dylan, Charlie, Ava), all inside
# existing chapters and states, none touching a fixed point.
JOSH4_CONVERSATIONS = [
    ("josh4_conv_ava_survivor", "Ava", JB.MAP_RIVERSIDE, (1500, 1500, GROUND), ["S2"], "S3",
     "Walk with Ava through Riverside, after the survivor.",
     [("Ava", "You told him the truth. I would have lied. That is the difference between us."),
      ("Josh", "A lie would have sent him out into the bombs."),
      ("Ava", "Then the truth is the difference. Keep it.")]),
    ("josh4_conv_dylan_letter", "Dylan", JB.MAP_RIVERSIDE, (0, 0, GROUND), ["S2"], "S3",
     "Walk with Dylan across the district, after the letter.",
     [("Dylan", "A letter across the district. You carry other people's lives now, Josh."),
      ("Josh", "It is one letter. It weighs nothing."),
      ("Dylan", "It weighs everything to the person waiting for it.")]),
    ("josh4_conv_ava_jump", "Ava", JB.MAP_FAR, (1500, -1000, GROUND), ["S3"], "S3a",
     "Walk with Ava by the rig, before the first jump.",
     [("Ava", "Do not wait up. That is what you said. I am still waiting up."),
      ("Josh", "Then wait up. I will be back before dark."),
      ("Ava", "You had better be. The rig is nothing without the person who jumps.")]),
    ("josh4_conv_charlie_door", "Charlie", JB.MAP_SEWERS, (1500, 0, GROUND), ["S3"], "S4",
     "Walk with Charlie at the manhole, before the door.",
     [("Charlie", "A door. A patrol. A minute. You make it sound easy, and it never is."),
      ("Josh", "It is easy if we move like we mean it."),
      ("Charlie", "Then move like you mean it. I am right behind you.")]),
    ("josh4_conv_dylan_school", "Dylan", JB.MAP_MIAMI, (2000, 0, GROUND), ["S5"], "S5",
     "Walk with Dylan in the hall, before the library.",
     [("Dylan", "The kid by the lockers knows everybody. That is how school works, Josh."),
      ("Josh", "Then we ask the kid by the lockers."),
      ("Dylan", "We ask everybody. That is how we find him.")]),
    ("josh4_conv_ava_home", "Ava", JB.MAP_GALA, (-1750, 0, GROUND), ["S5"], "S5",
     "Walk with Ava at home, after mom's question.",
     [("Ava", "Your mom asked where you were. I told her school. That is what you would have said."),
      ("Josh", "School. That is what I always say."),
      ("Ava", "Then school it is. For now. She will ask again.")]),
]
CONVERSATIONS.extend(JOSH4_CONVERSATIONS)

JOSH5_CONVERSATIONS = [
    ("josh5_conv_ava_neighbour", "Ava", JB.MAP_RIVERSIDE, (1500, 1500, GROUND), ["S2"], "S3",
     "Walk with Ava through Riverside, after the neighbour's door.",
     [("Ava", "You answered the door. I would have stayed quiet. That is the difference between us."),
      ("Josh", "She was looking for her son. You do not stay quiet for that."),
      ("Ava", "Then the door is the difference. Keep answering it.")]),
    ("josh5_conv_dylan_radio", "Dylan", JB.MAP_RIVERSIDE, (1500, 1500, GROUND), ["S2"], "S3",
     "Walk with Dylan across the district, after the radio.",
     [("Dylan", "The radio played the old anthem. The world that had fifty colonies, on a radio."),
      ("Josh", "Then the radio remembers what the world forgot."),
      ("Dylan", "Then we keep the radio. Memory is a weapon, and we are short on those.")]),
    ("josh5_conv_charlie_weakspot", "Charlie", JB.MAP_SEWERS, (-1250, 0, GROUND), ["S2"], "S3",
     "Walk with Charlie in the planning room, after the weak spot.",
     [("Charlie", "You named the weak spot. Ava looked at you like you had just drawn the map yourself."),
      ("Josh", "A named weak spot is a strong spot. She said so."),
      ("Charlie", "Then name them all. We will be unstoppable, and slightly late.")]),
    ("josh5_conv_dylan_manhole", "Dylan", JB.MAP_SEWERS, (1500, 0, GROUND), ["S3a"], "S4",
     "Walk with Dylan at the manhole, after going first.",
     [("Dylan", "You went first. I watched you drop in, and I thought: he is braver than he looks."),
      ("Josh", "I am exactly as brave as I look. The manhole is only dark for a second."),
      ("Dylan", "Then next time I go first. Bravery is a rota, Josh.")]),
    ("josh5_conv_dylan_date", "Dylan", JB.MAP_CAMPUS, (2500, 0, GROUND), ["S4"], "S5",
     "Walk with Dylan in the lab, after the wrong date.",
     [("Dylan", "1992 on the dial, 1989 on the wall. You knew, and you told me anyway."),
      ("Josh", "I did not know which one was real. I still do not."),
      ("Dylan", "Then we jump into the wrong year together. That is the plan now.")]),
    ("josh5_conv_charlie_miami", "Charlie", JB.MAP_MIAMI, (2000, 0, GROUND), ["S5"], "S5",
     "Walk with Charlie in the hall, before the library.",
     [("Charlie", "Miami High. Pastels, lockers, and a kid in the library who does not know he is the villain yet."),
      ("Josh", "He is not the villain yet. That is the whole point of us being here."),
      ("Charlie", "Then we talk to him. You are good at talking, Josh. I am good at jokes.")]),
]
CONVERSATIONS.extend(JOSH5_CONVERSATIONS)


def validate_josh5_collectibles():
    """Offline checks for the Josh-deepening-5 walk-and-talks. Mirrors
    validate_josh4_collectibles: unique ids, known companions / maps /
    states, in-bounds centres, expiry after availability, no banned
    brands."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for conv in JOSH5_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("josh5 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("josh5 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("josh5 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("josh5 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("josh5 conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("josh5 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("josh5 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("josh5 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("josh5 conversation %s line from unknown speaker %s" % (cid, speaker))
            for brand in banned:
                if brand.lower() in text.lower():
                    errors.append("josh5 conversation %s uses banned brand %s" % (cid, brand))
    if len(JOSH5_CONVERSATIONS) != 6:
        errors.append("josh5 conversations are %d, expected 6" % len(JOSH5_CONVERSATIONS))
    return errors



def validate_josh4_collectibles():
    """Offline checks for the Josh-deepening-4 walk-and-talks. Mirrors
    validate_josh3_collectibles: unique ids, known companions / maps /
    states, in-bounds centres, expiry after availability, no banned
    brands."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for conv in JOSH4_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("josh4 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("josh4 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("josh4 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("josh4 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("josh4 conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("josh4 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("josh4 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("josh4 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("josh4 conversation %s line from unknown speaker %s" % (cid, speaker))
            for brand in banned:
                if brand.lower() in text.lower():
                    errors.append("josh4 conversation %s uses banned brand %s" % (cid, brand))
    if len(JOSH4_CONVERSATIONS) != 6:
        errors.append("josh4 conversations are %d, expected 6" % len(JOSH4_CONVERSATIONS))
    return errors


def validate_josh3_collectibles():
    """Offline checks for the Josh-deepening-3 walk-and-talks. Mirrors
    validate_josh2_collectibles: unique ids, known companions / maps /
    states, in-bounds centres, expiry after availability, no banned
    brands."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for conv in JOSH3_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("josh3 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("josh3 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("josh3 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("josh3 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("josh3 conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("josh3 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("josh3 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("josh3 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("josh3 conversation %s line from unknown speaker %s" % (cid, speaker))
            for brand in banned:
                if brand.lower() in text.lower():
                    errors.append("josh3 conversation %s uses banned brand %s" % (cid, brand))
    if len(JOSH3_CONVERSATIONS) != 6:
        errors.append("josh3 conversations are %d, expected 6" % len(JOSH3_CONVERSATIONS))
    return errors


def validate_josh2_collectibles():
    """Offline checks for the Josh-deepening-2 walk-and-talks. Mirrors
    validate_hub2_collectibles for conversations: unique ids, known
    companions / maps / states, in-bounds centres, expiry after
    availability, no banned brands."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for conv in JOSH2_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("josh2 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("josh2 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("josh2 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("josh2 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("josh2 conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("josh2 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("josh2 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("josh2 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("josh2 conversation %s line from unknown speaker %s" % (cid, speaker))
            for brand in banned:
                if brand.lower() in text.lower():
                    errors.append("josh2 conversation %s uses banned brand %s" % (cid, brand))
    if len(JOSH2_CONVERSATIONS) != 6:
        errors.append("josh2 conversations are %d, expected 6" % len(JOSH2_CONVERSATIONS))
    return errors


def validate_hub2_collectibles():
    """Offline checks for the hub-deepening-2 collectibles. Returns a
    list of error strings (empty = ok). Mirrors the deepen4 / detail4
    validators: unique ids, known companions / maps / states, in-bounds
    centres, expiry after availability, no banned brands."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for eid, name, map_name, centre, states, text in HUB2_ECHOES:
        if eid in seen:
            errors.append("hub2 echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub2 echo %s names unknown map %s" % (eid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub2 echo %s centre %s outside %s" % (eid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("hub2 echo %s names unknown state %s" % (eid, s))
        for brand in banned:
            if brand.lower() in text.lower() or brand.lower() in name.lower():
                errors.append("hub2 echo %s uses banned brand %s" % (eid, brand))
    if len(HUB2_ECHOES) != 4:
        errors.append("hub2 echoes are %d, expected 4" % len(HUB2_ECHOES))
    seen = set()
    for jid, unlock, map_name, centre, text in HUB2_JOURNALS:
        if jid in seen:
            errors.append("hub2 journal %s listed twice" % jid)
        seen.add(jid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub2 journal %s names unknown map %s" % (jid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub2 journal %s centre %s outside %s" % (jid, centre, map_name))
        if not text:
            errors.append("hub2 journal %s has empty text" % jid)
    if len(HUB2_JOURNALS) != 4:
        errors.append("hub2 journals are %d, expected 4" % len(HUB2_JOURNALS))
    seen = set()
    for conv in HUB2_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("hub2 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("hub2 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("hub2 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub2 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("hub2 conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("hub2 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("hub2 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("hub2 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("hub2 conversation %s line from unknown speaker %s" % (cid, speaker))
    if len(HUB2_CONVERSATIONS) != 4:
        errors.append("hub2 conversations are %d, expected 4" % len(HUB2_CONVERSATIONS))
    return errors


def validate_hub3_collectibles():
    """Offline checks for the hub-deepening-3 collectibles. Returns a
    list of error strings (empty = ok). Same shape as
    validate_hub2_collectibles: unique ids, known companions / maps /
    states, in-bounds centres, expiry after availability, no banned
    brands."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for eid, name, map_name, centre, states, text in HUB3_ECHOES:
        if eid in seen:
            errors.append("hub3 echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub3 echo %s names unknown map %s" % (eid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub3 echo %s centre %s outside %s" % (eid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("hub3 echo %s names unknown state %s" % (eid, s))
        for brand in banned:
            if brand.lower() in text.lower() or brand.lower() in name.lower():
                errors.append("hub3 echo %s uses banned brand %s" % (eid, brand))
    if len(HUB3_ECHOES) != 4:
        errors.append("hub3 echoes are %d, expected 4" % len(HUB3_ECHOES))
    seen = set()
    for jid, unlock, map_name, centre, text in HUB3_JOURNALS:
        if jid in seen:
            errors.append("hub3 journal %s listed twice" % jid)
        seen.add(jid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub3 journal %s names unknown map %s" % (jid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub3 journal %s centre %s outside %s" % (jid, centre, map_name))
        if not text:
            errors.append("hub3 journal %s has empty text" % jid)
    if len(HUB3_JOURNALS) != 4:
        errors.append("hub3 journals are %d, expected 4" % len(HUB3_JOURNALS))
    seen = set()
    for conv in HUB3_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("hub3 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("hub3 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("hub3 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub3 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("hub3 conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("hub3 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("hub3 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("hub3 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("hub3 conversation %s line from unknown speaker %s" % (cid, speaker))
    if len(HUB3_CONVERSATIONS) != 4:
        errors.append("hub3 conversations are %d, expected 4" % len(HUB3_CONVERSATIONS))
    return errors


def validate_hub4_collectibles():
    """Offline checks for the hub-deepening-4 collectibles. Returns a
    list of error strings (empty = ok). Same shape as
    validate_hub3_collectibles: unique ids, known companions / maps /
    states, in-bounds centres, expiry after availability, no banned
    brands."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for eid, name, map_name, centre, states, text in HUB4_ECHOES:
        if eid in seen:
            errors.append("hub4 echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub4 echo %s names unknown map %s" % (eid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub4 echo %s centre %s outside %s" % (eid, centre, map_name))
        for st in states:
            if st not in TL.STATES:
                errors.append("hub4 echo %s names unknown state %s" % (eid, st))
        for brand in banned:
            if brand.lower() in text.lower() or brand.lower() in name.lower():
                errors.append("hub4 echo %s uses banned brand %s" % (eid, brand))
    if len(HUB4_ECHOES) != 4:
        errors.append("hub4 echoes are %d, expected 4" % len(HUB4_ECHOES))
    seen = set()
    for jid, unlock, map_name, centre, text in HUB4_JOURNALS:
        if jid in seen:
            errors.append("hub4 journal %s listed twice" % jid)
        seen.add(jid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub4 journal %s names unknown map %s" % (jid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub4 journal %s centre %s outside %s" % (jid, centre, map_name))
        if not text:
            errors.append("hub4 journal %s has empty text" % jid)
    if len(HUB4_JOURNALS) != 4:
        errors.append("hub4 journals are %d, expected 4" % len(HUB4_JOURNALS))
    seen = set()
    for conv in HUB4_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("hub4 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("hub4 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("hub4 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub4 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for st in states:
            if st not in TL.STATES:
                errors.append("hub4 conversation %s names unknown state %s" % (cid, st))
        if expires not in TL.STATES:
            errors.append("hub4 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(st) > TL.ORDER.index(expires) for st in states):
            errors.append("hub4 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("hub4 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("hub4 conversation %s line from unknown speaker %s" % (cid, speaker))
    if len(HUB4_CONVERSATIONS) != 4:
        errors.append("hub4 conversations are %d, expected 4" % len(HUB4_CONVERSATIONS))
    return errors


def validate_hub5_collectibles():
    """Hub deepening 5: 4 Echoes, 4 field notes, 4 walk-and-talks.
    Mirrors validate_hub4_collectibles — unique ids, in-bounds centres,
    real states, chapter unlocks, expiry after availability, no banned
    brands."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for eid, name, map_name, centre, states, text in HUB5_ECHOES:
        if eid in seen:
            errors.append("hub5 echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub5 echo %s names unknown map %s" % (eid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub5 echo %s centre %s outside %s" % (eid, centre, map_name))
        for st in states:
            if st not in TL.STATES:
                errors.append("hub5 echo %s names unknown state %s" % (eid, st))
        for brand in banned:
            if brand.lower() in text.lower() or brand.lower() in name.lower():
                errors.append("hub5 echo %s uses banned brand %s" % (eid, brand))
    if len(HUB5_ECHOES) != 4:
        errors.append("hub5 echoes are %d, expected 4" % len(HUB5_ECHOES))
    seen = set()
    for jid, unlock, map_name, centre, text in HUB5_JOURNALS:
        if jid in seen:
            errors.append("hub5 journal %s listed twice" % jid)
        seen.add(jid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub5 journal %s names unknown map %s" % (jid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub5 journal %s centre %s outside %s" % (jid, centre, map_name))
        if not text:
            errors.append("hub5 journal %s has empty text" % jid)
    if len(HUB5_JOURNALS) != 4:
        errors.append("hub5 journals are %d, expected 4" % len(HUB5_JOURNALS))
    seen = set()
    for conv in HUB5_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("hub5 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("hub5 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("hub5 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub5 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for st in states:
            if st not in TL.STATES:
                errors.append("hub5 conversation %s names unknown state %s" % (cid, st))
        if expires not in TL.STATES:
            errors.append("hub5 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(st) > TL.ORDER.index(expires) for st in states):
            errors.append("hub5 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("hub5 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("hub5 conversation %s line from unknown speaker %s" % (cid, speaker))
    if len(HUB5_CONVERSATIONS) != 4:
        errors.append("hub5 conversations are %d, expected 4" % len(HUB5_CONVERSATIONS))
    return errors


def validate_hub6_collectibles():
    """Hub deepening 6 collectibles: 4 Echoes, 4 field notes, 4
    walk-and-talks. Same shape as validate_hub5_collectibles."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for eid, name, map_name, centre, states, text in HUB6_ECHOES:
        if eid in seen:
            errors.append("hub6 echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub6 echo %s names unknown map %s" % (eid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub6 echo %s centre %s outside %s" % (eid, centre, map_name))
        for st in states:
            if st not in TL.STATES:
                errors.append("hub6 echo %s names unknown state %s" % (eid, st))
        for brand in banned:
            if brand.lower() in text.lower() or brand.lower() in name.lower():
                errors.append("hub6 echo %s uses banned brand %s" % (eid, brand))
    if len(HUB6_ECHOES) != 4:
        errors.append("hub6 echoes are %d, expected 4" % len(HUB6_ECHOES))
    seen = set()
    for jid, unlock, map_name, centre, text in HUB6_JOURNALS:
        if jid in seen:
            errors.append("hub6 journal %s listed twice" % jid)
        seen.add(jid)
        if map_name not in MAP_BOUNDS:
            errors.append("hub6 journal %s names unknown map %s" % (jid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub6 journal %s centre %s outside %s" % (jid, centre, map_name))
        if not text:
            errors.append("hub6 journal %s has empty text" % jid)
    if len(HUB6_JOURNALS) != 4:
        errors.append("hub6 journals are %d, expected 4" % len(HUB6_JOURNALS))
    seen = set()
    for conv in HUB6_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("hub6 conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("hub6 conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("hub6 conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("hub6 conversation %s centre %s outside %s" % (cid, centre, map_name))
        for st in states:
            if st not in TL.STATES:
                errors.append("hub6 conversation %s names unknown state %s" % (cid, st))
        if expires not in TL.STATES:
            errors.append("hub6 conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(st) > TL.ORDER.index(expires) for st in states):
            errors.append("hub6 conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("hub6 conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("hub6 conversation %s line from unknown speaker %s" % (cid, speaker))
    if len(HUB6_CONVERSATIONS) != 4:
        errors.append("hub6 conversations are %d, expected 4" % len(HUB6_CONVERSATIONS))
    return errors


def validate_josh6_collectibles():
    """Josh deepening 6 collectibles: 12 field notes, one per new
    Josh beat. Same shape as the hub6 journals half of
    validate_hub6_collectibles."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for jid, unlock, map_name, centre, text in JOSH6_JOURNALS:
        if jid in seen:
            errors.append("josh6 journal %s listed twice" % jid)
        seen.add(jid)
        if map_name not in MAP_BOUNDS:
            errors.append("josh6 journal %s names unknown map %s" % (jid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("josh6 journal %s centre %s outside %s" % (jid, centre, map_name))
        if not text:
            errors.append("josh6 journal %s has empty text" % jid)
        if unlock not in JB.CHAPTERS:
            errors.append("josh6 journal %s unlocks on unknown chapter %s" % (jid, unlock))
        for brand in banned:
            if brand.lower() in text.lower():
                errors.append("josh6 journal %s uses banned brand %s" % (jid, brand))
    if len(JOSH6_JOURNALS) != 12:
        errors.append("josh6 journals are %d, expected 12" % len(JOSH6_JOURNALS))
    return errors


def find_echo(gs, echo_id):
    """Record an Echo as found. Returns (ok, text or reason)."""
    for eid, _name, _map, _c, states, text in ECHOES + HUB_ECHOES + HUB2_ECHOES + HUB3_ECHOES + HUB4_ECHOES + HUB5_ECHOES + HUB6_ECHOES:
        if eid != echo_id:
            continue
        if "echo_%s" % echo_id in gs.flags:
            return False, "Already found: %s" % echo_id
        if gs.timeline_sid not in states:
            return False, "That Echo is not visible in %s." % gs.timeline_sid
        gs.flags.add("echo_%s" % echo_id)
        return True, text
    return False, "No Echo called %s." % echo_id


def ledger_for(state):
    """The Lakemont Ledger front page for a timeline state, or None."""
    return LEDGER_PAGES.get(state)


def read_ledger(gs, state):
    """Record a Ledger front page as read. Returns (ok, text or reason)."""
    page = LEDGER_PAGES.get(state)
    if page is None:
        return False, "No Ledger front page for %s." % state
    if "ledger_%s" % state in gs.flags:
        return False, "Already read: the %s front page." % state
    gs.flags.add("ledger_%s" % state)
    return True, "%s\n%s" % (page[0], page[1])


def journal(jid):
    """A Rivers journal page by id, or None."""
    for entry in JOURNALS + HUB_JOURNALS + HUB2_JOURNALS + HUB3_JOURNALS + HUB4_JOURNALS + HUB5_JOURNALS + HUB6_JOURNALS + JOSH6_JOURNALS + DETAIL4_JOURNALS:
        if entry[0] == jid:
            return entry
    return None


def read_journal(gs, jid):
    """Record a journal page as read. Locked until its anchor / chapter
    is open (flag anchor_<a>_open or anchor_<a>_complete for A2-A4,
    trial1_complete for A1, chapter reached for 13b / E)."""
    from . import game_state as GS
    entry = journal(jid)
    if entry is None:
        return False, "No journal page called %s." % jid
    _jid, unlock, _map, _c, text = entry
    locked = False
    if unlock == "A1":
        locked = "trial1_complete" not in gs.flags
    elif unlock.startswith("A"):
        locked = ("anchor_%s_complete" % unlock.lower() not in gs.flags and
                  "anchor_%s_open" % unlock.lower() not in gs.flags)
    else:
        try:
            locked = GS.CHAPTERS.index(gs.chapter) < GS.CHAPTERS.index(unlock)
        except ValueError:
            locked = True
    if locked:
        return False, "That journal is locked — visit %s first." % unlock
    if "journal_%s" % jid in gs.flags:
        return False, "Already read: %s." % jid
    gs.flags.add("journal_%s" % jid)
    return True, text


class ConversationSession:
    """A walk-and-talk: lines in order, then finish() records it."""

    def __init__(self, conv):
        self.conv = conv
        self.idx = 0

    def next_line(self):
        lines = self.conv[7]
        if self.idx >= len(lines):
            return None
        line = lines[self.idx]
        self.idx += 1
        return line

    def done(self):
        return self.idx >= len(self.conv[7])

    def finish(self, gs):
        gs.flags.add("talked_%s" % self.conv[0])
        return True


def open_conversation(cid):
    """Open a conversation by id. Returns a session, or None."""
    for conv in CONVERSATIONS:
        if conv[0] == cid:
            return ConversationSession(conv)
    return None


def conversations_for(gs):
    """Conversations available right now: state matches, not yet talked,
    and the state has not passed the expiry."""
    out = []
    for conv in CONVERSATIONS:
        cid, _comp, _map, _c, states, expires, _prompt, _lines = conv
        if "talked_%s" % cid in gs.flags:
            continue
        if gs.timeline_sid not in states:
            continue
        if TL.ORDER.index(gs.timeline_sid) > TL.ORDER.index(expires):
            continue
        out.append(conv)
    return out


def validate_collectibles():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    try:
        from . import visual_design as VD
        banned = VD.BANNED_BRANDS
    except Exception:
        banned = []
    seen = set()
    for eid, name, map_name, centre, states, text in ECHOES + HUB_ECHOES + HUB2_ECHOES + HUB3_ECHOES + HUB4_ECHOES + HUB5_ECHOES + HUB6_ECHOES:
        if eid in seen:
            errors.append("echo %s listed twice" % eid)
        seen.add(eid)
        if map_name not in MAP_BOUNDS:
            errors.append("echo %s names unknown map %s" % (eid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("echo %s centre %s outside %s" % (eid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("echo %s names unknown state %s" % (eid, s))
        for banned_brand in banned:
            if banned_brand.lower() in text.lower() or banned_brand.lower() in name.lower():
                errors.append("echo %s uses banned brand %s" % (eid, banned_brand))
    if set(LEDGER_PAGES) != set(TL.STATES):
        errors.append("ledger pages do not cover all 10 timeline states: %s" % sorted(set(TL.STATES) - set(LEDGER_PAGES)))
    for state, (headline, text, map_name, centre) in LEDGER_PAGES.items():
        if map_name not in MAP_BOUNDS:
            errors.append("ledger %s names unknown map %s" % (state, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("ledger %s centre %s outside %s" % (state, centre, map_name))
        if not headline or not text:
            errors.append("ledger %s has empty headline/text" % state)
        for banned_brand in banned:
            if banned_brand.lower() in headline.lower() or banned_brand.lower() in text.lower():
                errors.append("ledger %s uses banned brand %s" % (state, banned_brand))
    seen = set()
    for jid, unlock, map_name, centre, text in JOURNALS + HUB_JOURNALS + HUB2_JOURNALS:
        if jid in seen:
            errors.append("journal %s listed twice" % jid)
        seen.add(jid)
        if map_name not in MAP_BOUNDS:
            errors.append("journal %s names unknown map %s" % (jid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("journal %s centre %s outside %s" % (jid, centre, map_name))
        if unlock.startswith("A") and unlock not in TT_ANCHORS():
            errors.append("journal %s unlocks on unknown anchor %s" % (jid, unlock))
        if not text:
            errors.append("journal %s has empty text" % jid)
    seen = set()
    for conv in CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        if cid in seen:
            errors.append("conversation %s listed twice" % cid)
        seen.add(cid)
        if comp not in COMPANIONS:
            errors.append("conversation %s names unknown companion %s" % (cid, comp))
        if map_name not in MAP_BOUNDS:
            errors.append("conversation %s names unknown map %s" % (cid, map_name))
        elif not _in_bounds(map_name, centre):
            errors.append("conversation %s centre %s outside %s" % (cid, centre, map_name))
        for s in states:
            if s not in TL.STATES:
                errors.append("conversation %s names unknown state %s" % (cid, s))
        if expires not in TL.STATES:
            errors.append("conversation %s expires on unknown state %s" % (cid, expires))
        elif any(TL.ORDER.index(s) > TL.ORDER.index(expires) for s in states):
            errors.append("conversation %s is available after its expiry %s" % (cid, expires))
        if not prompt or not lines:
            errors.append("conversation %s has no prompt/lines" % cid)
        for speaker, text in lines:
            if speaker not in COMPANIONS and speaker != "Josh":
                errors.append("conversation %s line from unknown speaker %s" % (cid, speaker))
            for banned_brand in banned:
                if banned_brand.lower() in text.lower():
                    errors.append("conversation %s uses banned brand %s" % (cid, banned_brand))
    return errors


def TT_ANCHORS():
    """Anchor ids from time_travel, without importing it at module load
    (collectibles is imported by the validator before time_travel)."""
    try:
        from . import time_travel as TT
        return set(TT.ANCHORS)
    except Exception:
        return set()
