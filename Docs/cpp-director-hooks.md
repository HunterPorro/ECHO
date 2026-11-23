# Director Hooks — Code Sprint 21 (ECHO-CODE-21, Nov 22, 2026)

Three director hooks the earlier sprints left open: the save path
never accrued playtime, the dialogue sessions never asked about FAR
trust, and the autosave checkpoints had a gap across Trials 4–7.
All three are wiring, not new systems — each one connects a Python
rule that already existed to the place that was supposed to call it.

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below.

## Files

| File | What it is |
|---|---|
| `Content/Python/echo_kit/game_state.py` | Session clock + `record_session_playtime()`; the autosave-pending arm in `complete_beat`; `save_shared()` accrues playtime and fires a pending autosave; `AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY` (new) |
| `Content/Python/echo_kit/dialogue.py` | `open_session()` takes `far_trust` and offers `available_choices`, not `normalize_choices` |
| `Content/Python/echo_kit/*_runtime.py` (9) | Every director's dialogue opening passes `far_trust=GS.get_state().far_trust` |
| `Content/Python/echo_kit/echo_validate.py` | Entry-checkpoint checks, the autosave-arm check, the session-playtime test, the `open_session` gate test (both sides) |
| `Source/ECHO/Public/EchoSaveGame.h` + `Private/EchoSaveGame.cpp` | `GetTrustGateThreshold()` + `IsTrustGatedChoiceAvailable()` — the C++ mirror of `TRUST_GATED_CHOICES` |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `RecordSessionPlaytime()` + session clock; `IsAutosaveCheckpointBeat()` / `TriggerAutosaveForBeat()` / `OnBeatCompleted()`; Tick no longer accrues playtime |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_director_hooks_classes()` section + the three test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-21 marked done |

No new classes: all three pieces live on existing classes, so no new
`.h` / `.cpp` files.

## 1. record_playtime on save

### The gap

`GameState.record_playtime(seconds)` existed since save deepening 2,
and the game-state comment said "the directors, which call
record_playtime() on save" — but no director ever called it, and
`save_shared()` (the one save path every director uses) never
accrued anything. A Python save's `playtime_seconds` stayed 0
forever unless a test called `record_playtime` by hand. On the C++
side the game mode accrued playtime live in `Tick`
(`AddPlaytime(DeltaTime)`), which stopped while the game was paused
— the save menu is open while paused, so a save written from the
menu missed the time since the last tick — and never matched the
Python rule ("record on save").

### The Python rule (game_state.py, exact)

- `record_playtime(seconds)`: `float(seconds)`; non-numeric input
  ignored; added only when `> 0`; the total never goes backwards;
  returns the new total.
- `record_session_playtime()` (new): elapsed =
  `time.monotonic() - _session_started`; total =
  `record_playtime(elapsed)`; `_session_started` restarts at
  "now"; returns the total. A second call at once accrues ~0, so
  no session minute is ever counted twice.
- `_session_started` is set in `__init__` and is NOT saved — a
  loaded save starts a fresh session clock (`from_dict` builds
  through `__init__`).

### The wiring (Python)

`save_shared()` is the directors' save path — every runtime calls
it after a beat completes — so it is the one place that accrues:

```python
STATE.record_session_playtime()   # before the write
ok = STATE.save(path)
```

`GameState.save()` itself does NOT accrue: the validator asserts
exact playtime after `save()` (`record_playtime(3600)` then save
then load expects exactly 3600), so accrual inside `save()` would
break the round-trip contract. Explicit menu slot saves
(`menus.save_to_slot` / `save_to_slot`) also do not accrue — they
are user-initiated copies of the current state, and the session
clock is a director concern. The accrual is in `save_shared()`
only, and the label written by that save reflects real playtime.

### The wiring (C++)

The game mode owns a session clock, `SessionPlaytimeStartSeconds`
(`FPlatformTime::Seconds()` at the last record, or load / new
game). `RecordSessionPlaytime()` mirrors `record_session_playtime`
exactly: elapsed real time since the clock started, added through
`UEchoSaveGame::AddPlaytime` (which already mirrors
`record_playtime` — negative input ignored, total never goes
backwards), clock restarted. It is a no-op with no save loaded,
and starting the clock (first call) accrues nothing.

- `SaveToSlot` calls it **before** building the slot label, so
  the label reflects real playtime. It is the one place every
  save goes through (QuickSave, the save menu, autosaves,
  AdoptLoadedSave), so every save accrues.
- `WritePythonSaveToSlot` (the C++ save-writer path) calls it
  before writing, so the exported Python file's label and
  `playtime_seconds` reflect real playtime too.
- The clock resets on every load (`LoadSaveFromSlot`, all three
  paths), on `StartNewGame`, and in `AdoptLoadedSave` (before
  `SaveToSlot` records, so time played on the replaced save
  never accrues into the adopted one).
- `Tick` no longer accrues playtime at all. The old per-tick
  accrual is gone on purpose: one accrual path, no double
  counting. Headache recovery still lives in `Tick` (unchanged).

Two deliberate behaviour changes vs. the old Tick accrual, stated
plainly so nobody "fixes" them back:

1. The clock is **real time**, not game time: time spent in a
   paused menu now counts. The old accrual stopped while paused.
2. Playtime only lands in the save when a save is written. A
   crash loses everything since the last save either way — the
   old Tick comment claimed live accrual helped a crash, but
   accrual only ever mutated the in-memory save, so a crash
   lost it regardless. A level load also reloads the save from
   its slot, so unsaved playtime since the last save is lost
   on a level transition; the autosave checkpoints fire before
   handoffs, which is what bounds that window.

## 2. far_trust in available_choices

### The gap

`dialogue.py available_choices(beat, raw, order, far_trust)` already
existed and already gated the two trust-gated options — but
`open_session()` called the ungated `normalize_choices` instead,
and no director passed a trust value. The gate was dead code: a
trust-0 player was offered the "speak" / "lead" options and could
pick them.

### The Python rule (dialogue.py, exact — do not invent a threshold)

`TRUST_GATED_CHOICES`:

| Beat | Option tag | Minimum FAR trust |
|---|---|---|
| `Q_HUB_RECRUIT.B5` | `speak` | 2 |
| `Q_HUB_RESCUE.B5` | `lead` | 3 |

`available_choices` is `normalize_choices` minus the gated options
the player has not earned (`far_trust >= threshold` keeps the
option). It never returns an empty list — the gated option is
always the SECOND option, never the first — and raises
`ValueError` if a beat somehow ends up with no available choice.
FAR trust itself is `quests.py far_trust` (every completed quest
in the FAR or Side Labs chains counts; `Q_FAR_RADIO`,
`Q_FAR_CONVOY`, `Q_FAR_WALL` count double; max 20) — already
mirrored in C++ by `UEchoSaveGame::GetFarTrust()` (sprint 7), and
that mirror is unchanged.

### The wiring (Python)

- `open_session(beat_id, raw, order, far_trust=0, now_fn=None)`
  now builds the session from `available_choices`, not
  `normalize_choices`. The gated option is hidden from the
  session entirely — it cannot be picked by index, and the
  session never shows it. The default `far_trust=0` is the
  low-trust list, which always still offers a real choice.
- All nine directors pass their live trust at the dialogue
  opening: `DLG.open_session(..., far_trust=GS.get_state().far_trust)`
  in `intro_runtime`, `trial1_runtime`, `trials_runtime`,
  `josh_runtime`, `quest_runtime`, `anchors_runtime`,
  `historic_runtime`, `rivers_runtime`, and `epilogue_runtime`.
  The two gated beats are quest beats, so the quest director is
  the one that matters; the other eight pass the same value so
  the rule holds everywhere a choice opens.
- `campaign_walk.py` still calls `open_session` at the default
  trust 0: the walk picks the first option at every dialogue
  beat, and a gated option is always second, so the walk is
  unaffected. `validate_dialogue` still validates the raw tables
  through `normalize_choices` (data shape, not the offered list).

### The wiring (C++)

The C++ dialogue director exists since code sprint 23
(`AEchoDialogueDirector` — see `Docs/cpp-dialogue-director.md`);
the choice list itself lives in the Python directors as the
generated dialogue table — so the C++ surface is the per-option
check the dialogue widget reads:

- `UEchoSaveGame::GetTrustGateThreshold(BeatId, ChoiceTag)`
  (static): the threshold from the table above, or 0 when the
  option is not gated. The table is copied verbatim from
  `dialogue.py TRUST_GATED_CHOICES`; if Python changes a
  threshold, this table is wrong and must be re-mirrored
  (`cpp_validate.py` compares the two and fails on drift).
- `UEchoSaveGame::IsTrustGatedChoiceAvailable(BeatId, ChoiceTag)`
  (const, BlueprintPure): true when the option is ungated, or
  when `GetFarTrust() >=` its threshold — the exact
  `available_choices` rule. The widget (`WBP_DialogueChoice`,
  still a designer step) asks this per option and hides the
  ones it returns false for; it never hides the first option,
  because the gated option is never first.

## 3. The autosave checkpoint gap (Trials 4–7)

### The gap

The handoff checkpoints (`AUTOSAVE_CHECKPOINTS`) held one
checkpoint per trial at its **snap-back** beat — T4B.7, T5B.7,
T6B.7, T7B.7 — and nothing between Josh ch. 6c (`T3B.12`) and
ch. 17 (`J17.4`) except those four endings. A player who quit
mid-Trial-4 resumed at ch. 6c: three chapters back, the whole
trial to replay. Worse, nothing ever *fired* an autosave at all:
`autosave_due()` existed, `menus.autosave()` existed, and no
director called either — the checkpoint data was a list nobody
read.

### The Python rule

- New dict `AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY` (game_state.py):
  one checkpoint per trial at its **entry** beat — T4B.1, T5B.1,
  T6B.1, T7B.1, the "Arrival" beats (the 1.5 s hold that hides
  the suits). A separate dict because the entry beat and the
  snap-back beat complete in the SAME chapter (T4–T7), and
  `AUTOSAVE_CHECKPOINTS` holds one beat per chapter key — the
  same reason the Rivers checkpoints live in their own dict.
- `autosave_due()` now checks all three dicts (10 handoff + 4
  trial-entry + 7 Rivers = 21 checkpoint beats). No beat appears
  in two dicts.
- `autosave_points()` lists campaign checkpoints, then
  trial-entry checkpoints, then interludes, in chapter order.
- The firing: `GameState.complete_beat` arms `_autosave_pending`
  when the completed beat is a checkpoint (`autosave_due`); the
  next `save_shared()` writes the autosave slot too (from the
  same state, via `save_to_slot(STATE, "autosave", ...)`) and
  disarms the flag. Arming lives in `complete_beat`, not in the
  directors, so every director gets every checkpoint for free,
  and a renamed checkpoint beat fails validation instead of
  silently never firing. The autosave fires at most once per
  checkpoint; a failed shared save leaves it armed for the next
  save. `save_shared()` is editor-only (it returns false
  offline with no Saved dir), so the firing cannot run in the
  offline validators.
- No beat content or story changed — only where autosaves fire.

### The wiring (C++)

- `AEchoGameMode::IsAutosaveCheckpointBeat(BeatId)` (static,
  BlueprintPure): the union of the three Python dicts, copied
  verbatim — 21 beats. If Python adds, renames, or removes a
  checkpoint, this table is wrong and must be re-mirrored
  (`cpp_validate.py` compares the two sets and fails on drift).
- `AEchoGameMode::TriggerAutosaveForBeat(BeatId)`: writes the
  `"autosave"` slot through `SaveToSlot` when the beat is a
  checkpoint (false, nothing written, when it is not). Same
  tolerant contract as any save: USaveGame slot + JSON sidecar,
  a JSON write failure is a warning, not a failed save. The
  session playtime is recorded first (it goes through
  `SaveToSlot`), so the autosave's label carries real playtime.
- `AEchoGameMode::OnBeatCompleted(BeatId)`: the beat-completion
  hook for C++ directors — marks the beat complete on
  `CurrentSave` (`MarkBeatComplete`), then runs the autosave
  check. No-op with no save loaded. This hook exists because
  the encounter director's `MarkBeatComplete` only clears its
  own encounter state and never touches the save: a director
  that completes a beat through the encounter director alone
  never autosaves. Directors that finish a beat report it here.

## What each piece owns

| Piece | Owner | The other side must not |
|---|---|---|
| Session playtime (Python) | `GameState.record_session_playtime` + `save_shared` | `GameState.save()` never accrues (exact-playtime round-trip contract) |
| Session playtime (C++) | `AEchoGameMode::RecordSessionPlaytime` + `SaveToSlot` / `WritePythonSaveToSlot` | `Tick` never accrues (one accrual path) |
| Trust gate rule | `dialogue.py TRUST_GATED_CHOICES` | Neither side invents a threshold |
| Trust gate (Python surface) | `dialogue.open_session(far_trust=...)` | `normalize_choices` is data validation only, never the offered list |
| Trust gate (C++ surface) | `UEchoSaveGame::IsTrustGatedChoiceAvailable` | No C++ dialogue data — the widget reads this per option |
| Autosave checkpoints (Python) | `game_state.py` three dicts + `autosave_due` | No director calls `autosave_due` directly |
| Autosave firing (Python) | `complete_beat` arms, `save_shared` fires | `menus.autosave` is the manual entry point, not the firing path |
| Autosave checkpoints (C++) | `AEchoGameMode::IsAutosaveCheckpointBeat` | No director keeps its own checkpoint list |
| Autosave firing (C++) | `OnBeatCompleted` / `TriggerAutosaveForBeat` | The encounter director's `MarkBeatComplete` never autosaves |

## First compile (Hunter's laptop)

1. Pull this commit (local-only until the next bundle/push).
2. Open `ECHO.uproject` in Unreal 5.8; build the `ECHOEditor`
   target (Development Editor); fix whatever UBT/UHT reports,
   starting with "Lines to check first" below.
3. PIE the playtime: play ~60 s, save to slot_1, read the slot
   row — the label must show ~1m of playtime. Save again at
   once — the playtime must not jump (second record accrues ~0).
   Sit in the save menu (game paused) for 30 s, save — the
   label must include those 30 s (real-time clock).
4. PIE the trust gate: a save with FAR trust 0 opens
   Q_HUB_RECRUIT.B5 — the "speak" option must be absent and the
   other option present. Complete Q_FAR_RADIO (+2) and open it
   again — "speak" must appear. Same for Q_HUB_RESCUE.B5
   "lead" at trust 3.
5. PIE the autosave: complete T4B.1 — the autosave slot must
   hold a save at the Trial 4 arrival (check the autosave row
   in the save menu). Complete a non-checkpoint beat (e.g.
   J12.1) — the autosave slot must be untouched. Quit mid-Trial
   5 and reload the autosave — resume at the Trial 5 arrival,
   not ch. 6c.

## Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. `EchoGameMode.h` — `double SessionPlaytimeStartSeconds = 0.0;`
   as a plain (non-UPROPERTY) member on a `UCLASS` — plain
   members are legal, but confirm UHT does not complain about
   a `double` member without a property specifier.
2. `EchoGameMode.h` — the new `private:` section after the
   `protected:` section (with `ResetSessionPlaytimeClock`
   declared there) — confirm the GENERATED_BODY / access
   specifier layout is accepted.
3. `EchoGameMode.cpp` — `#include "HAL/PlatformTime.h"` and
   `FPlatformTime::Seconds()` — confirm the header path and
   that `Seconds()` is the right static in 5.8.
4. `EchoGameMode.cpp` — `static_cast<float>(NowSeconds -
   SessionPlaytimeStartSeconds)` — double-to-float narrowing
   on the AddPlaytime argument.
5. `EchoGameMode.cpp` — `static const TSet<FName>
   CheckpointBeats = { TEXT(...) ... }` — a static local
   `TSet` built from an initializer list (same shape as the
   `DoubleTrustQuests` set in `EchoSaveGame.cpp`, which sprint
   7 already flagged — if UBT rejects it, use a static
   `TArray<FName>` and a `Contains` check).
6. `EchoGameMode.cpp` — `RecordSessionPlaytime()` called from
   `SaveToSlot` and `WritePythonSaveToSlot` — both are member
   functions on the same object, but confirm no const-ness
   surprise (neither caller is const).
7. `EchoGameMode.cpp` — `ResetSessionPlaytimeClock()` called
   from `LoadSaveFromSlot` (three return paths) and
   `AdoptLoadedSave` — confirm every path that assigns
   `CurrentSave` resets the clock (BeginPlay goes through
   `LoadSaveFromSlot`).
8. `EchoSaveGame.cpp` — `GetTrustGateThreshold` comparing
   `FName == TEXT(...)` — FName equality against a string
   literal (same pattern as the quest-id comparisons elsewhere,
   but confirm the `TEXT` literal converts).
9. `EchoSaveGame.h` — a `static UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetTrustGateThreshold`) on a `USaveGame`
   subclass — confirm UHT accepts a static BlueprintPure
   function returning `int32` on this class.
10. `EchoGameMode.h` — `static UFUNCTION(BlueprintCallable,
    BlueprintPure)` (`IsAutosaveCheckpointBeat`) returning
    `bool` on the game mode — same static-UFUNCTION question
    as (9), on a different class.
11. `EchoGameMode.cpp` — `SaveToSlot(TEXT("autosave"))` inside
    `TriggerAutosaveForBeat` — the default `UserIndex = 0`
    argument; confirm the call resolves to the two-arg
    overload with the default.
12. `EchoGameMode.cpp` — the removed `AddPlaytime(DeltaTime)`
    in `Tick`: confirm nothing else in the module called into
    the old per-tick accrual (only the game mode did — verified
    by grep: `AddPlaytime` has no other caller).

## What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_DialogueChoice`, `WBP_PauseMenu`) — a designer/laptop
  step. The trust gate is a per-option query the dialogue
  widget will call; no widget exists to call it yet.
- The `M_SightOutline` material; the `P_Smoke` particle system;
  the `NS_Smoke` Niagara system; `M_EnemyFall`; the 29 MRQ
  preset assets; the 4 LevelSequence assets; the
  geometry-collection assets; the `BP_Convoy` / `BP_RamCar` /
  helicopter meshes; the four tool `.ogg` files; the
  `M_ECHO_Mix` SoundMix asset; `M_RippleTear`;
  `NS_RotorWash`.
- The C++ dialogue director exists since code sprint 23
  (`AEchoDialogueDirector` — see
  `Docs/cpp-dialogue-director.md`): it owns the sessions and
  reports through `OnBeatCompleted`, and the choice list lives
  in the Python directors (`dialogue.py DIALOGUE`) as the
  generated dialogue table. The C++ side also answers "is this
  option offered at this save's trust?"
- The C++ beat directors call `OnBeatCompleted` now: quest /
  historic / trials / anchor-chapter / hub / intro / campaign
  (the seven forwards in the game mode, code sprints 22–32) —
  so their beats complete (and autosave) through
  `OnBeatCompleted`, not through the Python `complete_beat` +
  `save_shared` path.
- The Python autosave firing (`save_shared`) is editor-only:
  it needs the editor's Saved dir, so it cannot be exercised
  by the offline validators — the firing is covered by the
  C++ validator's contract check and by the PIE steps above,
  not by an offline test.

## Open decisions (unchanged by this sprint)

T1_LOOK stays "night". Design-doc Q1–Q10, Miami High name,
save-Ava/Isabella branching, and ending-lens gating are still
Hunter's calls. No 1939 Germany content. No fixed point is
touched by any C++ here — the autosave only writes a slot file,
never a chapter, a state, or a flag. No Unreal run, PIE, MRQ
render, or in-engine screenshot. No push (no git auth on this
VM).
