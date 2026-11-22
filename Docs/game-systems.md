# ECHO — Game Systems (playable, Nov 20, 2026)

How the game actually plays now, end to end. This is the systems doc: what
is wired up, what the player does, and what still needs the laptop (Unreal
Editor) to prove. The story is in `Docs/design-doc.md`; the intro plan is
in `Docs/intro-plan.md`; the Trial 1 plan is in `Docs/trial1-plan.md`.

## Campaign flow (one save, three directors)

```
ch. P, 1-5  Intro (L_Prologue_Gala + L_Intro_*)   intro_runtime.py
   |  S04: walk into the portal
   v
ch. 6       Trial 1 (L_Trial1_Riverside2008)      trial1_runtime.py
   |  B11 snap-back: S0 -> S1, then B12 Aftermath
   v
ch. 7+      Hub (L_Hub_Lakemont)                  quest_runtime.py
```

One shared save ties it together: `Content/Python/echo_kit/game_state.py`
(pure Python, no Unreal). It holds the chapter, the timeline state, finished
beats, dialogue picks, finished quests, the Erased log, flags and the
headache meter. The directors share one in-memory instance per editor
session, and persist it to `Saved/ECHO_game_state.json` at each handoff
(intro S04, Trial 1 B12, every quest completion). So a player who plays the
intro and then loads Trial 1 in the same session — or in a later session,
via the JSON — arrives with their choices intact. Trial 1's director says
so on start ("The portal brought you here. January 22, 2008.") when the
intro flag is set.

## Trial 1 — finished as a playable sequence

20 beats, B01–B12a (`trial1_beats.py`) — deepened from 12 in the Sprint 1
polish pass (8 "a" beats: B01a, B02a, B03a, B04a, B05a, B07a, B08a,
B12a; B12's objective still sends the player to the Lucky Star).
What changed this pass:

- **B09 (Tyler's shot) and B10 (John's candle) are staged NPC actions,
  not on-screen lines.** When the beat's trigger fires, the director moves
  the named companion to the stage mark and plays timed lines: Tyler slips
  in (1.5 s), one suppressed shot (1.0 s), "CLEAR." (0.5 s) — then Cortaz
  is hidden; John opens the gas (2.0 s), strikes a match (1.5 s), the
  candle catches (1.0 s) — then the candle and its light come on. While a
  stage plays, beat progression pauses. `D.skip()` finishes the stage at
  once.
- **B11 snap-back now hands off instead of ending the slice.** When the
  shift finishes, the director advances the shared state S0 → S1 (the
  ripple log is printed: the Lucky Star is open, the owner is alive, the
  2010 robbery never happened), starts **B12 Aftermath**, and teleports
  the player to SnapBackView. The player walks across Cutler to the Lucky
  Star (`ROUTE_AFTERMATH`, kept separate from `ROUTE` so the offline walk
  test never tries to walk the teleport).
- **B12 completes Trial 1.** Chapter 7, flag `trial1_complete`, save
  written, and the director says to load `L_Hub_Lakemont` next.
- `D.force_shift()` now jumps to B11 (it used to jump to the last beat,
  which is now B12), and `_play_shift` parks Tyler/John at B11's parked
  positions (B12's companions are the SnapBackView watch positions).

## The timeline ripple — playable

`timeline.py` is the data (states, ripples, `WorldState`);
`timeline_runtime.py` is the playable half:

- `ripple_plan(from, to)` — pure: what changes, what is erased, which
  Data Layers swap, 12 s wave, +25 headache. The offline validator tests
  it directly.
- `begin_ripple(w, from, to, center)` — warns the player, sets the ripple
  MPC centre, swaps the actor groups, returns the plan. `apply_state(w,
  sid)` snaps a level to a state with no wave (level load / chapter start).
- **Tagging convention** (see `hub_levels.py`): actors whose visibility
  depends on the state get `ECHO.StateActor` plus one `ECHO.State.<sid>`
  per state they exist in, or `ECHO.State.Base` for every state. The swap
  is read per actor, so an actor tagged for two states stays visible in
  both. Actors with no `ECHO.StateActor` tag are untouched — Trial 1's
  shift (T1Group A/B) is not affected.
- **Data Layers** (`layers_for`): `DL_Base` plus one `DL_<District>_<sid>`
  per district in the state. Only changed content lives in a state layer.

Headache is one shared meter (game_state): +25 per ripple, +1/s on
Timeline Sight holds. No health UI yet — the number is logged.

## The hub and the side quests — playable

`L_Hub_Lakemont` (`hub_levels.py`, greybox v0.1, `ECHO_STAGES=hub`):
Riverside / Downtown / Harbor / South districts, the Rivers Industries
wall (S3/S3a only), a roof platform at z 420 reached by a 10-step stair
(42 cm rise each — walkable), the ghost lab room, the FAR basement, the
safe house, the substation, the checkpoint. 45 quest triggers, 26 beat
notes, 12 marks, 8 NPC mannequins, 1 collectible (the prototype).

`quest_beats.py` turns every quest in `quests.py` into playable beats
(26 beats across 9 quests) with the trigger kinds `quest_runtime.py`
implements: objective, hold, checklist, dialogue, sight, collectible,
shift. One quest is active at a time; `D.start_quest("Q_FAR_POSTERS")`
switches chains, `D.quests()` lists what is available in the current
state, and finishing a chain auto-activates the next unfinished quest.
Completing a quest writes the shared save. FAR trust is derived from
finished quests; S3a needs ≥ 3 (posters + radio + wall = 5, so the gate is
reachable). A quest whose state has passed is expired — the director says
so plainly and it lands in the Erased log.

| Quest | Beats | Mechanic |
|---|---|---|
| The Courier | follow (3 waypoints) → photograph (hold 2 s) → deliver | stealth follow as a waypoint checklist |
| The Medic | reach the door (hold 3 s) → escort (3 waypoints) → deliver records | stealth escort |
| Cut the Power | reach the substation → cut (hold 10 s, 60 s window) → raid | rooftops, timed |
| The Ghost Lab | find the seam (Sight, hold 3 s) → step through (shift teleport) → take the prototype → get out (shift back) | Timeline Sight + shift |
| Paper Walls | collect → 5 posters (checklist) → return | checklist |
| The Radio | climb the wall → disable the jammer (hold 10 s) → broadcast (hold 10 s, stands in for 60 s) | climb + hold |
| The Convoy | scout 3 checkpoints → choose: ambush or sabotage (dialogue) → deliver | dialogue choice |
| The Wall | reach the protest → hold the line (hold 10 s) → get the injured out | hold + walk |
| The Echoes | 10 echoes across the hub (checklist, Sight on entry) | exploration |

## Dialogue — a real choice, not the first option

`dialogue.py` is the shared choice system (pure, no Unreal). Every
dialogue beat in the intro and quest directors opens a ChoiceSession
and WAITS. The options print on screen; the player picks in the Output
Log Python console: `D.choose(1)` or `D.choose("ambush")`. Timed beats
(P02 speech, 10 s; T03 Witmore, 15 s) auto-pick option 1 on deadline
and record `timed_out=True` in the shared save's `dialogue_log`, so a
replay can tell a rushed pick from a chosen one. Picks land in
`game_state.choices` (choice id — unique per option) and in
`dialogue_log` (beat, id, timed_out), and survive the JSON round trip.

The convoy choice (Q_FAR_CONVOY.B2) is the game's first branch:
ambush sets flag `convoy_ambush`, sabotage sets `convoy_sabotage`;
later chapters read the flag. Intro choices stay tone-only — they
change what Rivers says, never a fixed outcome.

**Dialogue widget (laptop step, not built here):** a clickable UMG
widget is a Blueprint asset and cannot be authored as text. To build
it: create `WBP_DialogueChoice` (Canvas + vertical list of buttons,
one per choice, plus a timer bar for timed beats), bind each button to
call the active director's `D.choose(<n>)` via the Python console
bridge the directors already expose, and have the director hide the
widget on pick / timeout. Until then the console path above is the
usable PIE path.

## Deduction puzzles — playable

`puzzles.py` (pure). The beat opens a PuzzleSession and waits:
- **R03 The Board** — `D.link("cctv_alley", "grey_coat")`, 3 links, any
  order. Wrong links are rejected with feedback.
- **T02 The Formula** — `D.place(1)` / `D.place(2)` / `D.place(3)`, in
  order. Out-of-order equations are rejected.
- **S03 Choose the Target** — `D.pick("cortaz")` from three files.
  Wrong files are rejected. Only Cortaz is correct.
`D.puzzle()` re-prints the puzzle; `D.hint()` gives a hint (free after
2 wrong tries; the answer's shape after 5, never a hard stuck). A wrong
answer never fails the beat.

## NPC patrols — they walk now

`patrols.py` (pure movement + one actor helper). Patrol (loop /
pingpong / once, with a pause at each stop), Follow (walk toward a
moving leader, stop inside a distance), Escort (follow the player,
wait if the player gets too far ahead), CourierWalk (walk the route,
wait at the next waypoint if the player falls behind).
- Trial 1: Tyler/John walk to their beat marks (220 cm/s) instead of
  warping. Staged beats (B09/B10) and the shift still place them.
- Intro: robbers patrol during the stealth beats (I03 home, A02
  killers' house); the lab assistant works the control desks.
- Hub: the courier walks his route (bodega → yard → service door) and
  waits if the player lags; the medic follows the player out and waits
  if the player runs ahead; FAR contact, printer, commander and three
  protesters patrol their posts.
Routes reuse the checklist trigger centres, so a patrol and its beat
cannot drift — the validator checks this.

## Lighting — applied, not data-only

`lighting.py`. `light_plan()` turns each LIGHTS entry into a spawn
spec (kind inferred: Overcast / StreetMoon directional, PortalCore /
WallFlood spot, the rest point practicals). `apply_lights()` spawns
them at the end of `intro_levels.build_map()` and
`hub_levels.build_map()`, tagged `ECHO.Light.<map>.<label>`, and
`apply_beat()` retunes them per beat from the directors (the board
lamp is brightest in R03, the whiteboard glows in T01/T02, the portal
ramps in S01/S04 and dims in S02, the wall flood drops when the jammer
dies). The gala and Trial 1 lights are untouched (gala.py / trial1.py
own theirs).

## A01 night drive — scaffolded, not playable yet

`vehicles.py`. DriveSession is pure (idle → driving → parked, rain
speed warning above 350 cm/s, brake stops the car) along the route
PlayerStart (−400, 0) → park point (200, 0). Status is honestly
**scaffolding**: no WheeledVehicle Blueprint or car mesh exists yet.
The intro director checks for an actor tagged `ECHO.Vehicle.A01`: if
present, A01 drives it (`D.drive(0.5)` throttle, `D.brake()` to stop);
if absent, the beat falls back to the walk objective and says so.
Laptop step: build `BP_RiversCar` from the Chaos vehicle template,
tag it `ECHO.Vehicle.A01` (blueprint path in vehicles.py), and A01
becomes a drive with no director change.

## The Josh arc (ch. 7–19 + E) — the rest of the game, playable

Full plan: `Docs/josh-arc-plan.md`. 131 beats (J07.1–JE.3, incl. 18 Sprint 3 'a' beats + J07.1a/J18.1a + 12 Josh-deepening-2 beats + 12 Josh-deepening-3 beats + 12 Josh-deepening-4 beats) in
`josh_beats.py`, a PIE director in `josh_runtime.py` (chapter walk,
gated by map; `D.start() / D.status() / D.start_chapter() /
D.choose() / D.link() / D.place() / D.pick() / D.fire() / D.duck() /
D.breath() / D.pick_floor() / D.climb() / D.ram() / D.defib() / D.heli() /
D.skip()`), and 5 greybox maps in
`josh_levels.py` (`L_Josh_Riverside`, `L_Josh_Sewers`,
`L_Josh_FAR`, `L_Josh_Campus`, `L_Miami1989` — 578 actors under the
fake Unreal). The arc: Josh remembers the original timeline, the
F.A.R. recruits him, the sewer infiltration of Rivers Industries,
Ava's death (scripted fixed point, no save branch), the spider +
glass elevator, Rivers' suicide (cutscene — the player does not kill
him), and the 1989 Miami finale (J19.4 ends on black, UNRESOLVED —
design doc Q1, Hunter's call). Ch. 8 (Death Squad interludes, 9 beats),
ch. 10 (Code Red Convoy, 8 beats) and ch. 11b (Severed Line, 7 beats)
are expanded in `Docs/setpieces-plan.md` — the Khan scene is a
non-playable flash, never playable killing.

## Timeline states S1b–S5 as playable diffs

`state_diffs.py`: per-district lighting/crowd/props per state, the
built ladder S0→S1→S2 (ch. 7, live)→S2a (11b, live)→S3 (12)→S3a
(13c, live)→S4 (15/16)→S5 (19, final), plus `FULL_LADDER`, the
complete ladder with the Trials 2–7 detours built (S0→S1→S1a→S1b→
S2→S2a→S3→S3a→S4→S5; Trials 2/3 are ch. 6b/6c, Trials 4–7 are the
T4–T7 interludes — see `Docs/trials-plan.md`). Quest expiry is
derived from `quests.py` (the arbiter; a ripple erases whatever is no
longer available in the new state, and the Erased log dedupes per
quest). FAR trust is never reset by a ripple. Protest crowd: 2,000 +
1,500 (posters quest) + 500 (convoy choice), cap 5,000.

## Combat / stealth — pure logic, assets still needed

`combat.py`: Detection (sight cone 2,000 cm / ±55°, suspicion
45%/s, noise glass +40 / trip +25 / gunshot +100 — 100% resets the
beat to its checkpoint, never a death), Cover (low/high points),
Firefight (waves, ammo, shaky aim — Josh's crew is untrained, a
squad operative is not), SpiderScan (laser sweep, hold your breath
5 s), ElevatorShootout (duck the waves, pick a floor — Lab 5 only
advances). `time_travel.py`: the field rig unlocks player time
travel in ch. 13b (anchors A1–A7, +30 headache/jump, fixed points
snap back +25). What still needs the laptop: a weapon Blueprint +
firing animation, enemy perception AI (State Trees), the spider
mesh + laser Niagara, the elevator car, `BP_Convoy` for ch. 10.
The Python is the timing/state logic for those set pieces, not the
art.

## Visual design + Unreal Editor tools — palettes, dressing, cinematics

Full plan: `Docs/visual-design.md`. `visual_design.py` is the look as
data: 14 palettes (S0–S5 + anchors 2008 / 1989 Miami / early-1900s
Chicago / 2010 — bright states warm gold, torn states desaturated ash with
orange fire / smoke / snow), 24 Fab / Megascans materials from
`Kit/ASSETS.md` (each with its Fab search, `MATERIAL_OVERRIDES` hook,
licence and priority), 68 dressing items across all 15 maps, and the
"paper-tear" ripple look (values cited from `settings.py`).
`cinematics.py` adds shot lists that build real LevelSequences (17 now:
`LS_Intro_Funeral` 360/4, `LS_Josh_Elevator` 480/5, `LS_Miami_Finale` 600/5
ends on black — Q1 unresolved — plus `LS_Josh_Convoy`, `LS_Severed_Line`,
the cinematics-deepening six: `LS_Intro_Board` 312/4, `LS_Trial2_Fire`
456/5, `LS_Josh_Strangers` 336/4, `LS_FAR_Bridge` 384/4, `LS_Sewer_Rise`
360/4, `LS_Portal_Jump` 480/5, and the deepening-2 six, each 384/4:
`LS_Historic_Frombork`, `LS_Historic_Brno`, `LS_Historic_Paris`,
`LS_Historic_Gombe`, `LS_Historic_SilverSpring`, `LS_Rivers_Ledger` —
each with a music cue, a narration
subtitle beat, and an MRQ preset spec in `cinematics.MRQ_PRESET_SPECS`).
`editor_tools.py` is the one-click editor side: a 16-step checklist,
`ET.verify()` / `ET.dress_all()` / `ET.apply_palette(map, state)` /
`ET.build_cinematics()` / `ET.render_shot(name)` / `ET.build_all()`,
and a `design` stage in `main.py` (never part of `all`, never rebuilds
a level — it only dresses maps that already exist). Mock_run proves the
code paths: design stage 0 failures, 56 dressing actors + 14 cameras
when the maps exist. Still laptop steps: download the Fab packs and
fill `MATERIAL_OVERRIDES`, MetaHuman cast / Echo car / weapon /
spider / elevator assets, MRQ presets for the three new cinematics,
and judging any of it in play. Banned from shipping, enforced by the
validator: the GTA / RDR-style HUD and real brands from Hunter's
mockups (Budweiser, Chicago Tribune, Dolphins) — fictional brands only.

## The anchor chapters + exploration layer — observation only

Full plan: `Docs/anchors-plan.md`. A2 The Robbery Day (2010 bodega),
A3 The Crowded Night (Isabella's robbery night), A4 Capone's Chicago
(early-1900s raid aftermath) — 34 beats, 3 greybox maps, one director
(`anchors_runtime.py`, armed on editor start). They are unlocked by
the field rig in ch. 13b and return to ch. 13b on `L_Josh_FAR`. They
never ripple, never move the S-ladder, never set `gs.chapter` —
Josh stays on 13b. A3B.7 is the exception that proves it: trying to
warn Isabella touches the `isabella_death` fixed point and snaps him
back with +25 headache, by design. Germany 1939 stays a vision. The
design doc's old "visions only" rule for playable past quests was
overridden by Hunter on a voice call Nov 21, 2026 — he explicitly
asked for playable historic side quests where Josh saves figures the
Death Squad is trying to kill. See the historic quests section below.

`collectibles.py` is the exploration layer: 12 Echoes (Timeline
Sight only), 10 Lakemont Ledger front pages (one per state), 8 Rivers
journal pages (one per era, locked until its anchor / chapter opens),
12 companion walk-and-talks (Dylan, Charlie, Ava, FAR leader — they
react to place and state and expire when their state passes).
Console use: `CX.find_echo(gs, id)` / `CX.read_ledger(gs, state)` /
`CX.read_journal(gs, id)` / `CX.conversations_for(gs)`.

Four more hub quests from the design doc's seeds, playable beats in
the existing quest system: Q_HUB_TWODADS "Two Dads" (S1/S1a),
Q_HUB_SURVIVORS "Survivors" (S2/S2a), Q_HUB_RECRUIT "Recruit the
March" (S3/S3a, FAR +1), Q_HUB_RESCUE "The Boxed-In" (S4, FAR +1).

## Historic side quests H1–H10 — save the figure, micro-ripple only

Full plan: `Docs/historic-quests-plan.md`. Built Nov 21, 2026 at
Hunter's explicit direction ("Yeah, no, I definitely want to do it.
Go right ahead with that. Build, build, build."). Five optional
branches, unlocked by the field rig in ch. 13b, played as Josh, 8
beats each (40 total), 5 greybox maps, one director
(`historic_runtime.py`, armed on editor start):

- **H1 Paper, 105 CE** — save **Cai Lun** in Luoyang (paper-recipe
  link puzzle) → micro-ripple `saved_cai_lun` (the library's oldest
  paper is dated 105 CE).
- **H2 The Duomo, 1478** — save **Lorenzo de' Medici** in Florence
  (warn Lorenzo or Giuliano; Giuliano dies anyway — history, not the
  Squad, reported never staged) → `saved_lorenzo` (Medici wing in
  the art museum).
- **H3 The Inn, 1867** — save **Sakamoto Ryoma** in Kyoto (escape
  route order puzzle) → `saved_ryoma` (a Ryoma letter in the
  Lakemont archive).
- **H4 The First Pyramid, c. 2650 BCE** — save **Imhotep** at
  Saqqara (steps-plan pick puzzle) → `saved_imhotep` (the plan in
  the Lakemont museum).
- **H5 The Circles, 212 BCE** — save **Archimedes** in Syracuse
  → `saved_archimedes` (his circle diagram in the Lakemont library).

Every quest's `.5` beat is a real choice: **intervene** (step in
front of the figure — flag `squad_knows_josh`, the Squad sees his
face) or **distract** (flag `squad_blind`). Both save the figure;
the choice is how, and what the Squad learns. The final `.8` beat
applies the micro-ripple either way. A save is a fact in the present,
never a macro state move: no historic quest sets `gs.chapter`, none
advances the S-ladder, none touches a fixed point — the figures are
not in `time_travel.FIXED_POINTS` and the validator checks that no
historic beat touches one. No child killing, no school gunfight,
no Germany 1939 — those stay non-playable flashes / visions.

New collectibles: 5 Historic Echoes (one per map) and 5 field notes
Josh writes after each quest (locked until its quest completes) —
separate lists in `collectibles.py`, so the base counts (12 Echoes /
8 journals) do not move. New anchors `H1`–`H5` in `time_travel.py`
and five `(Hn, save_*)` entries in `MICRO_RIPPLES`. Patrol specs
live in `historic_beats.HISTORIC_PATROLS` (not `patrols.py` — that
file was owned by the concurrent NPC-AI tranche when this was built).

**Registration pending (one step):** `HISTORIC_QUESTS` in
`historic_beats.py` is the registry in the exact shape of
`quests.py` `QUESTS`. It was not appended to `quests.py` because the
NPC-AI tranche was editing that file in the same tree. Once that
tranche lands: `from .historic_beats import HISTORIC_QUESTS;
QUESTS.extend(HISTORIC_QUESTS)`. The quests are playable through
the historic director today without the append; the append only
puts them in the hub quest list.

## Rivers interludes RV1–RV5 — play as Rivers, memories only

Full plan: `Docs/rivers-plan.md`. Built Nov 21, 2026. The one
perspective the game never plays is Rivers' own: RV1 "The Founder"
(after Josh ch. 8, S2, office — founds the Death Squad), RV2 "The
City" (after ch. 12, S3, office — the wall becomes law), RV3 "The
Ambush" (after ch. 15, S0, robbery-night map — the night from his
side), RV4 "The Letter" (after ch. 19, S5, lab — the final
recording), RV5 "The Crackdown" (after ch. 16, S4, office — sign the
crackdown orders, or hold them one more night). 36 beats, 36 triggers,
7 each (RV5 has 8). Unlocks need the Josh
chapter (`game_state.chapter_reached`) AND the field rig (ch. 13b) —
the archive is where Josh watches them. Return shifts hand back to
the unlock chapter on its map. Memories, not edits: no timeline
move, no micro-ripple, no fixed-point touch, no `gs.chapter` set
(validator-enforced). The choices are real: RV1B.3 give/hold the
order → `rivers_order_given` (read by RV2B.2) / `rivers_order_held`;
RV2B.2 sign/refuse → `rivers_signed_ruling` / `rivers_refused_ruling`;
RV3B.4 wait/go in; RV4B.3 record/burn; RV5B.3 sign/delay the
crackdown → `rivers_signed_crackdown` / `rivers_delayed_crackdown`
(RV5B.6 reads `rivers_signed_ruling`). Four puzzles (units link,
signal pick, lab-steps order, crackdown-order pick), four recordings
as collectibles in the module. RV3B.6 reports the shot, never stages it. One new map,
`L_Rivers_Office` (4 districts, 10 props, 3 mannequins, 4 lights;
mock rivers 167 actors, 0 failures); RV3/RV4 reuse the robbery-night
and lab maps. Director `rivers_runtime.py` mirrors
`anchors_runtime.py` (Slate tick, stealth resets to checkpoint,
never death). Counts: 1084 beats in the data (1032 campaign + 52
rivers interludes), 287 subtitled, 258 VO beats / 517 lines. Test
cases RV-01–RV-05, RV2-01–RV2-06 and RV3-01–RV3-06 in `Docs/qa-playtest.md`, all
NOT RUN.

## Epilogue + New Game+ — the ending reads the save

Full plan: `Docs/epilogue-plan.md`. Built Nov 21, 2026. After JE.3
the walk JE.4–JE.9 (ch. E, S5, on `L_Josh_Riverside`) shows the city
Josh saved instead of telling the player how the story ends. The
walk never changes the ending — it reads the save:

- **JE.4 The Bodega, Restored** — the bodega from Trial 1, whole.
- **JE.5 The Library Remembers** — one line per historic figure
  saved (`saved_cai_lun`, `saved_lorenzo`, `saved_ryoma`,
  `saved_imhotep`, `saved_archimedes`); nothing if none were.
- **JE.6 The Wall Comes Down** — the Rivers Industries wall.
- **JE.7 The Memorial** — the Erased log, read aloud.
- **JE.8 The Known Face** — dialogue, 2 tone-only options; variant
  when `squad_knows_josh` (the Squad saw his face in a historic
  quest), default otherwise. Subtitled and VO-covered like every
  other dialogue beat (261 subtitled / 232 VO total).
- **JE.9 The Unveiling, Again** — the Echo, unveiled by Josh.

**9 ending lenses** in priority order (`ending_for(gs)` is
deterministic): known_face, remembered (3+ historic saves), family
(`saved_child_1978`), trusted (FAR trust ≥ 6), ally (FAR trust ≥
3), erased (Erased log ≥ 5), caravan, convoy, quiet_return (always
earned — an empty save earns only this). `ending_lenses(gs)` returns
all that hold.

**New Game+** (`epilogue.new_game_plus(gs)`): a fresh save at P /
S0, `ngplus=True`, cycles +1, `ngplus_chapters` = chapters reached
in this save ∪ previous cycles, flag `new_game_plus_cycle_<n>`.
Kept: collectible flags and the exact choice flags (35 historic
saves, `squad_knows_josh` / `squad_blind`, caravan/convoy flags,
`saved_child_1978` / `saved_building_1978`, all `rivers_*` flags —
Rivers' orders, rulings, crackdown and recordings). Reset: beats,
quests, Erased log, headache. Main menu gains a New Game+ entry,
greyed until a save has finished ch. E; chapter select unlocks
`gs.ngplus_chapters`. **Save version is 5** — v4 saves load fine
(a missing playtime means unknown, never corrupt; a missing
checksum means legacy, never corrupt); a present-but-wrong
checksum fails validation and `load()` falls back through .bak,
.bak1, .bak2. Named save slots (slot_1/2/3 + autosave,
`game_state` is the arbiter, the menus delegate), backup rotation
(.bak/.bak1/.bak2 on every save), playtime tracking
(`record_playtime`, shown in the slot summary), and Rivers autosave
checkpoints (one per interlude, on its return beat).
Chapter select (`game_state.chapter_select_load`) and the autosave
checkpoints (one per handoff, `AUTOSAVE_CHECKPOINTS`) are code now,
not menu-only — see `echo_validate._save_deep`.

**Detour entry states** (`chapter_entry_state(ch, gs)`): chapter
select shows the state a chapter *starts in* when the player
arrived through a Trial detour — ch. 7 from T3B.12 → S1b, 11b from
T4B.7 → S2a, 13c from T6B.7 → S3a, 15 from T7B.7 → S4. T4 is
deliberately not special-cased (its S1b bare-chain arrival is a
chain artefact — the S1b→S2 live ripple happens during ch. 7–8
play). Q1 is still unresolved: the epilogue does not answer who
fires in 1989 or the final library shot.

Laptop work not done here: drive the walk from the josh director
after JE.3, build the NG+ menu entry + summary screen in UMG, and
play the walk once per ending lens.

## NPC AI + ambient life + side content + rescue quests — playable logic, Blueprints still needed

Built Nov 21, 2026, on Hunter's "build, build, build" (see
`Docs/rescue-plan.md` and `Docs/qa-playtest.md`). Everything in this
section is pure Python director logic. **No NPC moves in-editor yet**
— the 6 NPC Blueprints (`BP_NPC_Guard`, `BP_NPC_Squad`,
`BP_NPC_Civilian`, `BP_NPC_Companion`, `BP_NPC_WallGuard`,
`BP_NPC_HistoricAgent`) are laptop steps, and the
packaging table marks `npc_ai` blocked on them.

- **NPC AI (`npc_ai.py`):** 8 archetypes (officer sight 2000 /
  suspicion 45, guard 1800/45, squad 2500/60, civilian 1200/0,
  companion 1500/0, plus squad_veteran 2700/70, wall_guard 1600/55
  with a 40-degree cone, historic_agent 1500/40), 6 guard states (patrol / suspicious / alerted /
  hunting / searching / returning), `GuardBrain` (difficulty
  suspicion multipliers Story 0.6 / Standard 1.0 / Hard 1.4, matching
  the accessibility difficulty table; a hunt that catches the player
  resets the beat to checkpoint — never death, per `combat.py`;
  per-state variants — S4 fastest/quickest to suspect, S5 stood down,
  S0 untouched), `CompanionBrain` (follow / wait / hide / distract / door — Dylan's
  foot in the door 10 s, Charlie's distraction 15 s, Ava overwatch,
  FAR cover; trust-gated when a `CompanionTrust` is attached —
  Dylan door 1, Ava overwatch 1, Charlie distract 2, FAR cover 2 —
  and wedge / line / single-file formations), `CompanionTrust`
  (trust 0–3, earned from verified story flags and every `saved_*`
  historic flag for Ava), `CivilianBrain` + `Crowd` (gunfire → flee/hide by
  state, alarm → hide/flee, ripple → shelter, protest → march,
  curfew → queue, celebration → cheer; `Crowd.react_to_ripple()` —
  torn transitions shrink and scare the crowd, S4→S5 is the only one
  that grows it), `SquadTactics` (3–4
  fireteam, point / flank / suppress / cover, flank after 5 s in
  cover, fixed `BREACH_STEPS`; `coordinate()` — a lone operative
  holds instead of flanking — and `callout()` lines so the player
  hears the flank coming). Each Blueprint spec carries a
  State Tree / Behaviour Tree, its senses, and the laptop step.
  GAP-8 fixed here: the three historic patrol specs (courtier /
  search / guard) now live in `historic_beats.HISTORIC_PATROLS`
  (they used to live only in `deepen4.PATROLS`, and the historic
  runtime raised KeyError on the first tick of H1/H3/H5).
- **Ambient life (`ambient.py`):** 10 encounters (vendor, busker,
  newsboy, ration line, protester, survivor, guard chat, recruiter,
  the dog, chaplain), each once per timeline state, reset on ripple;
  7 ambient NPCs. Encounters never give FAR trust and never touch a
  fixed point. The dog is in every state — "the dog does not change".
  4 new hub patrols (Tip Caller, Guide, Vendor, Busker) walk their
  posts; their 4 mannequins are a laptop step in `hub_levels.NPCS`
  (the runtime skips actors that do not exist yet).
- **Side content — 13 new hub quests (41 total incl. 15 historic, 86 quest beats):**
  a news tip line, a papers chain, an investor pitch, families of
  the saved 1978 block, a surveillance-camera chain, the last
  civilians off the Elevated, pieces of Josh's old life, a ruins
  scavenger with a sewer guide, a FAR supply caravan (the game's
  second real branch: take the supplies vs let it pass), a checkpoint
  papers chain, two side-lab raids (Harbor Lab, Campus Lab — flagged
  `"invented": True`, inventions, NOT Hunter-approved targets, in
  fictional Lakemont labs only), and a second echo hunt (6 more
  echoes). 5 new dialogue beats (Tip Caller, Witmore, Investor,
  Survivor, FAR Commander) are subtitled and VO-covered (85
  subtitled beats, 88 VO beats — the Sprint 3 deepening added 18
  more dialogue beats, all covered the same way).
- **Rescue quests R1/R2/R3 (`rescue_anchors.py`, 11 beats, 13
  triggers):** warn / hide / misdirect rescues in Tang-dynasty
  Chang'an (new map `L_Anchor_Changan`), Mongolia 1100s (new map
  `L_Anchor_Steppe`), and early-1900s Chicago (existing A4 map).
  Unlocked after ch. 13b, return to ch. 13b, never set `gs.chapter`.
  The rescue always succeeds; the micro-ripple only sticks if Josh
  warned the figure first (R1/R2 — the silent path rescues but nobody
  remembers). The Khan rescue is the ONE approved exception to the
  fixed-point rule, and it is warn/hide/misdirect only — the squad
  never reaches the boy, no child is harmed, no killing is playable,
  enforced by the validator's banned-phrase check. No 1939 Germany
  rescue exists (needs Hunter's explicit call).

**Corrected this pass (measured, not claimed):** the hub mock now
spawns 444 actors (was 226 at `ba6118d` — the growth is the 13 new
side quests' 37 beats plus the historic quests' 12 beats plus the
hub-life merge's 48: 22 district-change props + 26 ambient-NPC
mannequins), so the hub budget went 300 → 450 (via 400). Intro mock
288 (was 239). Josh mock 536 (was 481 — Sprint 3's 18 new beats and
their triggers/notes). Design mock
111 (88 dressing + 23 cameras), budget 100 → 120. 464 beats total
(intro 33, Trial 1 20, Trials 2–7 74, Josh 93, hub quests 104,
anchors 33, historic 90, rescue 11, epilogue 6) — the campaign total
the audit pins; the 36 Rivers interludes sit outside it (492 beats
in the data). Full test plan:
`Docs/qa-playtest.md` — per-chapter cases, per-system regression,
known gaps, bug-tracker template. Nothing in it is a playtest
result: no chapter has run in Unreal yet.

## How to test (Hunter's laptop)

```bash
# offline first — must pass before any push
python3 Content/Python/echo_kit/echo_validate.py   # intro + trial1 + handoffs + ripple + quests + hub + dialogue + puzzles + patrols + lighting + vehicles
python3 Content/Python/echo_kit/intro_validate.py  # intro only
python3 Kit/tools/mock_run.py hub                  # hub level builds under a fake Unreal (499 actors, 0 failures)
python3 Kit/tools/mock_run.py intro                # intro levels build under a fake Unreal (288 actors, 0 failures)
python3 Kit/tools/mock_run.py josh                 # josh levels build under a fake Unreal (578 actors, 0 failures)
python3 Kit/tools/mock_run.py design               # design stage: dressing + cinematics (88 dressing actors + 23 cameras, 0 failures)
python3 Kit/tools/mock_run.py anchors             # anchor levels build under a fake Unreal (312 actors, 0 failures)
python3 Kit/tools/mock_run.py historic            # historic levels build under a fake Unreal (336 actors, 0 failures)

# in the editor
ECHO_STAGES=hub python echo_build_all.py           # builds L_Hub_Lakemont (lights included)
# then Play-In-Editor on L_Hub_Lakemont; the quest director is armed on editor start.
# In the Output Log Python console:
import echo_kit.quest_runtime as D; D.quests(); D.start_quest("Q_FAR_POSTERS"); D.status()
# dialogue: when a choice prints, D.choose(1) or D.choose("ambush")
# puzzles (intro maps): D.link("cctv_alley", "grey_coat") / D.place(1) / D.pick("cortaz") / D.hint()
# drive (A01, once BP_RiversCar exists): D.drive(0.7) / D.brake()

# josh arc
ECHO_STAGES=josh python echo_build_all.py          # builds the 5 Josh maps (greybox v0.1)
# then Play-In-Editor on L_Josh_Riverside; the josh director is armed on editor start.
# In the Output Log Python console:
import echo_kit.josh_runtime as D; D.start(); D.status()
# puzzles (josh maps): D.link("chalk_bodega", "chalk_fire") / D.place(1) / D.pick("1992") / D.hint()
# combat: D.fire(True) / D.fire(False) to shoot / take cover; D.duck() in the elevator; D.breath() under the spider
# traversal + convoy + set pieces: D.climb() on a traversal route; D.ram() / D.pit() / D.defib() / D.heli() in the convoy; D.traversal_status() / D.convoy_status() / D.setpiece_status()
# time travel (after ch. 13b): D.travel("A2") / D.travel("A5") — A5 stays locked until J17.4

# anchors
ECHO_STAGES=anchors python echo_build_all.py       # builds the 3 anchor maps (greybox v0.1)
# then Play-In-Editor on L_Anchor_Bodega2010; the anchors director is armed on editor start.
# In the Output Log Python console:
import echo_kit.anchors_runtime as D; D.start(); D.status(); D.start_chapter("A2")
# dialogue: D.choose("warn") / D.choose("stay_silent")
# puzzles (anchor maps): D.link("flicker_door", "cased") / D.pick("names") / D.hint()
# collectibles: from echo_kit import collectibles as CX; CX.find_echo(gs, "echo_bodega_menu")

# historic quests
ECHO_STAGES=historic python echo_build_all.py      # builds the 35 historic maps (greybox v0.1)
# then Play-In-Editor on L_Historic_China105; the historic director is armed on editor start.
# In the Output Log Python console:
import echo_kit.historic_runtime as D; D.start(); D.status(); D.start_chapter("H1")
# save choice: D.choose("intervene") / D.choose("distract")
# puzzles (historic maps): D.link("bark", "soak") / D.place(1) / D.pick("steps") / D.hint()
# collectibles: from echo_kit import collectibles as CX; CX.find_historic_echo(gs, "historic_echo_1")
```

## What is verified offline vs what still needs the laptop

Verified here (validators + mock build, all passing Nov 20): beat/trigger/
checkpoint geometry in bounds, staged B09/B10 data, handoff state
transitions, ripple plans and erasure, quest chains and FAR trust gate,
hub districts/props/stairs/wall geometry, and that the hub level builds
(178 actors) under a fake Unreal. The Josh arc adds: 131 beats, 162
triggers, 5 maps (647 actors, 0 failures), state diffs S1b–S5, combat/
stealth/time-travel logic, and a pure-logic campaign simulation of the
whole arc (all 131 beats, ripples erase the right quests, FAR trust
holds at 3, Erased log has no duplicates). The set-pieces pass adds:
ch. 8 Death Squad interludes (9 beats, Khan as a non-playable flash),
ch. 10 Code Red Convoy (9 beats, ConvoyChase state machine), ch. 11b
Severed Line (7 beats, traversal + set-piece framework), 7 traversal
routes, 10 set pieces, 10 camera rails, 2 new sequences (LS_Josh_Convoy,
LS_Severed_Line), and the packaging port plan (12 steps, 16 Blueprints,
blocked on vehicles/combat/traversal/npc_ai assets — see `Docs/setpieces-plan.md`).
The Trials 2–7 pass adds:
74 beats, 6 maps (425 actors, 0 failures), the full
campaign handoff walk P → Trial 1 → 6b → 6c → 7 → T4 → 11b → T5 →
12 → T6 → 13c → T7 → 15 in the shared save, atomic save + .bak
fallback + tolerant load, and the original HUD (torn-paper objectives,
headache as a vignette, sparse map redraw, fictional brands only —
see `Docs/trials-plan.md`). The Anchors pass adds: 35 beats, 39
triggers, 5 maps (312 actors, 0 failures), the observation-only rule
(no ripple, no chapter set, no timeline move — enforced by the
validator), the A3B.7 fixed-point snap-back (+25 headache), 33 Echoes
/ 10 Ledger pages / 24 journals / 30 conversations at that point
(82 Echoes / 10 Ledger pages / 83 journals / 82 conversations after
the Josh-deepening-6 sprint, Nov 22, 2026), and 4 more hub
quests (Two Dads, Survivors, Recruit the March, The Boxed-In).

**Not verified here, needs the laptop:** that the Unreal API names used
by the directors are right in UE 5.8 (the mock accepts anything), that
`LS_Trial1_Shift` actually plays, that the staged NPC moves look right,
that the hub's stairs are actually climbable in play, that the wall roof
reads as a roof, and how any of it feels to play. The directors only act
in Play-In-Editor on their own maps, so testing one cannot break another.
The Josh combat/stealth/spider/elevator/traversal/convoy timing is pure
Python logic — its feel, and the assets it needs (weapon Blueprint,
spider mesh, elevator car, BP_Convoy, climb / grab / balance
animations, Chaos destruction geometry), are laptop steps.

## Death Squad interludes, convoy, traversal, set pieces + packaging prep

Full plan: `Docs/setpieces-plan.md`. This pass expands the three
stub chapters and starts the packaging prep, all as pure Python +
greybox:

- **Ch. 8 Death Squad interludes (9 beats):** the Chicago raid, the
  Khan scene as a **non-playable flash** (Timeline Sight vision only —
  no kill input, no choice, no combat trigger; the validator enforces
  it), the debrief, Rivers waiting, the ambush (shooter `rivers`,
  staged), Isabella living (fixed point), the collapse. New patrols
  `squad_chicago` / `squad_robbery`, set pieces `chicago_raid` /
  `robbery_ambush`.
- **Ch. 10 Code Red Convoy (8 beats):** take the wheel, the ram, the
  gates, the PIT flip (slow motion), the defib (Rivers' blurry
  first-person view, vision 0.2 → 1.0 over 5 beats), the second ram,
  helicopter cover, revived. The chase is `setpieces.ConvoyChase`
  (route x 0 → 1500 on the convoy road, speed 1500 → 600 cm/s).
  **Scaffolding:** no `BP_Convoy` yet — in PIE the chase is a walk
  objective and the director says so. New sequence `LS_Josh_Convoy`
  (480 frames).
- **Traversal (`traversal.py`):** 16 routes (fire escape, scaffold, spider scaffold,
  train outside, girder under fire, sewer pipe, rooftops, FAR yard wall,
  Miami roof run, campus roof escape, school fire escape, hub alley climb,
  campus lab ducts, FAR barn loft, Miami bleacher run, gala catwalk). Grip meter,
  slip resets to the last checkpoint, never a death. The director
  creates a `TraversalRun` on `traversal:` beats; checklist triggers
  advance it; `D.climb()` does the same from the console, and
  `D.open_route("<id>")` opens any route from the console. Laptop
  steps: climbable-surface tags, mantling / ledge-grab / balance /
  slide animations, ledge volumes on the greybox props.
- **Set pieces (`setpieces.py`):** timed event lists (destruction /
  camera / slowmo / shake / light / sound / dialogue), 4 pieces, 4
  chase-camera rails. The Severed Line (ch. 11b, 7 beats) adds
  climbing outside the train (J11B.5), the girder walk under fire
  (J11B.6), and the station collapse (J11B.7, 9 events: track tears,
  platform shreds, slow motion, roof collapses, line dissolves).
  New sequence `LS_Severed_Line` (360 frames).
- **Packaging prep (`packaging.py`):** the port plan as data — 21
  runtime modules → packaged equivalents, 9 data modules → DataTables,
  12 Blueprints (`BP_ECHO_GameMode`, `BP_ECHO_Director`,
  `BP_ECHO_PlayerController`, `BP_ECHO_SaveGame`, 3 widgets,
  `BP_ECHO_TimeTravel`, 4 vehicles), 12 ordered steps. Blocked on
  assets: vehicles, combat, traversal. Nothing claims done.
  `editor_tools.py` and `echo_validate.py` do NOT port — they stay
  editor-only / offline.

## Audio, menus, accessibility & performance

Full plan: `Docs/audio-menus-accessibility.md`.

- **Audio (`audio.py`):** 14 ambience beds (one per timeline state +
  anchor era), 41 music cues (gala → epilogue; the elevator cue is
  diegetic, the spider cue is silence + one note; + 6 in audio deepening 2:
  historic, Rivers, Trial 2, march, confrontation, memorial; + 6 in audio deepening 3:
  copernicus, mendel, pasteur, goodall, carson, courthouse; + 6 in audio deepening 4:
  euclid, pythagoras, fleming, salk, franklin, wallmap; + 6 in audio deepening 5:
  bell, edison, wrights, earhart, armstrong, safehouse), 73 SFX events (8
  footstep surfaces, combat noise matching `combat.py`, ripple tear,
  headache ring, defib, helicopter, crowd; + 6 new this sprint:
  rain_roof, paper_pages, siren_wail, glass_ring, door_squeak,
  crowd_cheer; + 6 more in audio deepening 2: clock_tick,
  fireworks_burst, church_bells, storm_bed, waves_shore,
  rain_window; + 6 more in audio deepening 3: sewer_trickle,
  school_bell, keyboard_typing, rainforest_birds, forest_wind,
  night_village; + 6 more in audio deepening 4: inkpen_scratch,
  harp_harmonics, lab_bubbling, playground_kids, darkroom_pour,
  locker_door_metal; + 6 more in audio deepening 5: telephone_ring,
  steam_engine, dune_breeze, airplane_cabin, morse_beeps,
  fireplace_burning; + 1 footstep event: footstep_leaves (leaf litter, no file
  yet)), mix ducking (dialogue −12 dB / −6 dB; `audio_mix.py` mix table:
  per-map ambient level + ducking rule, loudness labels quiet / moderate /
  loud, at most one loud cue per map), VO
  placeholders for all 253 dialogue beats + 5 encounter barks (258
  beats total; no recording exists), 6 audio Blueprints. The VO
  *script* (`vo_script.py`, `Docs/vo-script.md`) writes full spoken
  lines for all 201 beats (403 lines; scripted, no recording).
  **22 audio files are actually on disk**
  (`Content/ECHO/Imported/Audio/Wikimedia/`, public domain,
  SHA-1 verified): rain + thunder (60 s), applause (17 s), slow
  applause (37 s), rain 1 (45 s), rain on a veranda (30 s), squeaky
  door (8 s), paper pages (78 s), crowd cheer (12 s), civil-defence
  siren (76 s), glass ring (66 s), clock ticking (18 s), fireworks
  (103 s), church bells (48 s), rain + thunder second take (19 s),
  lake-shore waves (287 s, 17 MB), rain against a window (82 s), trickling
  water (96 s), old school bell (20 s), keyboard typing (84 s), rainforest walk
  with birdsong (31 s), forest ambience (123 s), country night noise (34 s).
  The rest of the catalogue is
  to-pull (freesound is login-gated — no login attempted).
- **Menus (`menus.py`):** 8 screens, a `MenuState` state machine that
  mirrors the UMG flow, chapter select (locked chapters show their
  number only), 3 save slots + autosave, `PlayerSettings` saved to
  `ECHO_settings.json` (separate from the campaign save), a journal
  viewer (Echoes / Ledger / journals / conversations / Erased), and 7
  concrete widget build checklists — including `WBP_DialogueChoice`
  (torn-paper panel, one button per choice bound to `D.choose(n)`,
  timer bar for timed beats) and its pure-Python mirror
  `DialogueWidgetState`, which does not change what a pick does.
- **Accessibility (`accessibility.py`):** subtitles for 85 beats (76
  dialogue + 10 narration; JE.3 is both, so 85 not 86), 4 colour-blind HUD modes with a text twin
  for every colour, 7 flash events each with a reduced version, and
  Story / Standard / Hard difficulty as multipliers on the existing
  tunables (suspicion 27/45/63 %/s, timed dialogue floored at 5 s).
- **Performance (`performance.py`):** budget rows for all 23 maps
  (hub measured 472 actors, design 111 — corrected this pass from the
  stale 226 / 91), FPS targets (1080p Medium 30 fps on the Radeon
  880M, 60 fps discrete RTX), light / ripple / memory budgets, LOD
  guidance for all 18 sourced models. The gala and Trial 1 maps are
  honestly unmeasured offline. Still laptop steps: import the 3 OGG
  files, build the 6 audio Blueprints and 7 UMG widgets, pull the
  catalogue, record VO, measure the gala + Trial 1 counts.

## Known gaps (not hidden)

- Dialogue picks are made in the Output Log Python console
  (`D.choose(1)`); a clickable UMG widget is a laptop Blueprint step
  (the concrete spec is in `menus.py` WIDGETS, with a pure-Python
  mirror in `DialogueWidgetState`). Timed beats auto-pick on deadline.
- No vehicle asset yet (A01 night drive is scaffolded; the beat walks
  the route until `BP_RiversCar` exists).
- Hub/intro lights are spawned by the builders and retuned per beat,
  but no lighting artist pass has judged them in the editor.
- Trial 1 look is still open: night (current `T1_LOOK`) vs the script's
  "11 AM" morning. The HUD exists as data (`hud.py`) and the save/load
  UI + pause menu exist as specs (`menus.py` — 3 slots + autosave,
  WBP_PauseMenu); the UMG widgets themselves are still a laptop step.

## §24 — Vertical slice: the first ~30 minutes (Nov 21)

The path Hunter plays first: gala → robbery → funeral → lab → Trial 1,
53 beats (33 intro + 20 Trial 1), 6 maps, 9 segments, ~33 min brisk
(`Docs/vertical-slice.md`, `vertical_slice.py`). One build:
`ECHO_STAGES=slice python echo_build_all.py` (gala already exists;
slice builds the 4 intro maps + Trial 1). `vertical_slice.walk_slice()`
walks the path in data — 12 dialogue picks, 6 puzzles (R03, R03a, T02, T02a, S03,
B08a), S04 handoff, B11 snap-back, B12a close — fresh save P/S0 →
chapter 7, S1, headache 25, flags `intro_complete` + `trial1_complete`.
`echo_validate.py` has a `_slice` section; `mock_run.py slice` checks
≥ 53 trigger volumes, 46 notes (53 beats minus the 7 gala beats, whose
map the `all` stage builds), 5 PlayerStarts. QA cases VS-01–VS-12
in `Docs/qa-playtest.md`, all NOT RUN.

Two gaps the slice found, both fixed here: (1) the intro director
ended the whole intro at the end of the gala — `_complete()` skipped
every beat on the next map. It now waits (`STATE["waiting"]`) and
resumes when the player loads the next map. (2) Trial 1's B11 snap-back
advanced S0 → S1 but never added the +25 headache the ripple contract
promises; `_tick_shift` now calls `gs.add_headache(TR.RIPPLE_HEADACHE)`.

Intentionally cut from the slice: hub + quests, Trials 2–7, Josh arc,
anchors, historic, rescue, Rivers interludes, VO, driving (walk
fallback), MetaHumans, real brands, GTA/RDR HUD. `T1_LOOK` stays
`"night"` — the script's 11 AM is Hunter's call, not a slice fix.

## §25 — Vertical slice 2: the Josh arc first hour + combat deepening (Nov 21)

The path Hunter plays second: ch. 7–11b, 46 beats (Josh ch. 7–11b),
2 maps, 7 segments, ~45 min brisk (`Docs/vertical-slice-2.md`,
`vertical_slice_2.py`). One build: `ECHO_STAGES=slice2 python
echo_build_all.py` (expands to `josh_level`). `walk_slice2()` walks
the path in data from slice 1's end state (ch. 7 / S1 / headache 25)
— 7 dialogue picks, 3 puzzles (J09.2, J11.1, J11.1a), ripples
S1 → S2 then S2 → S2a, ending at chapter 12 / S2a / headache 100
(the meter caps: 25 + 20 sight holds + 50 ripples + 25 collapse =
120, clamped). Hitting 100 has no gameplay consequence today —
Hunter's design call, not a bug (QA case VS2-11). `combat_deep.py`
adds 8 encounters (18 total): ch. 8 breach + ambush, ch. 11 sewer
guard + girder fire, ch. 15 tail guard + hall overwatch, ch. 16
stairwell breach + spider nest — each with cover labels, a detection
zone, and an own-beat checkpoint; the validator enforces shooter
matches the beat's trigger, waves non-decreasing, and no encounter
on J15.4 / J08.4 (fixed points). `combat_deep2.py` adds 9 more
(27 total): ch. 9 textbook sight, ch. 12 yard stealth, ch. 13 last
stand + smoke waypoints, ch. 14 manhole route + sewer water, ch. 17
confrontation patrol, ch. 19 social stealth + hallway run — plus
3 new traversal routes (FAR yard wall, Miami roof run, campus roof
escape; 16 routes total after the Sprint 5 deepening) and 3 new Miami cover points. `combat_deep3.py`
adds 9 more (36 total): ch. 2 home dark + the call, ch. 6b rooftop
chase + second can, ch. 10 PIT flip + helicopter cover, ch. 13 knife
talk, ch. 15 keycard lift + last call — plus a weapons registry
(7 weapons, 4 new: FAR rifle, flare gun, crowbar, smoke canister)
and a difficulty module (Story / Normal / Hard, enemy HP 75 / 100 /
125, enemy damage 30 / 50 / 70), and 8 new cover points (Rivers
home, Trial 2 tenement). QA cases VS2-01–VS2-12 and
CE-01–CE-08 in `Docs/qa-playtest.md`, all NOT RUN.

Two gaps the slice found, both fixed here: (3) the Josh director
stalled after every chapter — `_advance_chapter()` set
`STATE["chapter"]` but never `gs.chapter`, so a reload re-activated
the finished chapter; it now sets the save chapter and activates the
next chapter at once. (4) J08.9's mechanic promises "+25, you
collapse" but a plain hold beat added no headache; `_complete()` now
adds the ripple value.

## §26 — Vertical slice 3: the Miami 1989 finale + epilogue walk, and side deepening (Nov 21)

The path Hunter plays third: ch. 17–19 + E, 24 beats (18 Josh beats
+ 6 epilogue-walk beats), 4 maps, 5 segments, ~30 min brisk
(`Docs/vertical-slice-3.md`, `vertical_slice_3.py`). One build:
`ECHO_STAGES=slice3 python echo_build_all.py` (expands to
`josh_level`; the gala already exists). `walk_slice3()` walks the
path in data from a cold chapter-select start (ch. 17 / S4 / headache
0) — 8 dialogue picks (J19.2 defaults to "talk_to_him"), 1 puzzle
(J17.3, pick '1992'), ripple S4 → S5 (+25 headache), J19.4 close,
JE.1–JE.3 on the gala, JE.4–JE.9 through `EpilogueWalk` — ending at
chapter E / S5 / headache 25 with the Quiet Return (cold save: 0
saved, 0 library lines). A seeded walk in the validator (all fifteen
historic saves + `squad_knows_josh` + the 1978 child + caravan +
convoy) proves the epilogue reads the save: fifteen library lines,
primary lens The Known Face. Q1 is NOT resolved: J19.4 carries no
ripple and ends on black, and the validator asserts that. QA cases
VS3-01–VS3-12 in `Docs/qa-playtest.md`, all NOT RUN.

One gap the slice found, fixed here: (5) the epilogue walk JE.4–JE.9
had no in-editor driver — the Josh director ends after JE.3 and
nothing ever started the walk. New `epilogue_runtime.py` is a PIE
Slate-tick director on `L_Josh_Riverside` that walks `EpilogueWalk`
in order (JE.8 via `D.choose()`), armed by `init_unreal.py` (env
`ECHO_EPILOGUE_DIRECTOR=0` to disable), and it refuses to start
unless the save is at chapter E with JE.3 complete.

Side deepening (`Docs/side-deep-plan.md`, `quest_beats.py`): three
quests 3 → 6 beats each (+9 beats, 95 quest beats total) —
Q_LAB_HARBOR (invented, S3/S3a: pier watch hold, dockworker dialogue,
out in the dark), Q_LAB_CAMPUS (invented, S4: spider-sweep hold,
archivist dialogue, out), Q_FAR_CONVOY (S3/S3a: road watch hold,
manifest collectible, report — branch-safe after either B2 branch).
Each close (B6) carries a hub consequence in
`HUB_CONSEQUENCES` (7 total). The two new lab dialogues are
tone-only by design, like Q_LAB_GHOST.B5 — no choice effects.
Hub mock is now 613 actors (was 499), within the 650 budget (raised
from 550 — 613/650 leaves headroom).
Campaign total is now **634 beats** (intro 33, Trial 1 20, Trials
2–7 105, Josh 107, hub quests 140, anchors 40, historic 172, rescue 11,
epilogue 6; 670 in the data with the 36 Rivers interludes), **151
subtitled, 139 VO beats / 279 lines**. `T1_LOOK` stays `"night"`.
Q1–Q10 still open for Hunter. No 1939 Germany content.

## §27 — Side deepening 2 + full-campaign walk (Nov 21)

Side deepening 2 (`Docs/side-deep-2-plan.md`, `quest_beats.py`):
the last three 3-beat hub quests 3 → 6 beats each (+9 beats, 104
quest beats total) — Q_LAB_COURIER (S1/S1a/S1b/S2: second-courier
stealth hold, doorman dialogue, route burned), Q_LAB_MEDIC
(S1b/S2/S2a: ward stealth hold, nurse dialogue, records read),
Q_FAR_POSTERS (S0/S1/S1a: plaza-poster hold, printer's-boy
dialogue, bodega-wall check). Each close (B6) carries a hub
consequence in `HUB_CONSEQUENCES` (10 total). The three new
dialogues are tone-only by design, like Q_LAB_GHOST.B5 — no choice
effects. Every side-lab / FAR chain is now 6 beats; no 3-beat hub
quest chain remains. Hub mock 472 → 499 actors (9 triggers + 9
notes + 9 checkpoints, no collectible); budget raised 500 → 550
on the established precedent, since 499/500 left no headroom.

Full-campaign walk (`Docs/campaign-walk.md`,
`campaign_walk.py`): the whole story P → E on one fresh save —
178 beats (slice 1's 53 + slice 2's 55 + the middle leg's 40 +
slice 3's 30), 25 chapters, 11 maps, 53 dialogue picks, 12
puzzles, 5 live ripples (S0→S1, S1→S2, S2→S2a, S3→S3a, S4→S5),
ending at chapter E / S5 / headache 100 (capped), ending The
Witness on the main path (sprint 8 changed the default from The
Erased — see §42 of COOPER_BUILD_NOTES.md). The middle leg
(ch. 12–16) is the part no slice covered: FAR recruitment, the
knife, the field rig (J13B.2 sets the `field_rig` flag), the live
ripple at J13C.2 (S3→S3a, +25 headache), the sewer run, the
campus fight. QA cases CW-01–CW-12 and SC-04–SC-06 in
`Docs/qa-playtest.md`, all NOT RUN.

Two findings from the walk. (6) GAP-6 is a design note, not a
code fix: on the direct path the S2a→S3 and S3a→S4 transitions
are silent entry moves — chapter activation moves the world to
the chapter's entry state with no ripple wave and no headache, so
the player never experiences those two transitions. The Trials
detours T5/T7 DO play them as ripples; whether the direct path
should stage them is Hunter's call. (7) GAP-7, fixed here: the
Josh director's shift branch called `begin_ripple()` — +25
headache — even when the live state was already the ripple's
target, so a T6-detour player would pay +25 again at J13C.2 for
a transition that already happened. The branch now skips the
ripple when `_from == _to`; the beat still completes and the
player still teleports.

One more fact the walk surfaced: a main-path-only run earns The
Erased, not The Quiet Return — the five live ripples erase the
side quests the player never did (`erased_log` >= 5), so the
erased lens outranks the quiet return in `ending_for`. A cold
chapter-select slice-3 run earns only The Quiet Return, because
it plays no ripples and erases nothing. That is the system
working as designed, not a walk bug — but it means the default
ending for a player who skips every side quest is the Erased
one, which Hunter should know before he judges the ending.
`T1_LOOK` stays `"night"`. Q1–Q10 still open for Hunter. No
1939 Germany content.

## Hub deepening 2 (Nov 21, sprint 6 of 10)

Six new hub quests, one per timeline era, each 6 beats in the
deepened-lab shape (walk → checklist of 2 → hold/sight → stealth
hold → tone-only dialogue → walk close with a hub consequence):
Q_S0_GALA (press officer, Downtown plaza), Q_S1_FERRY (Ferryman,
Harbor pier), Q_S2_SHELTER (Chaplain, Harbor shelter), Q_S3_PRINT
(FAR printer, basement press, FAR trust +1), Q_S4_WINDOW (the
woman at the window, Riverside — Timeline Sight only, nobody is
rescued), Q_S5_LIBRARY (Librarian, Riverside library). 42 new
triggers, 6 new dialogue beats (subtitled, VO-covered, scripted),
6 new hub consequences — the present remembers each quest.

Eight new ambient encounters (26 total): baker, fisher, sweeper,
doctor, pressman, elder, gardener, driver. Once per state, no
quest, no timeline move, no FAR trust; mannequins are a laptop
step. Twelve new collectibles (`HUB2_` in `collectibles.py`): 4
Echoes, 4 field notes, 4 walk-and-talks. Journal now shows 46
Echoes / 10 Ledger / 35 journals / 48 conversations. VO script
covers 134 beats / 269 lines.

Campaign total is now **718 beats** (intro 33, Trial 1 20, Trials
2–7 117, Josh 119, hub quests 194, anchors 46, historic 172, rescue
11, epilogue 6; 762 in the data with the 44 Rivers interludes),
**874 triggers**, **59 quests** (39 hub + 20 historic), **183
subtitled, 171 VO beats / 343 lines**. Hub mock is 786 actors,
budget 850. QA cases LF2-01–LF2-06 in `Docs/qa-playtest.md`, all
NOT RUN. Full plan: `Docs/side-deep-3-plan.md`.

## Lab / FAR deepening 2 (Nov 21, sprint 2 of the second 10)

The last four 3-beat FAR chains deepened from 3 beats to 6 each
(+12 beats), plus one new 6-beat side-lab raid chain (+6 beats) —
Q_HUB_RECRUIT (march, continued: two more marchers, the
commander's test, the march moves), Q_HUB_RESCUE (boxed-in,
continued: two more injured out, the medic's call, the plaza
remembers), Q_S3_CARAVAN (second run: road watch, the
quartermaster, counted), Q_S3_CHECKPOINT (the checkpoint again:
Timeline Sight, the guard, the papers kept), and Q_LAB_SEWER (the
sewer lab, invented like Harbor and Campus: storm drain, patrol
below, the chemist, three valves, the sample, sealed).

The five new dialogues are NOT tone-only: every option sets a
flag the present remembers (`dialogue.CHOICE_EFFECTS`). Two
options are trust-gated (`dialogue.TRUST_GATED_CHOICES`, offered
through `dialogue.available_choices(beat, raw, order,
gs.far_trust)`): RECRUIT B5 "speak" needs FAR trust >= 2, RESCUE
B5 "lead" needs FAR trust >= 3. The gated option is always the
second one, never the only one. Max FAR trust is 20. Every lab
chain and every FAR chain is now 6 beats; the remaining 3-beat
chains are World chains, short by design.

Campaign total is now **718 beats** (intro 33, Trial 1 20, Trials
2–7 117, Josh 119, hub quests 194, anchors 46, historic 172, rescue
11, epilogue 6; 762 in the data with the 44 Rivers interludes),
**874 triggers**, **59 quests** (39 hub + 20 historic), **183
subtitled, 171 VO beats / 343 lines**. Hub mock is 786 actors,
budget 850. QA cases LF2-01–LF2-06 in `Docs/qa-playtest.md`, all
NOT RUN. Full plan: `Docs/side-deep-3-plan.md`.
