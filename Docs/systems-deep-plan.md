# ECHO — Systems deepening plan (Sprint 5, Nov 21, 2026)

Combat, traversal, set pieces, audio, and menu/UI depth — built on the
systems that already exist (`combat.py`, `traversal.py`, `setpieces.py`,
`audio.py`, `menus.py`, `accessibility.py`), without editing any of
them. Everything here is pure Python + data. No `.uasset` was edited,
nothing ran in Unreal here, and nothing here decides anything Hunter
has not decided (T1_LOOK stays "night", design-doc Q1–Q10 open, Miami
High name untouched, save-Ava/Isabella branching untouched).

## 1. What was built

New files only (nothing else touched):

| File | What it is |
|---|---|
| `Content/Python/echo_kit/systems_deep.py` | The data + logic: 10 combat encounters, 7 traversal routes, 5 set pieces + 2 camera rails, 13 audio entries, 7 VO bark placeholders, 10 chapter-select rules, 6 journal field notes, subtitles + 2 flash events + difficulty notes. `register()` merges the safe tables into the shared systems. `validate_systems_deep()` is the module's own offline check. |
| `Content/Python/echo_kit/systems_deep_validate.py` | Standalone validator for Sprint 5 only. Exit 0, prints counts. |
| `Docs/systems-deep-plan.md` | This file. |

Validator result (this sprint only — it does NOT run `echo_validate.py`;
the parent agent is reconciling sibling tranches in the same tree):

```
counts: 10 encounters, 7 routes, 5 set pieces, 2 rails, 5 music cues,
5 SFX, 3 ambience variations, 5 VO beats (7 lines), 10 chapter rules,
6 journal notes, 7 subtitles, 2 flash events
PASSED
```

Run it: `python3 Content/Python/echo_kit/systems_deep_validate.py`
(or `python3 -m echo_kit.systems_deep_validate` from `Content/Python/`).

## 2. Combat variety — 10 encounters (CE_*)

Variants of fights that already exist in the beat charts, not new
chapters and not new story outcomes. Each names a real beat on its own
map; the validator checks that.

| Encounter | Beat / chapter | Kind | What is new |
|---|---|---|---|
| CE_market_crossing | J9B.1a / 9b | stealth | Second patrol lane (market guard, opposite direction) + a droppable crate (noise +25, trip-level) |
| CE_far_yard_holdout | J13.1 / 13 | firefight (josh) | Holdout: hold the yard door for the 60 s burn, waves [2] / [3] / [3,2], smoke cover |
| CE_campus_hall_clear | J15.3 / 15 | stealth | Timed: Ava's clear-calls in windows (12 s / 8 s / 6 s clear, 4 s hold); second guard on Hard |
| CE_spider_upper_sweep | J16.1a / 16 | spider | Second cross-sweeping beam on Hard; ceiling panel drops halfway (noise +25, spider looks at it) |
| CE_elevator_long_ride | J16.2 / 16 | elevator | The long ride: waves [2,2] / [2,3,2] / [2,3,3,2]; car stalls between floors on Standard+ |
| CE_miami_alley_watch | J18.3 / 18 | stealth | Second guard at the alley mouth; rain masks footsteps (−10 suspicion while it pours) |
| CE_trial2_smoke_hall | T2B.10 / 6b | firefight (rivers) | Smoke-blinded accomplice on Hard who fires at sound, not sight |
| CE_trial3_garage_escape | T3B.9 / 6c | stealth → firefight | If seen, the exit becomes a firefight ([1] / [2] / [2,1]) — no hiding after |
| CE_kyoto_inn_corridor | H3B.6 / H3 | stealth | Second guard at the stair; a paper door slid too fast is glass-level noise (+40) |
| CE_chicago_raid_aftermath | A4B.2 / A4 | stealth | Beat cop outside (sight cone through the broken window); floorboard creak (+25) |

Difficulty tuning is computed, not hand-written: `tuned(id, difficulty)`
applies `accessibility.DIFFICULTY` multipliers to the base tunables in
`combat.py`, so a difficulty change never edits a tunable. Verified
monotonic in the validator (Story < Standard < Hard for suspicion and
detection range; Story > Standard > Hard for ammo and spider sweep;
waves non-decreasing):

- suspicion 27 / 45 / 63 %/s
- ammo (base 6): 12 / 6 / 4
- spider sweep: 12 / 8 / 6 s
- detection range: 1600 / 2000 / 2200 cm
- waves: holdout [2] / [3] / [3,2]; elevator [2,2] / [2,3,2] / [2,3,3,2]

## 3. Traversal variety — 7 routes (RT_*)

Same shape as `traversal.ROUTES`: nodes are
`(label, (x, y, z), kind, grip_cost, height_delta_cm)`, node 0 is always
a checkpoint, a slip resets to the last checkpoint with grip refilled —
never a death. One new node kind: **squeeze** (a low gap, crawled
through — a shimmy variant). One new hazard: **smoke** (+1 grip/s drain
on the Trial 2 stairwell), distinct from the girder's under-fire drain
(`traversal.py` reserves `under_fire` for the girder only, and no deep
route sets it).

| Route | Map | Beats / chapter | Notes |
|---|---|---|---|
| RT_hub_fire_escape | L_Hub_Lakemont | hub, Riverside | The hub's own climb (bodega block fire escape); teaches grip between chapters |
| RT_campus_roof_run | L_Josh_Campus | ch. 15 | Roofs to the guard room; balance beam, tarp slide |
| RT_sewer_pipe_low | L_Josh_Sewers | ch. 14 | Low pipe over the flooded stretch — the squeeze kind debuts here |
| RT_miami_rooftops | L_Miami1989 | ch. 18 | Rooftops while the Commander questions the cashier below; billboard slide |
| RT_historic_wall_luoyang | L_Historic_China105 | H1 | City wall around the gate guards; parapet balance, tower-gap jump |
| RT_trial2_stairwell | L_Trial2_Riverside1978 | ch. 6b | Burning stairwell, smoke hazard; checkpoints are the landings |
| RT_chicago_alley_gap | L_Anchor_Chicago1900s | A4 | Squeeze the boarded gap, crates, beam to the yard — the way out the raid missed |

`DeepTraversalRun` subclasses `traversal.TraversalRun` (same
advance / slip / status) and adds the smoke drain in `tick()`. All
nodes were checked in-bounds against each map's own bounds dict (the
hub's bounds are the district span from `hub_levels.DISTRICTS`,
−3000..3000).

## 4. Set-piece variety — 5 pieces (SP_*) + 2 rails

Same shape as `setpieces.PIECES`: timed `[t, label, kind, detail]`
events, kinds from `setpieces.EVENT_KINDS`. Slow motion is a director
time scale (0.2–0.25 for 1.5–2 s), not a player power.

| Piece | Beat | What happens |
|---|---|---|
| SP_market_collapse | J9B.2 | Market stall collapses as the patrol passes; chase camera on `market_collapse_cam`; crowd noise swallows the crash |
| SP_far_yard_breach | J13.1 | Door breach in slow motion, muzzle light, yard floods die, holdout starts in the dark |
| SP_spider_ceiling_drop | J16.1a | Ceiling panel drops mid-sweep; spider turns to it; slow motion on the fall |
| SP_miami_rain_chase | J18.2 | Rain chase, camera on `miami_rain_cam`, thunder light, rain bed over the footsteps |
| SP_trial2_fire_flashover | T2B.6a | Flashover in the hall; slow motion as the ceiling goes, then smoke swallows the light |

## 5. Audio variety — 13 entries + 7 VO lines

- **Music (5):** `market_tension` (J9B.1a→J9B.2, 96 bpm, low strings),
  `holdout` (J13.1→J13.1a, 132 bpm, percussion), `spider_upper`
  (J16.1a→J16.2, 40 bpm, silence + one note per sweep, a semitone
  higher than the hall cue), `miami_rain` (J18.2→J18.2a, 84 bpm, warm
  over the rain bed), `historic_wall` (H3B.6→H3B.7, 60 bpm, spare
  plucked strings). Every cue ducks −12 dB while a choice is open,
  −6 dB while a line plays (`audio.MIX_DUCKING`).
- **SFX (5):** `crate_drop` (noise +25), `smoke_cough` (two coughs in
  a row is +25), `slide_scrape`, `balance_wobble` (creak when grip
  drops below 30 — the warning before a slip), `squeeze_scrape`.
- **Ambience variations (3):** `S2_market` (S2 bed from inside the
  crowd), `H1_wall_dawn` (S0 bed with everything modern taken out),
  `A1900_alley` (A1900 bed from behind the flat).
- **VO placeholders (7 lines, 5 beats):** Dylan in the market and the
  yard, Ava's hall calls, Charlie above the spider, Tyler in the
  smoke. Same shape as `audio.vo_lines()`; status on every line is
  "placeholder — no recording yet". No recording exists.

## 6. Menu / UI depth

- **Chapter select:** no new chapters — `game_state.CHAPTER_MAP` does
  not move. `CHAPTER_SELECT_DEEP` gives one unlock rule per encounter:
  replayable once its chapter is unlocked (`menus.chapter_unlocked`)
  AND its unlock beat is in the save's finished beats. The H3 and A4
  encounters unlock in their own directors (historic / anchors are not
  in `CHAPTER_MAP`), not in chapter select — the rules say so.
- **Journal viewer:** 6 new "field note" entries (`fieldnote_*`
  flags) — a NEW tab in `WBP_Journal`, not a change to the 12 Echoes /
  10 Ledger pages / 8 Rivers journals. Unfound notes show "???", like
  the rest of the journal.
- **Accessibility:** subtitles for all 7 bark lines (speaker name
  always printed — colour is decoration, never information); 2 new
  flash events, each with a reduced version (`firelight_pulse` →
  "steady warm light, no pulse"; `spider_beam_sweep` → "a static dim
  line, no sweep"; nothing strobes, max 1 per 3 s); difficulty notes
  for 5 encounters, in the player's words, for the settings /
  how-to-play screen.

## 7. Merge / wiring instructions (for the parent / laptop pass)

`systems_deep.register()` already does the safe merges, idempotently,
and the validator proves it (a second `register()` changes nothing):

```python
from echo_kit import systems_deep
systems_deep.register()
# traversal.ROUTES += 7 deep routes; traversal.KINDS += ("squeeze",)
# setpieces.PIECES += 5 pieces; setpieces.CAMERA_RAILS += 2 rails
# audio.MUSIC_CUES += 5; audio.SFX_EVENTS += 5; audio.AMBIENCE += 3
# audio.VO_DEEP attached (see below — vo_lines() is a function)
```

Three merges still need a one-line edit each in the shared files
(nothing was edited here — this sprint creates new files only):

1. **VO (`audio.py`, `vo_lines()`):** add a 9th source loop over the
   attached table, next to the existing 8:
   ```python
   for beat, lines in VO_DEEP.items():
       out.setdefault(beat, []).extend(lines)
   ```
   (`VO_DEEP` is attached to the `audio` module by `register()`; or
   import it directly: `from .systems_deep import VO_DEEP`.)
2. **Journal (`menus.py`, `journal_pages()`):** add a 6th section
   reading `JOURNAL_DEEP` — found = `gs.flags` contains
   `fieldnote_<id>`, unfound shows "???". Flags are set when the
   unlock beat finishes (the directors set collectible flags today;
   the same hook sets these).
3. **Chapter select replay (`menus.py`, `chapter_select_entries()` /
   the replay entry point):** when a chapter row is opened, consult
   `CHAPTER_SELECT_DEEP` for that chapter and list its encounters
   whose `unlock_beat` is in `gs.beats`; picking one starts the
   encounter's beat through its own director. No change to the chapter
   list itself.

The directors do not yet start these encounters: a `traversal:` beat
creates a `TraversalRun` today — a deep-route beat should create a
`DeepTraversalRun` instead (same console path, `D.climb()`), and a
combat beat should be able to take its waves/ammo from
`tuned(encounter_id, gs.difficulty)` instead of the beat's defaults.
That is a director edit, not a data edit — listed under "still needs
Hunter" below.

## 8. What is playable in theory vs what still needs Hunter in Unreal

**Playable in theory (data + directors, offline-validated):** every
encounter's tuning (suspicion / ammo / waves / spider sweep per
difficulty), every route's nodes / grip costs / checkpoints / slip
resets (including the smoke drain), every set piece's event timing,
every audio cue's trigger / end beats and ducking, the chapter-select
unlock rules, the journal flags, the subtitle / flash / difficulty
notes. The validator is the arbiter — it checks all of it without the
editor.

**Still needs Hunter on his laptop (Unreal Editor, not done here):**
- The 3 one-line merges in §7, then the director hook: deep-route
  beats create a `DeepTraversalRun`; combat beats read
  `tuned()` for their waves/ammo.
- Weapon / spider / elevator assets (same blocker as `combat.py` —
  the encounters are timing/state logic, not art).
- Climb / balance / slide / squeeze animations + ledge/grab volumes
  on the new route props (hub fire escape, campus roofs, sewer pipe,
  Miami billboards, Luoyang wall, Trial 2 stairwell, Chicago alley).
- The 2 new camera rails as Level Sequences (`LS_Market_Collapse`,
  `LS_Miami_Rain_Chase` — shot lists not written here; the rails are
  the camera data).
- Importing the 5 music cues / 5 SFX / 3 ambience variations into the
  6 audio Blueprints; recording the 7 bark lines.
- Building the journal "field notes" tab in `WBP_Journal` and the
  chapter-select replay rows.
- Playtesting the tuned values in PIE: suspicion 27/45/63, the
  holdout's ammo economy (4 rounds on Hard), the spider's second beam,
  the elevator's 4th wave. The numbers are the design; the feel is
  untested until then.
- Push + playtest (all commits local only, as ever).

## 9. What this sprint could NOT do

- **No in-editor verification.** No Unreal Editor run, no PIE session,
  no in-engine screenshots — this VM cannot run Unreal. The validator
  passing is not a playtest.
- **No shared-file edits.** By the sprint's rules, `dialogue.py`,
  `puzzles.py`, `patrols.py`, `lighting.py`, `time_travel.py`,
  `audio.py`, `menus.py`, `josh_runtime.py` and the beat tables were
  not touched — so the VO merge, the journal tab, the chapter-select
  replay rows, and the director hooks in §7 are instructions, not
  done work.
- **No new dialogue beats or puzzles.** The bark lines are VO
  placeholders on existing beats, not new `DIALOGUE` entries — the
  encounters add combat / traversal / set-piece variety, not new
  choices. (The convoy choice stays the game's first real branch;
  nothing here adds a second.)
- **No new chapters, maps, or fixed points.** Every encounter, route,
  piece, cue, and rule references an existing beat / map / chapter.
  The Khan rule is untouched; no child killing, no school gunfight,
  no Germany 1939.
- **No `echo_validate.py` run.** Deliberate: the parent agent is
  reconciling sibling tranches in the same tree, so this sprint's
  validator reports Sprint 5 only. The whole-tree check is the
  parent's job once the tree settles.
