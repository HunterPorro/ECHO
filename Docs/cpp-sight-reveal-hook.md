# ECHO C++ — the Timeline Sight hold completion hook (ECHO-CODE-41)

Code sprint 41, Nov 23, 2026. The Timeline Sight hold that
reveals an Echo — the completion hook into the award path.
Sprint 38 named it as still not in C++: the award path
enforced the state half (`find_echo`'s rule), and the hold
itself — holding Sight on an Echo for 3 s, then calling the
award — had no completion hook. This sprint builds it: the
sight effect owns the hold timer on the focused Echo, and on
completion the award path (`UEchoCollectibleAward`, the one
writer of found flags) records the Echo. The HUD gets a
hold-progress hook (0–1). No new classes, no new files: the
hold lives on the sight effect, the forwards on the character,
the polling on the HUD.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 123 total commits (121 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 71 headers / 71
sources. No gameplay counts changed (a hook + wiring sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers,
97 quests (57 hub + 40 historic), 634 quest beats, 287 quest
objectives, 72 encounters, 14 weapons, 98 patrols, 29
cinematics, 16 set pieces, 54 anchors, 258 dialogue beats, 273
collectibles (87 Echoes / 10 Ledger / 88 journals / 6 field
notes / 82 conversations), 520 QA cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Source/ECHO/Public/EchoTimelineSightEffect.h` + `Private/EchoTimelineSightEffect.cpp` | The hold: `SightRevealHoldSeconds` (3.0 s), `SightRevealCancelDistanceCm` (25 cm), the progress / cancel delegates, the getters (`GetRevealHoldProgress` / `GetRevealHoldCollectibleId`), `CancelSightRevealHold`, and the tick (`UpdateRevealHold` + `CompleteRevealHold` + `CancelRevealHoldWithReason` + `ClearRevealHold`) |
| `Source/ECHO/Public/EchoCharacter.h` + `Private/EchoCharacter.cpp` | Forwards: `GetSightRevealHoldProgress()` / `GetSightRevealHoldCollectibleId()` (the `GetTimelineSightIntensity()` shape) |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | The HUD hook: `GetSightRevealHoldProgress()` / `GetSightRevealHoldCollectibleId()`, `OnSightRevealProgressChanged`, polled in `UpdateMeters` like the sight intensity |
| `Source/ECHO/Public/EchoCollectibleAward.h` | Stale comment fixed: the hook is no longer "a later step" |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_sight_reveal_hook_classes()` section + the test hook |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-41 marked done |

No hand transcription: the hold duration (3 s) is the Python
value, the state gate is the journal's getter, and the award
is the award path's call — nothing here re-derives a rule.

## 2. The Python rules mirrored, exactly

### 2.1 What an Echo reveal is, in Python

The four find functions are the awarding code for the 87
journal Echoes, and all four check the same two things, in
the same order (`collectibles.py`):

| Function | Echoes | Check order | Flag |
|---|---|---|---|
| `find_echo` | base 12 + hub 5 + HUB2 4 + HUB3 4 + HUB4 + HUB5 + HUB6 (37) | already-found, then state in `VisibleStates` | `echo_<id>` |
| `find_historic_echo` | `HISTORIC_ECHOES` (40) | already-found, then state in `VisibleStates` | `echo_<id>` |
| `find_deepen4_echo` | `DEEPEN4_ECHOES` (6) | already-found, then state in `VisibleStates` | `echo_<id>` |
| `find_detail4_echo` | `DETAIL4_ECHOES` (4) | already-found, then state in `VisibleStates` | `echo_<id>` |

The module docstring is the reveal rule: Echoes are
"visible only with Timeline Sight (hold 3 s)". The 3 s is
the journal-Echo hold duration — it is in the Python data,
not invented here, and it is the value
`SightRevealHoldSeconds` carries.

The state gate is the award's half, and it is enforced by
the award path, not by this hold: `AwardCollectible`
refuses an Echo whose current state is not in the entry's
`VisibleStates` (read through the journal's
`IsCollectibleAvailableNow`). The hold ALSO reads that gate
every tick and cancels when it closes mid-hold, so a hold
never runs out into an award that would be refused — but
the gate's owner is still the award path, and the hold's
tick-check is a courtesy, not a second implementation.

### 2.2 The hold itself, in Python

`quest_runtime.py`'s sight tick is the hold's shape:

- The hold accumulates (`STATE["hold"][trigger] += dt`)
  while the player is on the trigger, with the duration from
  the trigger: `need = trig[5].get("hold", 2.0)`.
- Leaving the trigger POPS the hold — it resets, it does not
  pause. A half-hold earns nothing. The C++ hold cancels
  (elapsed to 0) on every cancellation for the same reason.
- On completion a *sight* hold adds headache equal to its
  duration (`add_headache(need)` — +1 per second held).
  `josh_runtime.py` says the same thing the other way: only
  "sight" holds add headache; a plain "hold" beat adds none.

Two durations live in the Python data, and they belong to
two different systems — this sprint does not merge them:

- **3 s — the journal Echoes.** `collectibles.py`'s
  docstring. This hold. The award is a journal `echo_<id>`
  flag through `UEchoCollectibleAward`.
- **2.0 s — the quest echoes.** The 16
  `Q_WORLD_ECHO` / `Q_WORLD_ECHO2` sight triggers
  (`TRG_QE_Echo1`–`10`, `TRG_QE2_Echo1`–`6`) all carry
  `{"hold": 2.0}`. Those are quest beats, not journal
  awards: completing their stage beat sets no flag
  (sprint 38 §2.3 — the quest echoes are Sight visions, not
  journal entries), and the quest director owns their
  sight triggers. This hook never fires for them — the hold
  only runs on a focused actor that carries a journal Echo
  id (`Type == Echo` in the generated table), and a quest
  echo has no journal row to carry.

The other sight triggers in the data hold 3.0 s (the ghost
lab seam, the camera trace, the photos, Ava's headache) —
the same 3 s as the journal Echoes, which is consistent
with the docstring, not a coincidence to reconcile.

### 2.3 Headache: the one deliberate difference

The Python sight hold adds +need headache on completion
(+3 for a 3 s hold). The C++ hold adds **nothing** on
completion, on purpose: the character already drains the
meter at 2/s continuously while the sight is held (code
sprint 6 — a design value, "the Python has no rate"), so a
3 s hold costs ~6 headache through the drain. A +3
completion charge on top would double-count the same hold.
The cost of a reveal is the drain while you hold, not a
second charge when it lands. If Hunter ever wants the
Python's exact +3-on-completion shape in C++, the drain
would have to stop being the cost — that is a design call,
not a bug fix.

### 2.4 Cancellation: the lockpick's shape

The hold cancels the way the lockpick hold does (code
sprint 15, `UEchoCombatComponent` — same reasons where the
two holds share one):

| Reason | Lockpick | Reveal hold |
|---|---|---|
| `released` | — (not tied to a held input) | the player let go of Timeline Sight |
| `unfocused` | the target stopped being the interaction focus | the Echo stopped being the interaction focus — the player looked away, or it left the interaction range |
| `moved` | further than 25 cm from the hold start | same, same distance (`SightRevealCancelDistanceCm`, borrowed from `LockpickCancelDistanceCm` — the Python defines no distance; the lockpick's value is the in-module precedent) |
| `mantle` | the player vaulted | same (`bIsMantling`) |
| `unavailable` | — (a door does not stop being visible in a state) | the Echo stopped being visible in the current timeline state mid-hold |
| `cancelled` | `CancelLockpick` called directly | `CancelSightRevealHold` called directly |

Range is the interaction range: the hold runs on the
interaction component's focus, and the focus only exists
within `InteractionRadius` (220 cm). Looking away and
leaving range both drop the focus, so both cancel as
"unfocused" — the lockpick uses the same one reason for
the same observable. The sight's own 2000 / 2500 cm ranges
are for enemy / flicker highlights, not the hold.

Two endings are NOT cancellations, and broadcast no
cancel reason:

- **Awarded by another path mid-hold.** An Interact press
  while the sight is held awards the focused Echo through
  the sprint-38 route (the same award path, the same
  gates). The hold then ends silently — the found event
  already fired, and a "cancelled" reason for an Echo that
  WAS found would be wrong. The hold checks the found
  state first, every tick, before any focus check, so the
  silent end wins over the focus loss that follows it (a
  found collectible stops being focusable).
- **The component ending play** (level travel, pawn
  destroy): the hold clears silently, like the highlight
  clear in `EndPlay` — the listeners are going away too.

The hold never pauses: like the Python tick's pop, every
cancel resets the elapsed time to 0. Restarting the hold
on the same Echo starts from 0.

## 3. How it flows

The sight effect drives the hold — it ticks every frame,
owns the sight state, and already reads the interaction
focus for the highlight. `TickComponent` calls
`UpdateRevealHold` right after `UpdateSight`, so the focus
the hold reads is the one `UpdateHighlight` just settled.

Per tick, in order:

1. **No character / no game mode / no journal:** no hold
   runs (a test level on the template game mode still
   shows the sight — there is just nothing to reveal
   into). A running hold ends silently.
2. **Already found** (the hold's target, read through the
   game mode's `IsCollectibleFound`): the hold ends
   silently — see §2.4.
3. **Sight not active:** cancel `"released"`.
   `SetSightActive(false)` also cancels immediately, so
   the reason fires with the release, not a frame later;
   the tick check is the backstop.
4. **Mantling:** cancel `"mantle"`.
5. **Moved** more than 25 cm from the hold start: cancel
   `"moved"`.
6. **Focus:** no focus, a focus that does not implement
   `IEchoCollectibleInteractable`, or a `NAME_None` id:
   cancel `"unfocused"`.
7. **Type:** the focused id is not a journal Echo
   (`FEchoCollectiblesData::FindCollectible` says unknown,
   or `Type != Echo`): cancel `"unfocused"` — a Ledger
   page, a journal, a field note, or a conversation is read
   / talked to through Interact, not held on.
8. **A different Echo took the focus:** cancel
   `"unfocused"`.
9. **Already found** (the focused id, the same-tick
   backstop): end silently.
10. **State gate** (`IsCollectibleAvailableNow`): closed
    means cancel `"unavailable"`.
11. **Start** the hold on first sight of this Echo
    (target + id + start location + elapsed 0), then
    advance: elapsed += dt, progress = elapsed / 3.0 s.
    At progress 1.0 the hold completes; otherwise the
    progress broadcasts on a 0.01 change.

Completion (`CompleteRevealHold`): the hold state clears
first (progress to 0, so the widget's ring clears), then
the game mode's `AwardCollectible(id)` runs — the one
writer of found flags. The award enforces the state gate
and the idempotency a final time, so a race between the
tick's availability check and the award can only refuse,
never double-award. A refused award logs a warning; a
successful one logs the reveal. The completion
announcement is the journal's `OnCollectibleFound` (id +
type) — there is deliberately no second completion
delegate on the sight effect, because a second "Echo
found" event would duplicate the journal's.

## 4. Wiring

| Piece | Call |
|---|---|
| Sight effect | Owns the hold (`UpdateRevealHold` from `TickComponent`, after `UpdateSight`); reads the focus from the character's interaction component, the id from `IEchoCollectibleInteractable::Execute_GetCollectibleId`, the type from the generated table, the found / availability state from the game mode / journal, and awards through the game mode's `AwardCollectible` |
| Character | `GetSightRevealHoldProgress()` / `GetSightRevealHoldCollectibleId()` — forwards to the sight effect, the `GetTimelineSightIntensity()` shape; 0 / `NAME_None` with no sight effect |
| HUD | `GetSightRevealHoldProgress()` / `GetSightRevealHoldCollectibleId()` (through the character, 0 / `NAME_None` with no character); `UpdateMeters` polls the progress like the sight intensity and fires `OnSightRevealProgressChanged` on a 0.01 change |
| Award path | Unchanged behaviour — `AwardCollectible` is the same single writer; the hold is a second caller, alongside the interaction component and the conversation session. Its header comment no longer calls the hook "a later step" |
| Widget (designer step) | Binds `OnSightRevealProgressChanged` for the hold ring and reads `GetSightRevealHoldCollectibleId()` to name the Echo under it; the found toast comes from the existing `OnCollectibleFound` forward |

No new delegate on the HUD for cancellation: the progress
going to 0 is the widget's cancel signal (the lockpick's
cancel is likewise not forwarded by the HUD — the delegate
lives on the component, for level code). The sight effect's
`OnSightRevealCancelled` (reason + collectible id) is the
level-code hook for the reason.

### The Interact interplay, stated plainly

The sprint-38 interaction route can award a focused Echo
with one Interact press, without the 3 s hold. That is not
a second award path and not a rule break — both routes go
through the same `AwardCollectible`, with the same state
gate and the same idempotency, so whichever fires first
wins and the second refuses. The hold is the sight
system's enforcement of the fiction (the Echo is hidden
until Sight is held); the Interact route is the fallback
for a collectible that is already visible. The Echo
actor's Blueprint owns the visibility half: it hides the
Echo until Sight is held on it, and its `CanInteract`
should read false once the Echo is found (the
interface's "spent interactable returns false forever"
rule). What the Blueprint must NOT do is gate
`CanInteract` on the hold itself — the hold needs the
focus to run, and the focus needs `CanInteract` true.

## 5. Validation

`cpp_validate.py` gains `validate_sight_reveal_hook_classes()`,
hooked into `main()` after
`validate_ripple_erasure_classes()` and before
`validate_banned_patterns()`. It checks:

- The files and the declarations: the hold duration (3.0 s)
  and cancel distance (25 cm) on the sight effect, the
  progress / cancel delegates, the getters, `UpdateRevealHold`
  / `CompleteRevealHold` / `CancelRevealHoldWithReason` /
  `ClearRevealHold`, the character forwards, and the HUD
  getters / event / `UpdateMeters` polling.
- The hold behaviour by source inspection: the tick runs
  after `UpdateSight`; the release cancel in `SetSightActive`
  and the tick backstop; the mantle / moved / unfocused
  cancellations in the lockpick's shape; the Echo-only type
  check (`Type != Echo` cancels); the found-first silent
  end before the focus checks; the every-tick state-gate
  check (`IsCollectibleAvailableNow`) with the
  `"unavailable"` cancel; the reset-on-cancel (elapsed to 0
  in the clear); the completion (hold cleared first, then
  `AwardCollectible`, no flag written in the sight effect —
  no `Flags.Add` in `EchoTimelineSightEffect.cpp`); the
  progress broadcast (0.01 epsilon) and the 0 on clear.
- **The Python ground truth, re-measured, not re-typed:**
  the collectibles docstring carries "hold 3 s"; all four
  find functions refuse already-found before the state gate
  (checked by behaviour, below); the 16 quest-echo sight
  triggers (`TRG_QE_Echo1`–`10`, `TRG_QE2_Echo1`–`6`) all
  carry `{"hold": 2.0}` — the split the doc pins; the quest
  sight triggers carry only 2.0 and 3.0; the 87-Echo total
  still parses.
- **Test hook — the hold rules match the Python directors
  for a sample save.** The hold is mirrored in pure Python
  (accumulate while in, reset when out, complete at the
  need, award through `find_echo`): a save at S1 holds
  `echo_bodega_menu` 1.0 s, releases (reset), holds 2.75 s
  — nothing awarded; 0.25 s more (3.0 s total) — awarded,
  flag `echo_echo_bodega_menu` present. A save at S3 holds
  the same Echo 3.0 s — refused (not visible in S3), flag
  absent. A save at S1 that already found it holds again
  3.0 s — refused (already found), flag still exactly once.
  The C++ side is checked by source inspection (the
  3.0 s duration, the reset-on-cancel, the award call, and
  the state-gate check).
- The doc pins (3.0 s, 2.0 s, 25 cm, 220 cm, 87 Echoes,
  `ECHO-CODE-41`, the method and delegate names, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-41)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it completes beats through the
Python directors, and no C++ hold state changes the walk.

## 6. First compile (Hunter's laptop)

1. Pull all 123 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-41 addition
   to the consolidated first-compile list in
   `Docs/cpp-compile-readiness-4.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the hold: play with the `ECHO` game mode, load a
   save at S1 / ch. 7 with no Echo flags. Place a Blueprint
   actor implementing both interfaces with id
   `echo_bodega_menu` (visible, `CanInteract` true) and hold
   Timeline Sight on it: `GetSightRevealHoldProgress()` must
   climb 0 → 1 over ~3 s, `OnSightRevealProgressChanged`
   must fire on the HUD, and at 1.0 the
   `echo_bodega_menu` row must read found with
   `OnCollectibleFound` fired once. Release the sight at
   ~1.5 s: the progress must drop to 0 and no award fire.
   Look away mid-hold (focus another actor): same, 0, no
   award. Walk 1 m mid-hold: same. Start a vault mid-hold:
   same. Shift to S3 mid-hold (a state where the Echo is not
   visible): same, with the cancel reason `"unavailable"`.
   Hold the sight on the same Echo again after it is found:
   no hold starts (the actor is spent, `CanInteract`
   false). Hold the sight on a Ledger page actor (`S1`):
   no hold starts — it is read through Interact. The save
   must be unchanged by every hold except the one
   `FoundFlag` the completed award records.

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoTimelineSightEffect.h` — `DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnSightRevealCancelled, FName, Reason, FName, CollectibleId)`.**
   A two-`FName` dynamic delegate on a component — the
   lockpick's `FOnLockpickCancelled` is `(FName, AActor*)`,
   so the two-param shape is in-module, but this is the
   first two-`FName` one; confirm UHT generates it.
2. **`EchoTimelineSightEffect.h` — `UPROPERTY() TObjectPtr<AActor> RevealHoldTarget`.**
   A `TObjectPtr<AActor>` member with only the `AActor`
   forward declaration the header already relies on (the
   `HighlightedActor` member does the same shape) —
   confirm the second one generates cleanly.
3. **`EchoTimelineSightEffect.h` — `AEchoGameMode* FindEchoGameMode() const;`**
   with the new `class AEchoGameMode;` forward declaration.
   The header already forward-declares `AEchoCharacter` the
   same way; confirm the game mode forward declaration
   resolves for a private method return type.
4. **`EchoTimelineSightEffect.cpp` — `Focused->Implements<UEchoCollectibleInteractable>()`.**
   `Implements` with a `UINTERFACE` class argument on an
   `AActor*` — the interaction component does exactly this
   (sprint 38 #8), so the shape is in-module; confirm the
   include of `EchoCollectibleInteractable.h` resolves it
   from this component too.
5. **`EchoTimelineSightEffect.cpp` — `IEchoCollectibleInteractable::Execute_GetCollectibleId(Focused)` returning `FName`.**
   The static `Execute_` call on the interface — the
   interaction component does exactly this (sprint 38 #9);
   confirm it resolves for a `BlueprintNativeEvent` with a
   `const` qualifier from this component too.
6. **`EchoTimelineSightEffect.cpp` — `FEchoCollectiblesData::FindCollectible(FocusedId)` returning `const FEchoCollectibleSpec*`.**
   The award path does exactly this; confirm the generated
   data header's include resolves from this component.
7. **`EchoTimelineSightEffect.cpp` — `GameMode->GetCollectiblesJournal()` then `Journal->IsCollectibleAvailableNow(FocusedId)`.**
   A const `UFUNCTION` on the journal called through a
   pointer returned by a non-const game-mode getter — the
   award path calls the same getter from a non-const method,
   but this is the first call from a `TickComponent`-driven
   path; confirm the const method resolves on the returned
   pointer.
8. **`EchoTimelineSightEffect.cpp` — `GameMode->IsCollectibleFound(...)` (const) and `GameMode->AwardCollectible(...)` (non-const) called from `UpdateRevealHold` / `CompleteRevealHold` (non-const).**
   Both forwards exist on the game mode; confirm the
   non-const award call compiles from a component method
   (the interaction component calls the same forward from
   `TryInteract`, so the shape is in-module).
9. **`EchoTimelineSightEffect.cpp` — `FVector::Dist(Character->GetActorLocation(), RevealHoldStartLocation)`.**
   Plain `FVector::Dist` on two `FVector`s — the lockpick
   does exactly this; confirm nothing about the
   component's include set changes it.
10. **`EchoCharacter.cpp` — `GetSightRevealHoldProgress()` / `GetSightRevealHoldCollectibleId()` calling into `TimelineSightEffect`.**
    The same forward shape as `GetTimelineSightIntensity()`
    directly above them; confirm the two new const forwards
    resolve (the `NAME_None` return on the id getter needs
    no include beyond what the file already has).
11. **`EchoHUD.cpp` — `UpdateMeters` polling `GetSightRevealHoldProgress()` and firing `OnSightRevealProgressChanged`.**
    The same polling shape as the sight intensity directly
    above it; confirm the `BlueprintImplementableEvent`
    with one `float` param generates (the intensity event
    is the same shape, so this is near-certain).
12. **`EchoTimelineSightEffect.cpp` — `SetSightActive(false)` calling `CancelRevealHoldWithReason` while `bSightActive` is being set.**
    The cancel broadcasts two delegates from inside a
    setter — confirm no re-entrancy issue arises if a
    listener calls `SetSightActive` again from the cancel
    broadcast (no in-module listener does).

## 7. What is NOT yet in C++

- The UMG hold-progress widget layout itself (`WBP_HUD`'s
  hold ring — the layout, the fill, the Echo name label) —
  a designer / laptop step. The hook is here: the progress
  0–1, the Echo id, and the progress event.
- The scrip shop: the quest journal already shows the
  balance, but there is no spend path — `hub_economy.py`
  ITEMS (bandage 15, painkillers 25, canned food 20, extra
  cot 80, blackout curtains 60, radio battery 120) has no
  C++ shop UI, by the Python doc's own "Data-level only"
  note. (BUILT in code sprint 42: `UEchoScripShop` — see `Docs/cpp-scrip-shop.md`.)
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged).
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
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
