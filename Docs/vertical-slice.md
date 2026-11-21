# ECHO — Vertical slice: the first ~30 minutes (Nov 21, 2026)

The one path Hunter plays first on his laptop. Gala → robbery → funeral
→ lab → Trial 1 start → Trial 1 snap-back. **53 beats, 33 intro + 20
Trial 1, 6 maps, 9 segments, ~30 minutes at a brisk pace (~35–40 if
you read everything and explore).** Everything in this doc is
validator-checked: `vertical_slice.py` walks the whole path in data
(dialogue, puzzles, handoffs, snap-back) and `echo_validate.py` has a
`_slice` section. Nothing here has been played in Unreal — there is no
Unreal Editor on this VM, no PIE run, no in-engine screenshot. The
slice is a demo plan plus a data walk, not a playtest result.

## Build it (one command, on Hunter's laptop)

```
ECHO_STAGES=slice python echo_build_all.py
```

That builds the 4 intro maps + the whole Trial 1 set. The gala
(`L_Prologue_Gala`) already exists in the project — it is built by the
`all` stage, not by `slice`. Then, in the editor:

1. Arm the intro director: `from echo_kit import intro_runtime as D; D.start()`
2. PIE on `L_Prologue_Gala`. Play P01–P05.
3. When a segment ends, the director tells you which map to load next
   (it waits — it no longer ends the intro at the end of the gala; see
   "Gaps found" below). Load it, PIE again, keep playing.
4. After S04 (the portal), load `L_Trial1_Riverside2008`, arm the Trial 1
   director (`from echo_kit import trial1_runtime as D; D.start()`), play
   B01–B12a.
5. B12a ends the slice: chapter 7, timeline S1, `trial1_complete`.
   Load `L_Hub_Lakemont` next — that is a separate playtest, not the slice.

Console commands while playing: `D.status()`, `D.choose(1)`,
`D.skip()`, `D.link("cctv_alley", "grey_coat")`,
`D.place(1)`, `D.pick("cortaz")`. Timed beats auto-pick on deadline.

## The path, in order

| # | Segment | Beats | Map | ~Min | What to judge |
|---|---|---|---|---|---|
| 1 | The Unveiling (ch. P) | P01, P01a, P02, P02a, P03, P04, P05 (7) | L_Prologue_Gala | 4 | Does the gala feel like a real event — crowd, applause, the Echo reveal — or a grey room with a car in it? P02 is the first timed choice (10 s): does the default pick feel fair when the timer expires? |
| 2 | The Ride Home (ch. 1) | I01, I01a, I02, I02a, I03 (5) | L_Intro_RiversHome | 4 | The limo ride and the driver's warning (I01a) set the dread. I03 is a scripted loss — Isabella's death is a fixed point, no choice is offered. Does that land as story, or does it feel like the game took the controls away? |
| 3 | The Funeral and the Board (ch. 2) | R01, R01a, R02, R02a, R03, R03a (6) | L_Intro_Funeral | 5 | The rainy funeral (11 AM, `LS_Intro_Funeral`) and the investigation board (R03: link 3 CCTV stills to suspects). Is the board readable, and do wrong links teach rather than punish? |
| 4 | The Algorithm (ch. 3) | A01, A02, A02a, A03, A04 (5) | L_Intro_KillersHouse | 4 | The night drive (walk fallback — see "Cut") and the killers' house. Does the player understand what Rivers is becoming before he does it? |
| 5 | Paper (ch. 4) | T01, T02, T02a, T03, T03a (5) | L_Intro_RiversHome | 4 | The formula puzzle (T02: place 3 equations in order) and the Witmore conversation (T03, timed 15 s). Is the puzzle solvable from the whiteboard alone, without the hint? |
| 6 | Project Isabella (ch. 5) | S01, S01a, S02, S03, S04 (5) | L_Intro_Lab | 4 | Building the lab and picking the test target (S03: one file is right). S04 is the portal: does the handoff to Trial 1 feel like stepping through, and does the shared save survive the map load? |
| 7 | Trial 1 — Arrival (ch. 6) | B01, B01a, B02, B02a, B03, B03a, B04, B04a, B05, B05a (10) | L_Trial1_Riverside2008 | 3 | 2008 Riverside at night: the El overhead, the beat cop (B03a: nod or look away — the Lucky Star reads the flag), the boy waving (B04a). Does the street feel lived-in, or like a corridor? |
| 8 | Trial 1 — The Apartment (ch. 6) | B06, B07, B07a, B08, B08a, B09, B10 (7) | L_Trial1_Riverside2008 | 3 | Lockpick (B06, hold 3 s), the stairwell (B07a, no running), the photograph deduction (B08a: link 3 kept objects), then the two staged beats: B09 Tyler slips in, one suppressed shot, "CLEAR."; B10 John opens the gas, match, candle. Do the staged beats read as a plan, not a cutscene? |
| 9 | Trial 1 — Snap-back (ch. 6 → 7) | B11, B12, B12a (3) | L_Trial1_Riverside2008 | 2 | B11 is the whole game in one beat: the snap-back, the ripple log, headache +25, S0 → S1. B12 walks to the Lucky Star and B12a reads the changed front page. Does the player FEEL the world change, or only read about it? |

Walked in data (`vertical_slice.walk_slice()`): 53 beats, 12 dialogue
picks, 6 puzzles solved (R03, R03a, T02, T02a, S03, B08a), fresh save P/S0 →
chapter 7, timeline S1, headache 25, flags `intro_complete` +
`trial1_complete`.

## What is intentionally cut (do not judge the slice for these)

- Hub / `L_Hub_Lakemont` and all 32 hub quests — playtest after the slice.
- Trials 2–7, Josh arc, anchors, historic quests, rescue anchors, Rivers interludes.
- Side labs and FAR missions beyond what the slice teaches.
- Voice acting: VO is placeholders only (134 beats scripted, nothing recorded).
- A01 / getaway driving: walk fallback until `BP_RiversCar` / `BP_GetawayCar` exist.
- Real NPC faces: mannequin placeholders with tags, no MetaHumans.
- Real brands: fictional only (Lakemont Ledger, Lucky Star Deli) — the
  mockups' Budweiser / Chicago Tribune signage must not ship.
- GTA / RDR-style HUD: the slice uses the original torn-paper HUD only.
- The funeral cinematic is a Draft MRQ render, not a real-time cutscene.
- Harvard / Witmore is a dialogue room, not a campus map.
- B09 / B10 are staged NPC actions, not player combat — there is no
  weapon Blueprint yet.
- The ripple is a material-parameter wave + log lines, not a rebuilt
  street: the S1 street is the same greybox with different props and a
  different front page (`state_diffs.py`).

## Gaps this slice found (fixed in this tranche)

**GAP-1 — the intro ended at the end of the gala.** The intro
director's `_complete()` skipped every beat whose map was not the
current map, so after P05 it walked past all 26 home / funeral /
killers / lab beats and printed INTRO COMPLETE. The slice as built
could not be played past the gala in one session — the player had to
re-arm the director by hand on each new map. Fixed in
`intro_runtime.py`: the director now sets `STATE["waiting"]` to the
next beat's map and resumes when the player loads it
(`D.status()` reports "waiting for L_Intro_RiversHome" while it waits).

**GAP-2 — B11 never added the headache.** Trial 1's snap-back advanced
the timeline S0 → S1 but never called `add_headache`, so the +25 the
ripple contract (and QA case T1-11) promises never happened.
Fixed in `trial1_runtime.py`: `_tick_shift` now calls
`gs.add_headache(TR.RIPPLE_HEADACHE)` after `advance_timeline("S1")`,
mirroring `timeline_runtime.begin_ripple()`.

## What the slice does NOT prove

- That any map loads, lights, or looks right in the editor (greybox
  only, no baked lighting, no Fab/Megascans dressing applied in-engine).
- That the director's trigger volumes line up with the greybox geometry
  (volumes are data; the mock run only counts them).
- That the S04 → Trial 1 save round-trips through a real editor
  session (the walk uses one in-memory save; QA case VS-06 covers the
  real round-trip).
- That 30 minutes is the real playtime — it is a beat-count estimate,
  not a playtest. The first real playthrough will be slower.
- Night vs 11 AM for Trial 1 (`T1_LOOK` stays `"night"`): the script
  says 11 AM. That is Hunter's call, not a slice fix (QA case T1-13).

## QA cases

Slice-specific cases are VS-01–VS-12 in `Docs/qa-playtest.md`. All
NOT RUN — every one needs the editor.
