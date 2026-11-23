# Beat-Level Time-Travel Gate + Headache Recovery — Code Sprint 7 (Nov 22, 2026)

Beat-level time-travel gate (ECHO-CODE-3) + headache recovery, both
closing gaps the earlier code sprints left open. The time-travel
manager previously gated shifts only at chapter granularity; it now
reads the save's completed beats, so a shift is refused until the
story beat that earns it is finished. And the headache meter, which
sprint 6 left with no way down at all, now recovers out of danger
and resets on a chapter change.

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"First compile" below, and "Lines to check first" for the exact lines
the author is least sure about.

## Files

| File | What it is |
|---|---|
| `Source/ECHO/Public/EchoTimelineTypes.h` + `Private/EchoTimelineTypes.cpp` | Per-state beat-requirement table (`GetBeatRequirementsForState`), FAR-trust gate flag + threshold |
| `Source/ECHO/Public/EchoSaveGame.h` + `Private/EchoSaveGame.cpp` | `GetFarTrust()` (mirrors `quests.py far_trust`) and `CanEnterS3a()` |
| `Source/ECHO/Public/TimeTravelManager.h` + `Private/TimeTravelManager.cpp` | `BeatGate` / `FarTrustGate` results, `CheckShift`, `GetShiftBlockReason` |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | Headache recovery in `Tick`, `IsInDanger`, `IsTimelineSightActive`, chapter-change reset in `SetChapter` |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_timetravel_classes()` section |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-3 marked done |

No new classes: both pieces live on existing classes, so no new
`.h` / `.cpp` files.

## The beat-level gate (ECHO-CODE-3)

### What it is

`ATimeTravelManager::CanShiftTo` used to check three things: known
state, forward only, chapter gate. It now checks five, in this
order:

1. Known state (`Invalid` is refused).
2. Forward only in the story order.
3. **Beat gate (new):** every beat in
   `FEchoTimelineData::GetBeatRequirementsForState(TargetState)`
   must already be in the save's `CompletedBeats`. The first missing
   beat, in table order, is the one the block reason names.
4. **FAR-trust gate (new, S3a only):** the save's FAR trust must
   be >= 3 (`UEchoSaveGame::CanEnterS3a`).
5. Chapter gate (unchanged): the save's chapter must be at or past
   the target state's required chapter.

Beats are checked before chapters on purpose: a shift blocked on
story progress says "finish B12 first", not "chapter 6b", so the
player is never told to grind a chapter when the missing thing is
a beat.

### The requirement table

Copied from `timeline.py` `STATES[].requires` and the directors'
handoff beats (`game_state.py` `TRIAL*_TO_*` / `DETOUR_ARRIVALS`).
Nothing here is invented — if the Python changes a requirement,
this table is wrong and must be re-mirrored.

| Target state | Required beats | Source |
|---|---|---|
| S1 Ripple | B12 | "Trial 1 complete" — `TRIAL1_TO_TRIALS2` from_beat |
| S1a Saved Block | T2B.12 | "Trial 2 complete" — `TRIALS2_TO_TRIALS3` from_beat |
| S1b Rivers' City | T3B.12 | "Trial 3 complete" — `TRIALS3_TO_JOSH` from_beat |
| S2 Fracture | T3B.12, J07.5 | "Trial 3 complete + ch. 7 ripple" — J07.5 is the ch. 7 ripple beat (`josh_beats.py` `TRG_J07_Ripple`, ripple S1 -> S2) |
| S2a The Severed Line | T4B.7 | "Trial 4 complete" — `TRIAL4_TO_11B` from_beat |
| S3 Martial Law | T5B.7 | "Trial 5 complete" — `TRIAL5_TO_12` from_beat |
| S3a No Home | T6B.7 + FAR trust >= 3 | "Trial 6 complete + FAR trust >= 3" — `TRIAL6_TO_13C` from_beat + `quests.py FAR_TRUST_FOR_S3A` |
| S4 Lockdown | T7B.7 | "Trial 7 complete" — `TRIAL7_TO_15` from_beat |
| S5 Restored | J17.4 | "J17.4 portal jump (ch. 17)" — `josh_beats.py` `TRG_J17_Jump`, ripple S4 -> S5 |

S0 has no gate. Note the S2 row: the "ch. 7 ripple" is a real
beat, J07.5 ("The Ripple", ch. 7), not a chapter number — the
chapter gate for S2 is ch. 8, and the beat gate is what stops a
player who skipped the ripple from shifting early.

For S5, the beat must already be complete when the shift is
requested: the level code marks J17.4 complete and *then* requests
the shift, the same order the Python director plays the trigger
(the trigger fires on the beat, the beat completes, the ripple
plays). A shift request that arrives with J17.4 still incomplete
is refused with "finish J17.4 first".

### The block reason

`GetShiftBlockReason(TargetState)` returns an `FText` the HUD can
show directly, or empty text when the shift is allowed:

- Beat gate: "The timeline is not ready yet — finish B12 first."
- FAR-trust gate: "The F.A.R. does not trust you enough yet —
  trust 1 of 3. Help them first." (the numbers are live, read off
  the save)
- Chapter gate: "Not yet — the story reaches that timeline in
  chapter 8."
- Same state / not forward / unknown state / no save: one plain
  line each.

`CanShiftTo` and `GetShiftBlockReason` both call the same private
`CheckShift`, so the check and the reason can never drift apart —
the reason is computed from the same failed gate, not from a
second copy of the rules. `RequestTimelineShift` now logs the
reason too, so a refused shift in the Output Log says why.

### FAR trust

`UEchoSaveGame::GetFarTrust()` mirrors `game_state.py`'s
`far_trust` property, which calls `quests.py far_trust`: every
completed quest in the FAR or Side Labs chains counts, +2 for
Q_FAR_RADIO, Q_FAR_CONVOY and Q_FAR_WALL, +1 for the other
seventeen. The 20 quest ids are listed in `EchoSaveGame.cpp`,
copied from `quests.py QUESTS`:

Q_LAB_COURIER, Q_LAB_MEDIC, Q_LAB_POWER, Q_LAB_GHOST,
Q_FAR_POSTERS, Q_FAR_RADIO, Q_FAR_CONVOY, Q_FAR_WALL,
Q_HUB_RECRUIT, Q_HUB_RESCUE, Q_S3_CARAVAN, Q_S3_CHECKPOINT,
Q_LAB_HARBOR, Q_LAB_CAMPUS, Q_LAB_SEWER, Q_S3_PRINT, Q_S3_WIRE,
Q_S3_BAKER, Q_S3_RUNNER, Q_S2_CAPTAIN.

`CanEnterS3a()` is `GetFarTrust() >= 3`, mirroring
`game_state.py can_enter_s3a`. The threshold lives in one place,
`FEchoTimelineData::GetFarTrustThreshold()`, so a design change
to the number changes it everywhere.

## Headache recovery

### What it is

Sprint 6 left the meter with no way down: Timeline Sight drains
it at 2/s, a shift costs +10, and nothing in C++ lowered it — a
meter at 100 stayed at 100 and the sight stayed cut out. The
Python directors define no recovery rate either, so this sprint
sets one as a design call Hunter can tune.

### The rule

In `AEchoGameMode::Tick`, while a save is loaded and the meter is
above 0, headache recovers at `HeadacheRecoveryRate` per second
(default **1.0/s**), but only out of danger:

- **Paused while Timeline Sight is held** — the sight is draining
  the meter at 2/s, so recovering at the same time would cancel
  the cost. Read off the player character's
  `bIsTimelineSightActive` (`IsTimelineSightActive()`).
- **Paused while an encounter is active** — any placed
  `AEchoEncounterDirector` in its Active state means the player
  is in danger (`IsInDanger()`). Hiding behind cover mid-fight
  does not count as rest; the fight has to end first.

Recovery uses the same `AddHeadache` the drain and the shift use,
with a negative amount — it clamps at 0, so the meter can never
go below empty. At the default rate a full meter takes 100 s of
calm play to clear; a shift (+10) takes 10 s; Timeline Sight
still bites when it is used hard, because it drains twice as fast
as the meter recovers.

### Chapter change: full reset

`SetChapter` now resets the meter to 0 when the chapter actually
changes. A new chapter is a rest point. Setting the same chapter
again does not reset it, and an unknown chapter is still rejected
as before. The reset is a full clear, not a rate — the fiction is
that the headache is the timeline pushing back, and a new chapter
is a new day.

### Design values (all editable on the game mode)

| Value | Default | What it means |
|---|---|---|
| `HeadacheRecoveryRate` | 1.0/s | How fast the meter falls out of danger. Tune in the editor. |

The drain (2/s, on the character) and the shift cost (+10, on
the manager) are unchanged. All three feed the same meter on the
save, so the HUD reads one number.

## First compile (Hunter's laptop)

1. Pull this commit (local-only until the next bundle/push).
2. Open `ECHO.uproject` in Unreal 5.8; build the `ECHOEditor`
   target (Development Editor); fix whatever UBT/UHT reports,
   starting with "Lines to check first" below.
3. PIE the gate: start a fresh save (S0, no beats), call
   `CanShiftTo(S1)` — it must refuse with BeatGate and
   `GetShiftBlockReason` must read "finish B12 first". Complete
   B12 (or load a save with it), call again — it must still
   refuse on the chapter gate until ch. 6b. Complete B12 and
   reach ch. 6b — the shift must succeed, erase nothing (S1
   erases no quests), and add +10 headache.
4. PIE the trust gate: a save with T6B.7 but no FAR quests must
   refuse S3a with the trust line ("trust 0 of 3"). Complete
   three +1 FAR quests (or one +2 and one +1) and it must pass.
5. PIE the recovery: hold Timeline Sight until the meter climbs,
   release it out of combat — the meter must fall ~1/s. Start an
   encounter (director Active) with the meter above 0 — it must
   hold still until the encounter ends. Change chapter — the
   meter must read 0.

## Lines to check first

The 12 lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. `EchoSaveGame.cpp` — `static const TSet<FName> DoubleTrustQuests = { ... }` — a static local `TSet` built from an initializer list. If UHT/UBT rejects it, replace with a static `TArray<FName>` and an `Contains` check, or a plain `if` on the three ids.
2. `EchoSaveGame.cpp` — `static const TArray<FName> FarQuests = { TEXT(...) ... }` — a static local `TArray` built from an initializer list (same shape as the encounter/patrol tables, which already use it, but confirm).
3. `TimeTravelManager.cpp` — `NSLOCTEXT("ECHO", "ShiftBlockedBeat", "...{0}...")` with `FText::Format` and `FText::FromName(MissingBeat)` — the namespace/key pair must be unique, and `FromName` must exist in 5.8.
4. `TimeTravelManager.cpp` — `FText::AsNumber(Trust)` / `FText::AsNumber(Threshold)` inside `FText::Format` — confirm the overload takes an `int32`.
5. `TimeTravelManager.h` — `ETimelineShiftResult::BeatGate` / `FarTrustGate` added to a `UENUM(BlueprintType)` that already has Blueprint-exposed values — confirm no Blueprint asset has a stale copy of the enum (a recompile of Blueprints that reference it may be needed).
6. `TimeTravelManager.cpp` — `CheckShift` declared `const` in the header and defined `const` in the .cpp, taking `FName& OutMissingBeat` — a const member function with a non-const reference out-param.
7. `TimeTravelManager.cpp` — `GetShiftBlockReason` calling `CheckShift` from a `const` function — both const, but confirm the compiler accepts the call chain.
8. `EchoGameMode.cpp` — `TActorIterator<AEchoEncounterDirector>` in `IsInDanger()` — needs `EngineUtils.h` (added) and the director header (added); confirm the iterator works from a `const` member function (`GetWorld()` on a const `this`).
9. `EchoGameMode.cpp` — `UGameplayStatics::GetPlayerCharacter(GetWorld(), 0)` returning `APawn*`, then `Cast<AEchoCharacter>` — confirm the signature in 5.8 takes a world-context object and a player index.
10. `EchoGameMode.cpp` — reading `Character->bIsTimelineSightActive` from the game mode — the property is a public `UPROPERTY` on the character, but confirm there is no access-specifier surprise (it sits in the character's public section).
11. `EchoGameMode.cpp` — `CurrentSave->Headache = 0.0f;` in `SetChapter` — direct assignment to a `UPROPERTY` float on the save from the game mode (same pattern as `AddHeadache`, but confirm no setter is expected).
12. `EchoTimelineTypes.cpp` — `GetBeatRequirementsForState` returning `const TArray<FName>&` to function-local statics — same shape as `GetErasedQuestsForState`, but confirm the switch returns a reference to a static in every branch, including `default`.

## What is NOT in C++ yet

- Tool effects on the encounter director (flare / smoke) —
  done in code sprint 8 (ECHO-CODE-5 remainder — see
  `Docs/cpp-tools-companions.md`); the flare / smoke visuals
  are in C++ since code sprint 14 (`UEchoToolEffects`).
- Follow / escort / courier behaviours — in C++ since code
  sprint 8: `UEchoCompanionComponent` (see
  `Docs/cpp-tools-companions.md`).
- Cinematics / set pieces — in C++ since code sprint 10: the
  cinematic + set-piece directors (see `Docs/cpp-cinematics.md`).
  Menus / UMG — the save/load menu + HUD + pause menu code-behind
  are in C++ since code sprints 11 / 13 (see
  `Docs/cpp-hud-menus.md`, `Docs/cpp-pause-savewriter.md`); the
  save-slot screens show the block reason, and the widget layouts
  themselves are still a designer step. The Timeline Sight visual
  effect is in C++ since code sprint 14 (`UEchoTimelineSightEffect`
  — see `Docs/cpp-visuals-gameinstance.md`).
- The field-rig jump itself (`time_travel.py` `jump`) is now C++
  (code sprint 9, ECHO-CODE-9): the anchor travel, the +30 jump
  headache, the blackout at 100, the paradox snap-back on fixed
  points — see `Docs/cpp-anchor-jump.md`.
- The save converter writes a Python save directly from C++
  since code sprint 13 (`UEchoSaveLoader::WritePythonSave` /
  `WritePythonSaveToFile`, via the `FEchoSha256` implementation
  that sprint added — see `Docs/cpp-pause-savewriter.md`).

## Open decisions (unchanged by this sprint)

T1_LOOK stays "night". Q1–Q10 open. Miami High name. Save-Ava /
Isabella branching. Ending-lens gating. No 1939 Germany content.
No Unreal run, PIE, MRQ render, or in-engine screenshot. No push
(no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
