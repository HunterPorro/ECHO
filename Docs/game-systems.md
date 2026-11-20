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

12 beats, B01–B12 (`trial1_beats.py`). What changed this pass:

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

## How to test (Hunter's laptop)

```bash
# offline first — must pass before any push
python3 Content/Python/echo_kit/echo_validate.py   # intro + trial1 + handoffs + ripple + quests + hub + dialogue + puzzles + patrols + lighting + vehicles
python3 Content/Python/echo_kit/intro_validate.py  # intro only
python3 Kit/tools/mock_run.py hub                  # hub level builds under a fake Unreal (184 actors, 0 failures)
python3 Kit/tools/mock_run.py intro                # intro levels build under a fake Unreal (239 actors, 0 failures)

# in the editor
ECHO_STAGES=hub python echo_build_all.py           # builds L_Hub_Lakemont (lights included)
# then Play-In-Editor on L_Hub_Lakemont; the quest director is armed on editor start.
# In the Output Log Python console:
import echo_kit.quest_runtime as D; D.quests(); D.start_quest("Q_FAR_POSTERS"); D.status()
# dialogue: when a choice prints, D.choose(1) or D.choose("ambush")
# puzzles (intro maps): D.link("cctv_alley", "grey_coat") / D.place(1) / D.pick("cortaz") / D.hint()
# drive (A01, once BP_RiversCar exists): D.drive(0.7) / D.brake()
```

## What is verified offline vs what still needs the laptop

Verified here (validators + mock build, all passing Nov 20): beat/trigger/
checkpoint geometry in bounds, staged B09/B10 data, handoff state
transitions, ripple plans and erasure, quest chains and FAR trust gate,
hub districts/props/stairs/wall geometry, and that the hub level builds
(178 actors) under a fake Unreal.

**Not verified here, needs the laptop:** that the Unreal API names used
by the directors are right in UE 5.8 (the mock accepts anything), that
`LS_Trial1_Shift` actually plays, that the staged NPC moves look right,
that the hub's stairs are actually climbable in play, that the wall roof
reads as a roof, and how any of it feels to play. The directors only act
in Play-In-Editor on their own maps, so testing one cannot break another.

## Known gaps (not hidden)

- Dialogue picks are made in the Output Log Python console
  (`D.choose(1)`); a clickable UMG widget is a laptop Blueprint step
  (spec above). Timed beats auto-pick on deadline.
- No vehicle asset yet (A01 night drive is scaffolded; the beat walks
  the route until `BP_RiversCar` exists).
- Hub/intro lights are spawned by the builders and retuned per beat,
  but no lighting artist pass has judged them in the editor.
- Trial 1 look is still open: night (current `T1_LOOK`) vs the script's
  "11 AM" morning. No HUD, no save/load UI (JSON only), no pause menu.
