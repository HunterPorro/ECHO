# Field-Rig Anchor Jump — Code Sprint 9 (Nov 22, 2026)

The field-rig anchor jump (`time_travel.py` `jump`): the TimeTravelManager
gated macro state shifts, but the anchor jump itself was still Python.
Now the jump is real C++ on the same manager, sharing the same gates.

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"First compile" below, and "Lines to check first" for the exact lines
the author is least sure about.

## Files

| File | What it is |
|---|---|
| `Kit/tools/gen_anchor_data.py` | Generator: reads `time_travel.py` ANCHORS + FIXED_POINTS and writes the two files below |
| `Source/ECHO/Public/EchoAnchorData.h` + `Private/EchoAnchorData.cpp` | Generated table: all 54 anchors + all 6 fixed points |
| `Source/ECHO/Public/TimeTravelManager.h` + `Private/TimeTravelManager.cpp` | `JumpToAnchor`, `TouchFixedPoint`, the jump gates, `CheckStateGates` (refactored out of `CheckShift`) |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_anchor_jump_classes()` section |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-9 marked done |

No new actor or component class: the jump lives on the existing
`ATimeTravelManager`, and the anchor table follows the generated-data
pattern of the encounter table (sprint 2) and the patrol table
(sprint 3).

## The anchor list

The brief for this sprint said 64 anchors. The live count in
`time_travel.py` ANCHORS is **54** (A1–A11, R1–R3, H1–H40) — the
generator asserts 54 and would fail loudly on any other number, so
no anchors were invented. (The 64 in the Grok handoff is a different
number — 64 anchor *beats* in the campaign walk, not anchor eras —
and is still correct as beats.) If the Python directors add anchors
later, re-run the generator.

| Group | Anchors | Unlock |
|---|---|---|
| A1–A11 | Trial / anchor eras (2008, 2010, robbery night, 1900s Chicago, 1989 Miami, Trials 2–7) | Field rig (13b); A5 also needs the J17.4 beat |
| R1–R3 | Rescue quests (Chang'an, the steppe, Chicago neighbour boy) | Field rig (13b) |
| H1–H40 | Historic quests (Cai Lun … Sally Ride) | Field rig (13b) |

Each generated entry carries the Python fields verbatim: id, name,
date, map, chapter (`"6"`, `"13b+"`, `"18"`, `"T4+"`, `"R1"` …),
unlocked_by (`"6"`, `"13b"`, `"17"`). The trailing `"+"` on a
chapter means "this chapter and after" — the manager strips it
before looking the chapter up in the chapter map.

## The jump

`ATimeTravelManager::JumpToAnchor(AnchorId)` runs the gates in this
order (all mirrored from `time_travel.py`):

1. **Known anchor** — an unknown id is refused (`UnknownAnchor`).
   The Python raises `ValueError` here; C++ refuses cleanly instead,
   never a crash.
2. **No game mode / no save** — refused (`NoGameMode`).
3. **Field rig** — `IsTravelUnlocked()`: the `"field_rig"` flag on
   the save, or chapter 13b..19/E. The chapter list is copied
   verbatim from `travel_unlocked` — the T4/T5/T6/T7 detour chapters
   are NOT in it, so a detour chapter alone does not unlock travel.
   Refused with the Python's own line: "No field rig yet. The
   F.A.R. salvages it in ch. 13b — until then, you can only SEE
   other timelines."
4. **Blackout** — headache at or above 100 refuses the jump
   (`Blackout`), with the Python's own line: "Headache 100 —
   blackout. Rest before you travel again." The refusal also fires
   `OnAnchorJumpBlackout` for the HUD blackout effect. The meter
   recovers in the game mode Tick (sprint 7) or resets on a chapter
   change.
5. **A5 lock** — anchors with `unlocked_by == "17"` (only A5, 1989
   Miami) need the J17.4 beat in `CompletedBeats`
   (`anchors_available`). Refused with "<name> is locked until
   ch. 17 is done."
6. **Entry-state gates** — the anchor's chapter (trailing `"+"`
   stripped) looked up in the chapter map gives its entry state
   (A1 → S0, A6 → S1, A2 → S3, A5 → S5, …), and the beat / FAR-trust
   / chapter gates for that state are run — the same gates a macro
   shift runs, with the same block reason. The forward-only rule
   does NOT apply: anchors are revisits to earlier eras by design,
   so only the state gates are checked, never the direction.
   Anchors whose chapter is not in the map (R1–R3) have no state
   gate — the jump is gated only by the rig, the blackout, and the
   A5 lock.

The gates live in one place now: `CheckStateGates` (beat, trust,
chapter) was refactored out of `CheckShift`, so `CheckShift` and
`CheckAnchorJump` cannot drift apart. `CanJumpToAnchor` and
`GetJumpBlockReason` both call `CheckAnchorJump`, so the check and
the reason can never drift apart either.

### What a jump does — and does not do

On success:

- Headache **+30** (`HeadachePerJump`, `time_travel.py`
  JUMP_HEADACHE) — three times a macro shift's +10, on the same
  meter the game mode's recovery and Timeline Sight drain.
- The `travelled_<anchor>` flag is set on the save.
- `LastStableAnchorId` takes the anchor left behind and
  `CurrentAnchorId` moves to the new anchor.
- `OnAnchorJumped(FromAnchor, ToAnchor)` fires. `FromAnchor` is
  `NAME_None` when the player was in the present, not an anchor.

On success it does **not**:

- Erase quests. The sprint brief's parenthetical suggested erased
  quests on a jump, but `time_travel.py` `jump()` does not erase
  anything — and it must not: anchors are side visits, and the
  design doc's rule is that micro-ripples change facts in the
  present state, not the whole state. The macro state moves only
  through `RequestTimelineShift`, which is the only place erased
  quests are written.
- Move the macro timeline state, or change the save's chapter.
  The chapter stays the story chapter; the anchor's map is where
  the player goes.
- Load the anchor's map. The manager records the jump and the save;
  **level code loads the anchor's `MapName`** (from
  `FEchoAnchorData::FindAnchor`) — there is no level-loading code
  in C++ yet.

`CurrentAnchorId` / `LastStableAnchorId` are session state on the
manager, not saved — the save records `travelled_<anchor>` flags,
not where the player currently stands.

## Paradox snap-back

`ATimeTravelManager::TouchFixedPoint(FixedPoint)` mirrors
`time_travel.py` `touch_fixed_point` exactly:

- A known fixed point **always snaps back** — the interference
  never succeeds. Headache **+25** (`ParadoxHeadache`), the player
  returns to `LastStableAnchorId` (`NAME_None` when there is none,
  which means the present), and `OnParadoxSnapBack(FixedPoint,
  ReturnAnchor)` fires. `GetFixedPointMessage` builds the
  Python's own line: "PARADOX SNAP-BACK: <point> is a fixed
  point. The timeline throws you out. Headache +25 (now <n>)."
  The headache shown is the meter *after* the spike.
- An unknown point returns `UnknownFixedPoint` (the Python raises
  `ValueError` there — C++ refuses cleanly instead).

The six fixed points, from `FIXED_POINTS`: `isabella_death`,
`cortaz_death`, `capone_erasure`, `khan_erasure`, `ava_death`,
`rivers_suicide`.

Two things the brief asked about, answered by the Python rule
rather than invented:

- **Arriving at an anchor never snaps on its own.** Only
  *interfering* with a fixed point snaps. Jumping to A3 (the
  night of Isabella's robbery) is legitimate play — Josh observes
  — and the Python `jump()` succeeds there. The snap-back lives
  in `TouchFixedPoint`, not in `JumpToAnchor`.
- **The R2 / khan-erasure bend is not an exception here.**
  Hunter approved bending the Khan erasure in the R2 rescue quest,
  but that bend lives in the quest — `touch_fixed_point` still
  enforces all six fixed points, and so does `TouchFixedPoint`.

## Headache: one meter, four feeds

The save's headache meter (0–100) now has four feeds, all in C++:

| Feed | Amount | Where |
|---|---|---|
| Macro shift | +10 | `ATimeTravelManager::RequestTimelineShift` |
| Anchor jump | +30 | `ATimeTravelManager::JumpToAnchor` |
| Paradox snap-back | +25 | `ATimeTravelManager::TouchFixedPoint` |
| Timeline Sight | drains 2/s while held | `AEchoCharacter` (sprint 6) |
| Recovery | −1/s out of danger | `AEchoGameMode::Tick` (sprint 7) |

A full meter (100) blocks jumps outright and, per the design doc,
blocks travel until rest — recovery at 1/s out of danger, or a
chapter change resetting it to 0. The HUD reads one number. The
three costs are `UPROPERTY` values on the manager, editable in the
editor: `HeadachePerJump` (30), `BlackoutHeadache` (100),
`ParadoxHeadache` (25).

## First compile (Hunter's laptop)

1. Pull this commit (local-only until the next bundle/push).
2. Open `ECHO.uproject` in Unreal 5.8; build the `ECHOEditor`
   target (Development Editor); fix whatever UBT/UHT reports,
   starting with "Lines to check first" below.
3. PIE the jump: give the save the `field_rig` flag (or reach
   ch. 13b), call `JumpToAnchor("A2")` — it must succeed, add
   +30 headache, set the `travelled_A2` flag, and fire
   `OnAnchorJumped` with `FromAnchor` empty. Call
   `JumpToAnchor("A5")` before J17.4 — it must refuse with
   `AnchorLocked` and the "locked until ch. 17 is done" line.
   Complete J17.4 and it must pass the lock (the S5 entry-state
   gates then apply: J17.4 beat + ch. 17).
4. PIE the blackout: set headache to 100, call `JumpToAnchor` —
   it must refuse with `Blackout` and fire `OnAnchorJumpBlackout`.
   Let the meter recover out of danger and the same call must
   succeed.
5. PIE the snap-back: jump to A2, then call
   `TouchFixedPoint("cortaz_death")` — it must return `SnapBack`,
   add +25 headache, set `CurrentAnchorId` back to the anchor
   left before A2, and fire `OnParadoxSnapBack`. Call
   `TouchFixedPoint("not_a_point")` — it must return
   `UnknownFixedPoint` and change nothing.
6. PIE the no-rig case: a fresh save (no `field_rig` flag, ch. P)
   calling `JumpToAnchor("A1")` must refuse with `RigNotUnlocked`
   and the "No field rig yet" line.

## Lines to check first

The 12 lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. `TimeTravelManager.h` — `EAnchorJumpResult` / `EFixedPointResult`
   as new `UENUM(BlueprintType)` enums alongside the existing
   `ETimelineShiftResult` (confirm no Blueprint asset has a stale
   copy of either enum).
2. `TimeTravelManager.h` — the three new dynamic multicast
   delegates with `FName` parameters (`FOnAnchorJumped`,
   `FOnAnchorJumpBlackout`, `FOnParadoxSnapBack`) — same shape as
   sprint 2's delegates, but confirm `FName` is a legal delegate
   parameter type in 5.8.
3. `TimeTravelManager.h` — `FName CurrentAnchorId = NAME_None;`
   as a default member initialiser on a `UPROPERTY` (same shape as
   `HeadachePerShift = 10.0f`, but confirm for `FName`).
4. `TimeTravelManager.cpp` — `static const TArray<FName>
   RigChapters = { TEXT("13b"), ... };` — a static local `TArray`
   built from an initializer list (same shape as sprint 7's
   `FarQuests` table, flagged the same way).
5. `TimeTravelManager.cpp` — `FEchoAnchorData::GetAnchors()` range
   `for (const TPair<FName, FEchoAnchorSpec>& Pair : ...)` —
   confirm iterating a `const TMap&` by range-for works in 5.8.
6. `TimeTravelManager.cpp` — `GetChapterMap().Find(FName(...))`
   on the `const TMap&` returned by `FEchoTimelineData` — confirm
   the const `Find` overload is used.
7. `TimeTravelManager.cpp` — `ChapterString.LeftChopInline(1)`
   after `EndsWith(TEXT("+"))` — confirm `LeftChopInline` exists
   on `FString` in 5.8 (fallback: `ChapterString.Left(...)`).
8. `TimeTravelManager.cpp` — `FName(*FString::Printf(TEXT("travelled_%s"), *AnchorId.ToString()))` — confirm the `FString*` → `FName` construction compiles.
9. `TimeTravelManager.cpp` — `NSLOCTEXT("ECHO", "JumpBlockedLocked", ...)` and the other new keys — the namespace/key pairs must be unique across the module (the shift keys use `ShiftBlocked*`, these use `JumpBlocked*` / `FixedPointSnapBack`).
10. `TimeTravelManager.cpp` — `FText::AsNumber(FMath::RoundToInt(Headache))` inside `FText::Format` — confirm the `int32` overload is picked.
11. `EchoAnchorData.h` — a generated header with a plain `struct`
    (no `USTRUCT`/`UCLASS`) that includes only `CoreMinimal.h` —
    same shape as the patrol data header, but confirm UHT is happy
    with it.
12. `EchoAnchorData.cpp` — 54 anchor blocks built with plain
    member assignment in one function — confirm no UHT/UBT limit
    on function size is hit (the encounter table is 2,170 lines
    in one function and was flagged the same way in sprint 2).

## What is NOT in C++ yet

- Cinematics / set pieces are C++ now (code sprint 10), and
  level loading for the anchor's map is C++ now
  (`UEchoLevelLoader`, code sprint 12, see
  `Docs/cpp-levels-statemachines.md`).
- Menus / UMG — the save/load menu + HUD + pause menu code-behind
  are in C++ since code sprints 11 / 13 (see
  `Docs/cpp-hud-menus.md`, `Docs/cpp-pause-savewriter.md`); the
  save-slot screens show the jump block reason, and the widget
  layouts themselves are still a designer step. The Timeline
  Sight visual effect is in C++ since code sprint 14
  (`UEchoTimelineSightEffect`); flare / smoke visuals are in C++
  since code sprint 14 too (`UEchoToolEffects` — the director's
  flare / smoke logic is C++ from sprint 8).
- The save converter writes a Python save directly from C++
  since code sprint 13 (`UEchoSaveLoader::WritePythonSave`, via
  the `FEchoSha256` implementation that sprint added — see
  `Docs/cpp-pause-savewriter.md`).
- Micro-ripples (`micro_ripple` in the Python) are in C++ since
  code sprint 25: the anchor director's `ApplyMicroRipple` sets
  the per-act flags (`warned_shopkeeper`, `saved_tesla`, …) — the
  `travelled_<anchor>` flag is still set by the jump, and the
  chapter directors call `ApplyMicroRipple` with the act.

## Open decisions (unchanged by this sprint)

T1_LOOK stays "night". Q1–Q10 open. Miami High name. Save-Ava /
Isabella branching. Ending-lens gating. No 1939 Germany content.
No Unreal run, PIE, MRQ render, or in-engine screenshot. No push
(no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
