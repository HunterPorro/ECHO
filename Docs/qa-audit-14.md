# ECHO — QA Audit 14 (sprint 5 of the sixth 10, Nov 22, 2026)

A full QA / readiness pass on HEAD `bc34a24` (74 local commits, nothing
pushed), plus the fixes in this sprint. Everything below was checked
offline on this VM — there is no Unreal Editor here, so **nothing in
this audit is a playtest result**. Every QA case in
`Docs/qa-playtest.md` is still **NOT RUN**.

This audit supersedes `Docs/qa-audit-13.md` as the state of record.
Audit 13 stays as a dated log of the fifth batch; its §3a
checklist-string story is the pattern this audit found again (§3a
below), in places no guard covered — including one the audit-13 guard
itself could not see (the handoff breakdown, §3a.1).

## 1. Current totals (measured, not claimed)

- **1,020 campaign beats** (1,072 in the data with the 52 Rivers
  interludes), **1,220 triggers**, **92 quests** (57 hub + 35
  historic), 241 dialogue beats / 486 options (361 with an effect,
  merged; 333 raw), **275 subtitled**, **246 VO beats / 493 lines**
  (scripted, no recording).
- Breakdown: intro 33, Trial 1 20, Trials 2–7 149, Josh arc 143, hub
  quests 302, anchors 64, historic H1–H35 292, rescue anchors 11,
  epilogue 6. Triggers: intro 39, Trial 1 29, Trials 160, Josh 174,
  anchors 67, historic 362, quests 383, epilogue 6.
- Systems: 63 combat encounters, 16 traversal routes, 74 puzzles
  (67 on a bare import — see §3b), 98 patrols (85 bare), 13 weapons,
  3 difficulty modes, 23 cinematics (MRQ specs for all 23), 13 set
  pieces, 13 camera rails, 4 state machines (ConvoyChase, PortalSurge,
  BreachRun, TermiteWatch), 21 ending lenses, 41 narration captions,
  90 ambient encounters.
- Journal (audit6-verified via `menus.journal_pages()`): 82 Echoes /
  10 Ledger / 71 journals / 82 conversations.
- Assets: 108 texture keys / 33 models / 15 HDRIs on disk
  (~424 MB, 517 files), catalogue 23/24 (only `MI_Ripple_Paper`
  left, a torn-paper effect, not a surface), 28 public-domain
  OGG/OGA files, 67 SFX events, 35 music cues.
- Save: `SAVE_VERSION` 6 (checksum guard, atomic save, `.bak`
  fallback, chapter select, NG+ carry-over, autosave checkpoints,
  named save slots, backup rotation, playtime tracking, Rivers
  autosave checkpoints, slot labels, quick slot, integrity report).
- Full-campaign walk: 202 beats, 25 chapters, 73 dialogue picks,
  12 puzzles, 5 live ripples, ending
  **The Witness** on the main path (sprint 8 of the first 10 changed
  the default from The Erased — see §42 of `COOPER_BUILD_NOTES.md`;
  Hunter's call whether the lenses should need side-quest flags).
  The slice-3 cold walk still ends **The Quiet Return**.
- Slices: slice 1, 53 beats; slice 2, 66 beats; slice 3, 34 beats.
- Budgets (mock actors / budget): all 492/600, intro 288/400, hub
  1128/1250, josh 683/700, trials 654/700, anchors 405/450, design
  185/200, historic 2112/2200, trial1 617/700, rivers 167/200.

## 2. What was checked (all offline)

| Check | Command | Result |
|---|---|---|
| Full validator | `python3 Content/Python/echo_kit/echo_validate.py` | **PASSED** (incl. new `_qa_audit_14` section) |
| Intro validator | `python3 Content/Python/echo_kit/intro_validate.py` | PASSED (33 beats, 39 triggers, 92 quests) |
| Deepen validators | `deepen_validate.py`, `deepen3_validate.py`, `deepen4_validate.py`, `deepen5_validate.py`, `deepen6_validate.py` | All PASSED |
| Other module validators | `hub_life_validate.py`, `systems_deep_validate.py` | All PASSED |
| Trials difficulty | `trials_difficulty.validate_trials_difficulty()` imported as `echo_kit.*` | `[]` — no errors (7 trials, one entry each; every `worst_case_resume` is a real autosave checkpoint) |
| Hub economy | `hub_economy.validate_economy()` imported as `echo_kit.*` | `[]` — no errors (payouts 40+30+50+20+35+25 = 200 scrip; max item 120 <= 200; no item promises trust/timeline/trial/ripple/fixed point) |
| `epilogue_validate.py` / `unreal_ready.py` / `trials_difficulty.py` as scripts | direct run | Fail on a relative import — pre-existing invocation quirk, not a regression; all three pass when imported as `echo_kit.*` modules (see §4) |
| Audit | `python3 Content/Python/echo_kit/audit6.py` | Exit 0, **18 findings, 0 FIX, 18 notes** |
| Mock runs, every target | `python3 Kit/tools/mock_run.py <stage>` for all, intro, hub, josh, trials, anchors, historic, trial1, rivers, design, slice, slice2, slice3, ripple | **0 failures on every target** |
| Campaign walk | `campaign_walk.py` | PASSED (202 beats, 25 chapters, ending The Witness) |
| Slices | `vertical_slice.py`, `vertical_slice_2.py`, `vertical_slice_3.py` | PASSED (53 / 66 / 34 beats) |
| Unreal-ready | `from echo_kit import unreal_ready; validate_unreal_ready()` | `[]` — no errors; 108/108 override lines, 0 on-disk errors, 0/108 MIs created (expected, laptop step) |
| py_compile | whole `Content/Python/` tree | OK |

Mock actor counts (assets-existing run, 0 failures each): all 492,
intro 288, hub 1128, josh 683, trials 654, anchors 405, design 185
(88 dressing + 97 cameras), historic 2112, trial1 617, rivers 167,
slice 905, slice2 683, slice3 683, ripple 728 (729 assets-new variant
differs by 1 ISM actor — pre-existing, both 0 failures).

## 3. Drift found and fixed in this sprint

### 3a. Stale prose in places no guard read (real, fixed, guard added)

Audit 13's guard caught the doc-string drift it was built for — the
guide header, §6 table, handoff totals, QA-doc walk header and CW-12,
and VO script header all still agree with the live counts. But the
audit-14 sweep found five more stale claims, in places the audit-13
guard did not look:

1. **`Docs/GROK-HANDOFF.md` breakdown — anchors (58), not 64.**
   The breakdown read "intro (33) → Trial 1 (20) → Trials 2–7 (149) →
   Josh arc (143) → hub quests (302) → anchors (58) → historic H1–H35
   (292) → rescue anchors (11) → epilogue (6)". That sums to 1,014,
   not the live 1,020 — trials/anchors deepening 6 added 6 anchor
   beats and the breakdown was never re-pinned. Now **anchors (64)**;
   the breakdown sums to 1,020. The triggers column in the same doc
   was already right (1,220). This one matters because the handoff is
   the brief a future local agent reads first.
2. **`Docs/GROK-HANDOFF.md` graphics_detail list — stopped at 6.**
   "lighting rigs across the maps (`graphics_detail` 1/3/4/5/6)" while
   passes 7, 8, 9, and 10 exist. Now **1/3/4/5/6/7/8/9/10**.
3. **`Docs/qa-playtest.md` HD5-06 — "223 beats / 447 lines".** The
   hub-deepening-5 case text still quoted the pre-deepening-5 VO
   totals. Now **246 beats / 493 lines**. The QA doc is the live
   inventory, not a dated log, so this one is fixed in place (see
   §3f for what was deliberately left alone).
4. **`Content/Python/echo_kit/audit6.py` performance note — "row
   count at 23".** The MAP_BUDGET-missing-rows message still said
   `echo_validate._performance` pins the row count at 23; the live
   pin is **59** rows (`len(PF.MAP_BUDGET) == 59`, measured this
   session). The condition itself was fine — only the prose was
   stale. Fixed, and the guard now reads the string.
5. **`Content/Python/echo_kit/echo_validate.py` side-content print
   label — "20 new hub quests (75 total incl. 30 historic), 102 new
   beats".** A tranche label from an earlier batch, still printed on
   every validator run while the checks beside it pinned 92 quests
   and 302 quest beats. Now **"92 quests (57 hub + 35 historic),
   302 quest beats, caravan branch"** — the label names what the
   checks pin.
6. **`Content/ECHO/Imported/MANIFEST.json` — `MI_Tile_Blue_Ceramic`
   missing from `derived`.** The files are on disk
   (`Derived/blue_ceramic_tile/`, diff 157,986 bytes, rough 95,042
   bytes, md5/sha256 verified this session), the key is in
   `assets_sourced.py`, and the file-existence validator passes
   108/108 — but the manifest's `derived` section had only 8
   entries and no `blue_ceramic_tile`. File-existence is not
   manifest completeness. Entry added in the `_generate.py` shape
   (catalogue key, file records with bytes + sha256, generator,
   licence), and the guard now parses the manifest and checks the
   entry and both files exist.

**Guard added:** `echo_validate._qa_audit_14` now checks the
handoff breakdown (anchors 64), the handoff graphics_detail list,
the HD5-06 case text (246/493), the audit6 row-count note (59),
and the manifest entry (key + both files on disk), and re-asserts
the register-dependent puzzle/patrol pins (74 / 98, 7 "a" keys).
The `_qa_audit_13` commit pin moved 74 → 75 with the commit count,
per the audit-13 precedent (a sprint that moves a count moves the
string too), and its audit-doc references moved to `qa-audit-14.md`.
The build guide header moved to 75 commits / sprint 5 of the sixth
batch, and its §8 audit reference to `qa-audit-14.md`.

### 3b. Register-dependent counts — a fragility, not a bug (re-verified, unchanged)

Same shape as audit 13, numbers moved by the sixth batch:

- `puzzles.PUZZLES` is **67 on a bare import** and **74 after
  `DP/D3/D4.register()`** — the 7 "a" puzzles (`B08a`, `T2B.5a`,
  `T3B.4a`, `J11.1a`, `R03a`, `T02a`, `A2B.7b`) are registered by
  the deepen modules, not declared in `puzzles.py`.
- `patrols.PATROLS` is **85 on a bare import** and **98 after
  register()** — same shape, 13 registered patrols.

Both pins (74 puzzles, 98 patrols) are correct in the
full-validator context, and `_qa_audit_14` asserts them there
along with the 7 "a" keys. The long-term fix (declare them in
their home modules) is still a refactor, not this sprint.

### 3c. The headline "98 patrols" counts one registry, not all patrol specs (definition, recorded)

"98 patrols" is `len(patrols.PATROLS)` after register. The historic
runtime holds a second, separate registry,
`historic_beats.HISTORIC_PATROLS`, with **73 specs** (2 per historic
quest + 3), zero overlap with `PATROLS`. The repo therefore holds
**171 patrol specs** in total. Nothing is wrong — the two registries
serve different runtimes — but the headline number undercounts the
specs a laptop builder will meet. Do not "fix" 98 to 171: the
number is the `PATROLS` pin. This paragraph is the definition.

### 3d. Budget headroom is shrinking on three stages (watch, not a breach)

- josh **683 / 700** (17 left) — unchanged since audit 13; the next
  Josh deepening must raise the budget first (hub precedent).
- design **185 / 200** (15 left) — unchanged; the next cinematics
  pass must raise it first.
- anchors **405 / 450** (45 left) — deepening 6 raised the budget
  400 → 450 on the 405 measurement; headroom is back.
- historic **2112 / 2200** (88 left) — the stage outgrew 2000 in
  sprint 1 of the sixth batch; the next historic pass must raise it
  first.
- Others with room: hub 1128/1250, trials 654/700, rivers 167/200,
  intro 288/400, trial1 617/700, all 492/600.

### 3e. Save v6, trials difficulty, hub economy — checked for internal contradictions (none found)

- **Save v6:** `SAVE_VERSION` 6; autosave checkpoints are S04,
  B12, T2B.12, T3B.12, T4B.7, T5B.7, T6B.7, T7B.7, J17.4, J19.4.
  Every `worst_case_resume` in the trials-difficulty layer names
  one of them (T1→S04, T2→B12, T3→T2B.12, T4→T3B.12, T5→T4B.7,
  T6→T5B.7, T7→T6B.7) and every `retry_from` names a real beat of
  its trial's chapter — `validate_trials_difficulty()` returns no
  errors.
- **The honest gap stands:** the Josh arc still has no autosave
  checkpoints between ch. 6c (T3B.12) and ch. 17 (J17.4), so
  Trials 4–7 resume a long way back if the player quits without a
  quick-save. The difficulty notes say so instead of hiding it.
  That is the save system's shape, not this sprint's to fix.
- **Hub economy:** payouts 40+30+50+20+35+25 = **200 scrip**,
  all six paying quests are real hub quests, max item price 120
  (radio battery) <= 200 total payout, no item effect contains a
  banned word (trust / timeline / trial / ripple / fixed point) —
  `validate_economy()` returns no errors. Scrip is a reward
  currency only; it cannot be earned by grinding.
- **Audit6's own doc-counts note went stale the same way:** it
  hardcoded "its latest section is §78". The note is now computed
  live from `COOPER_BUILD_NOTES.md` (latest `## §N` header), so
  the next sprint cannot stale it. It currently reads §79.

### 3f. Deliberately NOT fixed (dated logs, not current-state claims)

- Dated plan docs (`Docs/historic-h6-h10-plan.md`,
  `Docs/historic-h16-h20-plan.md`, `Docs/gameplay-deep-2.md`,
  `Docs/gameplay-deep-4.md`, `Docs/josh-epilogue-deep2-plan.md`,
  `Docs/josh-epilogue-deep3-plan.md`, `Docs/trials-plan.md`
  deepening-2 section, `Docs/josh-arc-plan.md`,
  `Docs/audio-menus-accessibility.md` §5,
  `Docs/ASSETS-SOURCED.md` pass-4/5/8 sections,
  `Docs/game-systems.md` dated "Campaign total is now" sections,
  `Docs/rivers-plan.md` "Counts after sprint 9 of 10" section,
  `Docs/trials-anchors-deep5-plan.md` "88 → 90 patrols" line,
  `Docs/design-realism-10.md` "(71 local commits, 466 QA cases")
  still carry their at-the-time totals. They are dated plan docs
  for a single tranche, not the state of record. The state of
  record is `COOPER_BUILD_NOTES.md` §79,
  `Docs/game-systems.md` §27–§28, and this audit. Do not "fix"
  them by rewriting history — a future audit should check only the
  current-state docs listed in §3a.

## 4. Pre-existing quirks confirmed (not regressions)

- `epilogue_validate.py`, `unreal_ready.py`, and now
  `trials_difficulty.py` fail when run as scripts (`ImportError:
  attempted relative import`) and pass when imported as `echo_kit.*`
  modules. Same as audits 10, 11, 12, 13 for the first two.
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

- **480 distinct QA cases** in `Docs/qa-playtest.md`, every one
  marked NOT RUN. No PASS / FAIL result has ever been recorded.
  Verified this session by parsing the table: 480 case-id cells,
  480 distinct, 0 duplicates, 0 cases with any other status. All
  case ranges the build guide references (VS-01–VS-12, VS2-01–
  VS2-12, CE-01–CE-08, VS3-01–VS3-12, SC-01–SC-06, AD2-01–AD2-06,
  HS-01–HS-11, RV-01–RV-05, RV2-01–RV2-06, RV3-01–RV3-12,
  CW-01–CW-12) exist in the doc with the right counts.
  By family (largest first): T1 13, CW 12, RV3 12, VS 12, VS2 12,
  VS3 12, HS 11, D4 10, NPC2 10, CD2 9, CD3 9, CD4 9, CD5 9, CD6 9,
  CE 8, D5 8, D6 8, D7 8, D8 8, D9 8, D10 8, TR 8, HD6 7, TD6 7,
  TR3 7, then 33 families of 6 (AC2, AD2, AD3, AD4, AU2, AU3, AU4,
  CN, CN2, CN3, EL2, EL3, EL4, EL5, HD2, HD3, HD4, HD5, JD2, JD3,
  JD4, JD5, LF2, PZ3, RV2, SC, SV3, TD2, TD3, TD4, TD5, VO, VO2),
  RV 5, AM 4, SV 4, SV2 4, WP 4, DF 3, SP2 3, SP3 3, SP4 3, TR2 3,
  DF2 2, DF3 2, DF4 2, WP2 2, WP3 2, WP4 2.
  (Family counts are from the table-cell regex in
  `echo_validate._qa_audit_10`.)
- No Play-In-Editor run, no lighting bake, no MRQ render, no
  packaged build, no in-engine screenshot exists anywhere in the
  repo. The first real screenshot comes from slice 1 on the laptop
  (`Docs/UNREAL-BUILD-GUIDE.md` §6).

## 6. What still needs Hunter's laptop

- Push all 75 local commits (the Nov 22 bundle covers only through
  `831bb2b`, and its part links expire Nov 23, 07:26 UTC — a fresh
  bundle covering all 75 commits is due now that the sixth batch
  is complete, per Hunter's Nov 22 instruction; the 487 MB bundle
  in `~/workspace/echo-bundle-70-parts/` covers only through
  `831bb2b`).
- Import the 108 sourced assets; create the 108 Material Instances
  and uncomment the 108 override lines in `settings.py`
  (`UR.missing_material_instances()` is the list).
- Build slice 1 first (53 beats, 6 maps), bake lighting per map,
  run VS-01–VS-12 in PIE; then slice 2 (66 beats), slice 3
  (34 beats), trials, hub, anchors, historic, rivers, all — in
  that order.
- Everything in "Still needs the laptop" from §74 still stands:
  UMG widgets, NPC Blueprints, MetaHuman cast, Echo car mesh,
  weapon / spider / elevator / convoy Blueprints, Fab downloads,
  MRQ presets, VO recording, lighting bake, first real screenshot.
  The josh stage is the closest budget call (683/700 actors);
  the hub bake (1128 actors) is the heaviest single step.
- Run the 12 Blender scripts in `Kit/blender/` on his machine
  (locker row, Echo dashboard/console, Rivers wall map, classroom
  desk+chair, Echo car body, convoy truck, trophy case, gala
  podium, Wright Flyer, telephone box, Edison lab bench, lunar
  module leg — 12 total, syntax-checked only, never run in Blender)
  and import the FBX props.

## 7. Top 10 in-engine risks (ranked)

1. **Nothing has ever run in Unreal.** Every director, level
   builder, and sequence is Python data + greybox geometry.
   API names, sequence playback, and spawn calls are untested in
   the editor — the first PIE run will find real bugs the offline
   validators cannot see.
2. **108 Material Instances do not exist.** Until they are created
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
5. **Combat / spider / elevator are scaffolds.** 63 encounters,
   the spider scan, and the elevator shootout are state machines
   and data — no weapon Blueprint, firing animation, spider mesh,
   laser Niagara, or elevator car exists yet.
6. **No UMG widgets.** Dialogue runs on console picks
   (`D.choose()`); there is no clickable dialogue UI, no HUD, no
   chapter-select / journal / settings screen in-engine.
7. **Lighting is data only, never baked.** All lighting rigs are
   plans; Lumen budgets and the hub's 1128-actor bake are
   unmeasured. The hub is the heaviest single bake.
8. **Headache has no gameplay consequence.** Capped at 100, it is
   a vignette/pulse today (Hunter's design call, VS2-11). If it
   stays cosmetic, the ripple cost is only narrative.
9. **The finale is undecided.** Q1 (who fires in 1989) is open —
   J19.4 ends on black by design. Trials 2–7 targets are invented
   fictional figures, not Hunter-approved. The default ending is
   The Witness, and there are now 21 ending lenses, the newest
   three (the_sworn, the_returned, the_kept) on second options so
   the walk ending stays The Witness — the gating question
   (should lenses need side-quest flags instead of main-path
   dialogue picks?) is still his.
10. **Save v6 is untested in-engine.** Slot labels, the quick
    slot and its own backup chain, and the integrity report are
    new in save v6 and have never run in the editor; the
    corrupt-save → `.bak` → `.bak1` → `.bak2` fallback chain is
    untested in-engine; chapter-select loads start at the
    `CHAPTER_MAP` entry state, which differs from the canonical
    walk state for ch. 7, T4, 11b, 13c, and 15 (audit §4).

## 8. How to re-run this audit

```bash
cd ~/workspace/ECHO
python3 Content/Python/echo_kit/echo_validate.py   # must print PASSED (incl. qa audit 14)
python3 Content/Python/echo_kit/intro_validate.py  # must print OK
python3 Content/Python/echo_kit/audit6.py          # expect 18 findings, 0 FIX, 18 notes
python3 Kit/tools/mock_run.py                      # 0 failures on every target
python3 Content/Python/echo_kit/campaign_walk.py   # 202 beats, ending The Witness
```

`echo_validate._qa_audit_11` re-runs `mock_run.py` live for every
stage in `performance.STAGE_ACTORS` and compares against the pins.
`echo_validate._qa_audit_12` checks the editor checklist strings
against the live counts they name. `echo_validate._qa_audit_13`
checks the current-state doc strings (build guide header and §6
table, Grok handoff totals, QA-doc walk header and CW-12, VO
script header) against the live counts they name, and asserts the
register-dependent puzzle/patrol pins (74 / 98) in the
post-register context, including the 7 "a" puzzle keys.
`echo_validate._qa_audit_14` checks the audit-14 sweep strings
(handoff breakdown anchors 64, handoff graphics_detail list to
pass 10, HD5-06 VO text 246/493, audit6 row-count note 59, and
the MANIFEST.json `blue_ceramic_tile` entry with both files on
disk). If a deepening sprint moves a mock count, a beat total, or
a doc string, update `STAGE_ACTORS`, `audit6.MEASURED_MOCK`, the
map budget row, the stage budget, **and** the doc strings together
— the pins drifted apart twice already (audits 10 and 11), the
checklist strings drifted in audit 12, the doc strings drifted in
audit 13, and the handoff breakdown drifted in this audit (§3a),
and the audit is the tripwire for the next time.
