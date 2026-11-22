# ECHO — QA Audit 12 (sprint 10 of the third 10, Nov 22, 2026)

A full QA / readiness pass on HEAD `ed6de02` (58 local commits, nothing
pushed), plus the fixes in this sprint. Everything below was checked
offline on this VM — there is no Unreal Editor here, so **nothing in
this audit is a playtest result**. Every QA case in
`Docs/qa-playtest.md` is still **NOT RUN**.

This audit supersedes `Docs/qa-audit-11.md` as the state of record.
Audit 11 stays as a dated log of the second 10 sprints; its §3a
vacuous-pin story is still the cautionary tale. This audit found no
new vacuous pin — but it found the same drift pattern in a place no
guard covered (§3a below).

## 1. Current totals (measured, not claimed)

- **824 campaign beats** (876 in the data with the 52 Rivers
  interludes), **988 triggers**, **70 quests** (45 hub + 25 historic),
  197 dialogue beats / 398 options, **223 subtitled**,
  **202 VO beats / 405 lines** (scripted, no recording).
- Breakdown: intro 33, Trial 1 20, Trials 2–7 129, Josh arc 131, hub
  quests 230, anchors 52, historic H1–H25 212, rescue anchors 11,
  epilogue 6.
- Systems: 54 combat encounters, 16 traversal routes, 58 puzzles,
  88 patrols, 11 weapons, 3 difficulty modes, 17 cinematics (MRQ
  specs for all 17), 10 set pieces, 10 camera rails, 4 state machines
  (ConvoyChase, PortalSurge, BreachRun, TermiteWatch), 18 ending
  lenses, 31 narration captions, 58 ambient encounters.
- Assets: 90 texture keys / 24 models / 12 HDRIs on disk
  (~355 MB, 436 files), catalogue 23/24 (only `MI_Ripple_Paper`
  left, a torn-paper effect, not a surface), 22 public-domain
  OGG/OGA files, 61 SFX events, 29 music cues.
- Save: `SAVE_VERSION` 6 (checksum guard, atomic save, `.bak`
  fallback, chapter select, NG+ carry-over, autosave checkpoints,
  named save slots, backup rotation, playtime tracking, Rivers
  autosave checkpoints, slot labels, quick slot, integrity report).
- Full-campaign walk: 190 beats, 25 chapters, 63 dialogue picks,
  12 puzzles, 5 live ripples, ending
  **The Witness** on the main path (sprint 8 of the first 10 changed
  the default from The Erased — see §42 of `COOPER_BUILD_NOTES.md`;
  Hunter's call whether the lenses should need side-quest flags).
- Slices: slice 1, 53 beats; slice 2, 60 beats; slice 3, 33 beats.

## 2. What was checked (all offline)

| Check | Command | Result |
|---|---|---|
| Full validator | `python3 Content/Python/echo_kit/echo_validate.py` | **PASSED** (incl. new `_qa_audit_12` section) |
| Intro validator | `python3 Content/Python/echo_kit/intro_validate.py` | PASSED (33 beats, 39 triggers, 70 quests) |
| Deepen validators | `deepen_validate.py`, `deepen3_validate.py`, `deepen4_validate.py` | All PASSED |
| Other module validators | `hub_life_validate.py`, `systems_deep_validate.py` | All PASSED |
| `epilogue_validate.py` / `unreal_ready.py` as scripts | direct run | Fail on a relative import — pre-existing invocation quirk, not a regression; both pass when imported as `echo_kit.*` modules (see §4) |
| Audit | `python3 Content/Python/echo_kit/audit6.py` | Exit 0, **18 findings, 0 FIX, 18 notes** |
| Mock runs, every target | `python3 Kit/tools/mock_run.py <stage>` for all, intro, hub, josh, trials, anchors, historic, trial1, rivers, design, slice, slice2, slice3, ripple | **0 failures on every target** |
| Campaign walk | `campaign_walk.py` | PASSED (190 beats, 25 chapters, ending The Witness) |
| Slices | `vertical_slice.py`, `vertical_slice_2.py`, `vertical_slice_3.py` | PASSED (53 / 60 / 33 beats) |
| Unreal-ready | `from echo_kit import unreal_ready; validate_unreal_ready()` | `[]` — no errors; 90/90 override lines, 0 on-disk errors, 0/90 MIs created (expected, laptop step) |
| py_compile | whole `Content/Python/` tree | OK |

Mock actor counts (assets-existing run, 0 failures each): all 492,
intro 288, hub 900, josh 647, trials 590, anchors 369, design 161
(88 dressing + 73 cameras), historic 1522, trial1 617, rivers 167,
slice 905, slice2 647, slice3 647, ripple 728 (729 assets-new variant
differs by 1 ISM actor — pre-existing, both 0 failures).

## 3. Drift found and fixed in this sprint

### 3a. The editor checklist strings had drifted silently — no guard covered them (real, fixed, guard added)

Unlike audits 10 and 11, **no vacuous pin was found this time**:
`performance.STAGE_ACTORS`, `audit6.MEASURED_MOCK`, and the live
`mock_run.py` counts agree exactly for all 10 guarded stages, and
the map budget rows agree too (hub 900/950, rivers office 167/200).
The audit-11 all-stages guard worked — the pins did not drift.

But the same drift pattern was alive in prose that no validator
reads. `Content/Python/echo_kit/editor_tools.py` carries
human-readable count claims in its `STAGES` descriptions and
`checklist()` expected strings, and four of them were stale while
every validator passed:

1. **"70 MIs to create"** (checklist "unreal ready") — the pack
   has 90 sourced keys since graphics pass 7. Fixed to **90 MIs**.
2. **"L_Hub_Lakemont, 786 actors"** (checklist "build hub") — the
   live hub mock is 900 since hub deepening 4. Fixed to **900**.
3. **"5 anchor/rescue maps, 57 beats"** (checklist "build
   anchors") — anchors are 52 beats and rescue 11, so 63. Fixed to
   **63 beats**.
4. **"Josh arc maps (93 beats, 5 maps)"** (`STAGES` josh) — the
   Josh arc is 131 beats since Josh deepening 4. Fixed to
   **131 beats**.
5. Two more in the same pass: `design_cine` still said "The three
   new cinematics (funeral / elevator / Miami finale)" — now
   **17 sequences, MRQ specs for all 17**; the "cinematics"
   checklist step named 5 of 17 sequences — now **17 sequences
   (ET.build_cinematics()), MRQ specs for all 17**.

**Guard added:** `echo_validate._qa_audit_12` now checks each of
those strings against the live count it names (Josh beats from
`josh_beats.BEATS`, anchor+rescue beats, hub pin, sourced-key
count, cinematic count, VO beat count). A future sprint that moves
a count must move the string too, or the validator fails. The hub
check reads the `STAGE_ACTORS` pin, which `_qa_audit_11` guards
live — the string is only as true as the pin, and that chain is
now explicit in the guard's docstring.

### 3b. Stale current-state claims (fixed, pin or doc — whichever was wrong)

- `Docs/UNREAL-BUILD-GUIDE.md` header: was "after sprint 8 of the
  third 10, 57 local commits" — now **after sprint 9 of the third
  10, 58 local commits**. §6 table: slice 2 was "55 beats" — now
  **60 beats**; slice 3 was "30 beats" — now **33 beats**;
  full-campaign walk was "178 beats" — now **190 beats**. §7: VO
  was "195 beats / 391 lines" — now **202 / 405**. §8 audit6 row:
  subtitled was "214" — now **223**. Audit reference now
  `qa-audit-12.md`.
- `Docs/GROK-HANDOFF.md` "What is done": QA cases were "318" —
  now **388**; "MRQ presets for the 11 cinematics" — now **17
  cinematics**; audit reference now `qa-audit-12.md` (two places).
- `Content/Python/echo_kit/audit6.py` doc-counts label: the
  editor_tools VO claim was labelled `:147` but the string sits on
  line **149** (pre-existing 2-line label drift; the check itself
  never read the file, so it passed — the label is now correct).
  Its build-notes NOTE now points at **§64** (this sprint) as the
  latest section.

### 3c. Deliberately NOT fixed (dated logs, not current-state claims)

- Dated plan docs (`Docs/historic-h6-h10-plan.md`,
  `Docs/gameplay-deep-3.md`, `Docs/josh-arc-plan.md`,
  `Docs/gameplay-deep-2.md`, `Docs/historic-h11-h15-plan.md`,
  `Docs/historic-h16-h20-plan.md`, `Docs/trials-plan.md`
  deepening-2 section, `Docs/josh-epilogue-deep3-plan.md`,
  `Docs/audio-menus-accessibility.md` §5, `Docs/ASSETS-SOURCED.md`
  pass-4/5 sections, `Docs/game-systems.md` dated "Campaign total
  is now" sections, `Docs/rivers-plan.md` "Counts after sprint 9
  of 10" section) still carry their at-the-time totals. They are
  dated plan docs for a single tranche, not the state of record.
  The state of record is `COOPER_BUILD_NOTES.md` §64,
  `Docs/game-systems.md` §27–§28, and this audit. Do not "fix"
  them by rewriting history — a future audit should check only the
  current-state docs listed in §3b.

## 4. Pre-existing quirks confirmed (not regressions)

- `epilogue_validate.py` and `unreal_ready.py` fail when run as
  scripts (`ImportError: attempted relative import`) and pass when
  imported as `echo_kit.*` modules. Same as audits 10 and 11.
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

- **388 distinct QA cases** in `Docs/qa-playtest.md`, every one
  marked NOT RUN. No PASS / FAIL result has ever been recorded.
  By family (largest first): T1 13, RV3 12, VS3 12, CW 12, VS2 12,
  VS 12, D4 10, NPC2 10, CD5 9, HS 9, CD2 9, CD3 9, CD4 9, D5 8,
  TR 8, CE 8, D7 8, D6 8, TR3 7, then 27 families of 6 (VO2, AU2,
  HD3, AC2, JD4, TD2, AD2, HD2, JD3, CN2, TD3, RV2, SV3, EL2, CN,
  LF2, EL4, AD4, TD4, AD3, PZ3, EL3, VO, SC, AU3, JD2, HD4), RV 5,
  SV2 4, AM 4, WP 4, SV 4, DF 3, TR2 3, SP2 3, SP3 3, DF3 2, WP3 2,
  WP2 2, DF2 2.
- No Play-In-Editor run, no lighting bake, no MRQ render, no
  packaged build, no in-engine screenshot exists anywhere in the
  repo. The first real screenshot comes from slice 1 on the laptop
  (`Docs/UNREAL-BUILD-GUIDE.md` §9).

## 6. What still needs Hunter's laptop

- Push all 59 local commits (the Nov 21 bundle covers only through
  `80ef2d3`, and its part links expire Nov 23, 07:26 UTC — a fresh
  bundle covering all 59 commits is due right after this sprint,
  per Hunter's Nov 22 instruction).
- Import the 90 sourced assets; create the 90 Material Instances
  and uncomment the 90 override lines in `settings.py`
  (`UR.missing_material_instances()` is the list).
- Build slice 1 first (53 beats, 6 maps), bake lighting per map,
  run VS-01–VS-12 in PIE; then slice 2 (60 beats), slice 3
  (33 beats), trials, hub, anchors, historic, rivers, all — in
  that order.
- Everything in "Still needs the laptop" from §53 still stands:
  UMG widgets, NPC Blueprints, MetaHuman cast, Echo car mesh,
  weapon / spider / elevator / convoy Blueprints, Fab downloads,
  MRQ presets, VO recording, lighting bake, first real screenshot.
  The rivers office is the closest budget call (167/200 actors);
  the hub bake (900 actors) is the heaviest single step.

## 7. Top 10 in-engine risks (ranked)

1. **Nothing has ever run in Unreal.** Every director, level
   builder, and sequence is Python data + greybox geometry.
   API names, sequence playback, and spawn calls are untested in
   the editor — the first PIE run will find real bugs the offline
   validators cannot see.
2. **90 Material Instances do not exist.** Until they are created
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
5. **Combat / spider / elevator are scaffolds.** 54 encounters,
   the spider scan, and the elevator shootout are state machines
   and data — no weapon Blueprint, firing animation, spider mesh,
   laser Niagara, or elevator car exists yet.
6. **No UMG widgets.** Dialogue runs on console picks
   (`D.choose()`); there is no clickable dialogue UI, no HUD, no
   chapter-select / journal / settings screen in-engine.
7. **Lighting is data only, never baked.** All lighting rigs are
   plans; Lumen budgets and the hub's 900-actor bake are
   unmeasured. The hub is the heaviest single bake.
8. **Headache has no gameplay consequence.** Capped at 100, it is
   a vignette/pulse today (Hunter's design call, VS2-11). If it
   stays cosmetic, the ripple cost is only narrative.
9. **The finale is undecided.** Q1 (who fires in 1989) is open —
   J19.4 ends on black by design. Trials 2–7 targets are invented
   fictional figures, not Hunter-approved. The default ending is
   The Witness, and there are now 18 ending lenses, all three of
   the newest (the_sworn, the_returned, the_kept) on second options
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
python3 Content/Python/echo_kit/echo_validate.py   # must print PASSED (incl. qa audit 12)
python3 Content/Python/echo_kit/intro_validate.py  # must print OK
python3 Content/Python/echo_kit/audit6.py          # expect 18 findings, 0 FIX, 18 notes
python3 Kit/tools/mock_run.py                      # 0 failures on every target
python3 Content/Python/echo_kit/campaign_walk.py   # 190 beats, ending The Witness
```

`echo_validate._qa_audit_11` re-runs `mock_run.py` live for every
stage in `performance.STAGE_ACTORS` and compares against the pins.
`echo_validate._qa_audit_12` checks the editor checklist strings
against the live counts they name (Josh beats, anchor+rescue
beats, hub pin, sourced-key count, cinematic count, VO beats). If
a deepening sprint moves a mock count or a beat total, update
`STAGE_ACTORS`, `audit6.MEASURED_MOCK`, the map budget row, the
stage budget, **and** the editor_tools strings together — the pins
drifted apart twice already (audits 10 and 11), and the strings
drifted in this audit (§3a), and the audit is the tripwire for the
next time.
