"""Hub life — Lakemont (L_Hub_Lakemont) deepening: ambient life,
state-specific district changes, companion conversations, and hub
collectibles. Pure data + pure sessions, no `unreal` import.

Sprint 2 of the ECHO deepening pass (Nov 21, 2026). This file is
ADDITIVE ONLY: it does not edit, override, or restate any existing
system. What it builds on, read-only:

    hub_levels.py   the map + districts + PROPS + NPCS (geometry owner).
                    District bounds here MIRROR hub_levels.DISTRICTS;
                    the validator parses hub_levels.py with ast and
                    checks the two agree, so they cannot drift silently.
    state_diffs.py  the per-state diffs (lighting / crowd / props).
                    DISTRICT_CHANGES here are NEW changes on top of
                    those — the validator rejects any prop label that
                    already exists in state_diffs or hub_levels.
    ambient.py      the sibling tranche's 10 encounters + 7 ambient
                    NPCs. AMBIENT_NPCS here are a SECOND roster (26
                    more NPCs); ids are HL_-prefixed so the two
                    rosters can never collide, and the validator
                    cross-checks the names it can import.
    collectibles.py the 12 Echoes / 10 Ledger pages / 8 journals /
                    12 conversations. HUB_ECHOES / HUB_JOURNALS /
                    HUB_CONVERSATIONS here are NEW lists with HL_
                    ids; the Ledger's ten-pages rule is untouched
                    (one front page per state, still in
                    collectibles.py), and no conversation here offers
                    a branch that saves Ava or Isabella — that is
                    still Hunter's Q2, undecided.
    quests.py       the arbiter of quest expiry. Conversations here
                    expire the same way: a conversation's `expires`
                    is the LAST state it is available in, and
                    hub_erased_on_ripple() lists what a ripple
                    kills, so the Erased log can record it.

Layers:

    AMBIENT_NPCS       26 NPCs across Riverside / Downtown / Harbor /
                       South, each with a schedule, a state-specific
                       behaviour per state it exists in, one line,
                       and waypoints inside its district (the patrol
                       specs are a laptop/merge step — see register()).
    DISTRICT_CHANGES   22 per-district-per-state changes (props,
                       lighting mood, crowd density, signage,
                       closures) beyond state_diffs.STATE_DIFFS.
                       Each carries a prop label + centre + size so
                       the greybox pass can place it later.
    HUB_CONVERSATIONS  12 companion walk-and-talks (Dylan, Charlie,
                       Ava, FAR leader) reacting to place + state,
                       expiring when their state passes.
    HUB_ECHOES         5 Echoes on the hub map, visible only with
                       Timeline Sight (hold 3 s). Finding one records
                       flag echo_<id>.
    HUB_JOURNALS       3 of Josh's field notes, locked until their
                       chapter is reached. Reading one records flag
                       hub_journal_<id>.

Use from the editor console (Hunter's laptop):
    from echo_kit import hub_life as HL
    HL.ambient_npcs_in("S3")                 # who is out in martial law
    HL.district_changes_for("S4", "Downtown")
    HL.hub_conversations_for(gs)             # what is available right now
    s = HL.open_hub_conversation("hl_conv_dylan_seam")
    s.next_line()                            # ("Dylan", "...")
    s.finish(gs)                             # records talked_hl_conv_dylan_seam
    HL.find_hub_echo(gs, "hl_echo_menu_2010")
    HL.read_hub_journal(gs, "hl_journal_bodega")
    HL.hub_erased_on_ripple("S3", "S3a")    # what the ripple erases
    HL.register()                            # the merge payload (see below)

MERGE (not performed here — see Docs/hub-life-plan.md):
    register() returns the payload and prints the exact steps. It does
    NOT mutate any shared module. The merge, when the tree is clean,
    is: conversations -> collectibles.CONVERSATIONS, echoes/journals ->
    collectibles (new HUB_ lists or appended with HL_ ids), NPC
    waypoints -> patrols.py, district-change props -> hub_levels.PROPS
    (state-tagged), and a section in echo_validate.py. Until then this
    file is self-contained and validated by hub_life_validate.py alone.

Nothing here decides a design-doc question: T1_LOOK stays "night",
Q1–Q10 are open, the Miami High name is untouched, and no new
chapter, target, or real person is invented — every NPC is a
fictional Lakemont resident, never a real person.
"""
from . import game_state as GS
from . import quest_beats as QB
from . import timeline as TL

MAP_HUB = QB.MAP_HUB
GROUND = QB.GROUND
ROOF = QB.ROOF

# District bounds, mirrored from hub_levels.DISTRICTS (the geometry
# owner). GhostLab is the lab that is not there — it has no ambient
# life of its own, so no NPC or change names it.
DISTRICT_BOUNDS = {
    "Riverside": (-3000, 0, 0, 3000),
    "Downtown": (0, 3000, 0, 3000),
    "Harbor": (-3000, 0, -3000, 0),
    "South": (0, 3000, -3000, 0),
}
DISTRICTS = tuple(DISTRICT_BOUNDS)

COMPANIONS = ("Dylan", "Charlie", "Ava", "FAR leader")
NPC_KINDS = ("vendor", "protestor", "patrol", "civilian")
CHANGE_KINDS = ("prop", "lighting", "crowd", "signage", "closure")
SCHEDULE_WINDOWS = ("day", "night", "always", "curfew")

# Real people who must never appear as a hub NPC, a conversation
# speaker, or a collectible subject. The historic figures belong to
# the historic quests; the hub is fictional Lakemont residents only.
REAL_NAMES = ("Cai Lun", "Lorenzo", "Medici", "Giuliano", "Ryoma",
              "Imhotep", "Archimedes", "Capone", "Hitler", "Khan")


def _in_district(district, centre):
    x0, x1, y0, y1 = DISTRICT_BOUNDS[district]
    x, y, _z = centre
    return x0 <= x <= x1 and y0 <= y <= y1


def _in_hub(centre):
    b = QB.MAP_BOUNDS[MAP_HUB]
    x, y, z = centre
    return b[0] <= x <= b[1] and b[2] <= y <= b[3] and b[4] <= z <= b[5]


# ------------------------------------------------------------------ Ambient NPCs
# id, name, kind, district, centre (x, y, z), states, schedule window,
# line (one line on approach), behaviour {state: what they do there},
# waypoints [(x, y, z)] inside the district.
AMBIENT_NPCS = [
    {"id": "HL_NPC_VENDOR", "name": "Corner Vendor", "kind": "vendor",
     "district": "Riverside", "centre": (-1500, 1300, GROUND),
     "states": ["S0", "S1", "S1a", "S1b", "S5"], "schedule": "day",
     "line": "Paper? Cigarettes? Yesterday's Ledger.",
     "behaviour": {
         "S0": "Sells the Ledger from a folding table; the bodega behind him is shuttered.",
         "S1": "Sells the Ledger and points new customers at the reopened bodega.",
         "S1a": "Sells the Ledger; his table is one street over now, the saved block took his corner.",
         "S1b": "Sells the Ledger under a Rivers billboard; the prices went up with the branding.",
         "S5": "Sells the Ledger; the front page says the city woke up whole, and he believes it."},
     "waypoints": [(-1500, 1300, GROUND), (-1400, 1400, GROUND)]},
    {"id": "HL_NPC_NEWSBOY", "name": "Paper Boy", "kind": "civilian",
     "district": "Riverside", "centre": (-1000, 2500, GROUND),
     "states": ["S0", "S1"], "schedule": "day",
     "line": "Ledger! Rivers unveils the Echo!",
     "behaviour": {
         "S0": "Shouts the gala headline on the corner; the stack sells out by noon.",
         "S1": "Shouts the miracle headline — the bodega owner, alive — and cannot explain it."},
     "waypoints": [(-1000, 2500, GROUND), (-900, 2400, GROUND)]},
    {"id": "HL_NPC_BODEGA_OWNER", "name": "Bodega Owner", "kind": "vendor",
     "district": "Riverside", "centre": (-1500, 1000, GROUND),
     "states": ["S1", "S1a", "S1b", "S5"], "schedule": "always",
     "line": "You look familiar. Were you here before?",
     "behaviour": {
         "S1": "Behind the counter again, alive, stacking shelves like nothing happened.",
         "S1a": "Behind the counter; the saved block's families shop here now.",
         "S1b": "Behind the counter; a Rivers delivery truck parks outside twice a day.",
         "S5": "Behind the counter; ten years on, the shop is the same and he is older."},
     "waypoints": [(-1500, 1000, GROUND)]},
    {"id": "HL_NPC_BODEGA_SON", "name": "Bodega Son", "kind": "civilian",
     "district": "Riverside", "centre": (-1450, 1100, GROUND),
     "states": ["S1", "S1a", "S1b", "S5"], "schedule": "day",
     "line": "My dad says the shop was closed once. I do not remember it.",
     "behaviour": {
         "S1": "Sweeps the step; he is a teenager now, and the shop is his whole world.",
         "S1a": "Sweeps the step; he trades comics with the kids from the saved block.",
         "S1b": "Sweeps the step; the Rivers truck drivers tip him to keep the doorway clear.",
         "S5": "Runs the shop now; his father watches from the back, proud and tired."},
     "waypoints": [(-1450, 1100, GROUND), (-1500, 900, GROUND)]},
    {"id": "HL_NPC_WINDOW_WOMAN", "name": "Woman at the Window", "kind": "civilian",
     "district": "Riverside", "centre": (-2000, 2000, GROUND),
     "states": ["S2", "S2a"], "schedule": "always",
     "line": "My husband is in the basement. He has been there three days.",
     "behaviour": {
         "S2": "Watches from a ruined window; she does not come down, and she does not have to.",
         "S2a": "Watches from the same window; the street is emptier now, and she stays anyway."},
     "waypoints": [(-2000, 2000, GROUND)]},
    {"id": "HL_NPC_CURFEW_MOTHER", "name": "Mother at the Door", "kind": "civilian",
     "district": "Riverside", "centre": (-1200, 800, GROUND),
     "states": ["S3", "S3a"], "schedule": "curfew",
     "line": "Inside. Now. The patrol comes at nine.",
     "behaviour": {
         "S3": "Calls her children in before curfew; the door locks behind them at nine.",
         "S3a": "Calls her children in; the door is a safe-house door now, and she knows it."},
     "waypoints": [(-1200, 800, GROUND), (-1100, 900, GROUND)]},
    {"id": "HL_NPC_STRAY_DOG", "name": "Stray Dog", "kind": "civilian",
     "district": "Downtown", "centre": (500, 1000, GROUND),
     "states": ["S0", "S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a", "S4", "S5"],
     "schedule": "always",
     "line": "(The dog follows you for a block, then loses interest.)",
     "behaviour": {
         "S0": "Follows you for a block; it has survived every timeline so far.",
         "S1": "Follows you for a block; the bodega owner leaves it a bowl now.",
         "S1a": "Follows you for a block; the saved block's kids feed it scraps.",
         "S1b": "Follows you for a block; the Rivers trucks do not slow down for it.",
         "S2": "Follows you for a block; it flinches at the jets, then keeps walking.",
         "S2a": "Follows you for a block; the empty houses mean fewer doors, same dog.",
         "S3": "Follows you for a block; it knows the curfew hour and the patrol route.",
         "S3a": "Follows you for a block; the safe-house keeper leaves the back door open for it.",
         "S4": "Follows you for a block; it sleeps under the burned lot's fence.",
         "S5": "Follows you for a block; the city is whole again, and so is the dog."},
     "waypoints": [(500, 1000, GROUND), (600, 1100, GROUND), (400, 900, GROUND)]},
    {"id": "HL_NPC_LAB_DRIVER", "name": "Lab Truck Driver", "kind": "patrol",
     "district": "Riverside", "centre": (-2200, 1500, GROUND),
     "states": ["S1", "S1b", "S2"], "schedule": "night",
     "line": "Deliveries. Do not look in the truck.",
     "behaviour": {
         "S1": "Unloads crates at the lab service door at night; nobody asks what is in them.",
         "S1b": "Unloads crates at the lab door; the truck has a Rivers logo now.",
         "S2": "Unloads crates at the lab door; the crates are heavier, and he does not ask."},
     "waypoints": [(-2200, 1500, GROUND), (-2100, 1400, GROUND)]},
    {"id": "HL_NPC_SEAM_WATCHER", "name": "Seam Watcher", "kind": "civilian",
     "district": "Riverside", "centre": (-1500, 500, GROUND),
     "states": ["S3a"], "schedule": "night",
     "line": "The alley is thin here. You can feel it, can't you?",
     "behaviour": {
         "S3a": "Stands in the seam alley at night, watching the door that is not a door."},
     "waypoints": [(-1500, 500, GROUND)]},
    {"id": "HL_NPC_BUSKER", "name": "Busker", "kind": "civilian",
     "district": "Downtown", "centre": (1000, 2500, GROUND),
     "states": ["S0", "S1", "S5"], "schedule": "day",
     "line": "Same three chords. Every day.",
     "behaviour": {
         "S0": "Plays three chords in the plaza; the gala crowd drops coins.",
         "S1": "Plays three chords; the plaza listens, or it does not.",
         "S5": "Plays three chords; the restored city hums along."},
     "waypoints": [(1000, 2500, GROUND), (1100, 2400, GROUND)]},
    {"id": "HL_NPC_PROTESTER_OLD", "name": "Old Protester", "kind": "protestor",
     "district": "Downtown", "centre": (2150, 450, GROUND),
     "states": ["S3"], "schedule": "day",
     "line": "I marched before the wall went up. I will march after it comes down.",
     "behaviour": {
         "S3": "Stands at the wall in daylight, sign in hand, unmoved by the floodlights."},
     "waypoints": [(2150, 450, GROUND), (2150, 550, GROUND)]},
    {"id": "HL_NPC_PROTESTER_YOUNG", "name": "Young Protester", "kind": "protestor",
     "district": "Downtown", "centre": (2250, 550, GROUND),
     "states": ["S3", "S3a"], "schedule": "day",
     "line": "We are still here. That is the whole sign.",
     "behaviour": {
         "S3": "Marches the wall line in daylight, chanting with the crowd.",
         "S3a": "Meets in whispers now; the march is underground, but the sign is the same."},
     "waypoints": [(2250, 550, GROUND), (2200, 650, GROUND)]},
    {"id": "HL_NPC_PROTESTER_MOTHER", "name": "Protester Mother", "kind": "protestor",
     "district": "Downtown", "centre": (2200, 650, GROUND),
     "states": ["S3"], "schedule": "day",
     "line": "My daughter is behind that wall. I am not leaving.",
     "behaviour": {
         "S3": "Stands at the barrier with a photograph, asking every guard the same question."},
     "waypoints": [(2200, 650, GROUND), (2200, 550, GROUND)]},
    {"id": "HL_NPC_RATION_CLERK", "name": "Ration Clerk", "kind": "vendor",
     "district": "Downtown", "centre": (1500, 500, GROUND),
     "states": ["S3", "S3a"], "schedule": "day",
     "line": "One bag per family. Next.",
     "behaviour": {
         "S3": "Hands out ration bags at the checkpoint line, one per family, no exceptions.",
         "S3a": "Hands out ration bags; the line is shorter now — people get their food another way."},
     "waypoints": [(1500, 500, GROUND)]},
    {"id": "HL_NPC_CHECKPOINT_GUARD", "name": "Checkpoint Guard", "kind": "patrol",
     "district": "Downtown", "centre": (1600, 600, GROUND),
     "states": ["S3", "S3a", "S4"], "schedule": "always",
     "line": "Papers. Keep moving.",
     "behaviour": {
         "S3": "Checks papers at the checkpoint, bored and thorough in equal measure.",
         "S3a": "Checks papers; the queue is thinner, the questions are sharper.",
         "S4": "Checks papers at a sealed checkpoint; the spiders do the watching now."},
     "waypoints": [(1600, 600, GROUND), (1500, 500, GROUND)]},
    {"id": "HL_NPC_SQUAD_PATROL", "name": "Death Squad Patrol", "kind": "patrol",
     "district": "Downtown", "centre": (2000, 2000, GROUND),
     "states": ["S3", "S4"], "schedule": "night",
     "line": "(The patrol does not speak. It watches.)",
     "behaviour": {
         "S3": "Walks the substation block at night, two abreast, lights sweeping.",
         "S4": "Walks the substation block; the alarms do the talking now."},
     "waypoints": [(2000, 2000, GROUND), (2100, 2100, GROUND), (1900, 1900, GROUND)]},
    {"id": "HL_NPC_TIRED_GUARD", "name": "Tired Guard", "kind": "patrol",
     "district": "Downtown", "centre": (2000, 2500, GROUND),
     "states": ["S4"], "schedule": "night",
     "line": "The spiders do the watching now. I just stand here.",
     "behaviour": {
         "S4": "Leans on the barrier like it is the only thing holding him up."},
     "waypoints": [(2000, 2500, GROUND), (2100, 2500, GROUND)]},
    {"id": "HL_NPC_FAR_CONTACT", "name": "FAR Contact", "kind": "civilian",
     "district": "Harbor", "centre": (-2000, -500, GROUND),
     "states": ["S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a"], "schedule": "night",
     "line": "Keep your voice down.",
     "behaviour": {
         "S1": "Waits by the basement stairs; the printer is running, and the door is open.",
         "S1a": "Waits by the basement stairs; the saved block gave the FAR new names.",
         "S1b": "Waits by the basement stairs; the Rivers cameras make the walk longer.",
         "S2": "Waits by the basement stairs; the harbor is closed, so the basement is the road.",
         "S2a": "Waits by the basement stairs; the severed line means new runners, new routes.",
         "S3": "Waits by the basement stairs; the wall went up, and the basement got busier.",
         "S3a": "Waits by the basement stairs; the safe houses report to her now."},
     "waypoints": [(-2000, -500, GROUND), (-2100, -600, GROUND)]},
    {"id": "HL_NPC_PRINTER", "name": "Printer", "kind": "vendor",
     "district": "Harbor", "centre": (-2100, -600, GROUND),
     "states": ["S0", "S1", "S1a"], "schedule": "night",
     "line": "Five posters. Wet glue.",
     "behaviour": {
         "S0": "Runs the press in the basement; the first posters are still drying.",
         "S1": "Runs the press; the miracle headline sells itself, and he prints it anyway.",
         "S1a": "Runs the press; the saved block's story is the new poster."},
     "waypoints": [(-2100, -600, GROUND)]},
    {"id": "HL_NPC_CHAPLAIN", "name": "Chaplain", "kind": "civilian",
     "district": "Harbor", "centre": (-1000, -2000, GROUND),
     "states": ["S2"], "schedule": "always",
     "line": "I bury the dead in every timeline. The names change. The work does not.",
     "behaviour": {
         "S2": "Hands out blankets in the shelter; he does not ask who you are."},
     "waypoints": [(-1000, -2000, GROUND), (-900, -1900, GROUND)]},
    {"id": "HL_NPC_FISHERMAN", "name": "Fisherman", "kind": "civilian",
     "district": "Harbor", "centre": (-500, -2500, GROUND),
     "states": ["S0", "S1", "S5"], "schedule": "day",
     "line": "The river was here before the city. It will be here after.",
     "behaviour": {
         "S0": "Mends nets on the pier; the gala lights reflect on the water.",
         "S1": "Mends nets on the pier; the bodega owner buys his catch now.",
         "S5": "Mends nets on the reopened pier; the boats are back, and so is he."},
     "waypoints": [(-500, -2500, GROUND), (-400, -2400, GROUND)]},
    {"id": "HL_NPC_HARBOR_GUARD", "name": "Harbor Guard", "kind": "patrol",
     "district": "Harbor", "centre": (-200, -2500, GROUND),
     "states": ["S3", "S3a"], "schedule": "always",
     "line": "Harbor is closed. Turn around.",
     "behaviour": {
         "S3": "Stands at the closed barrier, turning everyone back, even the fishermen.",
         "S3a": "Stands at the closed barrier; the shelter boats leave at night, and he looks away."},
     "waypoints": [(-200, -2500, GROUND), (-300, -2400, GROUND)]},
    {"id": "HL_NPC_SAFEHOUSE_KEEPER", "name": "Safe-House Keeper", "kind": "civilian",
     "district": "South", "centre": (1500, -2000, GROUND),
     "states": ["S3a", "S4"], "schedule": "night",
     "line": "Knock twice. Say the street, not the name.",
     "behaviour": {
         "S3a": "Keeps the safe-house door; the candle in the window means it is open.",
         "S4": "Keeps the safe-house door; the lockdown made the knock twice as quiet."},
     "waypoints": [(1500, -2000, GROUND)]},
    {"id": "HL_NPC_CONVOY_DRIVER", "name": "Convoy Driver", "kind": "patrol",
     "district": "South", "centre": (1500, -1500, GROUND),
     "states": ["S3", "S4"], "schedule": "night",
     "line": "Convoy coming through. Clear the road.",
     "behaviour": {
         "S3": "Drives the convoy road at night, headlights sweeping the empty street.",
         "S4": "Drives the convoy road; the triage tent is the only light he slows for."},
     "waypoints": [(1500, -1500, GROUND), (1600, -1400, GROUND)]},
    {"id": "HL_NPC_TRIAGE_MEDIC", "name": "Triage Medic", "kind": "civilian",
     "district": "South", "centre": (1800, -1000, GROUND),
     "states": ["S2", "S4"], "schedule": "always",
     "line": "If you can walk, you can wait. If you cannot, come here.",
     "behaviour": {
         "S2": "Runs triage at the south corner; the fracture brought her more work than hands.",
         "S4": "Runs triage in the tent; the lockdown brought her the whole city."},
     "waypoints": [(1800, -1000, GROUND), (1700, -1100, GROUND)]},
    {"id": "HL_NPC_SOUTH_KID", "name": "Kid on a Bike", "kind": "civilian",
     "district": "South", "centre": (1000, -1500, GROUND),
     "states": ["S0", "S1", "S5"], "schedule": "day",
     "line": "Race you to the corner! No — you are too slow.",
     "behaviour": {
         "S0": "Rides in circles on the quiet street, ringing the bell at everyone.",
         "S1": "Rides in circles; the bodega son taught him to ride with no hands.",
         "S5": "Rides in circles; the restored street is his again, and he knows it."},
     "waypoints": [(1000, -1500, GROUND), (1100, -1400, GROUND), (900, -1600, GROUND)]},
]


def ambient_npcs_in(sid, district=None):
    """Ambient NPCs out in `sid` (optionally filtered to one district)."""
    return [n for n in AMBIENT_NPCS
            if sid in n["states"] and (district is None or n["district"] == district)]


# ------------------------------------------------------------------ District changes
# id, district, states, kind, description, lighting mood, crowd,
# prop (label, centre, size) for the later greybox pass, closure.
DISTRICT_CHANGES = [
    {"id": "HL_CHG_BODEGA_SHUTTERED", "district": "Riverside", "states": ["S0"],
     "kind": "closure", "description": "The bodega is shuttered; memorial flowers on the step.",
     "lighting": "dark shopfront, one memorial candle", "crowd": "no one stops; flowers on the step",
     "prop": ("BodegaShutters", (-1500, 1000, 60), (300, 120, 120)), "closure": True},
    {"id": "HL_CHG_BODEGA_OPEN", "district": "Riverside", "states": ["S1", "S1a", "S1b"],
     "kind": "signage", "description": "The bodega's OPEN sign is lit; the counter is busy.",
     "lighting": "warm neon over the doorway", "crowd": "regulars at the counter",
     "prop": ("BodegaOpenSign", (-1500, 900, 180), (120, 20, 60)), "closure": False},
    {"id": "HL_CHG_SAVED_BLOCK_CHALK", "district": "Riverside", "states": ["S1a"],
     "kind": "prop", "description": "Kids' chalk drawings cover the pavement of the saved block.",
     "lighting": "evening sun on the new block", "crowd": "kids drawing on the pavement",
     "prop": ("ChalkDrawings", (-1200, 2200, 10), (200, 200, 10)), "closure": False},
    {"id": "HL_CHG_RIVERS_BILLBOARD", "district": "Riverside", "states": ["S1b"],
     "kind": "signage", "description": "A Rivers Industries billboard covers the bodega's side wall.",
     "lighting": "billboard glow on the street", "crowd": "crowds under the billboards",
     "prop": ("RiversBillboard", (-800, 2500, 200), (400, 20, 200)), "closure": False},
    {"id": "HL_CHG_SCHOOL_SANDBAGS", "district": "Riverside", "states": ["S2"],
     "kind": "prop", "description": "Sandbags stack at the ruined school; its windows are boarded.",
     "lighting": "flickering lamps, one street dark", "crowd": "soldiers at the school",
     "prop": ("SchoolSandbags", (-2500, 2500, 50), (300, 100, 100)), "closure": False},
    {"id": "HL_CHG_VACANT_LOT_FENCE", "district": "Riverside", "states": ["S2a"],
     "kind": "closure", "description": "A fence rings the vacant lot where Josh's house was.",
     "lighting": "empty houses, no lights", "crowd": "nobody home",
     "prop": ("VacantLotFence", (-1800, 1800, 60), (400, 20, 120)), "closure": True},
    {"id": "HL_CHG_CURFEW_POSTERS", "district": "Riverside", "states": ["S3"],
     "kind": "signage", "description": "Curfew posters on every lamppost; the ration queue markers are painted on the kerb.",
     "lighting": "checkpoint floodlights, curfew", "crowd": "streets empty by 9 PM",
     "prop": ("CurfewPosters", (-1000, 1500, 200), (200, 20, 150)), "closure": False},
    {"id": "HL_CHG_FAR_CHALK", "district": "Riverside", "states": ["S3a"],
     "kind": "signage", "description": "A chalk FAR mark on the basement door; a candle burns in one window.",
     "lighting": "candles in windows", "crowd": "whispers, hidden doors",
     "prop": ("FARChalkMark", (-1500, 500, 10), (60, 60, 10)), "closure": False},
    {"id": "HL_CHG_BURNED_LOT", "district": "Riverside", "states": ["S4"],
     "kind": "prop", "description": "The burned lot: scorch marks, a fallen fence, a spider's track in the ash.",
     "lighting": "fires, no streetlights", "crowd": "no one on the streets",
     "prop": ("BurnedLotScorch", (-2000, 1000, 10), (400, 300, 10)), "closure": False},
    {"id": "HL_CHG_BUNTING", "district": "Riverside", "states": ["S5"],
     "kind": "prop", "description": "Bunting strung across the street; kids' bikes lean on the bodega wall.",
     "lighting": "golden hour", "crowd": "kids on bikes, the bodega busy",
     "prop": ("StreetBunting", (-1500, 1500, 300), (600, 20, 80)), "closure": False},
    {"id": "HL_CHG_GALA_POSTERS", "district": "Downtown", "states": ["S0"],
     "kind": "signage", "description": "Gala posters still up on the plaza boards: the Echo, unveiled.",
     "lighting": "warm evening", "crowd": "commuters, gala talk",
     "prop": ("GalaPosters", (500, 1000, 200), (200, 20, 150)), "closure": False},
    {"id": "HL_CHG_RIVERS_PLAZA_BANNER", "district": "Downtown", "states": ["S1b"],
     "kind": "signage", "description": "A Rivers Plaza banner spans the avenue; the logo is everywhere now.",
     "lighting": "branded white", "crowd": "crowds under the billboards",
     "prop": ("RiversPlazaBanner", (1500, 1500, 300), (300, 20, 120)), "closure": False},
    {"id": "HL_CHG_PROPAGANDA_FLICKER", "district": "Downtown", "states": ["S2"],
     "kind": "lighting", "description": "The propaganda screen flickers; evacuation arrows are painted on the road.",
     "lighting": "propaganda screens flicker", "crowd": "evacuation, armored traffic",
     "prop": ("PropagandaScreenFlicker", (2500, 2000, 200), (300, 20, 200)), "closure": False},
    {"id": "HL_CHG_WALL_GRAFFITI", "district": "Downtown", "states": ["S3"],
     "kind": "signage", "description": "Graffiti on the wall: WE REMEMBER, in white paint, already half-washed off.",
     "lighting": "wall floodlights, searchlights", "crowd": "protest at the wall",
     "prop": ("WallGraffiti", (2500, 200, 200), (20, 300, 150)), "closure": False},
    {"id": "HL_CHG_FLYERS_OVER_DECREE", "district": "Downtown", "states": ["S3a"],
     "kind": "signage", "description": "Protest flyers pasted over the martial-law decree, layer on layer.",
     "lighting": "searchlights sweep", "crowd": "the march gathers in whispers",
     "prop": ("ProtestFlyers", (2400, 400, 200), (20, 200, 120)), "closure": False},
    {"id": "HL_CHG_SEALED_CAMPUS", "district": "Downtown", "states": ["S4"],
     "kind": "closure", "description": "The campus is sealed with tape and barriers; the alarm tower strobes.",
     "lighting": "burning towers, alarms", "crowd": "evacuation; the campus is sealed",
     "prop": ("CampusSealTape", (2800, 2500, 150), (300, 20, 100)), "closure": True},
    {"id": "HL_CHG_JOSHUA_GALA_BANNER", "district": "Downtown", "states": ["S5"],
     "kind": "signage", "description": "A Joshua Industries gala banner: the city celebrates itself, ten years on.",
     "lighting": "gala gold", "crowd": "the Joshua Industries gala",
     "prop": ("JoshuaGalaBanner", (1500, 1500, 300), (300, 20, 120)), "closure": False},
    {"id": "HL_CHG_SHELTER_COTS", "district": "Harbor", "states": ["S2"],
     "kind": "prop", "description": "Shelter cots and blanket crates fill the harbor hall.",
     "lighting": "lantern light", "crowd": "families sheltering",
     "prop": ("ShelterCots", (-1000, -2000, 30), (400, 300, 60)), "closure": False},
    {"id": "HL_CHG_HARBOR_CLOSED", "district": "Harbor", "states": ["S3", "S3a"],
     "kind": "closure", "description": "The harbor is closed: barrier across the pier, HARBOR CLOSED sign.",
     "lighting": "dark", "crowd": "closed",
     "prop": ("HarborClosedSign", (-200, -2500, 150), (200, 20, 120)), "closure": True},
    {"id": "HL_CHG_PIER_REOPENED", "district": "Harbor", "states": ["S5"],
     "kind": "prop", "description": "The pier is reopened; fishing boats are back in the water.",
     "lighting": "morning sun on the water", "crowd": "fishermen back on the pier",
     "prop": ("PierBoats", (-500, -2500, 40), (300, 200, 80)), "closure": False},
    {"id": "HL_CHG_SAFEHOUSE_CANDLE", "district": "South", "states": ["S3a"],
     "kind": "lighting", "description": "One candle in the safe-house window: the house is open tonight.",
     "lighting": "one candle in the window", "crowd": "quiet, one light",
     "prop": ("SafeHouseCandle", (1500, -2000, 100), (40, 40, 60)), "closure": False},
    {"id": "HL_CHG_CONVOY_TRACKS", "district": "South", "states": ["S4"],
     "kind": "prop", "description": "Convoy tyre tracks score the road; the triage tent is the only light.",
     "lighting": "headlights sweep the road", "crowd": "convoys only",
     "prop": ("ConvoyTracks", (1500, -1500, 10), (600, 300, 10)), "closure": False},
]


def district_changes_for(sid, district=None):
    """District changes live in `sid` (optionally one district)."""
    return [c for c in DISTRICT_CHANGES
            if sid in c["states"] and (district is None or c["district"] == district)]


# ------------------------------------------------------------------ Conversations
# Same tuple shape as collectibles.CONVERSATIONS, so the merge is a
# plain append: (id, companion, map, centre, states, expires, prompt,
# lines [(speaker, text)]). `expires` is the LAST state the talk is
# available in — after the timeline moves past it, the conversation
# is gone and goes in the Erased log (see hub_erased_on_ripple).
# No conversation here promises to save Ava or Isabella, and none
# touches a fixed point.
HUB_CONVERSATIONS = [
    ("hl_conv_dylan_seam", "Dylan", MAP_HUB, (-1500, 500, GROUND), ["S1"], "S1a",
     "Walk with Dylan to the seam alley.",
     [("Dylan", "Witmore said the timeline is thin here. I can feel it. Like a draught."),
      ("Josh", "The ghost lab is on the other side of that door. The door that is not a door."),
      ("Dylan", "Then let's remember where it is. Thin places are the ones that move.")]),
    ("hl_conv_dylan_fracture", "Dylan", MAP_HUB, (-1000, 2000, GROUND), ["S2"], "S2a",
     "Walk with Dylan through fractured Riverside.",
     [("Dylan", "My dad's shop survived 2010. It did not survive this."),
      ("Josh", "The shop is still there. In S1. I remember it."),
      ("Dylan", "Then hold on to that. Somebody has to remember the good version.")]),
    ("hl_conv_dylan_safehouse", "Dylan", MAP_HUB, (1500, -2000, GROUND), ["S3a"], "S3a",
     "Walk with Dylan to the safe house.",
     [("Dylan", "Knock twice. Say the street, not the name. That is the rule now."),
      ("Josh", "Your family used to live three streets from here."),
      ("Dylan", "Used to. That is the word that hurts. Used to.")]),
    ("hl_conv_charlie_protest", "Charlie", MAP_HUB, (2200, 500, GROUND), ["S3"], "S3a",
     "Walk with Charlie to the protest line.",
     [("Charlie", "Two thousand people, and the wall does not care. That is why we are here."),
      ("Josh", "What if they open fire?"),
      ("Charlie", "Then we remember who fired. That is what the Ledger is for.")]),
    ("hl_conv_charlie_checkpoint", "Charlie", MAP_HUB, (1500, 500, GROUND), ["S3a"], "S3a",
     "Walk with Charlie past the checkpoint.",
     [("Charlie", "Papers. Keep moving. That is the whole city now, in three words."),
      ("Josh", "The FAR moves people through here every night."),
      ("Charlie", "And every morning the checkpoint is still here. Both things are true.")]),
    ("hl_conv_charlie_south", "Charlie", MAP_HUB, (1000, -1500, GROUND), ["S4"], "S4",
     "Walk with Charlie through South in lockdown.",
     [("Charlie", "The triage tent is the only place in the city that is still honest."),
      ("Josh", "The spiders patrol this street now."),
      ("Charlie", "Then we walk it anyway. Somebody has to.")]),
    ("hl_conv_ava_bodega", "Ava", MAP_HUB, (-1500, 1000, GROUND), ["S1"], "S1a",
     "Walk with Ava to the bodega.",
     [("Ava", "He is alive. The owner. I keep coming back to look at him, like he might vanish."),
      ("Josh", "He will not vanish. Not in this state."),
      ("Ava", "That is the thing about states, Josh. They pass.")]),
    ("hl_conv_ava_harbor", "Ava", MAP_HUB, (-200, -2500, GROUND), ["S2"], "S2a",
     "Walk with Ava to the closed pier.",
     [("Ava", "The harbor is closed. My father used to fish off this pier."),
      ("Josh", "He still does. In S1. I saw him mending nets."),
      ("Ava", "Then I will hold on to S1. It is the only one that still has him in it.")]),
    ("hl_conv_ava_wall", "Ava", MAP_HUB, (2500, 0, GROUND), ["S3"], "S3a",
     "Walk with Ava along the wall.",
     [("Ava", "If this goes wrong, I want you to know — I chose this. Nobody made me."),
      ("Josh", "It is not going wrong."),
      ("Ava", "Say that again when we are on the other side of the wall.")]),
    ("hl_conv_far_basement", "FAR leader", MAP_HUB, (-2000, -500, GROUND), ["S2"], "S2a",
     "Walk with the FAR leader in the basement.",
     [("FAR leader", "You are the boy who remembers. We have been waiting for you."),
      ("Josh", "Waiting for what?"),
      ("FAR leader", "For somebody who knows what the city used to be. That is rarer than a gun.")]),
    ("hl_conv_far_roof", "FAR leader", MAP_HUB, (2500, -300, ROOF), ["S3"], "S3a",
     "Walk with the FAR leader on the wall roof.",
     [("FAR leader", "The jammer goes here. One roof, one night, and the whole city hears us."),
      ("Josh", "And if they hear us, they come for us."),
      ("FAR leader", "They are already coming for us. That is why we climb.")]),
    ("hl_conv_far_restored", "FAR leader", MAP_HUB, (-1500, 1000, GROUND), ["S5"], "S5",
     "Walk with the FAR leader through restored Riverside.",
     [("FAR leader", "The city woke up whole. Nobody remembers the war. Somebody has to."),
      ("Josh", "I remember. All of it."),
      ("FAR leader", "Then the FAR is done marching, and you are done remembering alone.")]),
]


class HubConversationSession:
    """A hub walk-and-talk: lines in order, then finish() records it."""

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


def open_hub_conversation(cid):
    """Open a hub conversation by id. Returns a session, or None."""
    for conv in HUB_CONVERSATIONS:
        if conv[0] == cid:
            return HubConversationSession(conv)
    return None


def hub_conversations_for(gs):
    """Hub conversations available right now: state matches, not yet
    talked, and the state has not passed the expiry."""
    out = []
    for conv in HUB_CONVERSATIONS:
        cid, _comp, _map, _c, states, expires, _prompt, _lines = conv
        if "talked_%s" % cid in gs.flags:
            continue
        if gs.timeline_sid not in states:
            continue
        if TL.ORDER.index(gs.timeline_sid) > TL.ORDER.index(expires):
            continue
        out.append(conv)
    return out


def hub_erased_on_ripple(from_sid, to_sid, talked=frozenset()):
    """Hub conversations a ripple kills: available in the state the
    move leaves, not available in the state it lands in, not yet
    talked. A conversation is available in a state when that state is
    in its `states` and no later than its `expires`. The director
    feeds the result into the Erased log (quests.py is the arbiter
    for quests; this is the same rule for conversations)."""
    if from_sid not in TL.ORDER or to_sid not in TL.ORDER:
        raise ValueError("unknown timeline state %s -> %s" % (from_sid, to_sid))
    out = []
    for conv in HUB_CONVERSATIONS:
        cid, _comp, _map, _c, states, expires, _prompt, _lines = conv
        if "talked_%s" % cid in talked:
            continue

        def _available(sid):
            return sid in states and TL.ORDER.index(sid) <= TL.ORDER.index(expires)

        if _available(from_sid) and not _available(to_sid):
            out.append(cid)
    return out


# ------------------------------------------------------------------ Collectibles
# Hub Echoes: objects from erased timelines, on the hub map, visible
# only with Timeline Sight. (id, name, map, centre, states, text.)
# These are NEW — the 12 Echoes in collectibles.py are untouched.
HUB_ECHOES = [
    ("hl_echo_menu_2010", "A menu from the Lucky Star, 2010", MAP_HUB,
     (-1500, 1000, GROUND), ["S0"],
     "A laminated menu, prices in pencil. In this timeline the shop never reopened — the menu remembers when it was alive."),
    ("hl_echo_tram_ticket", "A tram ticket, the Elevated that never was", MAP_HUB,
     (1000, 2500, GROUND), ["S2a"],
     "A ticket for a line that was never built. The paper is real. The line is not."),
    ("hl_echo_poster_unprinted", "A protest poster, never printed", MAP_HUB,
     (2500, 0, GROUND), ["S4"],
     "A poster for a march that never happened, in a city that forgot how to march."),
    ("hl_echo_photo_wall", "A photograph: the wall, not yet built", MAP_HUB,
     (2200, 500, GROUND), ["S3"],
     "A photograph of this plaza with no wall in it. Somebody kept it. Somebody remembers."),
    ("hl_echo_bike", "A child's bike, rusted", MAP_HUB,
     (-500, 2000, GROUND), ["S2"],
     "A small bike, rusted, left against a ruined wall. Nobody came back for it."),
]

# Hub journals: Josh's field notes (his own words, not Rivers' —
# Rivers' eight journals stay in collectibles.py). Locked until the
# chapter is reached. (id, unlock chapter, map, centre, text.)
HUB_JOURNALS = [
    ("hl_journal_bodega", "7", MAP_HUB, (-1500, 1000, GROUND),
     "Josh, ch. 7: 'The bodega is open. The owner is alive. I did that — Rivers did that — and I do not know whether to be grateful or afraid.'"),
    ("hl_journal_wall", "12", MAP_HUB, (2500, 0, GROUND),
     "Josh, ch. 12: 'The wall went up in a week. A week. I keep thinking: if a city can change that fast, it can change back that fast.'"),
    ("hl_journal_dog", "7", MAP_HUB, (500, 1000, GROUND),
     "Josh, ch. 7: 'The dog is still here. Every timeline, same dog, same corner. If the world can keep one thing, maybe it can keep the rest.'"),
]


def hub_echoes_at(state):
    """Hub Echoes visible in `state` (Timeline Sight only)."""
    return [e for e in HUB_ECHOES if state in e[4]]


def find_hub_echo(gs, echo_id):
    """Record a hub Echo as found. Returns (ok, text or reason)."""
    for eid, _name, _map, _c, states, text in HUB_ECHOES:
        if eid != echo_id:
            continue
        if "echo_%s" % echo_id in gs.flags:
            return False, "Already found: %s" % echo_id
        if gs.timeline_sid not in states:
            return False, "That Echo is not visible in %s." % gs.timeline_sid
        gs.flags.add("echo_%s" % echo_id)
        return True, text
    return False, "No hub Echo called %s." % echo_id


def read_hub_journal(gs, jid):
    """Record a hub journal page as read. Locked until its chapter is
    reached (GS.CHAPTERS order). Returns (ok, text or reason)."""
    for entry in HUB_JOURNALS:
        if entry[0] != jid:
            continue
        _jid, unlock, _map, _c, text = entry
        try:
            locked = GS.CHAPTERS.index(gs.chapter) < GS.CHAPTERS.index(unlock)
        except ValueError:
            locked = True
        if locked:
            return False, "That note is locked — reach chapter %s first." % unlock
        if "hub_journal_%s" % jid in gs.flags:
            return False, "Already read: %s." % jid
        gs.flags.add("hub_journal_%s" % jid)
        return True, text
    return False, "No hub journal called %s." % jid


def hub_collectibles_for(gs):
    """Hub collectibles available right now: Echoes visible in this
    state and not yet found, journals unlocked and not yet read."""
    echoes = [e for e in HUB_ECHOES
              if gs.timeline_sid in e[4] and "echo_%s" % e[0] not in gs.flags]
    journals = []
    for entry in HUB_JOURNALS:
        jid, unlock, _map, _c, _text = entry
        try:
            locked = GS.CHAPTERS.index(gs.chapter) < GS.CHAPTERS.index(unlock)
        except ValueError:
            locked = True
        if not locked and "hub_journal_%s" % jid not in gs.flags:
            journals.append(entry)
    return {"echoes": echoes, "journals": journals}


def hub_life_summary():
    """Counts, for the validator and the plan doc."""
    return {"ambient_npcs": len(AMBIENT_NPCS),
            "district_changes": len(DISTRICT_CHANGES),
            "conversations": len(HUB_CONVERSATIONS),
            "hub_echoes": len(HUB_ECHOES),
            "hub_journals": len(HUB_JOURNALS),
            "collectibles": len(HUB_ECHOES) + len(HUB_JOURNALS),
            "districts": sorted(DISTRICTS),
            "states_covered": sorted({s for n in AMBIENT_NPCS for s in n["states"]} |
                                     {s for c in DISTRICT_CHANGES for s in c["states"]})}


# ------------------------------------------------------------------ Merge payload
def register():
    """Return the merge payload for the later clean-tree merge.

    Does NOT mutate any shared module — it returns fresh data plus the
    exact steps, which are documented in Docs/hub-life-plan.md. The
    merge (parent agent / Hunter, once the sibling tranches land):
      1. collectibles.py: HUB_CONVERSATIONS -> CONVERSATIONS (append,
         ids are HL_-prefixed, no collision); HUB_ECHOES -> a new
         HUB_ECHOES list or appended to ECHOES (base count 12 is
         pinned by the validator — update the pin to 17 if appended);
         HUB_JOURNALS -> a new HUB_JOURNALS list (Rivers' 8 stay).
      2. patrols.py: one patrol per AMBIENT_NPCS entry that has more
         than one waypoint, named hub_<npc-slug>, waypoints as listed.
      3. hub_levels.py: DISTRICT_CHANGES props -> PROPS, state-tagged
         with the change's states (labels are HL_-free but new —
         validator-checked against existing PROPS); NPC mannequins
         for the 26 ambient NPCs -> NPCS (laptop step).
      4. quest_runtime.py / a hub director hook: call
         hub_conversations_for(gs) alongside collectibles, and
         hub_erased_on_ripple() on every ripple so expired talks
         land in the Erased log.
      5. echo_validate.py: add a _hub_life section calling
         hub_life_validate.validate_hub_life() (or import this
         module's checks); update the collectible pins if step 1
         appends instead of adding lists.
      6. menus.py journal viewer: add the 3 hub journals (flag
         hub_journal_<id>) to the journal count.
    Idempotent: every call returns a fresh payload; calling it twice
    changes nothing in any module.
    """
    payload = {
        "conversations": list(HUB_CONVERSATIONS),
        "hub_echoes": list(HUB_ECHOES),
        "hub_journals": list(HUB_JOURNALS),
        "ambient_npcs": list(AMBIENT_NPCS),
        "district_changes": list(DISTRICT_CHANGES),
        "patrol_waypoints": {n["id"]: list(n["waypoints"])
                             for n in AMBIENT_NPCS if len(n["waypoints"]) > 1},
        "merge_steps": [
            "collectibles.py: append HUB_CONVERSATIONS to CONVERSATIONS",
            "collectibles.py: add HUB_ECHOES / HUB_JOURNALS lists (or append, updating the count pins)",
            "patrols.py: add one patrol per multi-waypoint ambient NPC (hub_<slug>)",
            "hub_levels.py: add DISTRICT_CHANGES props to PROPS, state-tagged; add 26 NPC mannequins to NPCS",
            "quest_runtime.py: offer hub_conversations_for(gs); call hub_erased_on_ripple() on ripples",
            "echo_validate.py: add a _hub_life section",
            "menus.py: journal viewer counts hub_journal_<id> flags",
        ],
    }
    return payload
