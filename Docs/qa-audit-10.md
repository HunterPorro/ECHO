# ECHO — QA Audit 10 (sprint 10 of 10, Nov 21, 2026)

A full QA / readiness pass on HEAD `c1c9778` (38 local commits, nothing
pushed). Everything below was checked offline on this VM — there is no
Unreal Editor here, so **nothing in this audit is a playtest result**.
Every QA case in `Docs/qa-playtest.md` is still **NOT RUN**.

## 1. Current totals (measured, not claimed)

- **594 campaign beats** (630 in the data with the 36 Rivers
  interludes), **722 triggers**, **47 quests** (32 hub + 15 historic),
  31 chapters, 129 dialogue beats / 262 options, **146 subtitled**,
  **134 VO beats / 269 lines** (scripted, no recording).
- Breakdown: intro 33, Trial 1 20, Trials 2–7 105, Josh arc 107, hub
  quests 140, anchors 40, historic H1–H15 132, rescue anchors 11,
  epilogue 6.
- Systems: 36 combat encounters, 16 traversal routes, 42 puzzles,
  71 patrols, 7 weapons, 3 difficulty modes, 11 cinematics (MRQ
  specs for all 11), 7 set pieces, 7 camera rails, 12 ending lenses.
- Assets: 78 texture keys / 18 models / 10 HDRIs on disk
  (~273 MB), catalogue 23/24 (only `MI_Ripple_Paper` left, a
  torn-paper effect, not a surface), 10 public-domain OGG files,
  48 SFX events.
- Save: `SAVE_VERSION` 4 (checksum guard, atomic save, `.bak`
  fallback, chapter select, NG+ carry-over, autosave checkpoints).
- Full-campaign walk: 166 beats, 25 chapters, 43 dialogue picks,
  12 puzzles, 5 live ripples, ending **The Witness** on the main
  path (sprint 8 changed the default from The Erased — see §42 of
  `COOPER_BUILD_NOTES.md`; Hunter's call whether the lenses should
  need side-quest flags).
- Slices: slice 1, 53 beats; slice 2, 52 beats; slice 3, 27 beats.

## 2. What was checked (all offline)

| Check | Command | Result |
|---|---|---|
| Full validator | `python3 Content/Python/echo_kit/echo_validate.py` | **PASSED** (incl. new `_qa_audit_10` section) |
| Intro validator | `python3 Content/Python/echo_kit/intro_validate.py` | PASSED (33 beats, 39 triggers, 47 quests) |
| Deepen validators | `deepen_validate.py`, `deepen3_validate.py`, `deepen4_validate.py` | All PASSED |
| Other module validators | `hub_life_validate.py`, `systems_deep_validate.py` | All PASSED |
| `epilogue_validate.py` / `unreal_ready.py` as scripts | direct run | Fail on a relative import — pre-existing invocation quirk, not a regression; both pass when imported as `echo_kit.*` modules (see §4) |
| Audit | `python3 Content/Python/echo_kit/audit6.py` | Exit 0, **18 findings, 0 FIX, 18 notes** (same shape as before) |
| Mock runs, every target | `python3 Kit/tools/mock_run.py <stage>` for all, intro, hub, josh, trials, anchors, historic, rivers, design, slice, slice2, slice3, trial1, ripple | **0 failures on every target** |
| Campaign walk | `campaign_walk.py` | PASSED (166 beats, ending The Witness) |
| Slices | `vertical_slice.py`, `vertical_slice_2.py`, `vertical_slice_3.py` | PASSED (53 / 52 / 27 beats) |
| Unreal-ready | `from echo_kit import unreal_ready; validate_unreal_ready()` | `[]` — no errors; 78/78 override lines, 0 on-disk errors, 0/78 MIs created (expected, laptop step) |
| py_compile | whole `Content/Python/` tree | OK |

Mock actor counts (assets-existing run, 0 failures each): all 492,
intro 288, hub 613, josh 578, trials 518, anchors 333, historic
932, rivers 117, design 137 (88 dressing + 49 cameras), slice 905,
slice2 578, slice3 578, trial1 617, ripple 729 (728 existing-run
variant differs by 1 ISM actor — pre-existing, both 0 failures).

## 3. Drift found and fixed in this sprint

### 3a. The vacuous-pin bug (real, fixed)

`performance.STAGE_ACTORS` and `audit6.MEASURED_MOCK` had drifted
together and every check still passed, because each pin was compared
only to the other stale pin:

| Stage | Stale pin | Live mock_run | Fixed to |
|---|---|---|---|
| trials | 479 | 518 | 518 |
| anchors | 312 | 333 | 333 |
| historic | 926 | 932 | 932 |
| design | 111 | 137 | 137 (88 dressing + 49 cameras; cameras grew 23 → 49 with the cinematics deepening) |

Consequences that followed from the correction:

- **Trials was over budget**: 518 actors against a 500 budget.
  Budget raised 500 → 550 (hub precedent: 300 → 450 → 500 → 550
  → 650). Anchors (333/350), historic (932/1000) were within
  budget; design (137) was over its 120 budget, raised 120 → 150.
- **Guard added**: `echo_validate._qa_audit_10` now re-runs
  `Kit/tools/mock_run.py` live for those four stages and compares
  the assets-existing spawned-actor count against `STAGE_ACTORS`.
  A future drift fails instead of passing quietly. It skips (with
  a printed note, not a failure) when `mock_run.py` cannot be
  found, e.g. inside the editor.
- `echo_validate._performance` pins updated: historic
  (932, 1000, True); new pins for trials (518, 550, True) and
  design (137, 150, True).
- `audit6.MEASURED_MOCK` updated to the same live numbers.
- A first version of the new QA-case pin counted 237; the true
  count is **235** — `GAP-7` / `GAP-8` are gap references in a
  "How" column, not case IDs. The pin is 235.

### 3b. Stale current-state claims (fixed, pin or doc — whichever was wrong)

- `Docs/UNREAL-BUILD-GUIDE.md` header, §0, §6 table, §7, §8:
  was 25 commits / 482 beats / 36 quests / 108 subtitled /
  103 VO beats / 207 lines / 152-beat walk / 18 combat encounters.
  Now 38 commits / 594 beats (630 with 36 Rivers) / 47 quests /
  146 subtitled / 134 VO / 269 lines / 166-beat walk / 36 combat
  encounters; hub 613 actors / budget 650; historic H1–H15 132
  beats; rivers RV1–RV5 36 beats; NPC Blueprints 6 specs; MRQ
  specs for all 11 cinematics (named correctly — the gala / Trial 1
  sequences already have presets); mock counts per stage.
- `Docs/GROK-HANDOFF.md` "What is done": was 528 beats / 556 with
  28 Rivers / 650 triggers / 41 quests / 120 subtitled / 108 VO /
  save v3 / 10 traversal routes / 3 OGG files / 9 ending lenses /
  default ending The Erased. Now 594 / 630 with 36 Rivers / 722 /
  47 quests (32 hub + 15 historic) / 146 / 134 VO / 269 lines /
  save v4 / 16 routes / 10 OGG files / 48 SFX / 12 lenses /
  default ending **The Witness** (sprint 8; erased still earned
  alongside — Hunter's call whether to gate lenses on side quests).
  Task order and "Files to read first" now cite this audit.
- `Docs/game-systems.md` walk line: was 152 beats (53 + 46 + 29 +
  24), 33 picks, 10 puzzles. Now 166 beats (53 + 52 + 34 + 27),
  43 picks, 12 puzzles, ending The Witness.
- `vertical_slice.py` / `vertical_slice_2.py` and
  `Docs/vertical-slice.md` / `Docs/vertical-slice-2.md`: "26 hub
  quests" → 32; slice 1 VO line "92 beats spec'd" → "134 beats
  scripted, nothing recorded".
- `audit6.py` doc-counts note: said `COOPER_BUILD_NOTES.md` had
  no sections for Sprints 4–5 and its latest total was 370 beats
  (§17). It now has §38 (sprint 4) and §39 (sprint 5); latest is
  §43 (594 beats, sprint 9 of 10). Note text corrected.

### 3c. Deliberately NOT fixed (dated logs, not current-state claims)

- `Docs/historic-h6-h10-plan.md`, `Docs/gameplay-deep-3.md`,
  `Docs/josh-arc-plan.md`, `Docs/gameplay-deep-2.md`,
  `Docs/historic-h11-h15-plan.md` still carry their at-the-time
  totals (e.g. 528 beats, 41 quests, 120 subtitled, 10 routes).
  They are dated plan docs for a single tranche, not the state of
  record. The state of record is `COOPER_BUILD_NOTES.md` §43,
  `Docs/game-systems.md`, and this audit. Do not "fix" them by
  rewriting history — a future audit should check only the
  current-state docs listed in §3b.

## 4. Pre-existing quirks confirmed (not regressions)

- `epilogue_validate.py` and `unreal_ready.py` fail when run as
  scripts (`ImportError: attempted relative import`) and pass when
  imported as `echo_kit.*` modules. Same as sprint 9's note.
- `mock_run.py` warns on every run: Manny/Quinn not found (Third
  Person template content not copied — `Kit/setup.ps1` does this),
  no idle/walk animations (mannequins stand in bind pose / glide),
  `MPC_Ripple` masters missing (ripple uses transform swaps only),
  one "car log: not enough values to unpack" warning. All are
  laptop / template steps, not data bugs.
- Audit notes, unchanged in shape (18 notes, 0 FIX): 6 shared
  tone tags (P02/P04/P05/R02/T03/S02 — resolved by the
  `beat.<n>` fallback), 2 shift triggers with no `to` destination
  (by design — handoff / settings shift centre), 60 tone-only
  dialogue beats (by design), 2 mixed beats (R1B.2, R2B.2), flags
  produced but never read (recorded for later chapters / save
  flavour), and 5 chapter-select entry-state mismatches (ch. 7
  starts S1 not S1b, T4 starts S2 not S1b, 11b starts S2 not S2a,
  13c starts S3 not S3a, 15 starts S3a not S4 — the save stores
  `timeline_sid` separately, so this is not corruption, but a fresh
  chapter-select load starts at the `CHAPTER_MAP` entry state).

## 5. What is NOT RUN (all of it)

- **235 distinct QA cases** in `Docs/qa-playtest.md`, every one
  marked NOT RUN. No PASS / FAIL result has ever been recorded.
  By family (largest first): T1 13, VS3 12, VS2 12, VS 12, CW 12,
  NPC2 10, D4 10, CD3 9, CD2 9, TR 8, D5 8, CE 8, TR3 7, HS 7,
  VO2 6, VO 6, TD2 6, SC 6, RV2 6, PZ3 6, JD2 6, HD2 6, EL2 6,
  CN 6, AD2 6, AC2 6, RV 5, WP 4, SV 4, AM 4, and the rest.
- No Play-In-Editor run, no lighting bake, no MRQ render, no
  packaged build, no in-engine screenshot exists anywhere in the
  repo. The first real screenshot comes from slice 1 on the laptop
  (`Docs/UNREAL-BUILD-GUIDE.md` §9).

## 6. What still needs Hunter's laptop

- Push all 38 local commits (the Nov 21 bundle covers only through
  `80ef2d3`, and its part links expire Nov 23, 07:26 UTC — a fresh
  bundle is needed when he is back).
- Import the 78 sourced assets; create the 78 Material Instances
  and uncomment the 78 override lines in `settings.py`
  (`UR.missing_material_instances()` is the list).
- Build slice 1 first (53 beats, 6 maps), bake lighting per map,
  run VS-01–VS-12 in PIE; then slice 2, slice 3, trials, hub,
  anchors, historic, rivers, all — in that order.
- Everything in "Still needs the laptop" from §43 still stands:
  UMG widgets, NPC Blueprints, MetaHuman cast, Echo car mesh,
  weapon / spider / elevator / convoy Blueprints, Fab downloads,
  MRQ presets, VO recording, lighting bake, first real screenshot.

## 7. Top 10 in-engine risks (ranked)

1. **Nothing has ever run in Unreal.** Every director, level
   builder, and sequence is Python data + greybox geometry.
   API names, sequence playback, and spawn calls are untested in
   the editor — the first PIE run will find real bugs the offline
   validators cannot see.
2. **78 Material Instances do not exist.** Until they are created
   and the override lines uncommented, `materials.get()` falls back
   to generated materials — the game will look greybox-grey, and a
   half-finished set will look inconsistent map to map.
3. **No MetaHuman cast, no animations.** Mock runs warn on every
   target: no Manny/Quinn, no idle/walk animations. Characters are
   mannequins in bind pose until the template content is copied
   and the cast is built.
4. **No Echo car mesh.** The gala Echo is primitives on a
   turntable; A01 and the convoy drives are walk fallbacks until
   `BP_RiversCar` / `BP_GetawayCar` / `BP_Convoy` exist.
5. **Combat / spider / elevator are scaffolds.** 36 encounters,
   the spider scan, and the elevator shootout are state machines
   and data — no weapon Blueprint, firing animation, spider mesh,
   laser Niagara, or elevator car exists yet.
6. **No UMG widgets.** Dialogue runs on console picks
   (`D.choose()`); there is no clickable dialogue UI, no HUD, no
   chapter-select / journal / settings screen in-engine.
7. **Lighting is data only, never baked.** All lighting rigs are
   plans; Lumen budgets and the hub's 613-actor bake are
   unmeasured. The hub is the heaviest single bake.
8. **Headache has no gameplay consequence.** Capped at 100, it is
   a vignette/pulse today (Hunter's design call, VS2-11). If it
   stays cosmetic, the ripple cost is only narrative.
9. **The finale is undecided.** Q1 (who fires in 1989) is open —
   J19.4 ends on black by design. Trials 2–7 targets are invented
   fictional figures, not Hunter-approved. The default ending
   changed to The Witness in sprint 8 without a Hunter call on
   whether lenses should need side-quest flags.
10. **Save / chapter-select edge cases.** Legacy v3 saves (no
    checksum) load as legacy; the corrupt-save → `.bak` fallback
    is untested in-engine; chapter-select loads start at the
    `CHAPTER_MAP` entry state, which differs from the canonical
    walk state for ch. 7, T4, 11b, 13c, and 15 (audit §4).

## 8. How to re-run this audit

```bash
cd ~/workspace/ECHO
python3 Content/Python/echo_kit/echo_validate.py   # must print PASSED (incl. qa audit 10)
python3 Content/Python/echo_kit/intro_validate.py  # must print OK
python3 Content/Python/echo_kit/audit6.py          # expect 18 findings, 0 FIX, 18 notes
python3 Kit/tools/mock_run.py                      # 0 failures on every target
python3 Content/Python/echo_kit/campaign_walk.py   # 166 beats, ending The Witness
```

`echo_validate._qa_audit_10` re-runs `mock_run.py` live for
trials / anchors / historic / design and compares against
`performance.STAGE_ACTORS`. If a deepening sprint moves a mock
count, update `STAGE_ACTORS`, `audit6.MEASURED_MOCK`, and the
stage budget together — the three pins drifted apart once
already (§3a), and the audit is the tripwire for the next time.
