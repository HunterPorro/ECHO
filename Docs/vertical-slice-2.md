# ECHO — Vertical slice 2: the Josh arc first hour (Nov 21, 2026)

The second path Hunter plays on his laptop. It starts where slice 1
ends (chapter 7, timeline S1, headache +25 from the B11 snap-back)
and runs ch. 7–11b — Josh wakes up remembering the original timeline,
the Death Squad interludes, recruiting his friends, the Code Red
Convoy, the sewer rehearsal, and the Severed Line — ending with
chapter 12 (FAR recruitment) unlocked, not played. **67 beats, 2
maps, 7 segments, ~59 minutes at a brisk pace (~66–72 if you read
everything and explore).** Everything in this doc is
validator-checked: `vertical_slice_2.py` walks the whole path in data
(dialogue, puzzles, both live ripples, the close) and
`echo_validate.py` has a `_slice2` section. Nothing here has been
played in Unreal — there is no Unreal Editor on this VM, no PIE run,
no in-engine screenshot. The slice is a demo plan plus a data walk,
not a playtest result.

## Build it (one command, on Hunter's laptop)

```
ECHO_STAGES=slice2 python echo_build_all.py
```

That expands to `josh_level`, which builds all 5 Josh maps. The
slice plays on 2 of them: `L_Josh_Riverside` (ch. 7, 8, 9, 9b, 10,
11b) and `L_Josh_Sewers` (ch. 11). Then, in the editor:

1. Arm the Josh director: `from echo_kit import josh_runtime as D; D.start()`
2. PIE on `L_Josh_Riverside`. Play J07.1–J07.5.
3. When a chapter ends, the director tells you the next chapter and
   activates it (it no longer stalls after the last beat of a chapter;
   see "Gaps found" below). If the next chapter is on the other map,
   load it and PIE again — the director resumes from the save.
4. After J11B.7, the slice ends: chapter 12, timeline S2a.
   Load `L_Josh_FAR` next — FAR recruitment is a separate playtest,
   not the slice.

Console commands while playing: `D.status()`, `D.choose(1)`,
`D.skip()`, `D.link("chalk_bodega", "rivers")`, `D.place(1)`,
`D.fire(True)`, `D.duck()`, `D.breath(True)`, `D.climb()`,
`D.ram()`, `D.defib()`, `D.heli()`. The staged combat beats
(J08.1, J08.7, J10.2, J10.4, J10.6) are fought with `D.fire()`;
the stealth beats reset to their checkpoint on detection, never a death.

## The path, in order

| # | Segment | Beats | Map | ~Min | What to judge |
|---|---|---|---|---|---|
| 1 | Wake Up (ch. 7) | J07.1, J07.1a, J07.2, J07.2a, J07.3, J07.3a, J07.4, J07.4a, J07.5, J07.5a (10) | L_Josh_Riverside | 9 | Josh wakes up remembering a timeline nobody else does — Dad alive, the photos, the chair. J07.5 is the first LIVE ripple the player walks through (S1 → S2, 12 s, +25 headache). Does the street changing around him feel like the world breaking, or like a lighting change? |
| 2 | Death Squad Interludes (ch. 8) | J08.1, J08.2, J08.3, J08.4, J08.5, J08.5a, J08.6, J08.6a, J08.7, J08.8, J08.9, J08.9a (12) | L_Josh_Riverside | 9 | Played as Unit 14: the breach, the Khan flash (shown, never played — no input exists), Rivers waiting in the dark, the ambush that saves Isabella, the collapse back. Does playing the other side land as dread, or does it feel like a cutscene with a gun in it? |
| 3 | Recruiting Friends (ch. 9) | J09.1, J09.1a, J09.2, J09.3, J09.3a, J09.4, J09.4a, J09.4b, J09.4c (9) | L_Josh_Riverside | 9 | Memory persuasion: the birthday, the ice cream, the chalkboard deduction (J09.2: link 3 pieces of evidence). Ava half-remembers and it hurts (J09.3a, J09.4), and Charlie finds a radio still playing the old world (J09.4b). J09.4c is Charlie, by the river, asking whether the captain's river — not on the Squad's map — is a way out or a trap. Do the personal facts convince, or do they read as trivia? |
| 4 | The Survivors (ch. 9b) | J9B.1, J9B.1a, J9B.2, J9B.2a, J9B.3, J9B.3a, J9B.3b (7) | L_Josh_Riverside | 6 | Dylan's parents, the market crossing, the guide under the campus. A quiet chapter on purpose — does the breather hold, or does it drag after the convoy tease? |
| 5 | Code Red Convoy (ch. 10) | J10.1, J10.2, J10.3, J10.3a, J10.4, J10.5, J10.6, J10.7, J10.7a, J10.8, J10.8a, J10.8b (12) | L_Josh_Riverside | 10 | The chase: drive (or walk the route until BP_Convoy exists), the ram, the PIT in slow motion, the defib blur, the helicopter, Rivers waking. Does the set piece feel like a chase, or like a corridor with sirens? |
| 6 | The Sewer Rehearsal (ch. 11) | J11.1, J11.1a, J11.2, J11.2a, J11.2b, J11.2c, J11.3, J11.3a, J11.3b (9) | L_Josh_Sewers | 9 | The plan: place the 3 sewer steps (J11.1), link the 3 landmarks to their exits (J11.1a), rehearse the run twice, then the choice — protest now or FAR first. Are the two puzzles solvable from the map alone? |
| 7 | Severed Line (ch. 11b) | J11B.1–J11B.7a (8) | L_Josh_Riverside | 7 | The train, the second live ripple (S2 → S2a, the paper-tear wave running ahead of the train), the outside climb, the girder under fire, the station erasing behind you. The slice ends here — does the player want chapter 12, or is the hour enough? |

Walked in data (`vertical_slice_2.walk_slice2()`): 67 beats, 24
dialogue picks, 3 puzzles solved (J09.2, J11.1, J11.1a), ripples
S1 → S2 then S2 → S2a, slice 1's end state (ch. 7 / S1 / headache
25) → chapter 12, timeline S2a, headache 100 (the meter caps: 25
start + 20 sight holds + 25 + 25 ripples + 25 collapse = 120,
clamped to 100), flags `intro_complete` + `trial1_complete` kept.

## The headache meter maxes out in this slice

By J11B.7 the meter reads 100 — the cap. That is arithmetic, not a
bug: the slice packs two ripples (+50), the J08.9 collapse (+25),
and seven Timeline Sight holds (+20) into one hour on top of the
+25 the player arrives with. Nothing in the code reacts to 100 (the
meter only clamps), so reaching the cap has no gameplay consequence
today. If Hunter wants hitting 100 to mean something — a blackout,
a forced rest, a new sight — that is a design decision for him, not
a slice fix. QA case VS2-11 records it.

## What is intentionally cut (do not judge the slice for these)

- Chapter 12 (FAR recruitment) and everything after it — the slice ends with ch. 12 unlocked.
- Hub / `L_Hub_Lakemont` and its 32 hub quests — separate playtest.
- Trials 2–7, anchors, historic quests, rescue anchors, Rivers interludes.
- Ch. 15–16 combat (the combat-deep encounters there are validated by `combat_deep.py`, not by this slice).
- Voice acting: VO is placeholders only (nothing recorded).
- J10.1 / convoy driving: walk fallback until `BP_Convoy` exists.
- Real NPC faces: mannequin placeholders with tags, no MetaHumans.
- Real brands: fictional only (Lakemont Ledger, Lucky Star Deli).
- GTA / RDR-style HUD: the slice uses the original torn-paper HUD only.
- The station collapse is a scripted set piece, not a physics demolition.
- The rehearsal is simulated, not the real infiltration: the real sewer run is ch. 14.

## Gaps this slice found (fixed in this tranche)

**GAP-3 — the Josh director stalled after every chapter.** The
director's `_advance_chapter()` set `STATE["chapter"]` to the next
chapter and `STATE["beat"]` to `None`, but never updated
`gs.chapter` — so the save still said the OLD chapter, and on the
next map load `_reset()` re-activated the old chapter, found all its
beats done, and advanced into the same stall. Nothing ever activated
the next chapter, so the director sat idle after the last beat of
every chapter (same-map 7 → 8 as well as cross-map 10 → 11 and
11 → 11b) until the player typed `D.start_chapter()` in the console.
Fixed in `josh_runtime.py`: `_advance_chapter()` now calls
`gs.set_chapter(nxt)` and returns `_activate_chapter(w, nxt)`, so
same-map chapters flow straight into the next beat and cross-map
chapters survive the reload because the save now says the right
chapter. The "load that map" message is kept for cross-map moves
only; same-map moves just announce the next chapter.

**GAP-4 — J08.9 never added the headache.** The beat's mechanic
says "headache +25, you collapse (3 s)", but a plain "hold" beat
adds no headache in the director — only "sight" holds do (they add
the hold seconds). The collapse was free. Fixed in
`josh_runtime.py`: `_complete()` now calls
`gs.add_headache(TR.RIPPLE_HEADACHE)` for J08.9, the same value as
a ripple.

## What the slice does NOT prove

- That any map loads, lights, or looks right in the editor (greybox
  only, no baked lighting, no Fab/Megascans dressing applied in-engine).
- That the director's trigger volumes line up with the greybox geometry
  (volumes are data; the mock run only counts them).
- That the ch. 7 → 8 → 9 → 9b → 10 → 11 → 11b chapter flow works
  through real editor sessions (the walk uses one in-memory save;
  QA cases VS2-02/VS2-03/VS2-04 cover the real flow, including the
  GAP-3 fix).
- That 45 minutes is the real playtime — it is a beat-count estimate,
  not a playtest. The first real playthrough will be slower.
- That the headache cap at 100 should do something (see above).

## QA cases

Slice-specific cases are VS2-01–VS2-12 in `Docs/qa-playtest.md`. All
NOT RUN — every one needs the editor. Combat-deep cases are
CE-01–CE-08 in the same file.
