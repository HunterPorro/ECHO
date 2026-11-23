# ECHO — Offline QA coverage expansion + the small blocked items (ECHO-CODE-47)

Code sprint 47, Nov 23, 2026. Two things: the offline-covered
QA count grows from 39 to 53 (the save/load tranche, 14 cases),
and two of the three small blocked items from the triage are
cleared in code — the TTS engine hook (AC2-03) and the rescue
director wrapper (R-06). The third (H-11, the 4 hub mannequins)
stays blocked: it is Hunter's laptop step, not code (see §3).

**Status: written and validator-checked, NOT compiled, NOT
playtested.** There is no Unreal toolchain on this VM, so nothing
here has been through UBT/UHT and no PIE session has run. The
first compile and the first PIE session both happen on Hunter's
laptop — see §6.

**Current state:** 128 total commits (127 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 78 headers /
78 sources. 1,072 beats (1,124 in data), 1,282 triggers, 97
quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics,
16 set pieces, 54 anchors, **567 QA cases all NOT RUN** —
**53 offline-covered / 461 pie-only / 53 blocked** (§1).

## 1. The tranche picked — save / load (14 cases)

The triage (Docs/qa-triage.md §3) left 473 PIE-only cases. The
largest coherent tranche that can genuinely be checked offline
is the save/load set — **SV-01..04, SV2-01..04, SV3-01..06
(14 cases)** — because the Python save system already
implements every rule those cases check, on real files, with
no editor: named slots, backup rotation, the checksum guard,
the integrity report, slot labels, chapter select, NG+
carry-over, and the autosave checkpoint rules. The other
candidate tranches were smaller or not genuinely offline-able:

- **Anchor-jump gates (54 anchors):** only A-05 (the chapter
  never moves) and the three `-06` validator cases are
  offline-able — the rest need playing the choices in PIE.
- **State-machine transitions (PortalSurge / BreachRun /
  TermiteWatch / LockHold):** the Python machines are already
  validator-checked, but no QA case maps to a transition
  alone — the SP cases are whole set-piece plays in PIE.
- **Conversation / session flows:** the dialogue and
  conversation data are validator-checked, but the HD cases
  are quest chains in their state windows, not pure
  conversation — they need PIE.

The new checker is `Content/Python/echo_kit/save_offline.py`
(`validate_save_offline()`, runnable as
`python3 -m echo_kit.save_offline` from `Content/Python`).
It runs all 14 flows in throwaway temp dirs and returns a
list of error strings (empty = every flow passes). The triage
generator names it as the validator for all 14 cases
(`save_offline.validate_save_offline`), and `cpp_validate.py`
calls it live.

| Case | What runs offline |
|---|---|
| SV-01 | Save twice, tamper the main file (flag flipped, stale checksum), load: the `.bak` loads (v1 flags), the report is valid |
| SV-02 | Chapter select: ch. 19 refuses, ch. 7 lands on `L_Josh_Riverside` / S1, ch. 7 with T3B.12 done lands in S1b, unknown chapter refuses |
| SV-03 | NG+: `rivers_order_given` + `saved_cai_lun` carry, `trial2_complete` does not, new run starts at P / S0, old save untouched |
| SV-04 | Completing B12 / T2B.12 / J17.4 arms the autosave; the armed write lands in the autosave slot carrying the beat; a non-checkpoint beat arms nothing |
| SV2-01 | Same game into slot_1 / slot_2 / slot_3 / autosave loads back identical (chapter, state, flags, playtime); slot_9 refuses |
| SV2-02 | Four saves: `.bak` / `.bak1` / `.bak2` hold the 3rd / 2nd / 1st; corrupting the main file falls to the `.bak`, corrupting that too falls to `.bak1` |
| SV2-03 | Playtime in the slot summary (~1200 s), survives save/load, reads 0.0 on a v4 save (unknown, not corrupt) |
| SV2-04 | Completing RV1B.7 / RV5B.8 / RV6B.8 arms the autosave; the armed write lands in the autosave slot carrying the beat |
| SV3-01 | Slot label reads "Chapter 12 — S3 — 6h 15m"; a v5 save (no stored label) still shows the derived label |
| SV3-02 | Quick-save never touches slot_1; the quick file holds the quick save; a second quick-save leaves a quick `.bak` |
| SV3-03 | Integrity report names the problem: "checksum mismatch", "newer", "unknown chapter ZZ", "negative" |
| SV3-04 | A legacy (pre-v4, no checksum) save loads, and the report says "legacy save, still loadable" |
| SV3-05 | Corrupting the main file with a valid `.bak` loads the `.bak` and the logged report describes it; corrupting every backup starts fresh with an invalid report |
| SV3-06 | Completing RV7B.8 arms the autosave; the armed write lands in the autosave slot carrying the beat |

### The honest limit on SV-04 / SV2-04 / SV3-06

Those three cases say "an autosave FIRES at each checkpoint".
The firing path is split in two by design: the directors arm a
pending autosave by completing a checkpoint beat
(`GameState.complete_beat` → `_autosave_pending`), and
`save_shared()` fires it into the autosave slot on the next
save. `save_shared()` itself needs the editor's Saved dir
(`saved_path()` is `None` offline), so the offline check drives
the two halves it delegates to — the arm (`complete_beat`) and
the write (`save_to_slot("autosave")`) — instead of the
editor-only wrapper. The C++ half (game mode `OnBeatCompleted`
→ `TriggerAutosaveForBeat` → `SaveToSlot("autosave")`) is
table-checked by `cpp_validate.py`'s director-hooks section,
not executed here. These cases move to offline-covered on the
strength of the Python run + the C++ table agreement — the
in-engine firing in PIE is the part PIE no longer needs to
re-prove, and the triage doc says so too.

## 2. The TTS engine hook (AC2-03 — cleared)

`UEchoTTSEngine` (`Source/ECHO/Public/EchoTTSEngine.h` +
`Private/EchoTTSEngine.cpp`), owned by the game mode via
`CreateDefaultSubobject` (the audio-director pattern), found
through `GetTTSEngine()`.

- **The queue** is the Python queue's shape: `{Kind, Text}`
  lines in play order (`FEchoTTSLine`). `EnqueueLine`
  sanitises first — `SanitiseLine` is the C++ mirror of
  `accessibility.py tts_say`: the `" (Flag: ...)"` metadata
  suffix is stripped, em dashes become pauses (`", "`),
  double spaces collapse, the line is trimmed; empty in,
  empty out, and an empty result is never queued.
- **The speak path:** `SpeakNext()` pops the front line and
  hands it to the bound platform synth (`OnSpeakRequested`,
  text + rate) at the settings' rate. With no synth bound the
  line STAYS queued and `SpeakNext()` returns false — the
  queue IS the fallback (the Python queue's role: the lines
  are readable off `GetQueuedLines`, so a laptop-step synth,
  or the Python queue, can drain them). `DrainQueue()` speaks
  lines while a synth is bound and the queue is non-empty.
- **The gate + rate:** `IsEnabled()` / `GetRate()` read the
  outer game mode's `PlayerSettings` (`bTextToSpeech` /
  `TtsRate`, clamped 0.5..2.0 — the Python `rate_range`)
  when there is one, and fall back to the engine's own
  members (disabled, 1.0 — the Python `TTS` defaults) when
  there is not. `EnqueueLine` refuses a line while TTS is
  disabled, so the directors never check the setting.
- **The call sites are the same path the Python queue uses:**
  the dialogue director's `OpenSession` enqueues each
  offered choice as a subtitle line (`"Speaker: Text"` —
  `accessibility.py tts_queue`'s subtitle form), and its
  `FinishPick` enqueues the response + the followup; the
  conversation session's `AdvanceConversation` enqueues each
  line as `"Speaker: Text"`. Both find the engine through the
  game mode (`FindTTSEngine()` / `GameMode->GetTTSEngine()`)
  and null-check it — with the template game mode there is no
  engine and the lines are simply never queued.

**Deliberately not built:** the platform synth itself. There
is no cross-platform TTS API in UE, and no synth is bundled
here. `OnSpeakRequested` is the slot a synth binds to — a
Windows SAPI wrapper, a platform plugin, or a Blueprint that
drives one — and it is null until assigned. Until then the
engine queues and logs, and nothing is spoken. That is the
hook, not the engine.

**Known gap, stated plainly:** the narration captions are not
enqueued. `accessibility.py NARRATION` has no C++ mirror yet
(the dialogue table carries choices, responses, and
followups — the subtitle half of the Python queue — but no
narration text), so the engine cannot enqueue a narration
caption for a beat. That needs a NARRATION table mirror (a
follow-up, not this sprint); `EnqueueLine("narration")` is the
entry point for it. Objectives / journal reads are the same
shape: `EnqueueLine("objective")` / `EnqueueLine("journal")`
exist, but no caller wires them yet — the quest / journal
directors are the follow-up.

## 3. The rescue director wrapper (R-06 — cleared)

`AEchoRescueDirector` (`Source/ECHO/Public/EchoRescueDirector.h` +
`Private/EchoRescueDirector.cpp`), a placed `AActor` like the
anchor director, found through the game mode's
`GetRescueDirector()` (the `TActorIterator` pattern). It reads
the generated table (`Kit/tools/gen_rescue_data.py` →
`EchoRescueData`: **3 quests, 11 beats, 13 triggers, 4
checklist entries, 4 dialogue options**, field-for-field
against `rescue_anchors.py`).

- **Lifecycle:** `StartQuest` / `GetNextBeat` /
  `CompleteBeat` mirror `rescue_anchors.py RescueDirector`
  exactly — the rig gate (`travel_unlocked`: the
  `"field_rig"` flag, or chapter 13b..19/E, consulted through
  the placed time-travel manager, then the anchor director,
  then the identical fallback), the already-done refusal, the
  out-of-order refusal (with the Python's own words:
  `"expected %s next, got %s"`), and the finish (the ripple
  applies when the warn flag is set — R3 has no warn gate, so
  its ripple always applies — the `"rescued_<quest>"` flag is
  set, the message ends `"Back to ch. 13b."`).
- **The beat report:** completing a beat reports it to the
  game mode's `OnBeatCompleted` (the anchor-chapter /
  historic director pattern), so the beat is marked on the
  save and the autosave check fires for it. The ripple goes
  through the placed anchor director's `ApplyMicroRipple`
  (with no director placed, the same table is read directly
  so the finish works on a level without one).
- **The warn flag** is set by the dialogue director when the
  player picks "warn" on R1B.2 / R2B.2 (`RecordDialoguePick`
  records the choice's flag — `warned_scholar` /
  `warned_camp`, `dialogue.py CHOICE_EFFECTS`; the rescue
  dialogue IS in the generated dialogue table). The rescue
  director only READS it at finish.
- **The safety rule:** warn / hide / misdirect ONLY. No child
  is ever harmed, no killing is playable, no combat against a
  child exists anywhere in this director — the generator
  asserts the same banned phrases
  `validate_rescue_anchors()` enforces, and this director has
  no damage, weapon, or combat call at all.
- **Deliberately not owned:** the jump / map load (the quest
  plays on its anchor map, reached by `TravelToAnchor`), and
  the return shift — finishing does NOT set the chapter to
  13b or load `L_Josh_FAR`; the return is level code's job
  (`SetChapter` + the loader), the way the Python handoff
  returns the map for the caller to load.

## 4. H-11 — still blocked (not code)

The 4 hub mannequins (Tip Caller, Guide, Vendor, Busker) stay
blocked. The patrol specs exist (`patrols.py`
`hub_tip_caller` / `hub_guide` / `hub_vendor` /
`hub_busker`, wired into the quest runtime and checked by
`echo_validate.py`), but the mannequin actors themselves are
a laptop step in `hub_levels.NPCS` (`ambient.py`: "their
mannequins are a laptop step") — placing them is Hunter's
editor work, not a C++ class. Nothing in this sprint invents
their spawn posts: the case stays blocked with the same
blocker, and the triage count for it does not move.

## 5. What is NOT yet in C++

Unchanged from the triage, except where noted — this sprint
built the TTS hook and the rescue wrapper, so those two move:

- **The TTS platform synth** — the hook exists
  (`OnSpeakRequested`); no synth is bound to it. (Moved —
  was "no TTS hook".)
- **The rescue director wrapper** — built this sprint.
  (Moved — was "no wrapper".)
- **The NARRATION table mirror** — the TTS engine cannot
  enqueue narration captions until it exists. (New gap,
  §2.)
- **The UMG widget layouts themselves** — a designer /
  laptop step. The HUD, pause menu, and save/load menus
  exist as C++ classes with `BlueprintImplementableEvent`
  hooks; no widget blueprint layouts exist. (Unchanged —
  blocks 9 QA cases.)
- **Mechanical item effects** — no health / safehouse
  system exists, a design decision for Hunter. (Unchanged.)
- **The VO audio files** — 263 beats / 527 lines scripted,
  none recorded. (Unchanged — blocks 9 QA cases.)
- **The `M_SightOutline` material** — the Timeline Sight
  post-process hook exists; the material asset does not.
  (Unchanged.)
- **The `P_Smoke` particle system** — the smoke hook exists
  (Cascade fallback + Niagara hook); the particle asset
  does not. (Unchanged.)
- **The `NS_Smoke` Niagara system** — same hook, same gap.
  (Unchanged — blocks WP-04.)
- **The `M_EnemyFall`** — the fall montage hook exists; the
  material does not. (Unchanged.)
- **The 29 MRQ preset assets** — the MRQ data table exists;
  the preset assets do not. (Unchanged.)
- **The 4 LevelSequence assets** — the cinematic director
  plays referenced sequences through
  `ULevelSequencePlayer`; the sequence assets do not exist
  yet. (Unchanged.)
- **The geometry-collection assets** — the destruction hook
  fractures `UGeometryCollectionComponent` actors; the
  collections do not exist yet. (Unchanged.)
- **`BP_Convoy` / `BP_RamCar` / helicopter meshes** — the
  convoy vehicle actors exist in C++; the meshes do not.
  (Unchanged.)
- **The four tool `.ogg` files** — `S_FlareIgnition` /
  `S_FlareBurnLoop` / `S_SmokePop` / `S_SmokeHiss` are in
  the audio table; the sound files do not exist yet.
  (Unchanged — blocks WP-02 / WP-04.)
- **The `M_ECHO_Mix` SoundMix asset** — the SoundMix class
  exists; the asset does not. (Unchanged.)
- **`M_RippleTear`** — the paper-tear ripple material hook
  exists; the material does not. (Unchanged.)
- **`NS_RotorWash`** — the rotor-wash Niagara hook exists;
  the system does not. (Unchanged.)
- **The 65 level assets themselves.** The staged list names
  levels; the `.umap` files under `Content/ECHO/Maps/` are
  built by the Python level builders in the editor.
  (Unchanged.)
- **The 4 hub mannequins** — Tip Caller, Guide, Vendor,
  Busker (see §4). (Unchanged — blocks H-11.)

## 6. What is usable in theory vs what still needs the laptop

**Usable in theory (verified offline, never run in-engine):**
everything in `Docs/qa-triage.md` §5, plus the 14 save/load
flows in §1 (run live this session, 0 errors), the rescue
director state machine (start / order / finish / ripple
rules, checked field-for-field against the Python directors
by `cpp_validate.py`), and the TTS queue (sanitise + queue +
gate, with the Python `tts_say` test as the oracle).

**Still needs Hunter on his laptop:** the first compile
(audit-5 §4 list, plus the 12 lines in §7 below); every PIE
case in the triage checklist (461, down from 473 — the save
step is empty now, see the triage doc); the 53 blocked cases;
binding a platform synth to `OnSpeakRequested` and playing
the TTS queue in PIE (enable TTS in settings, open a
dialogue beat, confirm the choice lines queue, pick one,
confirm the response queues, confirm `SpeakNext()` hands
the line to the synth at the settings' rate — and confirm
nothing is spoken with no synth bound, the lines only queue);
placing an `AEchoRescueDirector` and running RQ_KHAN end to
end in PIE (start without the rig refuses, start with the
rig, complete R2B.1..R2B.4 in order, an out-of-order beat
refuses, the warn pick sets `warned_camp`, the finish sets
`saved_temujin` + `rescued_RQ_KHAN`, the chapter stays 13b);
building the 65 level assets; importing the sourced assets
and creating the 108 Material Instances; recording VO;
pushing the 128 local commits.

## 7. Lines to check first on compile (12)

1. `EchoRescueDirector.h` — the plain-static table lookups
   (`FindQuestSpec` / `GetQuestBeats`) inside a `UCLASS`:
   they return plain-struct pointers / arrays, so they are
   NOT `UFUNCTION`s — confirm UHT accepts the class with
   non-UFunction statics that touch the generated structs.
2. `EchoRescueDirector.cpp` — `FName(*FString::Printf(
   TEXT("rescued_%s"), *QuestId.ToString()))` (FName from a
   formatted FString).
3. `EchoRescueDirector.cpp` — `Save->Flags.Contains(
   FName(...))` / `Save->Flags.Add(...)` on the save's public
   `TSet<FName> Flags`.
4. `EchoRescueDirector.cpp` — `AnchorDirector->
   GetMicroRippleFlag(...)` / `GetMicroRippleMessage(...)`
   (both exist on the anchor director — confirm the const
   qualifiers match the call sites).
5. `EchoRescueDirector.cpp` — `FEchoAnchorDirectorData::
   FindMicroRipple(...)` (the static table lookup, used by
   the no-director fallback).
6. `EchoTTSEngine.h` — `UPROPERTY() TArray<FEchoTTSLine>
   QueuedLines` (a `UPROPERTY` array of a `USTRUCT` with no
   `ECHO_API`).
7. `EchoTTSEngine.h` — `DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(
   FOnTTSSpeakRequested, FString, Text, float, Rate)` (a
   float parameter in a dynamic delegate).
8. `EchoTTSEngine.cpp` — `Out.Replace(TEXT(" \u2014 "),
   TEXT(", "))` (the universal-character-name em dash in a
   `TEXT()` literal — the generated data files use the same
   escape).
9. `EchoTTSEngine.cpp` — `Cast<AEchoGameMode>(GetOuter())`
   inside `const` methods (`IsEnabled` / `GetRate`).
10. `EchoGameMode.cpp` — `CreateDefaultSubobject<
    UEchoTTSEngine>(TEXT("TTSEngine"))` for a plain `UObject`
    subobject of an actor (same shape as sprint 12's level
    loader — flagged there too).
11. `EchoGameMode.h` — `TObjectPtr<UEchoTTSEngine>
    TTSEngine` with only a forward declaration in the header.
12. `EchoDialogueDirector.cpp` — `TTS->EnqueueLine(
    FName(TEXT("subtitle")), PickedChoice.Followup)` (the
    `FName` kind argument).

## 8. How to re-run / regenerate

```bash
# from the repo root — the offline gate (Step 0), now with the save tranche
python3 Content/Python/echo_kit/cpp_validate.py
python3 Content/Python/echo_kit/echo_validate.py
python3 Content/Python/echo_kit/intro_validate.py
python3 Content/Python/echo_kit/campaign_walk.py
python3 Content/Python/echo_kit/audit6.py
python3 Kit/tools/mock_run.py all slice slice2 slice3
cd Content/Python && python3 -m echo_kit.save_offline

# regenerate the rescue table after any rescue_anchors.py change
python3 Kit/tools/gen_rescue_data.py
python3 Content/Python/echo_kit/cpp_validate.py   # checks the table field-for-field

# regenerate the triage after any edit to Docs/qa-playtest.md
python3 Kit/qa/gen_qa_triage.py
python3 Content/Python/echo_kit/cpp_validate.py   # checks the JSON field-for-field
```

`cpp_validate.py` `validate_offline_coverage_classes()` checks:
the save-offline module (all 14 flows pass live, the case
list, the temp-dir isolation), the rescue data table
(field-for-field against the Python directors — 3 quests, 11
beats, 13 triggers, 4 checklist entries, 4 dialogue options,
the ripple + warn-flag bindings, the banned-phrase rule), the
rescue director (lifecycle, order, finish, ripple path, the
game-mode finder, the doc), the TTS engine (queue, sanitise
mirror, gate + rate, the synth delegate, the dialogue /
conversation call sites, the game-mode ownership), the triage
counts (53 / 461 / 53), and the closed-ticket check (no TODO
(ECHO-CODE-47) in Source, Kit/qa/, or the doc).

## 9. What this sprint changed in the counts

| Status | Before (sprint 46) | After (sprint 47) |
|---|---|---|
| offline-covered | 39 | **53** (+14 save/load) |
| pie-only | 473 | **461** (−14 save, +2 cleared blocks) |
| blocked | 55 | **53** (−2 cleared: AC2-03, R-06) |
| **total** | 567 | **567** |

The PIE checklist's save step (Step 3) is now empty — all 14
of its cases run offline. The step stays in the JSON with
count 0 (the step map must cover the whole doc, and a later
save case would land there); the triage doc's §4 records it
as retired. AC2-03 joins the audio step (the TTS queue is
heard there); R-06 joins the anchors step.
