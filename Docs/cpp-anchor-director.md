# ECHO C++ — the anchor director (ECHO-CODE-25)

Code sprint 25, Nov 22, 2026. The first C++ anchor director —
the next big remaining C++ gap before this sprint: the
time-travel manager owned the jump (code sprint 9), but no
director owned anchor STATE — which anchors are known /
reachable at the current timeline state and chapter, which have
been travelled to, whether the field rig exists, which fixed
points bite, and which facts changed per anchor (the
micro-ripples). This sprint builds the director that owns that
state, from a generated table of the same 57 micro-ripples, 48
beat effects, and 54 arrival beats the Python directors hold
(plus the 54-anchor table in `FEchoAnchorData`, which it reuses,
never duplicates), and wires the manager to consult it.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 106 total commits (105 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 49 headers / 49
sources. No gameplay counts changed (a director + wiring sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers, 97
quests (57 hub + 40 historic), 634 quest beats, 72 encounters,
14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54
anchors, 57 micro-ripples, 48 beat effects, 54 arrival beats,
258 dialogue beats, 520 dialogue choices, 520 QA cases all NOT
RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_anchor_director_data.py` | Generator: reads `time_travel.py` MICRO_RIPPLES (after `deepen4.register()`), `anchors_beats.py` / `historic_beats.py` BEAT_EFFECTS, and the anchor arrival beats, writes the C++ table |
| `Source/ECHO/Public/EchoAnchorDirectorData.h` + `Private/EchoAnchorDirectorData.cpp` | GENERATED table: 57 micro-ripples, 48 beat effects, 54 arrival beats, 54-anchor order (plain member assignment, like the quest / dialogue / anchor tables) |
| `Source/ECHO/Public/EchoAnchorDirector.h` + `Private/EchoAnchorDirector.cpp` | `AEchoAnchorDirector`: availability, travelled flags, field rig, handoff open/complete, fixed-point check + cost + message, micro-ripples, arrival-beat report |
| `Source/ECHO/Public/TimeTravelManager.h` + `Private/TimeTravelManager.cpp` | The manager consults the director for availability, the A5 lock, the fixed-point check, the paradox cost, and the snap-back message (its own identical computation is the fallback when no director is placed) |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `GetAnchorDirector` (the `TActorIterator` pattern, like `GetQuestDirector`) |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | Anchor-list binding + getters (`GetKnownAnchors` / `GetAvailableAnchors` / `GetTravelledAnchors` / `IsAnchorTravelled` / `IsAnchorAvailable` / `GetAnchorDisplayName` / `GetAnchorDisplayDate`) + forwarded events (`OnAnchorListChanged` / `OnMicroRippleApplied` / `OnAnchorArrived`) |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_anchor_director_classes()` section + the two test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-25 marked done |

No new save fields. The save game, the anchor table, and the
manager's gates are untouched — the manager and HUD only gain
methods / members, and the director reads the save's existing
`Flags` (`field_rig`, `travelled_<anchor>`,
`anchor_<id>_open` / `historic_<id>_open`,
`anchor_<id>_complete` / `historic_<id>_complete`, and the
ripple flags).

## 2. The Python rules mirrored, exactly

### 2.1 The tables (generator)

`time_travel.py MICRO_RIPPLES` — 57 entries, not 49. The
canonical table holds 49; `deepen4.py` holds 8 more
(`take_spare_key`, `read_name`, and six historic ones), merged
into the shared table by `deepen4.register()` — which the
directors call at import time (`anchors_runtime.py`,
`historic_runtime.py`). The generator calls `register()` first,
the way the dialogue generator does (sprint 23 lesson: effect
flags live in the deepen/deepen3/deepen4 `register()` merges),
and asserts the merged total. Per ripple the table stores the
anchor, the act, the save flag, and the present-state effect
text verbatim. The generator pins the counts (57 ripples, 48
beat effects, 54 arrival beats) and fails loudly if the Python
directors add one — bump the pins when that happens, the way
the quest generator pins 97 / 302 / 332 / 634. The generated
`.cpp` is pure ASCII: the only non-ASCII characters in the
ripple effects are em dashes (U+2014), written as `\u2014`
escapes. The validator decodes the escapes and compares the
real strings (§4, test hook 1).

`anchors_beats.py` / `historic_beats.py` BEAT_EFFECTS — 48
entries that carry a `micro_ripple` or a `fixed_point`
(43 historic + 4 anchor ripples + A3B.7's fixed point).
Flag-only entries (A4B.4 `echo_chicago_photo`, H2B.7
`echo_medici_coin`) are collectible flags, not ripples, and are
NOT in the table — they stay with the chapter directors. The
generator asserts every beat-effect ripple key exists in the
merged `MICRO_RIPPLES`: that is the check that catches a
`BEAT_EFFECTS` entry pointing at a ripple nobody registered.

The arrival beats — one per anchor, 54: the anchor chapter's
first beat, on the anchor's map. Two exceptions to the
`<anchor>B.1` rule: A1 revisits Trial 1, whose arrival beat is
`B01`, and A5 is 1989 Miami, whose arrival beat is the ch. 18
opener `J18.1`. The generator asserts each arrival beat exists
in its Python `BEATS` list — and, where the beat dict carries
a map (every list but Trial 1's and the rescue list), that it
is the anchor's own map.

The anchor order — all 54 ids in `time_travel.py` ANCHORS
order (A1..A11, R1..R3, H1..H40), the order the HUD anchor list
shows them in. A `TMap`'s iteration order is not the Python
order, so the list lives in the generated data, not in
`FEchoAnchorData` (the same reason the quest table carries
`GetQuestOrder`).

### 2.2 Availability is the director's; the jump is the manager's

`IsTravelUnlocked` / `GetAvailableAnchors` mirror
`time_travel.py` `travel_unlocked` / `anchors_available`
exactly: the `field_rig` flag, or chapter 13b..19/E (the list
copied verbatim — the T4/T5/T6/T7 detour chapters alone do not
unlock travel); empty before the rig; A5 (1989 Miami) stays out
until the J17.4 beat is complete, generalised on
`UnlockedBy == "17"` so the rule lives in the data, not in a
hard-coded anchor id (the same generalisation the manager
already used).

The manager consults the director when one is placed, and
falls back to its own identical computation when none is
placed, so a level without a director behaves exactly the same:

- `IsTravelUnlocked` / `GetAvailableAnchors` delegate to the
  director.
- `CheckAnchorJump`'s A5 lock asks the director's
  `IsAnchorAvailable`: the rig check above it already ran, so
  the only way a known anchor is missing from the director's
  available list is the A5 lock. The manager's gates — the
  blackout, and the entry-state beat / FAR-trust / chapter
  gates — are untouched: the director owns the state, the
  manager owns the jump.
- `TouchFixedPoint` asks the director's `IsFixedPoint` and
  reads the director's `ParadoxHeadache` (+25) for the spike;
  `GetFixedPointMessage` delegates to the director's message.
  The snap-back ACTION stays on the manager (+25 headache,
  return to the last stable anchor, `OnParadoxSnapBack`).
  Arriving at an anchor never snaps on its own; only
  interfering does.

### 2.3 Travelled flags are read, not written, here

`HasTravelled` / `GetTravelledAnchors` /
`GetUntravelledAvailableAnchors` read the save's
`travelled_<anchor>` flags — the flags `time_travel.py`
`jump()` sets, which the manager still writes in
`JumpToAnchor`. This director never writes a travelled flag:
it owns the state around the jump, not the jump. A jump
changes the travelled state, so the director binds the
manager's `OnAnchorJumped` in `BeginPlay` and re-broadcasts
`OnAnchorListChanged` for the HUD (the quest director binds
the game mode's `OnTimelineStateChanged` the same way).

### 2.4 The field rig

`HasFieldRig` is the `field_rig` flag alone (no chapter
fallback). `UnlockFieldRig` is the ch. 13b salvage, called by
level code when the F.A.R. builds the rig: it sets the flag
and fires `OnAnchorListChanged`, because unlocking the rig
changes which anchors are available. Calling it twice is a
no-op (true, no second broadcast).

### 2.5 Anchor chapter state — the handoff flags

`MarkAnchorOpen` / `MarkAnchorComplete` mirror
`game_state.py` `handoff_to_anchor` /
`handoff_anchor_to_present`: an anchor visit sets
`anchor_<id>_open` on entry and `anchor_<id>_complete` on
return — `historic_<id>_open` / `historic_<id>_complete` for
H1..H40 — and returns to ch. 13b on `L_Josh_FAR`
(`GetReturnChapter` / `GetReturnMap`, from
`anchors_beats.py` `RETURN_TO` / `RETURN_MAP`).

The handoff set is A2 / A3 / A4 / H1..H40 only — the Python
raises `ValueError` for any other anchor, so this director
refuses those cleanly instead, never a crash. `MarkAnchorOpen`
also requires travel to be unlocked (the Python's rig
check). Calling either twice is a no-op (true, no second
broadcast).

One deliberate difference from the Python: `MarkAnchorComplete`
sets the flag only. It does NOT set the chapter to 13b or load
`L_Josh_FAR` — the return shift is level code's job (game mode
`SetChapter` + the loader, using `GetReturnChapter` /
`GetReturnMap`). The Python handoff returns the map for the
caller to load; setting the chapter without loading the map
would leave the player in the anchor map with chapter 13b —
inconsistent — so the C++ keeps the flag and the shift apart,
and the split is stated here, not silent.

### 2.6 Fixed points — the check, the cost, the message

`IsFixedPoint` / `GetFixedPoints` read `FEchoAnchorData`, the
same table the manager reads: all 6 fixed points
(`isabella_death`, `cortaz_death`, `capone_erasure`,
`khan_erasure`, `ava_death`, `rivers_suicide`), in
`FIXED_POINTS` order. The R2 / khan-erasure bend lives in the
rescue quest, not here: `IsFixedPoint` still answers true for
`khan_erasure`.

`ParadoxHeadache` is 25.0f (`time_travel.py`
`touch_fixed_point`: +25). The manager reads it when a
director is placed, so the cost lives in exactly one place
then; the manager's own `ParadoxHeadache` is the fallback.
`GetFixedPointMessage` builds the Python's own line:
"PARADOX SNAP-BACK: `<point>` is a fixed point. The timeline
throws you out. Headache +25 (now `<n>`)." — the headache
shown is the meter AFTER the spike, so the caller (the
manager) adds the spike before reading it, the way the
manager's own message works.

### 2.7 Micro-ripples

`ApplyMicroRipple` mirrors `time_travel.py` `micro_ripple()`
exactly:

- An unknown (anchor, act) pair is refused cleanly (false —
  the Python raises `ValueError` there).
- An already-done ripple returns true, changes nothing, and
  broadcasts nothing ("Already done: `<effect>`").
- A new ripple sets its flag on the save and broadcasts
  `OnMicroRippleApplied` (anchor, act, flag, effect text).

`GetMicroRippleMessage` builds the two Python lines:
"Micro-ripple: `<effect>`" for a new ripple, "Already done:
`<effect>`" when its flag is already set, empty text for an
unknown pair (or no save). `HasMicroRipple` /
`GetMicroRippleFlag` / `GetMicroRippleEffect` /
`GetMicroRippleActs` are the read side; `GetBeatMicroRippleAnchor`
/ `GetBeatMicroRippleAct` / `GetBeatFixedPoint` answer the
beat → ripple / beat → fixed-point binding from `BEAT_EFFECTS`
(A3B.7 → `isabella_death`; A2B.6 → A2 `leave_note`;
H1B.8 → H1 `save_cai_lun`), so level code and the chapter
directors can call `ApplyMicroRipple` / the manager's
`TouchFixedPoint` with the right arguments.

### 2.8 Arrival — the one beat report, and the jump still reports nothing

`GetArrivalBeat` answers the anchor chapter's first beat
(A2 → `A2B.1`, A5 → `J18.1`, H1 → `H1B.1`, A1 → `B01`).
`NotifyAnchorArrived` is called by LEVEL CODE when the player
arrives in an anchor map: it marks the anchor open (best
effort — a failure there does not fail the arrival) and
reports the arrival beat to the game mode's `OnBeatCompleted`
(mark + autosave check, sprint 21/22), then broadcasts
`OnAnchorArrived`. False for an unknown anchor or with no
save loaded.

The jump itself still reports nothing — the sprint 22 rule,
unchanged: `JumpToAnchor` never calls this, and the director
never calls `JumpToAnchor`. The arrival beat belongs to the
anchor chapter, and it is reported when the chapter starts,
not when the jump lands. The validator checks the director
contains no `JumpToAnchor` call at all.

## 3. Wiring

| Piece | Call |
|---|---|
| Level code | `AEchoGameMode::GetAnchorDirector()` → `MarkAnchorOpen` / `MarkAnchorComplete` / `NotifyAnchorArrived` / `ApplyMicroRipple` / `UnlockFieldRig` (same `TActorIterator` finder pattern as `GetQuestDirector`) |
| Time-travel manager | `GetAnchorDirector()` (private, `TActorIterator`) → `IsTravelUnlocked` / `GetAvailableAnchors` / `IsAnchorAvailable` (A5 lock) / `IsFixedPoint` + `ParadoxHeadache` + `GetFixedPointMessage` (snap-back); own identical computation is the fallback with no director placed |
| Anchor director | Binds the manager's `OnAnchorJumped` in `BeginPlay` → `OnAnchorListChanged` (the travelled state changed); unbinds in `EndPlay` |
| Game mode | `OnBeatCompleted` marks the arrival beat the director reports (the quest director's `NotifyBeatCompleted` picks it up too — arrival beats are in no quest chain, so that path is a silent no-op there) |
| HUD | Binds the placed anchor director in `BindWorldActors` (re-tried in `Tick` while unbound, like the quest director) and forwards `OnAnchorListChanged` / `OnMicroRippleApplied` / `OnAnchorArrived` as `BlueprintImplementableEvent`s, plus the list getters for the widget |
| Widget | `AEchoHUD::GetKnownAnchors()` / `GetAvailableAnchors()` / `GetTravelledAnchors()` / `IsAnchorTravelled()` / `IsAnchorAvailable()` / `GetAnchorDisplayName()` / `GetAnchorDisplayDate()` for the anchor-list panel; `GetAnchorDirector()` for `MarkAnchorOpen` / `MarkAnchorComplete` / `NotifyAnchorArrived` / `ApplyMicroRipple` |
| Save | `Flags` only: `field_rig`, `travelled_<anchor>` (written by the manager), `anchor_<id>_open` / `historic_<id>_open`, `anchor_<id>_complete` / `historic_<id>_complete`, and the 57 ripple flags. No new save field. |

The game mode's `CurrentSave` is the state source: the
director reads `Flags`, `CompletedBeats` (J17.4), and
`Headache` off it on every call — nothing is cached on the
director except the manager binding, so a save loaded after
the director starts is picked up immediately.

## 4. Validation

`cpp_validate.py` gains `validate_anchor_director_classes()`,
hooked into `main()` after the sprint-24 section. It checks:

- The files, the class / struct / delegate declarations, and
  the generator pins (57 / 48 / 54, the `deepen4.register()`
  call, the arrival-beat map with its A1 → B01 / A5 → J18.1
  exceptions).
- The director's behaviour by source inspection: the
  travelled flag (`travelled_%s`), the rig flag and the rig
  chapter list, the J17.4 lock generalised on
  `UnlockedBy == "17"`, the handoff flag builders
  (`anchor_%s_%s` / `historic_%s_%s`), the open / complete
  broadcasts, the micro-ripple apply (broadcast on a new
  ripple, the two message lines), the arrival report
  (`ReportBeatCompleted` → `GameMode->OnBeatCompleted`),
  the manager-jump binding (`OnAnchorJumped.AddDynamic` /
  `RemoveDynamic`, `OnAnchorListChanged`), and the two
  deliberate negatives — no `JumpToAnchor` call anywhere in
  the director, and `MarkAnchorComplete` setting no chapter
  and loading no map.
- The wiring: manager consults (`GetAnchorDirector`,
  `IsTravelUnlocked`, `GetAvailableAnchors`,
  `IsAnchorAvailable`, `IsFixedPoint`, `ParadoxHeadache`,
  `GetFixedPointMessage`), game mode (`GetAnchorDirector`,
  `TActorIterator`), HUD (binding, list getters, events,
  `FEchoAnchorData::FindAnchor` for the display name/date).
- **Test hook 1 — the generated tables match the Python
  directors field-for-field.** The generated `.cpp` is parsed
  back (one block per ripple, one block per beat effect, one
  line per arrival beat and per anchor-order entry; the
  `\u2014` escapes are decoded first) and every field is
  compared against the live Python tables: every ripple's
  anchor / act / flag / effect (57, after
  `deepen4.register()`), every beat effect's ripple anchor /
  act and fixed point (48), every arrival beat against its
  Python `BEATS` list and its map (54), and the anchor order
  against `ANCHORS` order.
- **Test hook 2 — a jump to an unknown anchor is refused.**
  Simulated in Python (`jump` raises `ValueError` for an
  unknown id) and checked in C++ by source inspection
  (`CheckAnchorJump` returns `UnknownAnchor` when
  `FindAnchor` is null; the director's `IsAnchorAvailable`
  is false for an unknown id). Plus the availability rules
  simulated in Python: nothing before the rig, 53 anchors
  with the rig (A5 locked), A5 only after J17.4.
- The doc pins (57, 48, 54, `ECHO-CODE-25`, the method
  names, `OnAnchorListChanged`, `GetKnownAnchors`,
  `GetTravelledAnchors`, `WBP_HUD`, and the not-yet-in-C++
  list), and the closed-ticket check (no TODO
  `(ECHO-CODE-25)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it jumps and ripples through the
Python directors, and no C++ anchor state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 106 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-25
   addition to the consolidated first-compile list in
   `Docs/cpp-beat-hook-audit2.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the anchor director: place an
   `AEchoAnchorDirector` and an `ATimeTravelManager` in the
   hub level, load a save at ch. 13b with the `field_rig`
   flag — `GetAvailableAnchors()` must list 53 anchors (A5
   out), `GetKnownAnchors()` must list all 54 in ANCHORS
   order, and the HUD list must show them with their names
   and dates. Call `JumpToAnchor("A2")` on the manager — it
   must succeed, add +30 headache, set the `travelled_A2`
   flag, and fire `OnAnchorJumped`; the HUD list must then
   show A2 as travelled (`OnAnchorListChanged`). Call
   `JumpToAnchor("A5")` before J17.4 — it must refuse with
   `AnchorLocked`. Call `JumpToAnchor("A99")` — it must
   refuse with `UnknownAnchor` and change nothing. Call
   `NotifyAnchorArrived("A2")` — the save's `CompletedBeats`
   must contain `A2B.1` and `anchor_a2_open` must be set.
   Call `ApplyMicroRipple("A2", "warn_shopkeeper")` — the
   `warned_shopkeeper` flag must be set and
   `OnMicroRippleApplied` must fire with "The shopkeeper's
   store is open in the present." Call it again — it must
   return true, change nothing, and not fire the event.
   Call `ApplyMicroRipple("A2", "explode_bodega")` — it must
   return false and change nothing. Call
   `TouchFixedPoint("isabella_death")` — it must return
   `SnapBack`, add +25 headache, and fire
   `OnParadoxSnapBack`. Remove the director from the level
   and repeat the jump / snap-back checks — they must behave
   identically (the manager's fallback).

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoAnchorDirectorData.h` — `FindMicroRipple` /
   `FindBeatEffect` returning a pointer into a `static
   TArray` (`return &Ripple;` inside a range-for over
   `GetMicroRipples()`).** The same shape as
   `FEchoAnchorData::FindAnchor` returning a pointer into a
   `static TMap` (sprint 9, unflagged then) — but a `TArray`
   can reallocate, so confirm the returned pointer stays
   valid for the caller's use (the tables are built once and
   never appended to after, so in practice it does).
2. **`EchoAnchorDirectorData.cpp` — `static const TArray<FName>
   Order` built with `Order.Add(...)` calls in
   `BuildAnchorOrder`.** The same shape as the `CheckpointBeats`
   static `TSet` in `EchoGameMode.cpp` (audit2 §4 #7, still
   open) — plain `Add` calls, no initializer list, so this
   should be the safer shape; confirm anyway.
3. **`EchoAnchorDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_FourParams` with an `FString` parameter
   (`FOnMicroRippleApplied`).** Dynamic delegates with
   `FString` params are standard, but this is the first
   four-param delegate in the module — confirm UHT accepts
   the arity and the `FString`.
4. **`EchoAnchorDirector.h` — `static UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetReturnChapter` / `GetReturnMap`).**
   Static `UFUNCTION`s are used in the module already
   (`IsAutosaveCheckpointBeat`, sprint 21) — confirm the
   `FName` return is picked up the same way.
5. **`EchoAnchorDirector.cpp` — `IdString[0] != TEXT('H')`
   in `IsHandoffAnchor`.** `FString::operator[]` returning a
   `TCHAR` compared against a `TEXT('H')` literal — confirm
   the comparison compiles (fallback: `IdString.StartsWith(TEXT("H"))`).
6. **`EchoAnchorDirector.cpp` — `FCString::Atoi(*NumberPart)`
   after `NumberPart.IsNumeric()`.** Confirm `FCString::Atoi`
   is visible from the includes here (`CoreMinimal.h` should
   bring it in) — fallback: `NumberPart` parsed with
   `LexTryParseString`.
7. **`EchoAnchorDirector.cpp` — `LowerId.StartsWith(TEXT("h"))`
   after `AnchorId.ToString().ToLower()`.** `ToLower()` on the
   temporary `FString` returned by `ToString()` — the same
   shape as the quest data's `GetHistoricCompleteFlag`
   (sprint 24 #1, still open). If UBT rejects it, build the
   lower-cased id in a named local first.
8. **`TimeTravelManager.cpp` — `Director ? Director->
   ParadoxHeadache : ParadoxHeadache` in `TouchFixedPoint`.**
   Reading a `UPROPERTY` float directly off the director
   pointer — should hold; confirm no UHT complaint about
   accessing another actor's property.
9. **`EchoAnchorDirector.cpp` — `CachedManager->
   OnAnchorJumped.RemoveDynamic(this, &AEchoAnchorDirector::
   HandleAnchorJumped)` in `EndPlay`.** `RemoveDynamic` with
   a `UFUNCTION` handler — confirm the signature matches the
   `AddDynamic` binding (the module's other `RemoveDynamic`
   is the fall-montage hook, audit2 §4 #12, still open).
10. **`EchoHUD.cpp` — `GetKnownAnchors` /
    `GetAvailableAnchors` / `GetTravelledAnchors` returning
    `TArray<FName>` by value from `UFUNCTION(BlueprintCallable,
    BlueprintPure)`.** A `TArray` return by value — the quest
    director already returns a `TArray<FName>` by value
    (sprint 24 #4, still open); confirm it.
11. **`EchoAnchorDirector.h` — `TObjectPtr<ATimeTravelManager>
    CachedManager` as a `UPROPERTY`-less plain member.** The
    quest director keeps its `CachedGameMode` as a
    `TObjectPtr` plain member too (sprint 24, unflagged) —
    confirm a raw `TObjectPtr` member without `UPROPERTY`
    compiles here.
12. **`EchoAnchorDirectorData.h` — a generated header with two
    plain `struct`s (no `USTRUCT`/`UCLASS`) that includes only
    `CoreMinimal.h`.** Same shape as the anchor data header
    (sprint 9 #11, still open) — confirm UHT is happy with it.

## 6. What is NOT yet in C++

- The UMG widget layout itself (the WBP_HUD anchor-list
  panel) — a designer / laptop step. The HUD exposes the
  list (known anchors + travelled / available state, display
  name + date) and forwards the three anchor events; the
  widget binds to those. No widget exists yet to show them.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged).
- The C++ historic / trials directors. This director owns
  anchor STATE (availability, travelled flags, rig, fixed
  points, ripples, arrival beats) — it does not drive a
  chapter's beat order, and the anchor / historic / trials
  beats themselves still complete through the Python
  directors. A historic quest's beats are completed by level
  code calling the quest director's `AdvanceStage` (or by
  another director reporting them) — there is no historic
  chapter director in C++ yet to walk H1B.1→H1B.8 on its own,
  and no anchor chapter director to walk A2B.1→A2B.8.
- The `M_SightOutline` material; the `P_Smoke` particle
  system; the `NS_Smoke` Niagara system; `M_EnemyFall`; the
  29 MRQ preset assets; the 4 LevelSequence assets; the
  geometry-collection assets; the `BP_Convoy` / `BP_RamCar` /
  helicopter meshes; the four tool `.ogg` files; the
  `M_ECHO_Mix` SoundMix asset; `M_RippleTear`;
  `NS_RotorWash`.
- The `WBP_HUD`, `WBP_SaveMenu`, `WBP_DialogueChoice`, and
  `WBP_PauseMenu` layouts (unchanged — still designer / laptop
  steps).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava / Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
