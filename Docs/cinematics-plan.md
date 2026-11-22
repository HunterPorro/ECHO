# Cinematics deepening — 6 new sequences + 3 new set pieces (Nov 21, 2026)

Sprint 1 of Hunter's "10 more sprints". The five sequences from the
visual-design pass (funeral / elevator / Miami finale / convoy /
Severed Line) left ch. 2, 6b, 9, 12, 14 and 17 with no cinematic of
their own. This pass fills those gaps, and adds three set pieces on
the same pattern as the convoy / Severed Line.

## The six new sequences

All in `cinematics.SEQUENCES` (11 total now). Shot rules are the
same as before (validator-enforced): shots contiguous from frame 0,
every camera and target inside the map bounds, focal 14–200 mm,
f-stop 1.2–16, moves static / dolly / crane / arc / handheld.
Each sequence also has a `CINE_META` entry (music cue from
`audio.MUSIC_CUES`, narration subtitle beat from
`accessibility.NARRATION` — 10 new captions were added for this
pass, narration total 11 → 21, subtitled beats 113 → 120 (four of
the new narration beats are also dialogue beats: R02, T2B.6, J09.1,
JE.3 was already both) and an
MRQ preset spec in `cinematics.MRQ_PRESET_SPECS`.

| Sequence | Ch / beat | Map | Frames / shots | Music cue | Subtitle beat |
|---|---|---|---|---|---|
| `LS_Intro_Board` | 2 / R03 | `L_Intro_RiversHome` | 312 / 4 | investigation | R03 |
| `LS_Trial2_Fire` | 6b / T2B.6 | `L_Trial2_Riverside1978` | 456 / 5 | war | T2B.6 |
| `LS_Josh_Strangers` | 9 / J09.1 | `L_Josh_Riverside` | 336 / 4 | hope | J09.1 |
| `LS_FAR_Bridge` | 12 / J12.1 | `L_Josh_FAR` | 384 / 4 | martial | J12.1 |
| `LS_Sewer_Rise` | 14 / J14.2 | `L_Josh_Sewers` | 360 / 4 | noir | J14.2 |
| `LS_Portal_Jump` | 17 / J17.4 | `L_Josh_Campus` | 480 / 5 | ripple | J17.4 |

Shot lists:

- **Board** — wide crane, board dolly, stills (85 mm), address dolly on
  Rivers. The deduction puzzle is gameplay (R03), not staged.
- **Trial 2 Fire** — street dolly, tenement crane, hall (smoke), child
  (85 mm, the asleep child — shown, never in danger on camera), choice
  dolly. The save choice is gameplay (T2B.6), not staged.
- **Strangers** — street dolly, faces (50 mm), Ava (85 mm), believe
  dolly. Memory persuasion is gameplay (J09.1).
- **FAR Bridge** — snow dolly, bridge crane, van (50 mm, headlights),
  doors dolly on Dylan.
- **Sewer Rise** — manhole crane, water dolly, guide (50 mm, Charlie),
  rise handheld on Josh.
- **Portal Jump** — lab dolly, portal crane, push (50 mm, Dylan),
  jump handheld, white static. Ends on white portal light — it never
  shows Miami and never decides Q1 (who fires, design-doc Q1,
  unresolved, Hunter's call).

## MRQ preset specs

No MRQ preset exists yet for any of the 11 sequences — the spec is
the build instruction, not a claim. For each sequence, on the laptop:
copy `MRQ_Gala_1080p_Draft`, point it at
`/Game/ECHO/Cinematics/<name>`, 1920×1080, 24 fps, EXR, burn-in on.
Preset name: `MRQ_<sequence>_1080p_Draft`. `editor_tools.render_shot()`
already prints the exact command once the preset is created
(validator-enforced: the command names the sequence).

## The three new set pieces

All in `setpieces.PIECES` (7 total now) and `CAMERA_RAILS` (7 total).
Each new piece carries a `fail` field — the condition and the
checkpoint reset — which the validator requires. A fail never kills
the player: it resets to the piece's beat checkpoint.

| Piece | Beat / map | Fail state |
|---|---|---|
| `lab_portal` | S01 / `L_Intro_Lab` | surge overload → reset to the S01 checkpoint, the ring cools |
| `bridge_van` | J12.1 / `L_Josh_FAR` | spotted by the patrol → reset to the J12.1 checkpoint, back under the bridge |
| `campus_siege` | J17.1 / `L_Josh_Campus` | caught in the open → reset to the J17.1 checkpoint, back behind the bench |

Two new state machines, same shape as `ConvoyChase`:

- **`PortalSurge`** (lab portal): charge the ring to 100%, surge, then
  stabilise. A surge below full charge is refused; an overload resets
  charge to 0, phase to idle, resets +1.
- **`BreachRun`** (campus siege): approach → breach → hold → escape.
  Hold before the breach and escape before the hold are refused;
  `caught()` resets to approach, resets +1.

The validator now checks camera rails and set-piece beats against
the intro + Josh + trials bounds/beat tables (previously Josh only —
a Trial 2 cinematic or an intro-lab set piece would have failed as
"unknown map"), and plays all three new pieces plus both state
machines offline.

## What still needs the laptop

- Build all 11 sequences in the editor (`ET.build_cinematics()`),
  create the 11 MRQ presets from the specs, render each Draft, and
  judge framing / focus / lighting in the renders (QA cases CN-01–CN-06).
- Build the 3 new pieces in PIE with their camera rails, Chaos
  destruction geometry for the door / van doors / portal tear, and
  the CineCameraActors on the rails (QA cases SP2-01–SP2-03).
- No Unreal Editor run, PIE, MRQ render, or in-engine screenshot
  exists for any of this — data + validators only, as before.


## Cinematics deepening 2 — 6 new sequences + 3 new set pieces (Nov 22, 2026)

Sprint 9 of the third 10. The first deepening covered ch. 2, 6b, 9, 12,
14 and 17; this one covers what that pass could not reach: the five
new H21–H25 historic quests (each gets a field-arrival establishing
shot) and RV7's ledger decision.

## The six new sequences

All in `cinematics.SEQUENCES` (17 total now). Shot rules are the same
as before (validator-enforced): shots contiguous from frame 0, every
camera and target inside the map bounds, focal 14–200 mm, f-stop
1.2–16, moves static / dolly / crane / arc / handheld. Each sequence
also has a `CINE_META` entry (music cue from `audio.MUSIC_CUES`,
narration subtitle beat from `accessibility.NARRATION` — 10 new
captions were added for this pass, narration total 21 → 31, subtitled
beats 214 → 223; RV7B.3 is the fifth beat that carries both a dialogue
line and a narration caption) and an MRQ preset spec in
`cinematics.MRQ_PRESET_SPECS`.

| Sequence | Ch / beat | Map | Frames / shots | Music cue | Subtitle beat |
|---|---|---|---|---|---|
| `LS_Historic_Frombork` | 13b / H21B.1 | `L_Historic_Frombork1543` | 384 / 4 | copernicus | H21B.1 |
| `LS_Historic_Brno` | 13b / H22B.1 | `L_Historic_Brno1865` | 384 / 4 | mendel | H22B.1 |
| `LS_Historic_Paris` | 13b / H23B.1 | `L_Historic_Paris1885` | 384 / 4 | pasteur | H23B.1 |
| `LS_Historic_Gombe` | 13b / H24B.1 | `L_Historic_Gombe1960` | 384 / 4 | goodall | H24B.1 |
| `LS_Historic_SilverSpring` | 13b / H25B.1 | `L_Historic_SilverSpring1962` | 384 / 4 | carson | H25B.1 |
| `LS_Rivers_Ledger` | 18 / RV7B.3 | `L_Rivers_Office` | 384 / 4 | rivers | RV7B.3 |

Shot lists:

- **Frombork** — tower crane, study dolly, manuscript (85 mm, Copernicus),
  astrolabe. The book is the reason the Squad is here.
- **Brno** — garden crane, beds dolly, notebook (85 mm, Mendel), ratio.
  A notebook, counted by hand, is a target.
- **Paris** — lab crane, vial (50 mm, Pasteur), flask (85 mm), needle
  dolly. The boy (Joseph Meister, 9) is never shown and never in danger
  on camera — the cinematic holds on Pasteur and the glass, never on
  him. Validator-enforced: no Paris shot focuses him.
- **Gombe** — forest crane, clearing dolly, mound (50 mm, Jane), grass
  blade (85 mm). A tool, stripped, is a target.
- **Silver Spring** — study crane, desk dolly, manuscript (85 mm, Carson),
  robin. The robin is a found object from the beat data (H25B.3
  flicker), shown still — never a staged killing.
- **Rivers Ledger** — office crane, desk dolly, ledger (85 mm, Rivers),
  window. The burn-or-keep choice is gameplay (RV7B.3), not staged:
  the sequence holds on the ledger, never on a fire. It never shows
  Miami and never decides Q1 (who fires, design-doc Q1, unresolved,
  Hunter's call) — RV7B.8's return to ch. 18 is gameplay, not staged
  here. That is the deliberate reading of the brief's "one cinematic
  for RV7's return": the return itself stays gameplay, the cinematic
  is the decision that sends him back.

## The three new set pieces

All in `setpieces.PIECES` (10 total now) and `CAMERA_RAILS` (10 total).
Each new piece carries a `fail` field — the condition and the
checkpoint reset — which the validator requires. A fail never kills
the player: it resets to the piece's beat checkpoint.

| Piece | Beat / map | Fail state |
|---|---|---|
| `gombe_mound` | H24B.4 / `L_Historic_Gombe1960` | spotted by the Squad's agent → reset to the H24B.4 checkpoint, back behind the trees |
| `courthouse_swap` | T5B.3 / `L_Trial5_Courthouse1980s` | the clerk turns → reset to the T5B.3 checkpoint, back behind the archive shelf |
| `ledger_hold` | RV7B.4 / `L_Rivers_Office` | the phone rings → reset to the RV7B.4 checkpoint, back at the desk |

One new state machine, same shape as `PortalSurge` / `BreachRun`:

- **`TermiteWatch`** (Gombe mound): watch → hold → move. Move before
  the hold and hold before the watch are refused; `spotted()` resets
  to watch, resets +1. The other two pieces are pure event lists, like
  `bridge_van` — no machine needed.

The validator now checks camera rails and set-piece beats against the
intro + Josh + trials + historic + rivers bounds/beat tables
(previously intro + Josh + trials only — a historic or Rivers piece
would have failed as "unknown map" / "unknown beat"), and plays all
three new pieces plus the TermiteWatch offline.

Design-stage consequence, measured live: each new sequence is 4 shots,
so the design mock grows 137 → 161 actors (88 dressing + 73 cameras),
which outgrew the 150 budget — budget raised to 200 (hub precedent).
The `_qa_audit_11` live re-run guards this pin.

## What still needs the laptop

- Build all 17 sequences in the editor (`ET.build_cinematics()`),
  create the 17 MRQ presets from the specs, render each Draft, and
  judge framing / focus / lighting in the renders (QA cases CN2-01–CN2-06).
- Build the 3 new pieces in PIE with their camera rails, Chaos
  destruction geometry for the mound / archive door / desk, and the
  CineCameraActors on the rails (QA cases SP3-01–SP3-03).
- No Unreal Editor run, PIE, MRQ render, or in-engine screenshot
  exists for any of this — data + validators only, as before.


## Cinematics deepening 3 — 6 new sequences + 3 new set pieces (Nov 22, 2026)

Sprint 2 of the fifth 10, keeping the detail/visuals focus. The first
two deepenings covered ch. 2, 6b, 9, 12, 14, 17, the five H21–H25
historic arrivals, and RV7's ledger. This one covers what neither
reached: the Trial 1 arrival itself, the hub after the first ripple,
a second Rivers interlude, the first H26–H30 historic arrival, a
Josh chapter moment, and the epilogue morning.

## The six new sequences

All in `cinematics.SEQUENCES` (23 total now). Shot rules are the
same as before (validator-enforced): shots contiguous from frame 0,
every camera and target inside the map bounds, focal 14–200 mm,
f-stop 1.2–16, moves static / dolly / crane / arc / handheld. Each
sequence also has a `CINE_META` entry (music cue from
`audio.MUSIC_CUES`, narration subtitle beat from
`accessibility.NARRATION` — 10 new captions were added for this
pass, narration total 31 → 41, subtitled beats 238 → 246; J08.5 and
RV5B.3 are the sixth and seventh beats that carry both a dialogue
line and a narration caption) and an MRQ preset spec in
`cinematics.MRQ_PRESET_SPECS`.

| Sequence | Ch / beat | Map | Frames / shots | Music cue | Subtitle beat |
|---|---|---|---|---|---|
| `LS_Trial1_Arrival` | 6 / B01 | `L_Trial1_Riverside2008` | 384 / 4 | trial1 | B01 |
| `LS_Hub_Ferry` | 7 / Q_S1_FERRY.B1 | `L_Hub_Lakemont` | 384 / 4 | hope | Q_S1_FERRY.B1 |
| `LS_Rivers_Crackdown` | 16 / RV5B.3 | `L_Rivers_Office` | 384 / 4 | rivers | RV5B.3 |
| `LS_Historic_Alexandria` | 13b / H26B.1 | `L_Historic_Alexandria300` | 384 / 4 | euclid | H26B.1 |
| `LS_Josh_Unit14` | 8 / J08.5 | `L_Josh_Riverside` | 384 / 4 | confrontation | J08.5 |
| `LS_Epilogue_Morning` | E / JE.9 | `L_Josh_Riverside` | 384 / 4 | epilogue | JE.9 |

Shot lists:

- **Trial 1 Arrival** — portal crane, alley dolly, suits (50 mm, Josh),
  caps dolly. The portal dies behind them; the cover is three guys
  in an alley. Trial 1 bounds are the measured extent of its
  triggers/checkpoints (x -2640..2150, y -1440..3650), rounded out
  to (-2700, 2200, -1500, 3700) in the validators — Trial 1 has no
  MAP_BOUNDS table of its own.
- **Hub Ferry** — pier crane, river dolly, Ferryman (85 mm), crossing
  dolly. The hub after the first ripple: the river is still there,
  the fare has changed.
- **Rivers Crackdown** — office crane, desk dolly, order (85 mm, Rivers),
  window. The sign-or-delay choice is gameplay (RV5B.3), not staged:
  the sequence holds on the order, never on the sweep, which is
  never staged, only signed.
- **Alexandria** — harbour crane, library dolly, proof (85 mm, Euclid),
  Elements. A proof, once written, is a target.
- **Unit 14** — street dolly, unit (50 mm, Josh), choice (85 mm, Josh),
  cold dolly. The first real choice as Unit 14 is gameplay (J08.5).
- **Epilogue Morning** — morning crane, street dolly, podium (85 mm,
  Josh), unveiling. The restored morning (S5), the same speech on
  the same podium — Josh's now. It never shows Miami and never
  decides Q1: the finale is behind him, the unveiling is the morning
  after. JE.9 is on `L_Josh_Riverside` (the epilogue walk map), not
  the gala map.

## The three new set pieces

All in `setpieces.PIECES` (13 total now) and `CAMERA_RAILS` (13 total).
Each new piece carries a `fail` field — the condition and the
checkpoint reset — which the validator requires. A fail never kills
the player: it resets to the piece's beat checkpoint.

| Piece | Beat / map | Fail state |
|---|---|---|
| `trial1_lock` | B06 / `L_Trial1_Riverside2008` | the lock jams → reset to the B06 checkpoint, the door stays shut |
| `hub_window` | Q_S4_WINDOW.B3 / `L_Hub_Lakemont` | the light goes out → reset to the Q_S4_WINDOW.B3 checkpoint, back at the ruined window |
| `alexandria_proof` | H26B.4 / `L_Historic_Alexandria300` | spotted by the Squad's agent → reset to the H26B.4 checkpoint, back behind the scroll shelf |

One new state machine, same shape as `PortalSurge` / `BreachRun` /
`TermiteWatch`:

- **`LockHold`** (Trial 1 lock): approach → pick → turn → open. Turn
  before the pick and open before the turn are refused; `jam()`
  resets to approach, resets +1. The other two pieces are pure event
  lists, like `bridge_van` — no machine needed. The hub window piece
  is looking only: Timeline Sight on the window, never a rescue,
  never a fixed point.

The validators now check camera rails and set-piece beats against
the intro + Josh + trials + historic + rivers + hub + Trial 1
bounds/beat tables (previously intro + Josh + trials + historic +
rivers only — a hub or Trial 1 piece would have failed as "unknown
map" / "unknown beat"), and play all three new pieces plus the
LockHold offline.

Design-stage consequence, measured live: each new sequence is 4
shots, so the design mock grows 161 → 185 actors (88 dressing + 97
cameras), still inside the 200 budget. The `_qa_audit_11` live
re-run guards this pin, and the `_qa_audit_12` sequence-string
checks are now dynamic (they read the live sequence count instead
of a "17 sequences" literal, so they cannot drift silently again).

## What still needs the laptop

- Build all 23 sequences in the editor (`ET.build_cinematics()`),
  create the 23 MRQ presets from the specs, render each Draft, and
  judge framing / focus / lighting in the renders (QA cases CN3-01–CN3-06).
- Build the 3 new pieces in PIE with their camera rails, Chaos
  destruction geometry for the door / window / shelf, and the
  CineCameraActors on the rails (QA cases SP4-01–SP4-03).
- No Unreal Editor run, PIE, MRQ render, or in-engine screenshot
  exists for any of this — data + validators only, as before.


## Cinematics deepening 4 — 6 new sequences + 3 new set pieces + continuity table (Nov 22, 2026)

Sprint 4 of the seventh 10. The first three deepenings covered ch. 2,
6, 6b, 7, 8, 9, 12, 14, 16, 17, the five H21–H25 historic arrivals,
the first H26–H30 historic arrival, RV5/RV7, and the epilogue morning.
This one covers what neither reached: the five H31–H35 historic holds
— the moments the game still showed only in text — and the hub's night
press run, the print-shop apprentice's quest.

## The six new sequences

All in `cinematics.SEQUENCES` (29 total now). Shot rules are the same
as before (validator-enforced): shots contiguous from frame 0, every
camera and target inside the map bounds, focal 14–200 mm, f-stop
1.2–16, moves static / dolly / crane / arc / handheld. Each sequence
also has a `CINE_META` entry (music cue from `audio.MUSIC_CUES` —
bell / edison / wrights / earhart / armstrong already existed for the
H31–H35 quests; surveillance for the press run — narration subtitle
beat from `accessibility.NARRATION` — 6 new captions were added for
this pass, narration total 41 → 47, subtitled beats 287 → 293; none
of the six beats is a dialogue beat, so the overlap stays 7) and an
MRQ preset spec in `cinematics.MRQ_PRESET_SPECS`.

| Sequence | Ch / beat | Map | Frames / shots | Music cue | Subtitle beat |
|---|---|---|---|---|---|
| `LS_Historic_Boston1876` | 13b / H31B.7 | `L_Historic_Boston1876` | 384 / 4 | bell | H31B.7 |
| `LS_Historic_MenloPark1879` | 13b / H32B.7 | `L_Historic_MenloPark1879` | 384 / 4 | edison | H32B.7 |
| `LS_Historic_KittyHawk1903` | 13b / H33B.7 | `L_Historic_KittyHawk1903` | 384 / 4 | wrights | H33B.7 |
| `LS_Historic_HarbourGrace1932` | 13b / H34B.7 | `L_Historic_HarbourGrace1932` | 384 / 4 | earhart | H34B.7 |
| `LS_Historic_Moon1969` | 13b / H35B.7 | `L_Historic_Moon1969` | 384 / 4 | armstrong | H35B.7 |
| `LS_Hub_PressRun` | 7 / Q_S3_APPRENTICE.B3 | `L_Hub_Lakemont` | 384 / 4 | surveillance | Q_S3_APPRENTICE.B3 |

Shot lists:

- **Boston 1876** — workshop crane, transmitter dolly, receiver
  (85 mm, Bell), call dolly. The first call going through is the hold
  itself (H31B.7) — gameplay, not staged: the sequence holds on the
  receiver while Bell finishes it.
- **Menlo Park 1879** — lab crane, bench dolly, bulb (85 mm, Edison),
  glow dolly. The bulb burning thirteen and a half hours is the hold
  itself (H32B.7).
- **Kitty Hawk 1903** — dunes crane, rail dolly, propeller (85 mm,
  Wright), liftoff crane. The Flyer leaving the ground is the hold
  itself (H33B.7).
- **Harbour Grace 1932** — field crane, Vega dolly, logbook (85 mm,
  Earhart), takeoff crane. The takeoff is the hold itself (H34B.7).
- **Moon 1969** — surface crane, Eagle dolly, ladder (85 mm,
  Armstrong), step dolly. The step is the hold itself (H35B.7). Lit
  by the sun only — no atmosphere, shadows black (graphics pass 10).
- **Press Run** — shop crane, press dolly, type (85 mm, Apprentice),
  van dolly. The night run is the hold itself (Q_S3_APPRENTICE.B3):
  Squad posters by day, FAR's by night. The van's search is never
  staged — the sequence holds on the press, never on the van.

## The three new set pieces

All in `setpieces.PIECES` (16 total now) and `CAMERA_RAILS` (16 total).
Each new piece carries a `fail` field — the condition and the
checkpoint reset — which the validator requires. A fail never kills
the player: it resets to the piece's beat checkpoint.

Unlike deepening 3, where each piece sat on a different beat from its
cinematic, these three share their cinematic's beat: the piece IS the
scripted moment inside the beat the cinematic frames (the liftoff is
the H33B.7 hold; the step is the H35B.7 hold; the press run is the
Q_S3_APPRENTICE.B3 hold). The validator pins that sharing, so a
future edit that moves one without the other fails.

| Piece | Beat / map | Fail state |
|---|---|---|
| `wright_liftoff` | H33B.7 / `L_Historic_KittyHawk1903` | the wind drops → reset to the H33B.7 checkpoint, back on the dunes |
| `moon_step` | H35B.7 / `L_Historic_Moon1969` | spotted by the Squad's agent → reset to the H35B.7 checkpoint, back behind the Eagle leg |
| `press_run` | Q_S3_APPRENTICE.B3 / `L_Hub_Lakemont` | the Squad van passes → reset to the Q_S3_APPRENTICE.B3 checkpoint, back at the type case |

No new state machine this pass — all three pieces are pure event
lists, like `bridge_van`. The press run's fail is the van passing,
not a search: the search itself is never staged, in the piece or in
the cinematic.

## The cinematic-continuity table

New module `cinematics_continuity.py` (`CONTINUITY` +
`validate_cinematics_continuity()`, wired into `echo_validate.py` as
`_cinematics_deep4`). For each of the 6 new sequences: which earlier
sequence it follows, what it assumes the player has already seen,
and which quest it belongs to.

The rule the validator enforces: a "follows" reference must be an
older sequence id that actually exists, and its beat must be on the
main campaign walk (the 214-beat walk) — what the player has
necessarily played. A sequence from a side quest can never be a
follows reference, because the player may never have played that
quest. So the five H31–H35 arrivals all follow `LS_Trial1_Arrival`
(B01, ch. 6 — the first jump the player ever makes), and the press
run follows `LS_FAR_Bridge` (J12.1, ch. 12 — the night the player
meets FAR). The table also asserts its own premise: each new
sequence's own beat is NOT on the walk (all six are side content),
and no follows reference is itself a new sequence. Nothing about a
sequence's own figure or quest is assumed known — the beat introduces
it. No sequence here shows Miami or decides Q1.

Design-stage consequence, measured live: each new sequence is 4
shots, so the design mock grows 185 → 209 actors (88 dressing + 121
cameras), which outgrew the 200 budget — budget raised to 250 (hub
precedent). The `_cinematics_deep4` section pins the dressing count,
the camera count, and the budget live, so a future sprint that adds
shots must move all three.

## What still needs the laptop

- Build all 29 sequences in the editor (`ET.build_cinematics()`),
  create the 29 MRQ presets from the specs, render each Draft, and
  judge framing / focus / lighting in the renders (QA cases CN4-01–CN4-06).
- Build the 3 new pieces in PIE with their camera rails, Chaos
  destruction geometry for the Flyer / Eagle leg / press, and the
  CineCameraActors on the rails (QA cases SP5-01–SP5-03).
- No Unreal Editor run, PIE, MRQ render, or in-engine screenshot
  exists for any of this — data + validators only, as before.
