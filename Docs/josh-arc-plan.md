# ECHO — Josh arc plan (chapters 7–19 + E, script pp. 11–54)

Status: v0.1, Nov 20, 2026. The Josh arc is the rest of the game after
Trial 1 / the hub: Josh remembering the original timeline, the F.A.R.,
the sewer infiltration of Rivers Industries, Ava's death, the spider
and the glass elevator, Rivers' suicide, and the 1989 Miami finale.
Story-first, Uncharted-style, playable not cutscene-only — the same
pattern as the intro and Trial 1: beats as pure data, a PIE director,
greybox levels, an offline validator section.

## What this pass built

| File | What it is |
|---|---|
| `Content/Python/echo_kit/josh_beats.py` | Beat chart as DATA: 143 beats (J07.1–JE.3, Sprint 3 deepening + 12 Josh-deepening-2 beats + 12 Josh-deepening-3 beats + 12 Josh-deepening-4 beats + 12 Josh-deepening-5 beats), 174 triggers, dialogue choices, checklists, `MAP_BOUNDS`, `MARKS`, `CHAPTERS`. No `unreal` import. Ch. 8 (12 beats), ch. 10 (12 beats) and ch. 11b (8 beats) expanded in the set-pieces pass — see `Docs/setpieces-plan.md`. Josh deepening 2 added the ch. 8/11/13/16/17 dialogue beats — see `Docs/josh-epilogue-deep2-plan.md`. Josh deepening 3 added the ch. 7/9b/10/12/13b/13c/14/15/16/17/18/19 dialogue beats — see `Docs/josh-epilogue-deep3-plan.md`. Josh deepening 4 added the ch. 7/9/9b/10/11b/12/13b/14/15/18/19/E dialogue beats — see `Docs/josh-epilogue-deep4-plan.md`. Josh deepening 5 added the ch. 7/8/9/9b/10/11/12/13/13c/14/16/17 dialogue beats — see `Docs/josh-epilogue-deep5-plan.md`. |
| `Content/Python/echo_kit/josh_runtime.py` | PIE director, mirrors `quest_runtime.py`. Walks chapters in order, gated by map; objectives, holds, checklists, dialogue, puzzles, combat, stealth, spider, elevator, shift ripples, vehicle fallback, traversal, convoy, set pieces. `D.start() / D.status() / D.start_chapter() / D.choose() / D.link() / D.place() / D.pick() / D.fire() / D.duck() / D.breath() / D.pick_floor() / D.climb() / D.ram() / D.pit() / D.defib() / D.heli() / D.skip()`. Armed by `init_unreal.py` (env `ECHO_JOSH_DIRECTOR=0` to disable). |
| `Content/Python/echo_kit/traversal.py` | Traversal routes (pure): 10 routes (combat deepening 2 added `far_yard_wall` ch. 12, `miami_roof_run` ch. 19, `campus_roof_escape` ch. 17), TraversalRun (grip meter, slip resets to checkpoint), `D.climb()`. |
| `Content/Python/echo_kit/setpieces.py` | Set pieces (pure): 4 pieces, 4 camera rails, ConvoyChase state machine (`D.ram()` / `D.pit()` / `D.defib()` / `D.heli()`). |
| `Content/Python/echo_kit/packaging.py` | Packaging port plan (pure data): 21 runtime modules, 12 steps, 12 Blueprints. |
| `Content/Python/echo_kit/josh_levels.py` | Greybox builders for the 5 new maps (see below). Floors/walls/props as boxes, PlayerStart, triggers, marks, checkpoints, NPC placeholders, Notes. Lights applied by `lighting.py`. Run: `ECHO_STAGES=josh` via `echo_build_all.py`, or `josh_levels.build_all()` in the editor console. |
| `Content/Python/echo_kit/combat.py` | Combat + stealth systems (pure): Detection (sight cone, suspicion 45%/s, noise), Cover, Firefight (waves, ammo, shaky aim), SpiderScan (laser sweep, hold-breath), ElevatorShootout (duck the waves, pick a floor). |
| `Content/Python/echo_kit/time_travel.py` | Player time travel (pure): field rig unlock (ch. 13b), anchors A1–A7, micro-ripples, fixed-point paradox snap-back, +30 headache per jump. |
| `Content/Python/echo_kit/state_diffs.py` | Timeline states S1b–S5 as playable diffs on the hub districts, the state ladder, protest crowd size (2,000 + 1,500 posters + 500 convoy, cap 5,000). |
| `Content/Python/echo_kit/echo_validate.py` | 7 new sections (josh, josh handoffs, state diffs, combat, time travel, josh dialogue, josh geometry). Currently passing. |

Edited (wiring, text only — no `.uasset` touched):
- `puzzles.py` — generalised: chalkboard (J09.2, link), sewer plan (J11.1, order), portal date (J17.3, pick) reuse the same PuzzleSession.
- `dialogue.py` — timed J13.3 (knife, 10 s) and JE.2 (speech, 10 s); effects for J11.3 (distraction) and J13.3 (survived). J19.2 has NO effect on purpose.
- `patrols.py` — Josh companions (Dylan, Charlie, Ava), campus guards, F.A.R. leader, Riverside squad patrol.
- `lighting.py` — BEAT_LIGHTS for the Josh beats; `DIRECTIONAL_LABELS` gained BridgeMoon + MiamiSun (a validator run caught them spawning as point lights); `validate_lighting()` now takes the Josh beats/lights too.
- `game_state.py` — CHAPTER_MAP for ch. 7–19 + E; handoffs hub→Josh, campus→Miami, Miami→epilogue; Erased-log dedupe is now per quest id (timeline.py's per-state erased lists overlap, and the log double-counted a quest — caught by the campaign simulation).
- `timeline.py` — S2's erased list fixed: the courier is available in S2 per quests.py, so it is not erased there. quests.py is the arbiter.
- `main.py` / `echo_build_all.py` / `init_unreal.py` — the `josh` stage, imports/reloads, director arming.

Set-pieces pass (ch. 8 / 10 / 11b expansion, Nov 20 — see `Docs/setpieces-plan.md`):
- `combat.py` — new shooter `rivers` (the J08.7 ambush only).
- `patrols.py` — +3 (`squad_chicago`, `squad_robbery`, `convoy_escort`).
- `lighting.py` — +10 BEAT_LIGHTS entries (ch. 8/10/11b).
- `cinematics.py` — +2 sequences (`LS_Josh_Convoy` 480f, `LS_Severed_Line` 360f).
- `editor_tools.py` — checklist 16 → 17 steps (packaging prep).

## Beat map (143 beats — 93 after Sprint 3 deepening, + 12 Josh deepening 2, Sprint 8 of 10, + 12 Josh deepening 3, Sprint 6 of the second 10, + 12 Josh deepening 4, Sprint 5 of the third 10, + 12 Josh deepening 5, Sprint 5 of the fourth 10)

- **7 Two Worlds** — wake up (first-person, Timeline Sight), two photos, the billboard, run to the ruined school, LIVE ripple S1→S2. **Sprint 3: J07.2a Dad's Chair (Timeline Sight — Dad's chair, in both versions).**
- **8 Interlude: The Squad** — Chicago breach-and-clear (Unit 14), Capone (staged, fixed point), the robbery night from the other side (Isabella lives), **the Khan flash (J08.4 — a Timeline Sight vision, shown never played; no kill input, no choice)**, the debrief, Rivers waiting, the ambush (Rivers, staged), Isabella lives (fixed point), the collapse.
- **9 Strangers** — memory persuasion dialogue (Dylan's birthday, Ava's violet-and-mint ice cream), the chalkboard deduction puzzle, Ava half-remembers, the textbook flickers. **Sprint 3: J09.1a Charlie's Joke Falls Flat (dialogue — a REAL choice: side with Dylan, `sided_dylan_ch9`, or back Charlie's joke, `backed_charlie_ch9`; read by J11.2a); J09.3a Ava's Headache (Timeline Sight — hold her hand through the half-memory).**
- **9b Ruins of Riverside** — wide-linear S2 hub: cross Riverside, find the sewer guide, 3 echoes. **Sprint 3: J9B.1a The Market Stall (stealth — a Death Squad foot patrol works the market, combat.py Detection).**
- **10 Code Red Convoy** — take the wheel (vehicle, scaffolded), the PIT ram (slow motion), helicopter cover to the gates, **the PIT flip (J10.4), the defib (J10.5, Rivers' blurry first-person view), the second ram (J10.6), helicopter cover (J10.7), revived (J10.8)**. **Sprint 3: J10.3a Rivers' Hand (dialogue, tone-only — in the ambulance, Rivers grabs Josh's wrist: promise him the car, or promise him).**
- **11 The Plan** — sewer-plan puzzle, the simulated rehearsal (ends "we forgot the guns"), choose the distraction. **Sprint 3: J11.1a The Second Map (link puzzle — each sewer landmark to its exit: the plan needs a way out, not just a way in); J11.2a The Rehearsal, Again (checklist — with the distraction in, reads the ch. 9 side-taking flags).**
- **11b The Severed Line** — ride the Elevated, LIVE ripple S2→S2a (the track dissolves ahead of the train), jump cars, leap to the station, **climb outside the car (J11B.5, traversal), the girder walk under fire (J11B.6, traversal), the station collapse (J11B.7, set piece)**.
- **12 Recruited** — snowy bridge stealth, bagged (scripted), the DNA test + Dylan's parents. **Sprint 3: J12.1a Dylan's Whisper (dialogue — a REAL choice: ask him to tell you now, `dylan_opened_up`, or tell him to save it for after, `dylan_saved_it`; read in Miami, J18.2a).**
- **13 Breach** — doors blow (firefight, 3 enemies), smoke escape, the knife standoff (TIMED dialogue, 10 s — wrong answer is a retry, not a death). **Sprint 3: J13.1a The Last Stand (combat — a F.A.R. soldier holds the door, Josh gives covering fire, one wave); J13.3a The Knife Lowers (dialogue, tone-only — why should the leader trust a kid who remembers a world that never was).**
- **13b The Tether** — steal the field portal rig from the scavenger yard; **player time travel unlocks**. **Sprint 3: J13B.1a Ava's Hands (hold — Ava's hands shake on the rig; Josh steadies them).**
- **13c No Place Like Home** — go home, LIVE ripple S3→S3a (your mom becomes a stranger), rooftop escape. *(No Sprint 3 beats.)*
- **14 March on Rivers** — hold the line with the crowd (2,000–5,000, by your quests/choices), down the manhole, sewer infiltration for real, the first-person peek. **Sprint 3: J14.2a The Guide's Story (dialogue, tone-only — why the guide stays under the city).**
- **15 Eyes in the Sky** — tail the guard, the keycard, Ava on cameras (overwatch stealth), **Ava's death — SCRIPTED fixed point, no save branch**. **Sprint 3: J15.3a Ava's Last Call (dialogue, tone-only — what Josh says back before she goes quiet; NOT a save branch, no choice effect, J15.4 still takes her).**
- **16 The Spider + the glass elevator** — hide from the spider's lasers (hold your breath), the elevator under fire (duck the waves, pick Lab 5), stairwell breach. **Sprint 3: J16.1a Above the Spider (traversal — climb the scaffold above the spider's sweep, new `spider_scaffold` route in `traversal.py`).**
- **17 Remember** — confront Rivers (Timeline Sight), **Rivers' suicide — cutscene beat, the player does not kill him**, set the portal (1992 Jan 1, as written — the 1992/1989 mismatch is flagged, not fixed), push them in. **Sprint 3: J17.1a Rivers Remembers Isabella (dialogue, tone-only — the cough, and the speech she wrote).**
- **18 Miami, 1989** — dirty Miami, shoplifting (Charlie distracts the cashier), the Commander arrives. **Sprint 3: J18.2a Dylan Tells It (dialogue — "after" finally arrives; reads `dylan_opened_up` / `dylan_saved_it`).**
- **19 Miami High** — blend in, the argument (choice recorded only), the storming / hallway escape, **the final library shot — UNRESOLVED (design doc Q1): one gunshot, black, Hunter has not decided who fires or whether young Rivers is killed**. **Sprint 3: J19.3a Charlie's Last Joke (dialogue, tone-only — hope, not fear, in the hallway).**
- **E Echo** — wake up home, ten years later the Joshua Industries gala (the same speech), Ava revealed as his wife. THE END. **Sprint 3: JE.1a Mom's Cooking (objective — mom cooks, the smell is the same as before the war).**

## Map grids (cm, floor z = 0, GROUND 120)

- `L_Josh_Riverside`: X −3000..3000, Y −3000..3000. Bodega (−1500,1000), school (1500,1500), billboard (−500,2000), Elevated (0,−2000), Josh's house (−2500,−1500), Chicago flat (2500,−2500), convoy road (0,−1000).
- `L_Josh_Sewers`: X −2000..2000, Y −1500..1500. Planning room (−1500,0), junction (0,0), manhole (1500,0).
- `L_Josh_FAR`: X −2000..2000, Y −1500..1500. Snowy bridge (−1500,−1000), warehouse (0,0), hatch (500,500), scavenger yard (1500,−1000).
- `L_Josh_Campus`: X −3000..3000, Y −3000..3000. Guard room (−1000,500), camera room (−1000,−1000), spider hall (0,0), elevator (1000,0), lab (2500,0).
- `L_Miami1989`: X −3000..3000, Y −2000..2000. Street (−2000,0), clothing store (−500,500), Miami High (2000,0), library (2500,−500).

## Timeline states as diffs (S1b–S5)

The built ladder is S0→S1 (ch. 6) →S2 (ch. 7, live) →S2a (ch. 11b, live) →S3 (ch. 12) →S3a (ch. 13c, live) →S4 (ch. 15/16) →S5 (ch. 19, final). S1a/S1b are OPTIONAL detours (Trials 2/3, ch. 6b/6c) — new chapters needing Hunter's sign-off, not built, not ladder steps; their diffs are kept in `state_diffs.py` as design. Each state lists per-district lighting/crowd/props added/removed/open, and the escalation (jets → wall/checkpoints → spiders/alarms → reset). Quest expiry is derived from `quests.py` (the arbiter); FAR trust is never reset by a ripple. The protest crowd is 2,000 + 1,500 (posters quest) + 500 (convoy choice), capped at 5,000.

## Combat / stealth (pure logic)

- **Detection:** sight cone (2,000 cm, ±55°), suspicion 45%/s seen, 6%/s decay, noise (glass +40, trip +25, gunshot +100). 100% = the beat resets to its checkpoint (a retry, never a death).
- **Firefight:** waves, ammo, hit chance by shooter/distance/cover/movement. Josh/Dylan/Charlie are untrained (spread 90–110 cm at 10 m, 4–6 rounds); a squad operative is 30 cm / 30 rounds. Ammo 0 = duck, run, or hide.
- **Spider:** laser sweeps −70°..+70° every 8 s; hold your breath 5 s while the beam is on you, or hide. It cannot be shot.
- **Elevator:** 3 waves (6 s / 8 s / 6 s); duck through a wave to clear it; then pick a floor — Lab 5 only advances the story.
- **Still needs the laptop:** a weapon Blueprint + firing animation + muzzle/tracer/impact, enemy AI perception (State Trees), the spider mesh + laser Niagara, the elevator car, BP_Convoy for ch. 10. `combat.py` / `vehicles.py` are the timing and state logic for those set pieces, not the art.

## Time travel (pure logic)

Unlocked only in ch. 13b (the field rig). Anchors A1 (2008 alley), A2 (2010 robbery day), A3 (Isabella's robbery night), A4 (early-1900s Chicago), A6 (1978), A7 (1990s Midtown) open after 13b; A5 (1989 Miami) stays locked until J17.4. Each jump costs +30 headache; 100 = blackout, no travel until rest. Fixed points (Isabella, Cortaz, Capone, Khan, Ava, Rivers) snap back with +25 headache. Micro-ripples change facts, not states (warn a shopkeeper, leave a note, take a 2010 keycard).

## Sprint 3 deepening (Nov 20, 2026 — Josh arc, 75 → 93 beats)

18 new beats, all inside the existing chapters and states — no new
chapters, no new ripples, no fixed-point touches. The new beats are
`suffixed "a"` and slot in after the beat they deepen, so the chapter
order, handoffs and the full ladder are unchanged. Ch. 10 is now
9 beats (was 8); ch. 8 and ch. 11b are unchanged at 9 and 7.

- **Emotional beats:** J07.2a Dad's Chair (grief, Timeline Sight);
  J09.3a Ava's Headache (hold her hand through the half-memory);
  J10.3a Rivers' Hand (Rivers grabs Josh's wrist in the ambulance);
  J13B.1a Ava's Hands (steady her shaking hands on the rig);
  J14.2a The Guide's Story (FAR / sewer life); J15.3a Ava's Last Call
  (the goodbye before the fixed point — tone-only, NO choice effect,
  J15.4 still takes her); J17.1a Rivers Remembers Isabella (grief,
  before the gun); J18.2a Dylan Tells It (the "after" from ch. 12);
  J19.3a Charlie's Last Joke (hope, not fear); JE.1a Mom's Cooking.
- **Real choices (flags, read later):** J09.1a Charlie's Joke Falls
  Flat (`sided_dylan_ch9` / `backed_charlie_ch9`, read by J11.2a);
  J12.1a Dylan's Whisper (`dylan_opened_up` / `dylan_saved_it`, read
  by J18.2a). The other new dialogue beats are tone-only, like J19.2.
- **Combat / stealth variety (combat.py patterns):** J9B.1a The Market
  Stall (stealth — Death Squad foot patrol, Detection); J13.1a The Last
  Stand (combat — one-wave Josh firefight, covering the soldier).
- **Traversal:** J16.1a Above the Spider (new `spider_scaffold` route
  in `traversal.py` — climb above the spider's sweep; not under fire,
  the spider cannot aim up).
- **Puzzle:** J11.1a The Second Map (link — sewer landmarks to exits).
- **Registrations** live in `deepen3.py` with the trial ones (8 choice
  effects total, 3 puzzles, 7 patrols, 39 beat-light entries); the
  directors call `deepen3.register()` at import time. Validator:
  `deepen3_validate.py` — 93 beats in exact order, fixed points
  intact, flags and `reads_flags` chains, puzzles solve right/wrong,
  patrols in bounds, lighting boosts, combat/traversal systems, and
  the mock_run trials build.

## What still needs Hunter's laptop / Unreal Editor

1. `ECHO_STAGES=josh` build — creates the 5 new maps (greybox v0.1).
2. Play-In-Editor on each Josh map with the josh director (armed on editor start); test commands in `Docs/game-systems.md`.
3. Verifying the directors' Unreal API names in UE 5.8, play feel of combat/stealth/spider/elevator, and the live ripples.
4. Asset steps: BP_Convoy (ch. 10), BP_RamCar (ch. 10 PIT), weapon Blueprint, spider mesh + laser, elevator car, MetaHuman cast, Megascans surfaces, climb / grab / balance / slide animations + ledge volumes (traversal), Chaos destruction geometry (set pieces).
5. Dialogue choice UI: console picks (`D.choose`) work; a clickable UMG widget is still a laptop Blueprint step.
6. Packaging: the 12-step port plan in `packaging.py` — Director, GameMode, SaveGame, widgets — is a laptop pass; nothing in it is done yet.

## Blockers / open questions (for Hunter — NOT decided here)

- Q1 (design doc): who fires the final gunshot in the 1989 library? Is teenage Rivers killed, and should the player choose? J19.2 records the pick and changes nothing; J19.4 ends on black.
- Q2: branching — save Ava / Isabella? Not built; the fixed-point system is where it would go.
- Q3: sensitive content — the school gunfight, child killing (Khan), Rivers' suicide, killing a teenager. The beats keep the school action to the hallway escape + library finale and do not add a classroom shootout.
- Q4: new chapters — Trials 2/3 (6b/6c), Severed Line (11b, built), Ruins (9b, built), No Place Like Home (13c, built). Trials 2/3 still need his sign-off.
- Q7: Miami High — real school name or fictional? Unchanged.
- Q10: lore gaps — 1992/1989 dates, Isabella in the war timeline, Hitler/WW3 cause, unnamed characters. The 1992 date is used as written and flagged.
- Trial 1 look (night vs. script's 11 AM) still open; `T1_LOOK = "night"`.
