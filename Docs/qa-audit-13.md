# ECHO — QA Audit 13 (sprint 5 of the fifth 10, Nov 22, 2026)

A full QA / readiness pass on HEAD `7deea1f` (69 local commits, nothing
pushed), plus the fixes in this sprint. Everything below was checked
offline on this VM — there is no Unreal Editor here, so **nothing in
this audit is a playtest result**. Every QA case in
`Docs/qa-playtest.md` is still **NOT RUN**.

This audit supersedes `Docs/qa-audit-12.md` as the state of record.
Audit 12 stays as a dated log of the third 10 sprints; its §3a
checklist-string story is the pattern this audit found again (§3a
below), in places no guard covered.

## 1. Current totals (measured, not claimed)

- **930 campaign beats** (982 in the data with the 52 Rivers
  interludes), **1,110 triggers**, **81 quests** (51 hub + 30
  historic), 227 dialogue beats / 458 options (333 with an effect),
  **261 subtitled**, **232 VO beats / 465 lines** (scripted, no
  recording).
- Breakdown: intro 33, Trial 1 20, Trials 2–7 141, Josh arc 143, hub
  quests 266, anchors 58, historic H1–H30 252, rescue anchors 11,
  epilogue 6. Triggers: intro 39, Trial 1 29, Trials 148, Josh 174,
  anchors 61, historic 312, quests 341, epilogue 6.
- Systems: 63 combat encounters, 16 traversal routes, 65 puzzles,
  90 patrols, 13 weapons, 3 difficulty modes, 23 cinematics (MRQ
  specs for all 23), 13 set pieces, 13 camera rails, 4 state machines
  (ConvoyChase, PortalSurge, BreachRun, TermiteWatch), 21 ending
  lenses, 31 narration captions, 74 ambient encounters.
- Journal (audit6-verified via `menus.journal_pages()`): 73 Echoes /
  10 Ledger / 62 journals / 78 conversations.
- Assets: 102 texture keys / 30 models / 14 HDRIs on disk
  (~402 MB, 492 files), catalogue 23/24 (only `MI_Ripple_Paper`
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

## 2. What was checked (all offline)

| Check | Command | Result |
|---|---|---|
| Full validator | `python3 Content/Python/echo_kit/echo_validate.py` | **PASSED** (incl. new `_qa_audit_13` section) |
| Intro validator | `python3 Content/Python/echo_kit/intro_validate.py` | PASSED (33 beats, 39 triggers, 81 quests) |
| Deepen validators | `deepen_validate.py`, `deepen3_validate.py`, `deepen4_validate.py`, `deepen5_validate.py` | All PASSED |
| Other module validators | `hub_life_validate.py`, `systems_deep_validate.py` | All PASSED |
| `epilogue_validate.py` / `unreal_ready.py` as scripts | direct run | Fail on a relative import — pre-existing invocation quirk, not a regression; both pass when imported as `echo_kit.*` modules (see §4) |
| Audit | `python3 Content/Python/echo_kit/audit6.py` | Exit 0, **18 findings, 0 FIX, 18 notes** |
| Mock runs, every target | `python3 Kit/tools/mock_run.py <stage>` for all, intro, hub, josh, trials, anchors, historic, trial1, rivers, design, slice, slice2, slice3, ripple | **0 failures on every target** |
| Campaign walk | `campaign_walk.py` | PASSED (202 beats, 25 chapters, ending The Witness) |
| Slices | `vertical_slice.py`, `vertical_slice_2.py`, `vertical_slice_3.py` | PASSED (53 / 66 / 34 beats) |
| Unreal-ready | `from echo_kit import unreal_ready; validate_unreal_ready()` | `[]` — no errors; 102/102 override lines, 0 on-disk errors, 0/102 MIs created (expected, laptop step) |
| py_compile | whole `Content/Python/` tree | OK |

Mock actor counts (assets-existing run, 0 failures each): all 492,
intro 288, hub 1014, josh 683, trials 626, anchors 387, design 185
(88 dressing + 97 cameras), historic 1817, trial1 617, rivers 167,
slice 905, slice2 683, slice3 683, ripple 728 (729 assets-new variant
differs by 1 ISM actor — pre-existing, both 0 failures).

## 3. Drift found and fixed in this sprint

### 3a. No vacuous pin this time — but the same drift pattern in prose no guard read (real, fixed, guard added)

**No vacuous pin was found:** `performance.STAGE_ACTORS`,
`audit6.MEASURED_MOCK`, and the live `mock_run.py` counts agree
exactly for all 10 guarded stages, and the map budget rows agree
too (hub 1014/1100, trials 626/700, anchors 387/400, rivers office
167/200, josh 683/700, design 185/200). The audit-11 all-stages
guard worked — the pins did not drift.

But the audit-12 pattern was alive in prose that no validator
reads. Four current-state docs carried pre-sprint-4 numbers while
every validator passed:

**`Docs/UNREAL-BUILD-GUIDE.md`** (the laptop guide — the worst
place for stale numbers, since Hunter follows it on his machine):
1. Header: "after sprint 3 of the fifth batch of 10, 67 local
   commits" — now **after sprint 4, 69 local commits**.
2. Header: "912 campaign beats (964 in the data), 252 subtitled,
   223 VO beats / 447 lines" — now **930 (982), 261 subtitled,
   232 / 465**.
3. Header: "58 puzzles" — now **65**; "every QA case (445)" — now
   **457**.
4. §0: hub "(900 mock actors, budget 950)" — now **(1014, 1100)**;
   "project is ~345 MB" — now **~402 MB** (492 files on disk).
5. §3 header: "Import the 96 sourced assets" — now **102**.
6. §4: "All 96 lines are present now" — now **102 lines**.
7. §6 table: slice 2 "60 beats" → **66**; slice 3 "33 beats" →
   **34**; trials "129 beats" → **141**; hub "45 hub quests" →
   **51**; anchors "52 beats" → **58**; all "full-campaign walk,
   190 beats" → **202**.
8. §7: "all 223 VO beats / 447 lines" — now **232 / 465**.
9. §8: deepen3 "Trials 2–7: 129 beats" → **141**; audit6
   "(campaign 912, subtitled 252, VO 223)" → **(930, 261, 232)**.
10. Audit reference: `qa-audit-12.md` → **qa-audit-13.md**.

**`Docs/GROK-HANDOFF.md`:**
1. "912 campaign beats (964 in the data), 1092 triggers" — now
   **930 (982), 1,110 triggers**.
2. "252 subtitled, 223 VO beats / 447 lines" — now **261, 232 /
   465**.
3. "Trials 2–7 (129)" → **141**; "anchors (52)" → **58**.
4. "dialogue choices with real flags (212 dialogue beats, 428
   options)" — now **227 / 458**.
5. "puzzles (58)" → **65**; "patrols (88)" → **90**.
6. "Every QA case (388 in `Docs/qa-playtest.md`)" — now **457**.
7. Audit references: `qa-audit-12.md` → **qa-audit-13.md** (two
   places); "§5 the 96 keys" → **102 keys**.

**`Docs/qa-playtest.md`** (the live QA inventory):
1. Walk header: "one save, 166 beats" — now **202 beats**. This
   one was already stale at audit 12 (walk was 190 then) and no
   guard read it — the oldest stale claim in this audit.
2. CW-12: "Both must still pass with 166 beats" — now **202**.

**`Docs/vo-script.md`** header: "(`VO_SCRIPT`, 223 beats, 447
lines" — now **232 beats, 465 lines**.

**Guard added:** `echo_validate._qa_audit_13` now checks each of
those strings against the live count it names (guide header beats
and commits, §6 slice/trials/hub/anchors/walk numbers, handoff
beats/triggers/QA count, QA-doc walk header and CW-12, VO script
header). A future sprint that moves a count must move the string
too, or the validator fails. File reads skip with a printed note,
not a failure, when the doc is missing (e.g. inside the editor) —
the audit-10 pattern.

### 3b. Register-dependent counts — a fragility, not a bug (real, recorded, guard added)

Two headline counts are only true **after**
`deepen` / `deepen3` / `deepen4` register:

- `puzzles.PUZZLES` is **58 on a bare import** and **65 after
  `DP/D3/D4.register()`** — the 7 "a" puzzles (`B08a`, `T2B.5a`,
  `T3B.4a`, `J11.1a`, `R03a`, `T02a`, `A2B.7b`) are registered by
  the deepen modules, not declared in `puzzles.py`. A standalone
  `import puzzles` sees 58, and `validate_puzzles()` on that bare
  import *fails* with the expected-65 list. The full validator
  sees 65 because `main()` calls `register()` first — which is why
  this never failed a run, and why a naive re-measurement during
  this audit briefly read 58.
- `patrols.PATROLS` is **77 on a bare import** and **90 after
  register()** — same shape, 13 registered patrols.

Both pins (65 puzzles, 90 patrols) are correct in the
full-validator context, and the validator's own checks enforce
them there. The fragility is that the count depends on import
order, so a future reader measuring from a bare import will think
the pin is wrong. `_qa_audit_13` now asserts the 7 "a" puzzle keys
are present in `PUZZLES` and `len(PATROLS) == 90` in the
post-register context, and this audit records the raw numbers
(58 / 77) so the next measurer is not surprised. The right
long-term fix — declaring the "a" puzzles and registered patrols
in their home modules instead of registering them at import —
is a refactor, not this sprint; it is recorded here, not done.

### 3c. The headline "90 patrols" counts one registry, not all patrol specs (definition, recorded)

"90 patrols" is `len(patrols.PATROLS)` after register. The historic
runtime holds a second, separate registry,
`historic_beats.HISTORIC_PATROLS`, with **63 specs** (2 per
historic quest + 3), zero overlap with `PATROLS`. The repo
therefore holds **153 patrol specs** in total. Nothing is wrong —
the two registries serve different runtimes and the GAP-8 guard
keeps them consistent — but the headline number undercounts the
specs a laptop builder will meet. Do not "fix" 90 to 153: the
number is the `PATROLS` pin. This paragraph is the definition.

### 3d. Budget headroom is shrinking on three stages (watch, not a breach)

- josh **683 / 700** (17 left) — Josh deepening 5 added 12 beats
  and the mock followed; the next Josh deepening must raise the
  budget first (hub precedent).
- design **185 / 200** (15 left) — cinematics deepening 3 added 6
  sequences, cameras 73 → 97; the next cinematics pass must raise
  it first.
- anchors **387 / 400** (13 left) — trials/anchors deepening 5
  added 18 beats; the next anchors pass must raise it first.
- Others with room: hub 1014/1100, trials 626/700, rivers 167/200,
  historic 1817/2000, intro 288/400, trial1 617/700, all 492/600.

### 3e. Walk picks grew 63 → 73 (consequence, not a bug)

The full-campaign walk now makes **73 dialogue picks** (was 63 at
audit 12) because Josh deepening 5 added 10 real choices on the
main path. The walk still ends **The Witness** and the slice-3
cold walk still ends **The Quiet Return** — the three newest
lenses (the_sworn, the_returned, the_kept) sit on second options,
as designed. The lens-gating question (should lenses need
side-quest flags instead of main-path dialogue picks?) is still
Hunter's, unchanged since sprint 8 of the first 10.

### 3f. Deliberately NOT fixed (dated logs, not current-state claims)

- Dated plan docs (`Docs/historic-h6-h10-plan.md`,
  `Docs/gameplay-deep-3.md`, `Docs/josh-arc-plan.md`,
  `Docs/gameplay-deep-2.md`, `Docs/historic-h11-h15-plan.md`,
  `Docs/historic-h16-h20-plan.md`, `Docs/trials-plan.md`
  deepening-2 section, `Docs/josh-epilogue-deep3-plan.md`,
  `Docs/audio-menus-accessibility.md` §5, `Docs/ASSETS-SOURCED.md`
  pass-4/5/8 sections, `Docs/game-systems.md` dated "Campaign total
  is now" sections, `Docs/rivers-plan.md` "Counts after sprint 9
  of 10" section, `Docs/trials-anchors-deep5-plan.md` "88 → 90
  patrols" line — that one is now the definition of the 90, see
  §3c) still carry their at-the-time totals. They are dated plan
  docs for a single tranche, not the state of record. The state of
  record is `COOPER_BUILD_NOTES.md` §74,
  `Docs/game-systems.md` §27–§28, and this audit. Do not "fix"
  them by rewriting history — a future audit should check only the
  current-state docs listed in §3a.

## 4. Pre-existing quirks confirmed (not regressions)

- `epilogue_validate.py` and `unreal_ready.py` fail when run as
  scripts (`ImportError: attempted relative import`) and pass when
  imported as `echo_kit.*` modules. Same as audits 10, 11, 12.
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

- **457 distinct QA cases** in `Docs/qa-playtest.md`, every one
  marked NOT RUN. No PASS / FAIL result has ever been recorded.
  By family (largest first): T1 13, CW 12, RV3 12, VS 12, VS2 12,
  VS3 12, D4 10, HS 10, NPC2 10, CD2 9, CD3 9, CD4 9, CD5 9, CD6 9,
  CE 8, D5 8, D6 8, D7 8, D8 8, D9 8, TR 8, TR3 7, then 33
  families of 6 (AC2, AD2, AD3, AD4, AU2, AU3, AU4, CN, CN2, CN3,
  EL2, EL3, EL4, EL5, HD2, HD3, HD4, HD5, JD2, JD3, JD4, JD5, LF2,
  PZ3, RV2, SC, SV3, TD2, TD3, TD4, TD5, VO, VO2), RV 5, AM 4,
  SV 4, SV2 4, WP 4, DF 3, SP2 3, SP3 3, SP4 3, TR2 3, DF2 2,
  DF3 2, DF4 2, WP2 2, WP3 2, WP4 2.
  (Family counts are from the table-cell regex in
  `echo_validate._qa_audit_10`.)
- No Play-In-Editor run, no lighting bake, no MRQ render, no
  packaged build, no in-engine screenshot exists anywhere in the
  repo. The first real screenshot comes from slice 1 on the laptop
  (`Docs/UNREAL-BUILD-GUIDE.md` §6).

## 6. What still needs Hunter's laptop

- Push all 70 local commits (the Nov 21 bundle covers only through
  `80ef2d3`, and its part links expire Nov 23, 07:26 UTC — a fresh
  bundle covering all 69 commits is due now that the fifth batch
  is complete, per Hunter's Nov 22 instruction; the 439 MB bundle
  in `~/workspace/echo-bundle-59-parts/` covers only through
  `d764d00`).
- Import the 102 sourced assets; create the 102 Material Instances
  and uncomment the 102 override lines in `settings.py`
  (`UR.missing_material_instances()` is the list).
- Build slice 1 first (53 beats, 6 maps), bake lighting per map,
  run VS-01–VS-12 in PIE; then slice 2 (66 beats), slice 3
  (34 beats), trials, hub, anchors, historic, rivers, all — in
  that order.
- Everything in "Still needs the laptop" from §73 still stands:
  UMG widgets, NPC Blueprints, MetaHuman cast, Echo car mesh,
  weapon / spider / elevator / convoy Blueprints, Fab downloads,
  MRQ presets, VO recording, lighting bake, first real screenshot.
  The josh stage is the closest budget call (683/700 actors);
  the hub bake (1014 actors) is the heaviest single step.
- Run the 4 Blender scripts in `Kit/blender/` on his machine
  (locker row, Echo dashboard/console, Rivers wall map, classroom
  desk+chair, Echo car body, convoy truck, trophy case, gala
  podium — 8 total, syntax-checked only, never run in Blender)
  and import the FBX props.

## 7. Top 10 in-engine risks (ranked)

1. **Nothing has ever run in Unreal.** Every director, level
   builder, and sequence is Python data + greybox geometry.
   API names, sequence playback, and spawn calls are untested in
   the editor — the first PIE run will find real bugs the offline
   validators cannot see.
2. **102 Material Instances do not exist.** Until they are created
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
   plans; Lumen budgets and the hub's 1014-actor bake are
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
python3 Content/Python/echo_kit/echo_validate.py   # must print PASSED (incl. qa audit 13)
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
register-dependent puzzle/patrol pins (65 / 90) in the
post-register context, including the 7 "a" puzzle keys. If a
deepening sprint moves a mock count, a beat total, or a doc
string, update `STAGE_ACTORS`, `audit6.MEASURED_MOCK`, the map
budget row, the stage budget, **and** the doc strings together —
the pins drifted apart twice already (audits 10 and 11), the
checklist strings drifted in audit 12, and the doc strings
drifted in this audit (§3a), and the audit is the tripwire for the
next time.
