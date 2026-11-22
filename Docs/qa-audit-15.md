# ECHO — QA Audit 15 (sprint 5 of the seventh 10, Nov 22, 2026)

A full QA / readiness pass on HEAD `53ee26c` (79 local commits, nothing
pushed), plus the fixes in this sprint. Everything below was checked
offline on this VM — there is no Unreal Editor here, so **nothing in
this audit is a playtest result**. Every QA case in
`Docs/qa-playtest.md` is still **NOT RUN**.

This audit supersedes `Docs/qa-audit-14.md` as the state of record.
Audit 14 stays as a dated log of the sixth batch; its §3a
checklist-string story is the pattern this audit found again (§3a
below), in places no guard covered — including two the audit-12
guard itself could not see (the checklist's josh actors and audio
file count).

## 1. Current totals (measured, not claimed)

- **1,032 campaign beats** (1,084 in the data with the 52 Rivers
  interludes), **1,232 triggers**, **92 quests** (57 hub + 35
  historic), 253 dialogue beats / 510 options, **293 subtitled**
  (253 dialogue + 47 narration, 7 beats both), **258 VO beats /
  517 lines** (scripted, no recording).
- Breakdown: intro 33, Trial 1 20, Trials 2–7 149, Josh arc 155, hub
  quests 302, anchors 64, historic H1–H35 292, rescue anchors 11,
  epilogue 6. Triggers: intro 39, Trial 1 29, Trials 160, Josh 186,
  anchors 67, historic 362, quests 383, epilogue 6 (rescue anchors
  hold 13 more triggers outside the 1,232 headline — same
  convention as audit 14).
- Systems: 72 combat encounters, 16 traversal routes, 74 puzzles
  (67 on a bare import — see §3b), 98 patrols (85 bare), 14 weapons,
  3 difficulty modes, 29 cinematics (MRQ specs for all 29), 16 set
  pieces, 16 camera rails, 4 state machines (ConvoyChase, PortalSurge,
  BreachRun, TermiteWatch), 24 ending lenses, 47 narration captions,
  90 ambient encounters.
- Journal (audit6-verified via `menus.journal_pages()`): 82 Echoes /
  10 Ledger / 83 journals / 82 conversations.
- Assets: 108 texture keys / 33 models / 15 HDRIs on disk
  (~428 MB, 523 files: 297 texture + 157 model + 15 HDRI + 34 audio
  + 18 derived + 2 manifests), catalogue 23/24 (only `MI_Ripple_Paper`
  left, a torn-paper effect, not a surface), 34 public-domain
  OGG/OGA files, 73 SFX events, 41 music cues.
- Save: `SAVE_VERSION` 6 (checksum guard, atomic save, `.bak`
  fallback, chapter select, NG+ carry-over, autosave checkpoints,
  named save slots, backup rotation, playtime tracking, Rivers
  autosave checkpoints, slot labels, quick slot, integrity report).
- Full-campaign walk: 214 beats, 25 chapters, 73 dialogue picks,
  12 puzzles, 5 live ripples, ending
  **The Witness** on the main path (sprint 8 of the first 10 changed
  the default from The Erased — see §42 of `COOPER_BUILD_NOTES.md`;
  Hunter's call whether the lenses should need side-quest flags).
  The slice-3 cold walk still ends **The Quiet Return**.
- Slices: slice 1, 53 beats; slice 2, 67 beats; slice 3, 35 beats.
- Budgets (mock actors / budget): all 492/600, intro 288/400, hub
  1128/1250, josh 719/750, trials 654/700, anchors 405/450, design
  209/250, historic 2112/2200, trial1 617/700, rivers 167/200.

## 2. What was checked (all offline)

| Check | Command | Result |
|---|---|---|
| Full validator | `python3 Content/Python/echo_kit/echo_validate.py` | **PASSED** (incl. new `_qa_audit_15` section) |
| Intro validator | `python3 Content/Python/echo_kit/intro_validate.py` | PASSED (33 beats, 39 triggers, 92 quests) |
| Deepen validators | `deepen_validate.py`, `deepen3_validate.py`, `deepen4_validate.py`, `deepen5_validate.py`, `deepen6_validate.py` | All PASSED |
| Other module validators | `hub_life_validate.py`, `systems_deep_validate.py` | All PASSED |
| Trials difficulty | `trials_difficulty.validate_trials_difficulty()` imported as `echo_kit.*` | `[]` — no errors (7 trials, one entry each; every `worst_case_resume` is a real autosave checkpoint) |
| Hub economy | `hub_economy.validate_economy()` imported as `echo_kit.*` | `[]` — no errors (payouts 40+30+50+20+35+25 = 200 scrip; max item 120 <= 200; no item promises trust/timeline/trial/ripple/fixed point) |
| Combat fairness | `combat_fairness.validate_combat_fairness()` imported as `echo_kit.*` | `[]` — no errors (72 entries, one per encounter, min warning 3.0s design-time) |
| Audio mix | `audio_mix.validate_audio_mix()` imported as `echo_kit.*` | `[]` — no errors (34 files / 73 SFX / 41 cues, mix table) |
| Josh continuity | `josh_continuity.validate_josh_continuity()` imported as `echo_kit.*` | `[]` — no errors (155 beats, continuity table) |
| Cinematics continuity | `cinematics_continuity.validate_cinematics_continuity()` imported as `echo_kit.*` | `[]` — no errors (6 new sequences, all follows on the main path) |
| `epilogue_validate.py` / `unreal_ready.py` / `trials_difficulty.py` as scripts | direct run | Fail on a relative import — pre-existing invocation quirk, not a regression; all three pass when imported as `echo_kit.*` modules (see §4) |
| Audit | `python3 Content/Python/echo_kit/audit6.py` | Exit 0, **18 findings, 0 FIX, 18 notes** |
| Mock runs, every target | `python3 Kit/tools/mock_run.py <stage>` for all, intro, hub, josh, trials, anchors, historic, trial1, rivers, design, slice, slice2, slice3, ripple | **0 failures on every target** |
| Campaign walk | `campaign_walk.py` | PASSED (214 beats, 25 chapters, ending The Witness) |
| Slices | `vertical_slice.py`, `vertical_slice_2.py`, `vertical_slice_3.py` | PASSED (53 / 67 / 35 beats) |
| Unreal-ready | `from echo_kit import unreal_ready; validate_unreal_ready()` | `[]` — no errors; 108/108 override lines, 0 on-disk errors, 0/108 MIs created (expected, laptop step) |
| py_compile | whole `Content/Python/` tree | OK |

Mock actor counts (assets-existing run, 0 failures each): all 492,
intro 288, hub 1128, josh 719, trials 654, anchors 405, design 209
(88 dressing + 121 cameras), historic 2112, trial1 617, rivers 167,
slice 905, slice2 719, slice3 719, ripple 728 (729 assets-new variant
differs by 1 ISM actor — pre-existing, both 0 failures).

## 3. Drift found and fixed in this sprint

### 3a. Stale prose in places no guard read (real, fixed, guard added)

Audit 14's guard caught the doc-string drift it was built for — the
guide header, §6 table, handoff totals, QA-doc walk header and CW-12,
and VO script header all still agree with the live counts. But the
audit-15 sweep found eight more stale claims, in places the audit-13/14
guards did not look:

1. **`Content/Python/echo_kit/editor_tools.py` checklist, "build josh" — "647 actors".**
   The live josh mock is **719** since Josh deepening 6 (sprint 3 of
   this batch: +36 actors, budget raised 700 → 750). The audit-12
   guard checked the checklist's hub actors, anchor beats, cinematics
   and VO beats — but not the josh step. Now **"5 Josh maps, 719
   actors"**. This one was flagged in the sprint-4 build notes as
   belonging to the next audit sweep; it is fixed here.
2. **`editor_tools.py` checklist, "menus + audio" — "28 audio files on disk".**
   The live sourced-audio count is **34** since audio deepening 5
   (sprint 1 of this batch: 6 new public-domain files). Same guard
   gap as (1): audit 12 checked the VO-beats half of that step's
   string, not the file count. Now **"34 audio files on disk"**.
3. **`Docs/UNREAL-BUILD-GUIDE.md` §8 table — "subtitled 287" (audit6 row) and "josh 683, design 185" (mock_run row).**
   Live subtitled is **293** since cinematics deepening 4 added 6
   narration captions; live mock counts are **josh 719** and **design
   209** (24 new shots outgrew the 200 budget, raised to 250). Now
   **293 / 719 / 209**. The §8 echo_validate row also listed only
   "graphics detail 1/3/4" — now **1/3/4/5/6/7/8/9/10** — and the §6
   lighting sentence stopped at `graphics_detail5.py` — now it names
   passes 6–10 (9 + 7 + 5 + 5 + 5 lighting-polish entries, 30
   dressing items each).
4. **Import-folder size — "~424 MB" (guide header + §0, handoff) and "~187 MB" (assets checklist step 1).**
   Live `du -sh` is **~428 MB, 523 files** (297 texture + 157 model
   + 15 HDRI + 34 audio + 18 derived + 2 manifests). The 424 figure
   was the sixth-batch size; the audio sprint's 6 files and the
   graphics passes moved it. The 187 figure was the third-pass size,
   still sitting in the live checklist step 1. Now **~428 MB**
   everywhere it is a current claim. The per-pass running totals in
   the assets doc §1 stopped at the seventh pass (~345 MB, 430
   files); the paragraph now carries the tenth-pass total too.
5. **`Docs/qa-playtest.md` — the CN4/SP5 block twice.**
   The cinematics-deepening-4 rows (CN4-01–CN4-06, SP5-01–SP5-03)
   appeared verbatim twice in a row (lines 691–699 and 700–708):
   528 case rows but only 519 distinct ids. The validator's pin
   counts distinct ids, so it passed with the duplication in place.
   The second copy is deleted; the doc now has **519 rows, 519
   distinct, 0 duplicates**, all NOT RUN except the two BLOCKED
   open-decision rows (T1-13, TR-08 — see §5).
6. **`Docs/qa-playtest.md` VO-01 and VO2-01 — "114 beats, 229 lines".**
   The live VO script is **258 beats / 517 lines**. VO-01 states the
   current total, VO2-01 states it against `audio.vo_lines()` — both
   fixed in place. HD2-06 quoted the same old totals for a
   deepening-2 case; it is re-scoped to what it actually tests
   ("covers the 6 new B5 dialogues"), and CN3-06 is re-scoped the
   same way ("the 23 sequences through deepening 3") instead of
   claiming all sequences.
7. **`Docs/qa-playtest.md` AU4-05 — "28 files ... pins 35 cues / 67 SFX / 28 files".**
   Live audio is **34 files, 41 cues, 73 SFX**. Fixed in place; the
   SHA-1 claim is untouched (still true — `audio.py` verifies SHA-1
   against the Commons API).
8. **Stale failure messages inside the guards themselves.**
   `_qa_audit_13` checked "79 local commits" but its message said
   "does not say 78", and its handoff message said "does not say 510
   QA cases" while checking 519. Both messages now name the count
   the check actually pins. The `_qa_audit_13` / `_qa_audit_14`
   commit pins moved 79 → 80 with the commit count, the sprint
   string moved to "sprint 5 of the seventh batch", and all
   "qa-audit-14.md" references in the guards and the pack moved to
   **qa-audit-15.md**, per the audit-13 precedent.

**Guard added:** `echo_validate._qa_audit_15` now checks the
checklist strings (josh 719, 34 audio files), the guide §8 rows
(subtitled 293, josh 719 / design 209, graphics detail list to 10),
the guide §6 lighting list (reaches `graphics_detail10.py`), the
~428 MB size in the guide / handoff / assets checklist, the assets
§1 tenth-pass totals (523 files), the QA case texts (VO-01, VO2-01,
HD2-06, CN3-06, AU4-05), and that the QA inventory has 519 rows
and 519 distinct ids (no duplicates). It re-asserts the
register-dependent puzzle/patrol pins (74 / 98, 7 "a" keys).

### 3b. Register-dependent counts — a fragility, not a bug (re-verified, unchanged)

Same shape as audits 13 and 14:

- `puzzles.PUZZLES` is **67 on a bare import** and **74 after
  `DP/D3/D4.register()`** — the 7 "a" puzzles (`B08a`, `T2B.5a`,
  `T3B.4a`, `J11.1a`, `R03a`, `T02a`, `A2B.7b`) are registered by
  the deepen modules, not declared in `puzzles.py`.
- `patrols.PATROLS` is **85 on a bare import** and **98 after
  register()** — same shape, 13 registered patrols.

Both pins (74 puzzles, 98 patrols) are correct in the
full-validator context, and `_qa_audit_15` asserts them there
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

### 3d. Budget headroom (watch, not a breach)

- josh **719 / 750** (31 left) — deepening 6 raised the budget
  700 → 750 on the 719 measurement; headroom is back.
- design **209 / 250** (41 left) — deepening 4 raised the budget
  200 → 250 on the 209 measurement; headroom is back.
- historic **2112 / 2200** (88 left) — the next historic pass must
  raise it first.
- Others with room: hub 1128/1250, trials 654/700, anchors 405/450,
  rivers 167/200, intro 288/400, trial1 617/700, all 492/600.

### 3e. Save v6, trials difficulty, hub economy, combat fairness, audio mix, Josh continuity, cinematics continuity — checked for internal contradictions (none found)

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
- **Combat fairness:** 72 entries, one per encounter, min warning
  3.0s design-time — `validate_combat_fairness()` returns no
  errors. All 72 encounters (63 base + 9 deepening 7) are covered,
  including the 9 new H31–H35 / hub-quest encounters and the
  fireman's axe.
- **Audio mix:** 34 files / 73 SFX / 41 music cues, mix table
  present — `validate_audio_mix()` returns no errors.
- **Josh continuity:** 155 beats, continuity table —
  `validate_josh_continuity()` returns no errors.
- **Cinematics continuity:** 6 new sequences, every follows
  reference is an older sequence whose beat is on the 214-beat
  campaign walk — `validate_cinematics_continuity()` returns no
  errors.
- Audit6's own doc-counts note is computed live from
  `COOPER_BUILD_NOTES.md` (latest `## §N` header), so it cannot
  go stale; it currently reads §84.

### 3f. Deliberately NOT fixed (dated logs, not current-state claims)

- Dated plan docs (`Docs/historic-h6-h10-plan.md`,
  `Docs/historic-h16-h20-plan.md`, `Docs/gameplay-deep-2.md`,
  `Docs/gameplay-deep-4.md`, `Docs/josh-epilogue-deep2-plan.md`,
  `Docs/josh-epilogue-deep3-plan.md`, `Docs/trials-plan.md`
  deepening-2 section, `Docs/josh-arc-plan.md`,
  `Docs/audio-menus-accessibility.md` §5,
  `Docs/ASSETS-SOURCED.md` per-pass sections (§1 third pass still
  says ~187 MB / 269 files — that was the third pass, and the
  paragraph now also carries the tenth-pass total),
  `Docs/game-systems.md` dated "Campaign total is now" sections,
  `Docs/rivers-plan.md` "Counts after sprint 9 of 10" section,
  `Docs/trials-anchors-deep5-plan.md` "88 → 90 patrols" line,
  `Docs/design-realism-10.md` "(71 local commits, 466 QA cases"),
  `Docs/qa-audit-14.md` itself (superseded, kept as the sixth-batch
  log) still carry their at-the-time totals. They are dated plan
  docs for a single tranche, not the state of record. The state of
  record is `COOPER_BUILD_NOTES.md` §84,
  `Docs/game-systems.md` §27–§28, and this audit. Do not "fix"
  them by rewriting history — a future audit should check only the
  current-state docs listed in §3a.

## 4. Pre-existing quirks confirmed (not regressions)

- `epilogue_validate.py`, `unreal_ready.py`, and
  `trials_difficulty.py` fail when run as scripts (`ImportError:
  attempted relative import`) and pass when imported as `echo_kit.*`
  modules. Same as audits 10, 11, 12, 13, 14 for the first two.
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

- **519 distinct QA cases** in `Docs/qa-playtest.md`, every one
  marked NOT RUN except two BLOCKED rows (T1-13, TR-08 — open
  decisions for Hunter, not playtest results). No PASS / FAIL
  result has ever been recorded. Verified this session by parsing
  the table: 519 case rows, 519 distinct ids, 0 duplicates (the
  CN4/SP5 duplication fixed in §3a.5 would have read 528 rows /
  519 distinct). All case ranges the build guide references
  (VS-01–VS-12, VS2-01–VS2-12, CE-01–CE-08, VS3-01–VS3-12,
  SC-01–SC-06, AD2-01–AD2-06, HS-01–HS-11, RV-01–RV-05,
  RV2-01–RV2-06, RV3-01–RV3-12, CW-01–CW-12) exist in the doc
  with the right counts. By family (largest first): T1 13, CW 12,
  RV3 12, VS 12, VS2 12, VS3 12, HS 11, D4 10, NPC2 10, CD2 9,
  CD3 9, CD4 9, CD5 9, CD6 9, CD7 9, CE 8, D5 8, D6 8, D7 8, D8 8,
  D9 8, D10 8, TR 8, HD6 7, TD6 7, TR3 7, CF7 1, DF5 1, WP5 1,
  then 37 families of 6 (AC2, AD2, AD3, AD4, AU2, AU3, AU4, AU5,
  CN, CN2, CN3, CN4, EL2, EL3, EL4, EL5, EL6, HD2, HD3, HD4, HD5,
  JD2, JD3, JD4, JD5, JD6, LF2, PZ3, RV2, SC, SV3, TD2, TD3,
  TD4, TD5, VO, VO2), RV 5, AM 4, SV 4, SV2 4, WP 4, DF 3,
  SP2 3, SP3 3, SP4 3, SP5 3, TR2 3, DF2 2, DF3 2, DF4 2, WP2 2,
  WP3 2, WP4 2.
  (Family counts are from the table-cell regex in
  `echo_validate._qa_audit_15`.)
- No Play-In-Editor run, no lighting bake, no MRQ render, no
  packaged build, no in-engine screenshot exists anywhere in the
  repo. The first real screenshot comes from slice 1 on the laptop
  (`Docs/UNREAL-BUILD-GUIDE.md` §6).

## 6. What still needs Hunter's laptop

- Push all 80 local commits (the Nov 22 bundle covers only through
  `831bb2b`, and its part links expire Nov 23, 07:26 UTC — a fresh
  bundle covering all 80 commits is due now that the seventh batch
  is complete, per Hunter's Nov 22 instruction; the 487 MB bundle
  in `~/workspace/echo-bundle-70-parts/` covers only through
  `831bb2b`).
- Import the 108 sourced assets; create the 108 Material Instances
  and uncomment the 108 override lines in `settings.py`
  (`UR.missing_material_instances()` is the list).
- Build slice 1 first (53 beats, 6 maps), bake lighting per map,
  run VS-01–VS-12 in PIE; then slice 2 (67 beats), slice 3
  (35 beats), trials, hub, anchors, historic, rivers, all — in
  that order.
- Everything in "Still needs the laptop" from §74 still stands:
  UMG widgets, NPC Blueprints, MetaHuman cast, Echo car mesh,
  weapon / spider / elevator / convoy Blueprints, Fab downloads,
  MRQ presets, VO recording, lighting bake, first real screenshot.
  The josh stage is the closest budget call (719/750 actors);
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
5. **Combat / spider / elevator are scaffolds.** 72 encounters,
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
   The Witness, and there are now 24 ending lenses, the newest
   three (the_uncounted, the_cold, the_dark_lamp) on second options
   so the walk ending stays The Witness — the gating question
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
python3 Content/Python/echo_kit/echo_validate.py   # must print PASSED (incl. qa audit 15)
python3 Content/Python/echo_kit/intro_validate.py  # must print OK
python3 Content/Python/echo_kit/audit6.py          # expect 18 findings, 0 FIX, 18 notes
python3 Kit/tools/mock_run.py                      # 0 failures on every target
python3 Content/Python/echo_kit/campaign_walk.py   # 214 beats, ending The Witness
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
pass 10, HD5-06 VO text 258/517, audit6 row-count note 59, and
the MANIFEST.json `blue_ceramic_tile` entry with both files on
disk). `echo_validate._qa_audit_15` checks the audit-15 sweep
strings (checklist josh 719 / 34 audio files, guide §8 subtitled
293 and mock counts josh 719 / design 209, guide §6 lighting list
to pass 10, ~428 MB in the guide / handoff / assets checklist,
assets §1 tenth-pass totals, QA case texts VO-01 / VO2-01 /
HD2-06 / CN3-06 / AU4-05, and 519 QA rows with 519 distinct ids).
If a deepening sprint moves a mock count, a beat total, or a doc
string, update `STAGE_ACTORS`, `audit6.MEASURED_MOCK`, the map
budget row, the stage budget, **and** the doc strings together —
the pins drifted apart twice already (audits 10 and 11), the
checklist strings drifted in audit 12, the doc strings drifted in
audit 13, the handoff breakdown drifted in audit 14, and the
checklist + QA-doc strings drifted in this audit (§3a), and the
audit is the tripwire for the next time.
