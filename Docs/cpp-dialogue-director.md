# ECHO C++ — the dialogue director (ECHO-CODE-23)

Code sprint 23, Nov 22, 2026. The first C++ dialogue director —
the biggest remaining C++ gap before this sprint: the choice list
still lived in the Python directors (`dialogue.py DIALOGUE`) and
the C++ side only answered "is this option offered at this save's
trust?" (sprint 21, `IsTrustGatedChoiceAvailable`). This sprint
builds the director that opens a real choice session in C++, from
a generated table of the same 258 beats and 520 choices the
Python directors hold, waits for a real pick, records it on the
save, and reports the completed beat to the game mode.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 104 total commits (103 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 45 headers / 45
sources. No gameplay counts changed (a director + wiring sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers, 97
quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16
set pieces, 54 anchors, 258 dialogue beats, 520 dialogue
choices, 520 QA cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_dialogue_data.py` | Generator: reads the ten Python DIALOGUE tables + `accessibility.py` speakers + `dialogue.py` TIMED_SECONDS / CHOICE_EFFECTS, writes the C++ table |
| `Source/ECHO/Public/EchoDialogueData.h` + `Private/EchoDialogueData.cpp` | GENERATED table: 258 beats, 520 choices (plain member assignment, like the anchor / patrol tables) |
| `Source/ECHO/Public/EchoDialogueDirector.h` + `Private/EchoDialogueDirector.cpp` | `AEchoDialogueDirector`: the session (open / pick / cancel / timed auto-pick), the trust-gated offered list, input take/restore, VO + ducking hooks, save record, beat report |
| `Source/ECHO/Public/EchoAudioDirector.h` + `Private/EchoAudioDirector.cpp` | `PlayVoLine` / `StopVoLine` / `IsVoLinePlaying` / `VoLineSounds` / `OnVoLineRequested` + the VO volume factor |
| `Source/ECHO/Public/EchoSaveGame.h` + `Private/EchoSaveGame.cpp` | `RecordDialoguePick` — the `dialogue.py record_choice` mirror |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `PlayDialogue` / `GetDialogueDirector` (the `TActorIterator` pattern, like `PlayCinematic`) |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | Dialogue binding + getters + forwarded widget events |
| `Source/ECHO/Public/EchoTimelineTypes.h` | `FDialoguePick.Tag` comment corrected: the stored value is the choice id, not the raw tag |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_dialogue_director_classes()` section + the two test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-23 marked done |

No new classes beyond the director and the generated data
structs. The audio director, save game, game mode, and HUD only
gain methods / members.

## 2. The Python rules mirrored, exactly

### 2.1 The table (generator)

The ten DIALOGUE dicts, in the same order `accessibility.py
subtitle_for` and `audio.py vo_lines` read them: intro (11
beats), quest (50), josh (72), trials (47), anchors (20),
historic (46), rivers (8), rescue (2), epilogue (1), trial1
(1) — 258 beats, 520 choices, beat ids unique across all ten
(the generator asserts it). Per beat the table stores:

- **Speaker** — `accessibility.py SPEAKERS`, else the per-module
  default (Rivers for intro / trials / rivers, FAR for quests,
  Josh for josh / anchors / historic / epilogue). The generator
  reads it through `subtitle_for` itself, so the speaker can
  never drift from the subtitle system.
- **TimedSeconds** — `dialogue.py TIMED_SECONDS`, or 0 when
  untimed. The five timed beats: P02 (10 s), T03 (15 s), T3B.7,
  J13.3, JE.2 (10 s each).
- **Per choice** — `normalize_choices` exactly: the **id** is
  the tag when the beat's tags are unique, `"<beat>.<n>"`
  when they are not (both P05 options are "tender", so P05
  records ids `P05.1` / `P05.2`); the **tag**; the
  **text**; the **response**; the **effect flag** and **followup**
  from `CHOICE_EFFECTS` (empty / `NAME_None` for a tone-only
  pick); the **1-based index**.
- **VO line id** — `"<beat>.<index>"` (`audio.py vo_lines`),
  1-based. It is NOT stored in the table: `FEchoDialogueSpec::
  GetVoLineId` computes it from the beat id and the choice
  index, so the id can never drift from the choice.

The generator pins the counts (258 beats, 520 choices) and
fails loudly if the Python directors add a beat — bump the
pins when that happens, the way the anchor generator pins 54.
The generated `.cpp` is pure ASCII: the only non-ASCII
character in the dialogue tables is the em dash (U+2014, 244
occurrences), written as `\u2014` escapes, and double quotes
as `\"`. The validator decodes the escapes and compares the
real strings (§4, test hook 1).

### 2.2 The session (`open_session`)

`AEchoDialogueDirector::OpenSession` mirrors
`dialogue.py open_session`:

- The offered list is `available_choices`, not the full list:
  each choice is filtered through the save's
  `IsTrustGatedChoiceAvailable` (the sprint-21 surface) at
  the save's live FAR trust — 0 with no save loaded (the
  template game mode), which is the low-trust list. A gated
  option the player has not earned is hidden from the session
  entirely: it cannot be picked by number, tag, or id.
- The offered list is never empty for a real beat (the gated
  option is never first) — but the director checks anyway and
  refuses to open on an empty list, so a bad table fails
  loudly instead of opening a session with nothing to pick.
- A session already open is cancelled first (no beat
  reported), like a cinematic already playing is stopped
  first.
- Timed beats get a wall-clock deadline
  (`FPlatformTime::Seconds()`, like `ChoiceSession`'s
  monotonic clock — a paused editor does not eat the timer),
  scaled by the session difficulty:
  `accessibility.py effective_timed_seconds` — Story 1.5x,
  Hard 0.75x, never below 5 s (`GetEffectiveTimedSeconds`,
  static, so the widget can show the deadline before
  opening). Untimed beats wait as long as the player needs.

### 2.3 The pick (`ChoiceSession.pick` + `record_choice`)

`ChooseChoice` (1-based number as printed, 0-based index
accepted too — `pick` accepts both), `ChooseChoiceByTag`
("ambush"), `ChooseChoiceById` ("P02.2") mirror
`ChoiceSession.pick`. On a pick, `FinishPick` does, in order:

1. The VO line: the picked choice's line id goes to the audio
   director (`PlayVoLine`) — see §2.4.
2. The ducking switches from `dialogue_choice_open` to
   `dialogue_line_playing` — but only while a real VO sound
   is playing (see §2.4).
3. `OnDialogueChoicePicked` (beat, choice id, tag, followup)
   and `OnDialogueResponse` (beat, speaker, response text).
4. The save record: `UEchoSaveGame::RecordDialoguePick`
   (dialogue.py `record_choice`, exactly) — the choice id in
   `Choices`, the pick appended to `DialogueLog` with its
   timed-out flag, the effect flag added to `Flags` when one
   is given. With no save loaded the pick still broadcasts
   but nothing is persisted (the template game mode has no
   save to write to).
5. Input restored, session closed, `OnDialogueClosed` (beat,
   choice id, `bTimedOut`).
6. The beat report: `ReportBeatCompleted` → the game mode's
   `OnBeatCompleted` (sprint 21/22) — after the close
   broadcast, so listeners see the finish first and the save
   update second.

A timed-out auto-pick (`Tick` past the deadline) picks the
first OFFERED choice and records `timed_out=True` — the
default is index 0 of the offered list, not of the full list,
so a gated option can never be the default. The beat reports
the same way: the Python directors record `timed_out=True`
and complete the beat.

`CancelSession` reports nothing: no pick, no save record, no
beat. The director's `EndPlay` restores input and clears any
ducking silently (the HUD and widget are going away too).

### 2.4 Subtitles + VO

**Subtitles.** The HUD reuses the cinematic subtitle pattern,
with one deliberate difference. The cinematic director
broadcasts a subtitle BEAT and the widget looks the caption up
in `accessibility.NARRATION` by beat id. A dialogue response
belongs to the picked CHOICE, not to the beat, so the dialogue
director sends the text with the event: `OnDialogueResponse`
(beat, speaker, response text), forwarded by the HUD as its
own `OnDialogueResponse` event. The widget shows that text as
the subtitle. The offered choices' texts come from the HUD's
`GetAvailableChoices()` — the widget never looks a dialogue
caption up in Python (it cannot: `subtitle_for` is Python).

**VO.** `UEchoAudioDirector::PlayVoLine(LineId)` is the
`PlayMusicCue` / `PlaySfx` contract, for a `"<beat>.<index>"`
line id: one line at a time (a new line stops the old one);
the sound is designer-assigned per line id in `VoLineSounds`;
with no sound assigned the line is still "playing"
(`CurrentVoLine` is set) and `OnVoLineRequested` broadcasts,
so a MetaSound / Sound Cue can be wired in Blueprint. The
volume is the VO volume factor (vo 90 × master 80 by default
— `menus.py PlayerSettings`). There is no generated VO table
to validate against on the audio director: the line ids live
in the dialogue table, and only the dialogue director calls
this, with ids it built from that table. `IsVoLinePlaying`
is true only while a real sound is sounding (not
request-only) — the dialogue director reads it to know when
the `dialogue_line_playing` duck may clear: the line duck
stays applied while the line plays and clears in `Tick` the
moment the line ends. When no VO sound is assigned (today —
none of the 520 lines is recorded), the line duck is never
applied at all and the choice duck clears with the session.

**Ducking.** The two `audio.py MIX_DUCKING` contexts, in the
director's hands: `dialogue_choice_open` (music −12 dB,
ambience −3 dB) while the player chooses, `dialogue_line_playing`
(music −6 dB, ambience 0 dB) while the picked line plays. A new
context replaces the old one in `ApplyDucking`, so at most one
is live. With no audio director the session still opens — the
duck is a mix nicety, not a playback gate.

### 2.5 Input

While a session is open, movement and look input are ignored
(`SetIgnoreMoveInput(true)` / `SetIgnoreLookInput(true)` on
the player controller, restored on pick / cancel / `EndPlay`)
— the same pattern as the cinematic director. Choice
selection comes through the HUD delegates: the
`WBP_DialogueChoice` widget reads the offered choices off the
HUD and calls `ChooseChoice` (or `ChooseChoiceByTag` /
`ById`) on the director (via the HUD's
`GetDialogueDirector`). The number-key handling (1 / 2 / 3)
lives in the widget, not here — the widget owns the look, this
class owns the data and the session.

One deliberate difference from the Python directors, stated
plainly: in the Python console path the player can still move
while a choice session is open (the beat pauses, the player
does not). Here the session is modal — movement is ignored
while it is open — because the C++ session is driven by a
widget, and a player walking away mid-choice would leave the
prompt behind. The timed rule, the trust gate, the choice ids,
the effects, and the recording are all unchanged.

One known limitation, same as a cinematic: `SetIgnoreMoveInput`
/ `SetIgnoreLookInput` ignore movement and look only. Other
action bindings (Interact, Attack, Pause) still fire while a
session is open — a player standing next to an interactable
who presses Interact mid-dialogue triggers it. Level design
should open dialogue away from interactables; a future sprint
can add an input-mode gate if that proves to bite.

## 3. Wiring

| Piece | Call |
|---|---|
| Level code | `AEchoGameMode::PlayDialogue(BeatId)` → `TActorIterator` finds the placed `AEchoDialogueDirector` → `OpenSession` (same shape as `PlayCinematic`) |
| Widget | `AEchoHUD::GetDialogueDirector()` → `ChooseChoice` / `ChooseChoiceByTag` / `ChooseChoiceById` / `CancelSession`; `GetAvailableChoices()` for the option texts, `GetDialogueSecondsLeft()` for the countdown |
| HUD | Binds the placed dialogue director in `BindWorldActors` (re-tried in `Tick` while unbound, like the cinematic director) and forwards the five events as `BlueprintImplementableEvent`s |
| Audio | Dialogue director → `FindAudioDirector()` (the cinematic director's shape) → `PlayVoLine` + `ApplyDucking` / `ClearDucking` |
| Save | Dialogue director → `FindSaveGame()` (game mode `CurrentSave`) → `RecordDialoguePick`; then `ReportBeatCompleted` → `OnBeatCompleted` |

The game mode's `CurrentSave` is the trust source: the
director reads `GetFarTrust()` off it at open time. A save
loaded after a session opens does not re-filter the offered
list — the list is built once, at open, like
`open_session` builds its `ChoiceSession` once.

## 4. Validation

`cpp_validate.py` gains `validate_dialogue_director_classes()`,
hooked into `main()` after the sprint-21 section. It checks:

- The files, the class / struct / delegate declarations, and
  the `GetVoLineId` `"<beat>.<index>"` construction.
- The director's behaviour by source inspection: input
  take/restore, the trust-gate call + `GetFarTrust()` read,
  both ducking contexts, `PlayVoLine`, `RecordDialoguePick`,
  the `OnBeatCompleted` report, the timeout auto-pick
  (`FinishPick(OfferedChoices[0], true)`), and the wall-clock
  deadline.
- The wiring: game mode (`PlayDialogue` /
  `GetDialogueDirector`, `TActorIterator`, `OpenSession`),
  HUD (getters, events, `AddDynamic` bindings), audio
  (`PlayVoLine` / `StopVoLine` / `IsVoLinePlaying` /
  `VoLineSounds` / `OnVoLineRequested` / the VO volume
  factor + the 2D spawn at that volume), save
  (`RecordDialoguePick` → `DialogueLog.Add` + `Flags.Add`).
- **Test hook 1 — the generated table matches the Python
  directors field-for-field.** The generated `.cpp` is parsed
  back (one block per beat, one sub-block per choice; the
  `\u2014` escapes are decoded first) and every field is
  compared against the live Python tables: speaker, timed
  seconds, and every choice's id / tag / text / response /
  effect flag / followup / index. 258 beats, 520 choices.
- **Test hook 2 — a low-trust session excludes the gated
  choices.** Simulated through `dialogue.open_session` at
  trust 0 (gated option absent, at least one choice offered)
  and at the threshold (gated option present), plus the C++
  side: the generated table keeps each gated option off the
  first slot, so the low-trust list is never empty.
- The doc pins (258, 520, `ECHO-CODE-23`, the method names,
  both ducking contexts, `WBP_DialogueChoice`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-23)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk still picks the first option at every dialogue
beat — the walk runs at trust 0 and a gated option is always
second, so it is unaffected.

## 5. First compile (Hunter's laptop)

1. Pull all 104 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-23
   addition to the consolidated first-compile list in
   `Docs/cpp-beat-hook-audit2.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the dialogue: place an `AEchoDialogueDirector` in
   the level, call `PlayDialogue("P02")` from level code —
   the P02 session must open with Rivers speaking, two
   options ("Lead with the lives saved" / "Lead with the
   future"), a 10 s countdown, and movement ignored. Pick
   option 2 — the response must show as a subtitle, the save's
   `Choices["P02"]` must be `"P02.2"`, `DialogueLog` must hold
   the pick with `bTimedOut` false, and `CompletedBeats` must
   contain `P02`. Open `Q_HUB_RECRUIT.B5` at FAR trust 0 —
   only "Carry the banner" must be offered; complete
   `Q_FAR_RADIO` (+2 trust) and open it again — "Speak for
   the march" must appear. Open `P02`, wait 10 s without
   picking — option 1 must auto-pick with `bTimedOut` true.
   Open a dialogue, then press Escape — the pause menu must
   still open (Pause is not a move/look input).

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoDialogueData.h` — `GetVoLineId` inline:
   `FName(*FString::Printf(TEXT("%s.%d"), ...))`.** A
   `FString`-to-`FName` construction inside a USTRUCT method
   in a generated header. If UHT/UBT rejects it, build the
   name in the `.cpp` instead (`FName(*FString)` needs the
   `const TCHAR*` constructor — confirm it exists in 5.8).
2. **`EchoDialogueData.cpp` — `\u2014` escapes inside
   `TEXT()` literals (242 of them).** Universal character
   names in a string literal are legal C++, but if MSVC/UBT
   rejects them in a `TEXT()` (wide) literal, the fallback is
   writing the generated file as UTF-8 with a BOM and raw em
   dashes instead.
3. **`EchoDialogueDirector.h` — `TArray<FEchoDialogueChoice>`
   returned by value from `UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetAvailableChoices`), and the same
   return on `AEchoHUD::GetAvailableChoices`.** A USTRUCT
   array as a Blueprint return — should hold, but it is the
   first `TArray<USTRUCT>` return in the module.
4. **`EchoDialogueDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_FourParams` with an `FString` parameter
   (`FOnDialogueChoicePicked`).** Dynamic delegates with
   `FString` params are standard, but confirm UHT accepts the
   four-param form here (the module's other delegates are
   one-to-three params).
5. **`EchoDialogueDirector.h` — `static UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetEffectiveTimedSeconds`) taking an
   `EEchoDifficultyMode` parameter.** The enum comes from
   `EchoCombatTypes.h`, included in this header — confirm no
   include cycle (that header includes only `CoreMinimal.h`
   and its own generated header).
6. **`EchoAudioDirector.h` — `TMap<FName, TObjectPtr<USoundBase>>`
   `VoLineSounds` UPROPERTY with only a forward declaration
   of `USoundBase`.** The same `TMap` value form as
   `MusicCueSounds` / `SfxSounds` (sprint 19 #4, still open
   in the consolidated list) — if UHT complains, add the full
   `Sound/SoundBase.h` include to the header.
7. **`EchoAudioDirector.cpp` — `VoAudio->IsPlaying()` on a
   `UAudioComponent`.** Confirm `IsPlaying()` exists on the
   component in 5.8 (and that it returns false once the sound
   finishes, so the line duck clears in `Tick`).
8. **`EchoDialogueDirector.cpp` — `Audio->ApplyDucking(FName(TEXT(
   "dialogue_choice_open")))` and the `dialogue_line_playing`
   call.** The contexts exist in the generated audio data (5
   contexts, checked by `cpp_validate.py`), but confirm
   `ApplyDucking` accepts a context id that was never applied
   before in this session (no prior duck to pop).
9. **`EchoSaveGame.cpp` — `RecordDialoguePick`: `FDialoguePick
   Pick; Pick.BeatId = ...; DialogueLog.Add(Pick);`.** Plain
   USTRUCT assignment into a `TArray` UPROPERTY — should hold;
   confirm `FDialoguePick` (in `EchoTimelineTypes.h`) needs
   no constructor for this.
10. **`EchoDialogueDirector.cpp` — `EndPlay` override signature
    `virtual void EndPlay(const EEndPlayReason::Type
    EndPlayReason) override`.** Confirm the signature matches
    `AActor::EndPlay` in 5.8.
11. **`EchoHUD.cpp` — `GetAvailableChoices` returning
    `TArray<FEchoDialogueChoice>()` (an empty temporary) when
    no director is cached.** Returning a default-constructed
    `TArray` by value — confirm no lifetime surprise (there
    is none: it is a return-by-value copy).
12. **`EchoDialogueDirector.cpp` — `Cast<AEchoGameMode>(World->
    GetAuthGameMode())` inside `OpenSession` (for the
    difficulty) while `FindSaveGame()` does the same cast.**
    The double cast is harmless but confirm `GetDifficulty()`
    is reachable on the game mode from the director (it is a
    public `UFUNCTION`, `EchoGameMode.h` is included).

## 6. What is NOT yet in C++

- The UMG widget layout itself (`WBP_DialogueChoice`) — a
  designer / laptop step. The HUD exposes the session (beat,
  speaker, offered choices, seconds left) and forwards the
  five events; the widget binds its buttons to the director's
  `ChooseChoice` / `ChooseChoiceByTag` / `ChooseChoiceById`
  and handles the 1 / 2 / 3 number keys. No widget exists yet
  to call them.
- The VO audio files — 263 beats / 527 lines scripted (258
  dialogue beats / 520 choice lines, plus 5 bark beats / 7
  lines in `VO_DEEP`), none recorded. `PlayVoLine` broadcasts
  the line id when no sound is assigned; the `VoLineSounds`
  map is empty by default.
- The C++ quest / anchor / historic / trials directors exist
  now (code sprints 24–27 — see `Docs/cpp-quest-director.md`,
  `Docs/cpp-anchor-director.md`,
  `Docs/cpp-historic-director.md`,
  `Docs/cpp-trials-director.md`). This director plays ONE
  dialogue beat when level code asks for it; it does not drive
  a chapter's beat order, and the other directors walk their
  own beats and report through `OnBeatCompleted`.
- The `M_SightOutline` material; the `P_Smoke` particle
  system; the `NS_Smoke` Niagara system; `M_EnemyFall`; the
  29 MRQ preset assets; the 4 LevelSequence assets; the
  geometry-collection assets; the `BP_Convoy` / `BP_RamCar` /
  helicopter meshes; the four tool `.ogg` files; the
  `M_ECHO_Mix` SoundMix asset; `M_RippleTear`;
  `NS_RotorWash`.
- The `WBP_HUD`, `WBP_SaveMenu`, and `WBP_PauseMenu` layouts
  (unchanged — still designer / laptop steps).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
