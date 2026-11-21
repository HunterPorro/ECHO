# ECHO — QA Audit 11 (sprint 10 of the second 10, Nov 21, 2026)

A full QA / readiness pass on HEAD `5b14391` (48 local commits, nothing
pushed). Everything below was checked offline on this VM — there is no
Unreal Editor here, so **nothing in this audit is a playtest result**.
Every QA case in `Docs/qa-playtest.md` is still **NOT RUN**.

This audit supersedes `Docs/qa-audit-10.md` as the state of record.
Audit 10 stays as a dated log of the first 10 sprints; its §3a
vacuous-pin story is still the cautionary tale, and this audit found
the same pattern again in a stage audit 10 did not cover (§3a below).

## 1. Current totals (measured, not claimed)

- **718 campaign beats** (762 in the data with the 44 Rivers
  interludes), **874 triggers**, **59 quests** (39 hub + 20 historic),
  31 chapters, 166 dialogue beats / 336 options, **183 subtitled**,
  **171 VO beats / 343 lines** (scripted, no recording).
- Breakdown: intro 33, Trial 1 20, Trials 2–7 117, Josh arc 119, hub
  quests 194, anchors 46, historic H1–H20 172, rescue anchors 11,
  epilogue 6.
- Systems: 45 combat encounters, 16 traversal routes, 50 puzzles,
  86 patrols, 9 weapons, 3 difficulty modes, 11 cinematics (MRQ
  specs for all 11), 7 set pieces, 7 camera rails, 15 ending lenses.
- Assets: 84 texture keys / 21 models / 11 HDRIs on disk
  (~322 MB), catalogue 23/24 (only `MI_Ripple_Paper` left, a
  torn-paper effect, not a surface), 16 public-domain OGG/OGA files,
  54 SFX events, 23 music cues.
- Save: `SAVE_VERSION` 5 (checksum guard, atomic save, `.bak`
  fallback, chapter select, NG+ carry-over, autosave checkpoints,
  named save slots, backup rotation, playtime tracking, Rivers
  autosave checkpoints).
- Full-campaign walk: 178 beats, 25 chapters, 53 dialogue picks,
  12 puzzles, 5 live ripples, ending **The Witness** on the main
  path (sprint 8 of the first 10 changed the default from The Erased
  — see §42 of `COOPER_BUILD_NOTES.md`; Hunter's call whether the
  lenses should need side-quest flags).
- Slices: slice 1, 53 beats; slice 2, 55 beats; slice 3, 30 beats.

## 2. What was checked (all offline)

| Check | Command | Result |
|---|---|---|
| Full validator | `python3 Content/Python/echo_kit/echo_validate.py` | **PASSED** (incl. new `_qa_audit_11` section) |
| Intro validator | `python3 Content/Python/echo_kit/intro_validate.py` | PASSED (33 beats, 39 triggers, 59 quests) |
| Deepen validators | `deepen_validate.py`, `deepen3_validate.py`, `deepen4_validate.py` | All PASSED |
| Other module validators | `hub_life_validate.py`, `systems_deep_validate.py` | All PASSED |
| `epilogue_validate.py` / `unreal_ready.py` as scripts | direct run | Fail on a relative import — pre-existing invocation quirk, not a regression; both pass when imported as `echo_kit.*` modules (see §4) |
| Audit | `python3 Content/Python/echo_kit/audit6.py` | Exit 0, **18 findings, 0 FIX, 18 notes** — after the §3a fix below; it reported 1 FIX on the first run of this audit |
| Mock runs, every target | `python3 Kit/tools/mock_run.py <stage>` for all, intro, hub, josh, trials, anchors, historic, rivers, design, slice, slice2, slice3, trial1, ripple | **0 failures on every target** |
| Campaign walk | `campaign_walk.py` | PASSED (178 beats, 53 picks, 12 puzzles, ending The Witness) |
| Slices | `vertical_slice.py`, `vertical_slice_2.py`, `vertical_slice_3.py` | PASSED (53 / 55 / 30 beats) |
| Unreal-ready | `from echo_kit import unreal_ready; validate_unreal_ready()` | `[]` — no errors; 84/84 override lines, 0 on-disk errors, 0/84 MIs created (expected, laptop step) |
| py_compile | whole `Content/Python/` tree | OK |

Mock actor counts (assets-existing run, 0 failures each): all 492,
intro 288, hub 786, josh 614, trials 554, anchors 351, historic
1227, rivers 142, design 137 (88 dressing + 49 cameras), slice 905,
slice2 614, slice3 614, trial1 617, ripple 729 (728 existing-run
variant differs by 1 ISM actor — pre-existing, both 0 failures).

## 3. Drift found and fixed in this sprint

### 3a. The rivers pin was wrong, and audit6 had a real FIX (both real, both fixed)

Two findings on the first run of this audit, both caused by sprint 9
of the second 10 (Rivers RV6 + save deepening 2) moving numbers
without moving every pin that names them:

1. **Rivers stage mock drift — the vacuous-pin pattern again.**
   Live `mock_run.py rivers` measured **142 actors**, but
   `performance.STAGE_ACTORS["rivers"]` and
   `audit6.MEASURED_MOCK["rivers"]` both said **133**, so every
   check passed while the live count disagreed. The 133 was the
   office-*map* row in `performance.MAP_BUDGET`, not the stage
   count — sprint 9 pinned the wrong number. Verified against the
   sprint-8 tree in a throwaway worktree: rivers stage mock was
   117 at `1015d1d`, matching the then-pin; RV6 added 25 stage
   actors (117 → 142: 8 notes + 8 triggers + 8 checkpoint
   TargetPoints + 1 mesh). Fixed: `STAGE_ACTORS["rivers"]`,
   `MEASURED_MOCK["rivers"]`, and the `L_Rivers_Office` budget row
   all re-pinned to **142** (budget 150 still holds; rivers is now
   the closest call in the pack at 142/150).
2. **audit6 reported 1 FIX** (19 findings, 1 fix-needed, 18 notes):
   `NON_CHAPTER_MAP_CHAPTERS` listed RV1–RV5 but not **RV6**, so
   the handoffs check flagged every anchor / historic / rivers
   chapter as "outside CHAPTER_MAP". Fixed: RV6 added to the set.
   Audit6 is back to **18 findings, 0 FIX, 18 notes**.

**Guard added:** `echo_validate._qa_audit_11` now re-runs
`Kit/tools/mock_run.py` live for **every** stage in
`performance.STAGE_ACTORS` (intro, hub, josh, trials, anchors,
design, all, historic, trial1, rivers) and compares the
assets-existing spawned-actor count against the pin, plus a
within-budget check per stage. Audit 10's guard covered only the
four stages that had drifted then (trials / anchors / historic /
design) — rivers drifted in a stage it did not cover, so the
guard is now all-stages. It skips (with a printed note, not a
failure) when `mock_run.py` cannot be found, e.g. inside the
editor. If a future sprint moves a mock count, update
`STAGE_ACTORS`, `audit6.MEASURED_MOCK`, and the stage budget
together — the three pins drifted apart twice already.

### 3b. Stale current-state claims (fixed, pin or doc — whichever was wrong)

- `Docs/UNREAL-BUILD-GUIDE.md` header, §0, §6 table, §7, §8:
  was 47 commits / 718 beats (754 with 36 Rivers) / 59 quests /
  181 subtitled / 169 VO / 339 lines / 49 puzzles / 269 QA cases /
  hub 672 actors / budget 750 / trials 518 / anchors 333 / rivers
  117 / hub "heaviest map (499 actors, budget 550)". Now
  48 commits / 718 beats (762 with 44 Rivers) / 183 subtitled /
  171 VO / 343 lines / 50 puzzles / 309 QA cases / hub 786 / 850 /
  trials 554 / anchors 351 / rivers 142 / hub 786 / 850; rivers
  row now RV1–RV6, 44 beats; hub row now 39 hub quests; anchors
  row now 46 beats; audit reference now `qa-audit-11.md`.
- `Docs/GROK-HANDOFF.md` "What is done": was 718 beats / 754 with
  36 Rivers / 866 triggers / 181 subtitled / 169 VO / save v4 /
  164 dialogue / 332 options / 49 puzzles / 71 patrols / 12 lenses
  / 10 OGG / 48 SFX / 237 QA cases / `qa-audit-10.md`. Now 718 /
  762 with 44 Rivers / 874 / 183 / 171 VO / 343 lines / save v5
  (named slots, backup rotation, playtime, Rivers autosaves) /
  166 dialogue / 336 options / 50 puzzles / 86 patrols / 15 lenses
  / 16 OGG files / 54 SFX / 23 music cues / 309 QA cases /
  `qa-audit-11.md`.
- `Content/Python/echo_kit/editor_tools.py` checklist strings:
  anchors step "44 beats" → **57 beats** (46 anchor beats + 11
  rescue beats on the 5 anchor/rescue maps — the 44 was 33 + 11
  from before the deepening passes); menus+audio step "3 audio
  files on disk" → **16 audio files on disk**.
- `Content/Python/echo_kit/audit6.py` doc-counts note: latest
  build-notes section §52 → **§54** (718 beats, sprint 10 of the
  second 10).
- QA-case pin verified, not moved: the validator's regex count of
  `Docs/qa-playtest.md` is **309 distinct case ids**, matching the
  pin (the pin was 309 after sprint 9; no cases were added in
  this audit sprint).

### 3c. Deliberately NOT fixed (dated logs, not current-state claims)

- Dated plan docs (`Docs/historic-h6-h10-plan.md`,
  `Docs/gameplay-deep-3.md`, `Docs/josh-arc-plan.md`,
  `Docs/gameplay-deep-2.md`, `Docs/historic-h11-h15-plan.md`,
  `Docs/historic-h16-h20-plan.md`, `Docs/trials-plan.md`
  deepening-2 section, `Docs/josh-epilogue-deep3-plan.md`,
  `Docs/audio-menus-accessibility.md` §5, `Docs/ASSETS-SOURCED.md`
  pass-4/5 sections, `Docs/game-systems.md` dated "Campaign total
  is now" sections before §27) still carry their at-the-time
  totals (e.g. 528 beats, 41 quests, 120 subtitled, 10 routes,
  36 Rivers, 134 VO beats / 269 lines). They are dated plan docs
  for a single tranche, not the state of record. The state of
  record is `COOPER_BUILD_NOTES.md` §54, `Docs/game-systems.md`
  §27–§28, and this audit. Do not "fix" them by rewriting history
  — a future audit should check only the current-state docs listed
  in §3b.

## 4. Pre-existing quirks confirmed (not regressions)

- `epilogue_validate.py` and `unreal_ready.py` fail when run as
  scripts (`ImportError: attempted relative import`) and pass when
  imported as `echo_kit.*` modules. Same as audit 10's note.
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

- **309 distinct QA cases** in `Docs/qa-playtest.md`, every one
  marked NOT RUN. No PASS / FAIL result has ever been recorded.
  By family (largest first): T1 13, VS 12, VS3 12, VS2 12, CW 12,
  D4 10, NPC2 10, CD4 9, CD3 9, CD2 9, TR 8, D6 8, CE 8, HS 8,
  D5 8, TR3 7, HD2 6, AD3 6, PZ3 6, VO2 6, JD3 6, RV2 6, TD3 6,
  TD2 6, EL3 6, SC 6, VO 6, AU2 6, HD3 6, EL2 6, RV3 6, JD2 6,
  AD2 6, CN 6, LF2 6, AC2 6, RV 5, WP 4, SV2 4, SV 4, AM 4,
  SP2 3, TR2 3, DF 3, DF2 2, WP2 2.
- No Play-In-Editor run, no lighting bake, no MRQ render, no
  packaged build, no in-engine screenshot exists anywhere in the
  repo. The first real screenshot comes from slice 1 on the laptop
  (`Docs/UNREAL-BUILD-GUIDE.md` §9).

## 6. What still needs Hunter's laptop

- Push all 48 local commits (the Nov 21 bundle covers only through
  `80ef2d3`, and its part links expire Nov 23, 07:26 UTC — a fresh
  bundle is needed when he is back).
- Import the 84 sourced assets; create the 84 Material Instances
  and uncomment the 84 override lines in `settings.py`
  (`UR.missing_material_instances()` is the list).
- Build slice 1 first (53 beats, 6 maps), bake lighting per map,
  run VS-01–VS-12 in PIE; then slice 2, slice 3, trials, hub,
  anchors, historic, rivers, all — in that order.
- Everything in "Still needs the laptop" from §53 still stands:
  UMG widgets, NPC Blueprints, MetaHuman cast, Echo car mesh,
  weapon / spider / elevator / convoy Blueprints, Fab downloads,
  MRQ presets, VO recording, lighting bake, first real screenshot.
  The rivers office is the closest budget call (142/150 actors);
  the hub bake (786 actors) is the heaviest single step.

## 7. Top 10 in-engine risks (ranked)

1. **Nothing has ever run in Unreal.** Every director, level
   builder, and sequence is Python data + greybox geometry.
   API names, sequence playback, and spawn calls are untested in
   the editor — the first PIE run will find real bugs the offline
   validators cannot see.
2. **84 Material Instances do not exist.** Until they are created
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
5. **Combat / spider / elevator are scaffolds.** 45 encounters,
   the spider scan, and the elevator shootout are state machines
   and data — no weapon Blueprint, firing animation, spider mesh,
   laser Niagara, or elevator car exists yet.
6. **No UMG widgets.** Dialogue runs on console picks
   (`D.choose()`); there is no clickable dialogue UI, no HUD, no
   chapter-select / journal / settings screen in-engine.
7. **Lighting is data only, never baked.** All lighting rigs are
   plans; Lumen budgets and the hub's 786-actor bake are
   unmeasured. The hub is the heaviest single bake.
8. **Headache has no gameplay consequence.** Capped at 100, it is
   a vignette/pulse today (Hunter's design call, VS2-11). If it
   stays cosmetic, the ripple cost is only narrative.
9. **The finale is undecided.** Q1 (who fires in 1989) is open —
   J19.4 ends on black by design. Trials 2–7 targets are invented
   fictional figures, not Hunter-approved. The default ending
   changed to The Witness in sprint 8 of the first 10 without a
   Hunter call on whether lenses should need side-quest flags.
   Three more lenses were added since (15 total), all on second
   options so the walk ending stays The Witness — the gating
   question is still his.
10. **Save / chapter-select edge cases.** Legacy v4 saves (no
    slots / playtime) load as legacy; the corrupt-save → `.bak`
    → `.bak1` → `.bak2` fallback chain is untested in-engine;
    chapter-select loads start at the `CHAPTER_MAP` entry state,
    which differs from the canonical walk state for ch. 7, T4,
    11b, 13c, and 15 (audit §4). Named slots and playtime tracking
    are new in save v5 and also untested in-engine.

## 8. How to re-run this audit

```bash
cd ~/workspace/ECHO
python3 Content/Python/echo_kit/echo_validate.py   # must print PASSED (incl. qa audit 11)
python3 Content/Python/echo_kit/intro_validate.py  # must print OK
python3 Content/Python/echo_kit/audit6.py          # expect 18 findings, 0 FIX, 18 notes
python3 Kit/tools/mock_run.py                      # 0 failures on every target
python3 Content/Python/echo_kit/campaign_walk.py   # 178 beats, 53 picks, 12 puzzles, ending The Witness
```

`echo_validate._qa_audit_11` re-runs `mock_run.py` live for every
stage in `performance.STAGE_ACTORS` and compares against the pins.
If a deepening sprint moves a mock count, update `STAGE_ACTORS`,
`audit6.MEASURED_MOCK`, the map budget row, and the stage budget
together — the pins drifted apart twice already (§3a in this audit
and §3a in audit 10), and the audit is the tripwire for the next
time. Note the rivers lesson specifically: the stage mock count
and the map budget row are different numbers only when the stage
builds more than one map — the rivers stage builds exactly one
map (`L_Rivers_Office`), so its stage count and its map row must
agree; sprint 9 pinned the map row to a number that was neither.
