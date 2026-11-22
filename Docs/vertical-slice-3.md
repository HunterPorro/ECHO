# ECHO — Vertical slice 3: the Miami 1989 finale + epilogue walk (Nov 21, 2026)

The third path Hunter plays on his laptop. It starts at chapter 17,
timeline S4 — played standalone, via chapter select — and runs
ch. 17–19 + E: the confrontation with Rivers, the portal jump to
1989 Miami, the library, the gala as Dr. Joshua, and the epilogue
walk, ending on the ending screen. **35 beats, 4 maps, 5 segments,
~38 minutes at a brisk pace (~48 if you read everything).**
Everything in this doc is validator-checked:
`vertical_slice_3.py` walks the whole path in data (dialogue, the
portal-date puzzle, the S4 → S5 ripple, the J19.4 close, the
EpilogueWalk, the ending screen) and `echo_validate.py` has a
`_slice3` section. Nothing here has been played in Unreal — there is
no Unreal Editor on this VM, no PIE run, no in-engine screenshot.
The slice is a demo plan plus a data walk, not a playtest result.

## Build it (one command, on Hunter's laptop)

```
ECHO_STAGES=slice3 python echo_build_all.py
```

That expands to `josh_level`, which builds all 5 Josh maps. The
slice plays on 3 of them plus the gala: `L_Josh_Campus` (ch. 17),
`L_Miami1989` (ch. 18–19), `L_Prologue_Gala` (ch. E, JE.1–JE.3,
already exists), `L_Josh_Riverside` (ch. E, JE.4–JE.9). Then, in the
editor:

1. Chapter-select to 17 (the slice starts cold at ch. 17 / S4 — it
   is NOT a continuation of slice 2, which ends at ch. 12 / S2a;
   ch. 12–16 are a separate playtest).
2. Arm the Josh director: `from echo_kit import josh_runtime as D; D.start()`
3. PIE on `L_Josh_Campus`. Play J17.1–J17.4.
4. When a chapter ends, the director tells you the next chapter and
   activates it (it no longer stalls after the last beat of a chapter;
   see slice 2's GAP-3). If the next chapter is on another map, load
   it and PIE again — the director resumes from the save.
5. After JE.3, load `L_Josh_Riverside` and arm the epilogue director:
   `from echo_kit import epilogue_runtime as D; D.start()` — the walk
   starts itself once the save is at chapter E (see "Gaps found").
6. After JE.9, the slice ends: the ending screen, with the lenses
   this save earned.

Console commands while playing: `D.status()`, `D.choose(1)`,
`D.skip()`, `D.pick("1992")`. The stealth beat (J18.3) resets to its
checkpoint on detection, never a death. J19.2's pick is recorded and
changes nothing yet.

## The path, in order

| # | Segment | Beats | Map | ~Min | What to judge |
|---|---|---|---|---|---|
| 1 | The Confrontation (ch. 17) | J17.1, J17.1a, J17.1b, J17.2, J17.2a, J17.2b, J17.3, J17.3a, J17.4 (9) | L_Josh_Campus | 9 | Rivers remembers — the bodega, Isabella, the cough, the speech she wrote. J17.2 is scripted (watch, no input) and J17.3 is the portal-date pick (1992 Jan 1, as written). Does the confrontation land as the argument the whole game was building to, or as two dialogue menus in a row? |
| 2 | Miami 1989 (ch. 18) | J18.1, J18.1a, J18.2, J18.2a, J18.3, J18.3a, J18.3b, J18.3c (8) | L_Miami1989 | 7 | No war, no patrols: the trio in 80s clothes they do not own yet, two grabs while Charlie distracts the cashier, Dylan finally telling it, the Commander questioning the cashier. J18.3c is Charlie, on the street after, telling Josh about the lighthouse keeper's daughter and her log — believe the lamp was lit, or say it never was. Does the breather hold after the confrontation, or does it drag before the library? |
| 3 | The Library (ch. 19) | J19.1, J19.1a, J19.2, J19.2a, J19.3, J19.3a, J19.4 (7) | L_Miami1989 | 9 | Ask two students, argue over young Rivers, run while firing sounds behind you, Charlie's last joke — then slow motion, one gunshot, black. The J19.2 pick is recorded and changes nothing yet (Q1 unresolved). Does the argument feel like a real choice, or like a menu that already knows the answer? |
| 4 | Home (ch. E, JE.1–JE.3) | JE.1, JE.1a, JE.1b, JE.2, JE.3 (5) | L_Prologue_Gala | 5 | Home, mom, the same line — "I am going to pick you up" — then the gala again, ten years later, the same speech as Dr. Joshua (JE.2, timed 10 s), and Ava: "I could tell." Does the reset feel earned, or like a victory lap? |
| 5 | The Epilogue Walk (ch. E, JE.4–JE.9) | JE.4, JE.5, JE.6, JE.7, JE.8, JE.9 (6) | L_Josh_Riverside | 8 | The bodega restored, the library remembering what you saved, the wall coming down, the memorial, the stranger who knows your face, the unveiling again. On a cold save the library is empty and the ending is only the Quiet Return — that is the honest outcome, not a bug. Does the walk feel like a homecoming, or like a checklist? |

Walked in data (`vertical_slice_3.walk_slice3()`): 35 beats, 17
dialogue picks, 1 puzzle solved (J17.3, pick '1992'), ripple
S4 → S5 (+25 headache), slice start (ch. 17 / S4 / headache 0) →
chapter E, timeline S5, headache 25, ending The Quiet Return (cold
save, 0 saved, 0 library lines). A seeded walk (all fifteen historic
saves + squad_knows_josh + the 1978 child + caravan + convoy) ends
with fifteen library lines and primary lens The Known Face.

## The cold save, and what it proves

Slice 3 plays cold on purpose: chapter select to 17, no flags, no
historic saves. That means JE.5's library is empty and the ending
screen earns only the Quiet Return. That is the honest outcome for
a save that skipped the historic quests — not a bug, and not a
reason to seed the demo save. The seeded walk in the validator
proves the other side: with the saves, JE.5 reads all ten lines,
JE.8 reads `squad_knows_josh`, and `ending_for()` earns Known Face
/ Remembered / Family / Supplies / Ambush. If Hunter wants the
demo save seeded, that is his call — the slice does not seed it.

## What is intentionally cut (do not judge the slice for these)

- Chapters 12–16 (FAR recruitment, anchors, historic quests, the sewer run, the campus fight) — the slice starts at ch. 17 via chapter select.
- Hub / `L_Hub_Lakemont` and its hub quests — separate playtest.
- Trials 2–7, anchors, historic quests, rescue anchors, Rivers interludes.
- Voice acting: VO is placeholders only (nothing recorded).
- Real NPC faces: mannequin placeholders with tags, no MetaHumans.
- Real brands: fictional only (Lakemont Ledger, Lucky Star Deli).
- GTA / RDR-style HUD: the slice uses the original torn-paper HUD only.
- Q1 (who fires in 1989) — unresolved by design, J19.4 ends on black.

## Gaps this slice found (fixed in this tranche)

**GAP-5 — the epilogue walk JE.4–JE.9 had no in-editor driver.**
The Josh director ends after JE.3 ("THE END. The campaign is
complete — the epilogue is yours.") and nothing ever started the
walk, so the last segment of the game could not be played in-editor
at all — `EpilogueWalk` existed only as a pure class in
`epilogue.py`. Fixed: new `epilogue_runtime.py`, a PIE Slate-tick
director on `L_Josh_Riverside` that walks `EpilogueWalk` in order
(objective beats on trigger entry, JE.8 via `D.choose()`), armed by
`init_unreal.py` (env `ECHO_EPILOGUE_DIRECTOR=0` to disable). It
refuses to start the walk unless the save is at chapter E with JE.3
complete, and says so plainly. The walk never changes the ending:
`ending_for()` is only read for the status line and the final screen.

## What the slice does NOT prove

- That any map loads, lights, or looks right in the editor (greybox
  only, no baked lighting, no Fab/Megascans dressing applied in-engine).
- That the director's trigger volumes line up with the greybox geometry
  (volumes are data; the mock run only counts them).
- That the ch. 17 → 18 → 19 → E chapter flow works through real editor
  sessions (the walk uses one in-memory save; QA cases VS3-02/VS3-03
  cover the real flow, including the GAP-5 fix).
- That 30 minutes is the real playtime — it is a beat-count estimate,
  not a playtest. The first real playthrough will be slower.
- That the Quiet Return is the right ending for a cold save — it is
  the deterministic outcome of `ending_for()`, not a design verdict.

## QA cases

Slice-specific cases are VS3-01–VS3-12 in `Docs/qa-playtest.md`. All
NOT RUN — every one needs the editor. Side-deepening cases are
SC-01–SC-03 in the same file.
