# ECHO — Intro plan (chapters P, 1–5, script pp. 1–10)

Status: v0.1, Nov 20, 2026. The intro is the FIRST playable sequence (Hunter,
Nov 20 call). It is story-first and Uncharted-style: playable, not a
cutscene-only movie. Stock third-person movement is kept for now; the work is
sequence, objectives, dialogue, atmosphere, and the handoff into Trial 1.

## What exists already

- **Gala (ch. P)**: `L_Prologue_Gala` is built (`gala.py`) with a 32 s cinematic
  `LS_Prologue_Unveiling` (6 shots). It had no playable director until now.
- **Trial 1 (ch. 6)**: `L_Trial1_Riverside2008` + `trial1_runtime.py` director.
  The intro hands off to it at S04 ("TRIAL 1 BEGINS. January 22, 2008.").
- **Ripple demo**: `L_Riverside_Ripple` proves the timeline-shift tech
  (State A vacant bodega -> State B busy bodega, `MPC_Ripple`).

## What v0.1 adds

| File | What it is |
|---|---|
| `Content/Python/echo_kit/intro_beats.py` | The beat chart as DATA: 22 beats (P01–P05, I01–I03, R01–R03, A01–A04, T01–T03, S01–S04), 26 triggers (incl. 2 lore, 2 collectibles), dialogue choices, checklists, `MAP_BOUNDS`, `MARKS`, `ROUTES`. No `unreal` import. |
| `Content/Python/echo_kit/intro_runtime.py` | Play-In-Editor director, mirrors `trial1_runtime.py`. Walks beats in order, gated by map; objectives, holds, timed dialogue (v0.1 records the first option — no choice UI yet), stealth, checklists (one item per ENTRY, v0.2 fix), lore/collectibles, shift handoff at S04. `D.start() / D.stop() / D.status() / D.skip()`. Armed by `init_unreal.py` (env `ECHO_INTRO_DIRECTOR=0` to disable). |
| `Content/Python/echo_kit/intro_levels.py` | Greybox builders for the 4 new maps. Floors/walls/props as boxes, PlayerStart, triggers, marks, checkpoints, NPC placeholders, Notes. Lights are DATA only — the laptop pass applies them with `trial1.light()`. Run: `ECHO_STAGES=intro` via `echo_build_all.py`, or `intro_levels.build_all()` in the editor console. |
| `Content/Python/echo_kit/intro_validate.py` | Offline validator, no Unreal. Checks triggers/checkpoints/marks/routes inside map bounds, dialogue/checklist references, level geometry inside bounds, quest/timeline consistency. Run before every push: `python3 intro_validate.py`. Currently passing (22 beats, 26 triggers, 9 quests, 10 states). |
| `Content/Python/echo_kit/timeline.py` | World-state system: 10 states S0–S5 (Origin → Restored), per-state tone/weather/ripples/fixed points, `ripples_between()`, `WorldState` machine. Level builders implement a state as a diff, not a new map. |
| `Content/Python/echo_kit/quests.py` | 9 side quests: 4 side-lab raids (Courier, Medic, Cut the Power, Ghost Lab), 4 FAR missions (Paper Walls, Radio, Convoy, Wall), 1 world-building echo hunt. Each lists `available_in` states; leaving that window ERASES the quest (the "Erased" log). FAR trust gates S3a (needs 3). |

## Beat map (playable loop)

- **P. The Unveiling (Rivers, gala)** — red carpet walk-in (cameras flash) →
  speech at the podium (timed dialogue prompts, "saving 1.35 million lives") →
  the reveal (hold to point, cover lifts, `LS_Prologue_Unveiling` plays) →
  backstage walk-and-talk (3 million orders, board meeting tomorrow) →
  Isabella (dialogue; she insists he stay; she takes the limo alone).
- **1. The Ride Home (Isabella, home)** — limo ride (passenger, look around) →
  put things down (hold) → glass breaks: stealth, hide, heel strike.
  **Scripted loss**: she is shot after 8 s of hiding. The director says so
  plainly. She cannot be saved — not yet. That is the fixed point the whole
  game is about.
- **2. Rain (Rivers, home + funeral)** — come home 11 PM, find her → rainy
  funeral, eulogy choices (tone only) → investigation board: deduction puzzle
  (link 3 CCTV stills to suspects, any order) → an address. Tonight.
- **3. The Algorithm (Rivers, killers' house)** — night drive, park down the
  street → sneak in (stealth, as in Trial 1) → the shooting (forced shaky aim,
  fixed outcome) → cover-up checklist: casings, gasoline, stove, candle
  (mirrors Trial 1 B10 — same beat, earlier in the story).
- **4. Paper (Rivers, home garage + Harvard room)** — tear the photo
  (first paper-tear ripple) → whiteboard formula puzzle (3 equations in order)
  → convince Professor Witmore (dialogue; he agrees, with a warning).
- **5. Project Isabella (Rivers, lab)** — build the machine (3 interactions:
  component, cable, calibration) → the assistant objects (dialogue; fixed
  outcome — she is caged, whatever you pick) → pick the target (Cortaz file,
  from three) → walk into the portal → **Trial 1**.

## Map grids (cm, floor z = 0)

- `L_Intro_RiversHome`: X −400..2000, Y −1000..1000. Front door (0,0),
  hallway (400,0), living room (900,0), kitchen (900,650), bedroom (900,−650),
  garage/board (1600,−650), Harvard room (1600,650). PlayerStart (−300,0)
  at the limo.
- `L_Intro_Funeral`: X −2000..1600, Y −1200..1200. Chapel (−1800,0),
  casket (0,0), mourners (300,400). PlayerStart (1200,0) on the path.
- `L_Intro_KillersHouse`: X −600..2400, Y −1000..1000. Street (0,0),
  front door (1200,0), living room/TV (1600,0), kitchen (1900,500),
  back door (1200,−700). PlayerStart (−400,0).
- `L_Intro_Lab`: X −200..2600, Y −1200..1200. Control desk (500,900),
  ring/portal (1200,0), glass cage (1900,900), file wall/big screen (2100,0).
  PlayerStart (−100,900).
- `L_Prologue_Gala`: gala.py grid (street X<−2800 → hall 0..6000 → stage
  4700..6000, Y −2000..2000).

All coordinates live in `intro_beats.py` (`MAP_BOUNDS`, `MARKS`, `ROUTES`);
`intro_levels.py` reads them, it does not restate them. The validator fails
the build if any trigger/checkpoint/mark/route/prop/light/NPC leaves bounds.
(Fixed Nov 20: the home PlayerStart and the I01/R01 checkpoints were at
x=−800, outside the −400 bound — moved to −300, next to the limo.)

## Lighting / atmosphere notes (per beat, in the beat data)

- Gala: sodium street lamps outside, warm canopy at the door, Rivers key +
  rim + follow spot on stage, hall dark around it; car spots ramp on reveal.
- Home ch. 1: one hallway lamp, cold window light, robbers' torch beams.
- Funeral: overcast diffuse light, black umbrellas, white lilies at the casket
  (matches Hunter's rainy-funeral mockup: rain, chapel in fog, 11:00 AM).
- Killers' house: TV-blue flicker, headlights in the rain outside.
- Lab: blue-white portal core, cranes and server racks in haze
  (matches Hunter's portal-lab mockup: ring, control desks, glass cage).

## Hunter's mockups (Nov 20, visual direction for the whole script)

Six images Hunter shared as inspiration — they set the look, but two things
in them must NOT ship as-is: the baked-in GTA/RDR-style HUD (minimap,
health bars, "Objective prompt") and real brands (e.g. Budweiser signage).
Use an original HUD and fictional brands (Lakemont Ledger, Lucky Star Deli).
- Rainy funeral → R02. Time-portal lab → S01/S04. FAR protest vs Death Squad
  at the Rivers Industries wall → FAR quest Q_FAR_WALL (S3). Death Squad
  convoy in war-torn streets → Q_FAR_CONVOY (S3). Glass-elevator shootout →
  later side-lab raid. Miami High 1989 (Josh, Ava, Dylan, Charlie) → S5 finale.

## Timeline system (after the intro)

States S0–S5, see `timeline.py`. The hub between chapters is wide-linear
Lakemont; each state is a diff on the same districts (Riverside / Downtown /
Harbor), applied the way the Ripple demo swaps State A/B. Fixed points
(Isabella's death, Josh remembering the original timeline) never move.
Side quests expire when their state window closes and are logged "Erased".

## What still needs Hunter's laptop / Unreal Editor

1. `ECHO_STAGES=intro` build — creates the 4 new maps (greybox v0.1).
2. Play-In-Editor on the gala: P01–P05 with the intro director (already armed).
3. Play-In-Editor on each new map: beats, holds, stealth, checklists.
4. Lighting pass: DONE in code — `lighting.apply_lights()` runs at the
   end of `build_map()` (see `Docs/game-systems.md`); the editor pass is
   judging it in play, not applying it.
5. MRQ renders of the intro (gala preset exists; intro presets are TODO).
6. Asset swaps per `Kit/ASSETS.md`: MetaHuman cast (Rivers, Isabella,
   assistant, Witmore), Echo car mesh (City Sample Vehicles / Epic Automotive
   Materials), Megascans surfaces. All free, check licence on the listing.
7. Dialogue choice UI: DONE as a console path (`dialogue.py`,
   `D.choose(1)` / `D.choose("ambush")`, timed auto-pick). A clickable
   UMG widget is still a laptop Blueprint step (spec in game-systems.md).
8. Deduction puzzles (R03 board, T02 formula, S03 target file): DONE as
   playable sessions (`puzzles.py`, `D.link()` / `D.place()` / `D.pick()`).
9. A01 night drive: SCAFFOLDED (`vehicles.py`, DriveSession). Needs the
   `BP_RiversCar` WheeledVehicle Blueprint on the laptop; until then the
   beat walks the route and says so.

## Deepening pass — Sprint 1 (Nov 21, 2026)

Intro is now 33 beats (was 22), 39 triggers (was 26). New beats, in order:
P01a The Press Pit (gala, press/board life) · P02a The Board Table (dialogue:
announce the release now or hold for review — flag `board_announce_now` /
`board_hold_release`, read by P04) · I01a The Driver's Warning (dialogue:
Eddie's grey sedan — flag `driver_warned` / `driver_dismissed`, read by
R03) · I02a The Heels (hold: heels off, one in hand) · R01a The Call
(dialogue: tell Okafor everything or just the basics — flag `police_told` /
`police_held_back`, read by A02) · R02a The Mourners (dialogue: promise
justice or promise to remember — flag `promise_justice` / `promise_remember`,
read by S02) · R03a The Tip Line (NEW deduction puzzle, link 3 callers to
what they saw) · A02a The Back Window (the stash; collectible cash roll C03)
· T02a The Drawer (NEW deduction puzzle, pick the item that proves the tear
worked) · T03a The Walk to Harvard (Witmore names the cost) · S01a The Crew
(dialogue: tell the crew the truth or a cover story — flag `crew_told_truth` /
`crew_told_cover`, read by S02). Plus free lore L03 (Isabella's voicemail, in
the bedroom). New NPCs: Driver (Eddie), Aunt Celia, Priya, Owen; new props:
heels, hallway phone, drawer, voicemail machine, cash roll, back window,
crew desks, mourner bench. New patrols: gala_press, gala_guest1/2,
home_driver, funeral_mourner, lab_crew_priya/owen. New beat lights for
I01a/I02a/R01a/R02a/R03a/A02a/T02a/T03a/S01a.

Registration note (coordination): the choice effects, the 3 puzzle
datasets and the beat-light entries live in `Content/Python/echo_kit/
deepen.py` and are merged into dialogue.py / puzzles.py / lighting.py
by `deepen.register()`, called at import by the directors — because
those three shared files are owned by the parallel historic-quests
tranche right now. Once that tranche lands, move the entries into the
shared files proper and delete `deepen.py`; `deepen_validate.py` checks
every entry has a matching beat/dialogue/light, so the move is verifiable.
Validator: `python3 deepen_validate.py` (also runs echo_validate as a
whole-tree check; see its output for the 3 known-stale _trial1 lines).

## Blockers / open questions (for Hunter)

- Q (design doc Q1–Q10): final library shot, branching/saving Ava/Isabella,
  sensitive content (school gunfight, child killing, suicide), new-chapter
  approvals, set-piece priorities, anchor eras, Miami High name,
  hardware/budget, goal (portfolio/pitch/Steam), lore gaps (2008/2010 dates,
  1992/1989, Isabella in the war timeline, Hitler/WW3 cause, unnamed chars).
- The intro uses placeholder mannequins and greybox rooms until the asset
  swaps in (6) happen. Nothing here is final art.
- Trial 1's look is still open (night vs. the script's "11 AM" morning);
  `T1_LOOK = "night"` in settings.
