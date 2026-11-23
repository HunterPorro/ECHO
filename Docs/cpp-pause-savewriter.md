# ECHO C++ — pause menu + the Python-save writer (code sprint 13)

Code sprint 13 (Nov 22, 2026) closes ticket **ECHO-CODE-13**: the
dedicated pause menu the save menu has been standing in for, and
the way back from C++ to Python saves — a self-contained SHA-256
plus a writer that produces a Python save-v6 file the Python
directors accept. **NOT compiled** — no Unreal toolchain on this
VM. Manual review only; the 12 lines least sure to compile are at
the end. The UMG widget layouts are NOT in this sprint (they are
Blueprint assets a designer builds in the editor, on top of the
code-behind below).

## 1. What this sprint owns

| Piece | Files | Owns |
|---|---|---|
| Pause menu code-behind | `Source/ECHO/Public/EchoPauseMenu.h`, `Private/EchoPauseMenu.cpp` | Resume / Save / Settings / Quit to title; Escape to close; settings change + quit events |
| Player settings | `Source/ECHO/Public/EchoSettings.h`, `Private/EchoSettings.cpp` | `FEchoPlayerSettings`, mirroring `menus.py` `PlayerSettings` field for field; `ECHO_settings.json` in the Saved dir |
| SHA-256 | `Source/ECHO/Public/EchoSha256.h`, `Private/EchoSha256.cpp` | `FEchoSha256`: `HashString` / `HashBytes` / `ShortHash` (takes a full 64-char hex, returns the first 16 chars) — FIPS 180-4, no external library |
| Python-save writer | `EchoSaveLoader.h` / `.cpp` (extended) | `WritePythonSave` / `WritePythonSaveToFile`: a UE save → a Python save-v6 JSON file with the correct checksum |
| Game-mode wiring | `EchoGameMode.h` / `.cpp` (extended) | Both menus, one shared pause rule, settings load, `WritePythonSaveToSlot` |
| Character wiring | `EchoCharacter.h` / `.cpp` (extended) | `PauseAction` + `PausePressed` → `TogglePauseMenu` |
| Writer mirror (test) | `Content/Python/echo_kit/save_convert.py` (extended) | `cpp_float_repr`, `cpp_escape_string`, `cpp_canonical_json`, `cpp_pretty_json`, `write_python_save_mirror`, `validate_cpp_writer_mirror` |
| Validator | `Content/Python/echo_kit/cpp_validate.py` (extended) | `validate_pause_savewriter_classes()` + the writer mirror hook |

## 2. The pause menu

`UEchoPauseMenu : UUserWidget` is the code-behind only: it holds
no layout. A designer builds `WBP_PauseMenu` (a Blueprint child
of this class) in the editor and assigns it to the game mode's
`PauseMenuClass`; the widget's buttons call the functions below
and bind to the events. Creating a bare `UUserWidget` is never
attempted — with no class assigned, `ShowPauseMenu` logs and
returns false.

| Function / event | What it does |
|---|---|
| `Resume()` | Fires `OnPauseMenuClosed`, then closes the pause menu through the game mode (`HidePauseMenu`); the game unpauses only if no other menu is open |
| `OpenSaveMenu()` | Fires `OnPauseMenuClosed`, then opens the save menu through the game mode (`ShowSaveMenu`); the game mode closes the pause menu first — the two menus never stack. Closing the save menu afterwards returns to gameplay, not to the pause menu — the pause menu does not reappear on its own |
| `QuitToTitle()` | Autosaves first (`SaveToSlot("autosave")`, best effort — a failed autosave logs a warning, it never refuses the quit), fires `OnPauseMenuClosed`, closes the menu through the game mode (`HidePauseMenu`, which unpauses), then opens `TitleMapName` with `UGameplayStatics::OpenLevel`. With no title map assigned (there is no title level in the project yet — only `L_Prologue_Gala`, `L_Riverside_Ripple`, `L_Trial1_Riverside2008` exist) it broadcasts `OnQuitToTitleRequested` instead and returns true — the game stays in the level, unpaused, with the autosave written, and the Blueprint child shows the main-menu widget |
| `SetMasterVolume` / `SetMusicVolume` / `SetSfxVolume` / `SetVoVolume` / `SetAmbienceVolume` (0..100, clamped with `FMath::Clamp`) | Write through `ApplySettingsChange` (see below): mutate the game mode's `PlayerSettings`, persist immediately (`SavePlayerSettings`), fire `OnSettingsChanged`. Volumes are stored and persisted only — there is no C++ audio session to apply them to yet (`audio.py` is a Python spec) |
| `SetDifficulty` (`EEchoDifficultyMode`) | Same path. The enum cannot carry an unknown value, so this always applies — the "unknown difficulty is ignored" rule lives in the settings file load (`FromJson`), not here. This is the *session* difficulty; the encounter directors keep their per-placement `Difficulty`, which still wins per encounter |
| `SetSubtitles(bool)` | Same path. The pause menu exposes the subtitle toggle because it is a one-tap setting players reach for mid-game; the rest of the settings struct is read-only here |
| `ResetSettingsToDefaults()` | Replaces the game mode's settings with a fresh `FEchoPlayerSettings()` (the Python defaults) through the same path, and persists |
| `GetMasterVolume` / `GetMusicVolume` / `GetSfxVolume` / `GetVoVolume` / `GetAmbienceVolume` / `GetDifficulty` / `GetSubtitles` / `GetPlayerSettings` | Pure getters the widget binds its sliders to. With no game mode they return a fresh struct's defaults (so the widget never reads garbage) |
| `OnPauseMenuOpened` / `OnPauseMenuClosed` | `BlueprintImplementableEvent`s. Opened fires from `NativeConstruct`; closed fires explicitly from `Resume` / `OpenSaveMenu` / `QuitToTitle` — **not** from `RemoveFromParent`, so there is no double-fire when the game mode also removes the widget. One gap: if something calls the game mode's `ShowSaveMenu` directly while the pause menu is open (bypassing the pause menu's own `OpenSaveMenu`), the closed event does not fire — the normal path always goes through the pause menu |
| `OnSettingsChanged` | `BlueprintImplementableEvent`, fired after every settings write (so the Blueprint can refresh its sliders) |
| `OnQuitToTitleRequested` | `BlueprintImplementableEvent`, fired when quitting with no title map assigned |
| `NativeOnKeyDown` (Escape) | Closes the menu (`Resume()`). The character's `PauseAction` binding cannot fire while a menu is open (input mode is UI-only then), so the widget owns its own close key. Any other key falls through to the default handling |
| `ResolveGameMode()` (protected) | `UGameplayStatics::GetGameMode` + `Cast<AEchoGameMode>` — null when there is no game mode; every action checks it first |
| `ApplySettingsChange(TFunction<void(FEchoPlayerSettings&)>)` (protected) | The one write path: resolve the game mode, run the mutation on `GameMode->PlayerSettings`, `SavePlayerSettings()`, fire `OnSettingsChanged`. No game mode → nothing happens (no persist, no event) |

The game mode owns both menus. The pause rule lives in one
place, `UpdateMenuPauseState()`: **the game is paused exactly
while a menu is open** (`IsAnyMenuOpen()`). Every show / hide
goes through it, so switching menus (pause → save, save → pause)
never unpauses mid-switch, and closing the last open menu always
unpauses. The save menu's `ShowSaveMenu` / `HideSaveMenu` were
refactored onto the same rule (previously they called
`SetGamePaused` directly); opening either menu closes the other
first, and opening the same menu twice is a no-op (true).

The character's `PauseAction` (`UInputAction`, assigned in the
editor like the other actions, null-guarded the same way) binds
`Started` → `PausePressed()`, which calls the game mode's
`TogglePauseMenu()`. The binding is `Started`, not `Triggered` —
a hold would toggle the menu repeatedly.

## 3. Player settings — `FEchoPlayerSettings`

A plain `USTRUCT` (no `ECHO_API` — it is used only within this
module; a second module consuming it would need the macro),
mirroring `menus.py` `PlayerSettings` field for field. Nothing is
invented: every field, every default, and every clamp comes from
the Python side. The defaults live in the header as member
initializers; `ToJson` writes the Python field names (so the
Python directors read the same file), and `FromJson` is the
tolerant load.

| C++ field | Python field | Default | Range / values |
|---|---|---|---|
| `MasterVolume` (int32) | `master_volume` | 80 | 0..100 |
| `MusicVolume` (int32) | `music_volume` | 70 | 0..100 |
| `SfxVolume` (int32) | `sfx_volume` | 80 | 0..100 |
| `VoVolume` (int32) | `vo_volume` | 90 | 0..100 |
| `AmbienceVolume` (int32) | `ambience_volume` | 70 | 0..100 |
| `bSubtitles` (bool) | `subtitles` | true | — |
| `SubtitleSize` (int32) | `subtitle_size` | 100 | 75..150 |
| `bSubtitleBackground` (bool) | `subtitle_background` | true | — |
| `Difficulty` (`EEchoDifficultyMode`) | `difficulty` | Normal | Story / Normal / Hard — the Python strings are `"story"` / `"standard"` / `"hard"` |
| `ColourblindMode` (`FName`) | `colourblind_mode` | `"none"` | `"none"` / `"protan"` / `"deutan"` / `"tritan"` |
| `bPhotosensitivity` (bool) | `photosensitivity` | false | — |
| `PhotosensitivityMode` (`FName`) | `photosensitivity_mode` | `"reduce"` | `"off"` / `"reduce"` / `"strict"` |
| `bHighContrast` (bool) | `high_contrast` | false | — |
| `bTextToSpeech` (bool) | `tts_enabled` | false | — |
| `TtsRate` (float) | `tts_rate` | 1.0 | 0.5..2.0 |
| `CameraShake` (int32) | `camera_shake` | 100 | 0..100 |
| `bHeadBob` (bool) | `head_bob` | true | — |
| `HeadacheVignette` (int32) | `headache_vignette` | 100 | 0..100 |
| `bReduceMotion` (bool) | `reduce_motion` | false | — |
| `SettingsVersion` (int32) | `settings_version` | 1 | — |

Rules:

- **Difficulty strings.** Python stores `"story"` / `"standard"` /
  `"hard"` (`menus.py` `DIFFICULTIES`); C++ uses the existing
  `EEchoDifficultyMode` (`Story` / `Normal` / `Hard`) from
  `EchoCombatTypes.h`. The mapping (`EchoSettings::
  DifficultyToString` / `DifficultyFromString`) is `story → Story`,
  `standard` → `Normal`, `hard → Hard`, and anything unknown →
  `Normal` — the same tolerant rule the Python side uses
  (`from_dict` keeps its default on an unknown value).
- **Tolerant load.** `FromJson` reads each field only if it is
  present and the right type (via `TryGetNumberField` /
  `TryGetBoolField` / `TryGetStringField` helpers that fall back
  to the current value); a missing or wrong-typed field keeps
  the current value (the struct default on a fresh load).
  Difficulty, colour-blind mode, and photosensitivity mode are
  accepted only when the string is one of the known names —
  anything else is ignored and the default stands.
  `LoadFromFile` returns the defaults when the file is missing,
  empty, or fails to parse — the game never fails to start over
  a settings file. Unknown extra fields are ignored.
- **Clamps on load.** Volumes, subtitle size, TTS rate, camera
  shake and headache vignette are clamped to their ranges after
  load (`FMath::Clamp`, via the `ClampVolume` helper), so a
  hand-edited file cannot put the game in an invalid state.
- **Settings live apart from campaign saves.** The Python rule
  (`menus.py`) is that settings are stored separately from save
  slots — in `ECHO_settings.json` in the Saved directory — so
  the C++ side does the same (`ECHO_SETTINGS_FILENAME`,
  `GetSettingsFilePath()` = `ProjectSavedDir() /
  ECHO_settings.json`). `LoadFromFile` / `SaveToFile` use that
  path; `SaveToFile` serializes with `FJsonSerializer`
  (unsorted keys — the settings file is not checksummed, so key
  order does not matter here).
- **Session ownership.** The game mode holds one
  `PlayerSettings` member, loads it in `BeginPlay` (before the
  save load — the save load does not touch settings), and
  exposes `LoadPlayerSettings` / `SavePlayerSettings` /
  `GetDifficulty` / `SetDifficulty`. The pause menu never reads
  the file directly; it writes through the game mode
  (`ApplySettingsChange`).

## 4. SHA-256 — `FEchoSha256`

A small self-contained implementation (FIPS 180-4), ~200 lines
including the tables, no external library, no engine dependency
beyond `CoreMinimal` (plus `Containers/StringConv.h` for
`FTCHARToUTF8`). Static, stateless:

- `HashString(const FString&)` — hashes the UTF-8 bytes of the
  string (the checksum covers UTF-8 bytes, same as Python's
  `hashlib.sha256(canonical.encode("utf-8"))`). `FTCHARToUTF8`
  gives the bytes; `Length()` is the byte count without the
  terminator.
- `HashBytes(const uint8*, int32)` — hashes raw bytes. Returns
  an empty string on a null pointer or a negative length.
- `ShortHash(const FString& FullHex)` — the first 16 hex chars of
  a full hash: `FullHex.Left(16)`. It does NOT hash — the caller
  hashes first (`ShortHash(HashString(Canonical))`, as the loader
  does). The `_save_checksum` form (see §5).

Test vectors in the header comment (NIST):

- `SHA256("") = e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `SHA256("abc") = ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`

Implementation notes: the 64 K constants (`Sha256K`) and the 8
initial values (`Sha256H0`) in an anonymous namespace, `RotRight`
+ `HashBlock` (message schedule W[0..15] from the block, W[16..63]
= σ1(W[t-2]) + W[t-7] + σ0(W[t-15]) + W[t-16], the 64 rounds with
Ch / Maj, state added back at the end), padding per FIPS 180-4
§5.1.1 (a 0x80 byte, zeros, the original length in bits as a
64-bit big-endian integer; the padded length is
`((Length + 9 + 63) / 64) * 64`), and lowercase hex via `%08x`
per word — `hashlib.hexdigest()`. Lengths above 2^32 bits are not
supported (a save file never comes close) — `HashBytes` takes an
`int32` length, so the limit is structural, not a silent
truncation.

## 5. The Python-save writer — `WritePythonSave`

The save converter (code sprint 4) converts Python → UE →
Python *in Python*; the C++ loader could read a Python save but
could not write one, because there was no SHA-256 in C++. This
sprint closes that gap. `UEchoSaveLoader::WritePythonSave(
const UEchoSaveGame*, FString& OutJson)` builds the Python
save-v6 JSON for a UE save and returns it as a string;
`WritePythonSaveToFile(Save, FilePath)` writes it with
`FFileHelper::SaveStringToFile`. The game mode's
`WritePythonSaveToSlot(SlotName)` writes the current save to
that slot's JSON path (`UEchoSaveMenu::GetSlotFilePath`) — the
same path the Python directors read (`SLOT_FILENAMES`) — so the
Python side can load it directly.

The writer mirrors `game_state.py` exactly. `BuildPythonSaveObject`
builds the payload as an `FJsonObject` tree (the Python keys only),
then `WritePythonSave` canonicalizes it, checksums it, and pretty-
prints it:

- **Payload, Python keys only.** `save_version` (6), `chapter`,
  `timeline_sid`, `completed_beats` (sorted via `NameArray`),
  `choices` (keys sorted), `quests_done` (sorted), `erased_log`
  (each entry a 3-item array of quest id / from-state / to-state),
  `flags` (sorted), `headache`, `playtime_seconds` (rounded to 1
  decimal — `FMath::FloorToDouble(double(PlaytimeSeconds) * 10.0
  + 0.5) / 10.0`, in double so 22345.6f, which is 22345.5996… as a
  float, comes out as the clean 22345.6), `dialogue_log` (beat /
  tag / timed_out per pick), `scrip_purchases` (item id -> times
  bought, via `NameIntMap` — code sprint 43; the counts are
  written as bare integers, `"2"` not `"2.0"`, by the
  `PythonIntObjectFields` rule, so the checksum covers the same
  canonical form Python's `json.dumps` produces), `ngplus`,
  `ngplus_cycles`,
  `ngplus_chapters` (sorted), `label` (`PythonSlotLabel` — the
  Python format `"Chapter 12 — S3 — 6h 12m"`, built from
  `RoundToInt(PlaytimeSeconds)` — not the C++ `"Ch. …"` label),
  then `checksum`. **No `slot_name` field** (that is UE-only), and
  **none of the four derived fields** (`ending_lenses_earned`,
  `trial_progress`, `anchor_progress`, `scrip`) — the Python side
  derives them on load, same as sprint 4.
- **Root integer fields stay integers.** `save_version` and
  `ngplus_cycles` are written as bare integers (`"6"`, not
  `"6.0"`): `FJsonValueNumber` stores doubles, so the serializers
  take a `RootIntFields` set (`PythonIntFields` =
  `{save_version, ngplus_cycles}`) and write those two fields
  with `FString::FromInt(RoundToInt(Number))` at the root only.
- **Canonical JSON for the checksum.** The checksum is the
  first 16 hex chars of SHA-256 over the *canonical* JSON of
  the payload **without** the checksum field: sorted keys,
  compact separators (`,` and `:` with no spaces) — Python's
  `json.dumps(payload, sort_keys=True, separators=(",", ":"))`.
  The writer has its own canonical serializer
  (`AppendCanonicalObject` / `AppendCanonicalValue`, taking the
  object, the int-fields set, and a root flag) because
  `FJsonSerializer` does not sort keys or produce compact
  output. The checksum is computed as
  `FEchoSha256::ShortHash(FEchoSha256::HashString(Canonical))`
  — hash first, then take the first 16 chars — then the file is
  written in *pretty* form (`json.dump(indent=2, sort_keys=True)`,
  2 spaces per level, `": "` after keys) by a second serializer
  (`AppendPrettyObject` / `AppendPrettyValue`, same int-fields
  rule, indent parameter). Both serializers sort keys with
  `Keys.Sort()` and escape strings the same way; empty
  containers come out as `[]` / `{}`.
- **Float formatting — the fiddly part.** Python's
  `json.dumps` writes floats with `repr(float)` — the shortest
  string that round-trips. C++ has no equivalent, so the writer
  implements one (`FormatPythonFloat(double)`): find the shortest
  digit string that round-trips by trying `FCStringAnsi::Snprintf`
  `"%.*e"` at precisions 1..17 and checking the round-trip with
  `FCStringAnsi::Atof` (first precision that round-trips wins),
  then lay the digits out Python-style: fixed notation when the
  decimal exponent is −4..15, scientific otherwise (exponent
  always signed, two digits minimum: `"1e+16"`, `"1.5e-07"`).
  The fallback, unreachable in practice (17 significant digits
  always round-trip a double), is `%.17g` with a `.0` appended
  when the result has no `.` or `e`. `-0.0` keeps its sign
  (`1.0 / Value < 0.0`). A non-finite value returns an empty
  string — and `WritePythonSave` refuses the whole save first
  (non-finite headache / playtime → false + a warning) rather
  than writing `Infinity` / `NaN`, which is not valid JSON.
- **String escaping — the other fiddly part.** `EscapePythonString`
  escapes exactly the way `json.dumps(ensure_ascii=True)` does:
  `"` and `\`, the five short control escapes (`\b \f \n \r \t`),
  other control chars as `\u00XX`, and DEL (0x7F) plus every
  non-ASCII code point as `\uXXXX` (surrogate pairs above
  U+FFFF). `/` is NOT escaped. The DEL rule was caught by the
  mirror test before commit: the first draft of the comment
  said DEL was not escaped — wrong, CPython's ASCII escape
  regex is `[^ -~]`, so 0x7F becomes `\u007f`. The FString is
  decoded from UTF-8 first (`FTCHARToUTF8`, then a manual byte
  loop that rebuilds each code point from its lead byte +
  continuation bytes and emits an invalid lead byte escaped,
  never crashing) — so the code points are right whatever
  `TCHAR` is.

**What the writer is not.** It is an explicit export, not part
of `SaveToSlot`: `SaveToSlot` keeps writing the UE JSON sidecar
(no checksum, by design — sprint 11). The loader still does
**not verify checksums on load** — only the writer computes
them now (the header comment says so). Verifying on load is a
later ticket: the Python side already warns rather than
refusing on a bad checksum (`_save_checksum` mismatch →
`integrity_report` warning), and the C++ side should match
that behaviour when it lands.

**Acceptance (run, not claimed).** The written file must pass
`game_state.validate_save_dict` with zero errors. That is
checked by the Python mirror (see §6), which produces
byte-identical output to `json.dumps` for the same payload —
canonical form, pretty form, checksum, and a clean
`validate_save_dict` — so the C++ writer's *spec* is proven
even though the C++ itself has never run.

## 6. The writer test hook — the Python mirror

`save_convert.py` gained a mirror of the C++ writer's rules,
because the C++ cannot run here: `cpp_float_repr` (the
`%.*e` digit search + Python layout), `cpp_escape_string`
(the `json.dumps(ensure_ascii=True)` rules),
`cpp_canonical_json` (compact, sorted keys),
`cpp_pretty_json` (`indent=2`, sorted keys),
`write_python_save_mirror` (build the Python payload from a UE
dict using those rules, checksum it), and
`validate_cpp_writer_mirror` (the hook `cpp_validate.py` runs).
The hook checks, in order:

1. `cpp_float_repr` == `repr()` for 22 floats (0.0, −0.0,
   22345.6, 1e16, 1e15, 1e-10, 9999999999999998.0, …);
2. `cpp_escape_string` == `json.dumps(ensure_ascii=True)` for
   14 strings (em dashes, emoji, control chars, DEL, `/`);
3. the mirror's canonical JSON == `json.dumps(sort_keys=True,
   separators=(",", ":"))` byte-for-byte on the sample save;
4. the mirror's file text == `json.dumps(indent=2,
   sort_keys=True)` byte-for-byte;
5. the mirror-written save passes `validate_save_dict` with
   zero errors;
6. the mirror's checksum == the checksum Python's own
   `to_dict` produces for the same payload;
7. the mirror-written file loads back through `from_dict`.

Result at commit: **0 errors** — the mirror's checksum for the
sample save is `d582fb0df78bea6f`, identical to Python's own.
The mirror caught one real spec bug before commit (the DEL
escape above). The mirror is a spec test, not a C++ test: it
proves the *rules* are right; the C++ implementation still
needs its first compile on Hunter's laptop.

## 7. What is NOT yet in C++

- **The UMG widget layouts themselves** (`WBP_PauseMenu`,
  `WBP_SaveMenu`, the HUD widgets). The code-behind is here;
  the layouts are Blueprint assets a designer builds in the
  editor, wiring buttons to these functions and binding the
  events. The pause menu's settings sliders need the layout to
  exist before they do anything visible.
- **The Timeline Sight visual effect** — in C++ since code
  sprint 14 (`UEchoTimelineSightEffect`: grade + focused
  interactable highlight + outline material hook — see
  `Docs/cpp-visuals-gameinstance.md`). The `M_SightOutline`
  material itself is still a designer step.
- **Flare / smoke visuals** — in C++ since code sprint 14
  (`UEchoToolEffects`: the flare light is spawned from code,
  the smoke emitter from an assigned particle template — see
  `Docs/cpp-visuals-gameinstance.md`). The `P_Smoke` /
  `NS_Smoke` systems themselves are still laptop steps.
- **MRQ presets** — in C++ since code sprint 16
  (`FEchoMRQData` + the cinematic director's `ApplyMRQPreset`
  — see `Docs/cpp-mrq-montage-niagara.md`); the 29 preset
  assets are still laptop steps.
- **A custom GameInstance subclass for the loader's
  cross-level state** — in C++ since code sprint 14:
  `UEchoGameInstance` owns `PendingLoadMapName` /
  `ReturnAnchorId` / `ReturnMapName` (see
  `Docs/cpp-visuals-gameinstance.md`); the loader reads them
  through the game instance instead of process-lifetime
  statics.
- **Checksum verification on load** — in C++ since code sprint
  14 (`VerifySaveChecksum` in the loader, via `FEchoSha256` —
  see `Docs/cpp-visuals-gameinstance.md` §4).
- **Applying the volume settings to a real audio session** —
  in C++ since code sprint 17: the audio director reads the
  game mode's `PlayerSettings` volumes (`GetMusicVolumeFactor`
  / `GetSfxVolumeFactor` / `GetVoVolumeFactor` /
  `GetAmbienceVolumeFactor`) and applies them to the music /
  SFX / VO / ambience components (see
  `Docs/cpp-sequences-audio.md`).

## 8. 12 lines least sure to compile

1. `EchoSaveLoader.cpp` — `FormatPythonFloat` builds the digit
   string with `FString(1, static_cast<ANSICHAR>(Buffer[0]))`:
   the `(count, char)` `FString` constructor, with an `ANSICHAR`
   widened to `TCHAR`. If that constructor does not exist (or
   does not take an `ANSICHAR`), this is the first compile
   error. The safe fallback is `FString::Chr(Buffer[0])`.
2. `EchoSaveLoader.cpp` — `FCStringAnsi::Snprintf(Buffer,
   sizeof(Buffer), "%.*e", Precision - 1, AbsValue)`: `%.*e`
   with a precision argument through Unreal's ANSI `snprintf`
   wrapper. Standard C, and the wrapper forwards to the
   platform `vsnprintf`, but the `*` precision through the
   wrapper is the thing to check.
3. `EchoSaveLoader.cpp` — `FCStringAnsi::Atof(Buffer)` as the
   round-trip check: `Atof` exists on `FCStringAnsi` and returns
   `double`, but if the project only exposes the `TCHAR`
   `FCString::Atof`, this line needs the `TCHAR` form instead.
4. `EchoSaveLoader.cpp` — `EscapePythonString` rebuilds each
   code point by hand from the UTF-8 lead byte + continuation
   bytes (`CodePoint = First & 0x07`, then `<< 6 | (byte &
   0x3F)` per continuation). The math is right for 2-, 3- and
   4-byte sequences (checked for U+1F600: F0 9F 98 80 →
   0x1F600), but the surrogate-pair emission
   (`0xD800 + (V >> 10)`, `0xDC00 + (V & 0x3FF)` through
   `FString::Printf(TEXT("\\u%04x\\u%04x"), ...)`) is the
   fiddliest line in the file — `%04x` with a `uint32`
   argument is fine (`Printf` forwards to `vsnprintf`), but the
   `\\u` literal in a `TEXT()` macro is the usual trap (it is
   written as `"\\u%04x"`, two characters `\` + `u`, which is
   right).
5. `EchoSettings.h` — `struct FEchoPlayerSettings` has a
   `USTRUCT(BlueprintType)` with `GENERATED_BODY()` but no
   `ECHO_API`, and `UEchoPauseMenu::GetPlayerSettings()` returns
   it by value from a `UFUNCTION`. Same-module use should be
   fine, but check UHT accepts a non-exported `USTRUCT` as a
   `UFUNCTION` return type.
6. `EchoSettings.h` — `UPROPERTY` fields of type `FName`
   (`ColourblindMode`, `PhotosensitivityMode`) with
   `TEXT("none")` / `TEXT("reduce")` member initializers:
   standard, but `FName` `UPROPERTY` defaults through the
   generated header are the thing to watch if UHT complains.
7. `EchoPauseMenu.h` — `ApplySettingsChange(TFunction<void(
   FEchoPlayerSettings&)>)`: a `TFunction` taking a non-const
   reference, called with lambdas that capture by value
   (`[Volume]`, `[Difficulty]`). `TFunction` comes from
   `CoreMinimal`, but the reference-parameter form is the
   least-used one in the module — check it binds.
8. `EchoPauseMenu.cpp` — `NativeOnKeyDown` compares
   `InKeyEvent.GetKey() == EKeys::Escape`. The `.cpp` includes
   `InputCoreTypes.h` (which brings in `EKeys`); the header
   does not — the comparison lives in the `.cpp`, so this
   should be fine, but if `EKeys` is not visible there, the
   fix is the include, not the logic.
9. `EchoGameMode.h` — `TObjectPtr<UEchoPauseMenu> ActivePauseMenu`
   and `TSubclassOf<UEchoPauseMenu> PauseMenuClass` with only a
   forward declaration of `UEchoPauseMenu`: the same pattern the
   save menu already uses, but check the generated header
   accepts it for a `UUserWidget` subclass.
10. `EchoGameMode.cpp` — `InputMode.SetWidgetToFocus(
    ActivePauseMenu->TakeWidget())`: `TakeWidget()` returns a
    `TSharedRef<SWidget>`; `SetWidgetToFocus` takes a
    `TSharedPtr<SWidget>` — the implicit conversion from
    `TSharedRef` to `TSharedPtr` should hold, and it is the
    same call the save menu already uses, so it compiles or
    both break together.
11. `EchoSha256.cpp` — `Padded[PaddedLength - 1 - i] =
    static_cast<uint8>((BitLength >> (8 * i)) & 0xFF)`: the
    64-bit bit length placed big-endian in the last 8 bytes of
    the padding. The `Sha256K` table was counted by hand at
    64 entries (8 rows of 8) and `Sha256H0` at 8 — a missing
    entry silently shifts every round after it, so count them
    again on the laptop.
12. `EchoGameMode.cpp` — `WritePythonSaveToSlot` calls
    `UEchoSaveMenu::GetSlotFilePath(SlotName)` on the class:
    it is declared `static` in the header, so this is fine;
    the risk is only that `WritePythonSaveToSlot` is called
    when `CurrentSave` is null (guarded: returns false).

## 9. Counts (re-measured, not added)

- C++ module: 32 header/source pairs in `Source/ECHO/`
  (EchoSha256, EchoSettings, EchoPauseMenu new this sprint).
- Python mirror: `validate_cpp_writer_mirror` — 0 errors at
  commit (22-float battery, 14-string battery, canonical and
  file byte-identical to `json.dumps`, written save validates
  clean, checksum `d582fb0df78bea6f` matches Python's own).
- Validators at commit: `cpp_validate.py` PASSED (see §10 for
  the full run).

## 10. Validator run at commit

```
python3 -m py_compile Content/Python/echo_kit/save_convert.py Content/Python/echo_kit/cpp_validate.py Content/Python/echo_kit/echo_validate.py   # clean
python3 Content/Python/echo_kit/cpp_validate.py   # PASSED (incl. the new pause/save-writer section + writer mirror hook)
python3 Content/Python/echo_kit/echo_validate.py # PASSED (intro + trial1 + handoffs + ripple + quests + … + qa audit 15)
python3 Content/Python/echo_kit/intro_validate.py # OK (33 beats, 39 triggers, 97 quests, 10 timeline states)
python3 Content/Python/echo_kit/campaign_walk.py  # PASSED (214 beats, 25 chapters, P/S0 -> ch. E/S5, ending The Witness)
python3 Kit/tools/mock_run.py --all               # 0 failures
```
Brace / paren / bracket balance checked on all 12 touched C++
files (all 0). No gameplay counts changed (code sprint, not
content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests,
72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set
pieces, 54 anchors, 520 QA cases all NOT RUN.
