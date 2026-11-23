# ECHO Save Converter — Code Sprint 4 (ECHO-CODE-4, Nov 22, 2026)

The Python directors save the campaign as JSON in the Saved dir
(`game_state.py`, SAVE_VERSION 6). The C++ game saves as a USaveGame
through `UGameplayStatics`. They describe the SAME campaign with the
same field and slot names on purpose — this sprint is the bridge
between them, in both directions.

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below.

## Files

| File | What it is |
|---|---|
| `Content/Python/echo_kit/save_convert.py` | The converter: Python save <-> UE JSON, round-trip test, sample save, CLI |
| `Source/ECHO/Public/EchoSaveLoader.h` + `Private/EchoSaveLoader.cpp` | `UEchoSaveLoader` — UObject with static load / save / validate functions for the UE JSON |
| `Source/ECHO/ECHO.Build.cs` | Adds the `Json` module (FJsonObject / FJsonSerializer), which the loader needs |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_save_converter()` section + round-trip hook |

## The two formats

**Python save** (`game_state.GameState.to_dict`):

    save_version, chapter, timeline_sid, completed_beats, choices,
    quests_done, erased_log, flags, headache, playtime_seconds,
    dialogue_log, scrip_purchases, ngplus, ngplus_cycles,
    ngplus_chapters, label, checksum

`checksum` is SHA-256 (first 16 hex) over the canonical JSON of the
payload without the checksum field. Slot files are
`ECHO_save_slot1.json` / `slot2` / `slot3` / `autosave` / `quick`
(`SLOT_FILENAMES`); the save dict itself carries NO slot name — the
slot comes from the filename. `scrip_purchases` (item id -> times
bought) is a stored field since code sprint 43 — a save without it
is a legacy save and loads as zero purchases; see
`Docs/cpp-scrip-purchases-roundtrip.md`.

**UE JSON** (what `UEchoSaveLoader` reads and writes): the same keys,
plus `slot_name`, plus four fields the Python save does NOT store:

| UE-only field | Where it comes from |
|---|---|
| `ending_lenses_earned` | Derived: `epilogue.ending_for(gs)["earned"]` — deterministic from flags / quests / erased log. `quiet_return` is always earned, so never empty. |
| `trial_progress` | Derived: completed beats counted per trial — T1 = `B01`..`B12`, T2..T7 = `T2B.`..`T7B.` |
| `anchor_progress` | Derived: completed beats counted per anchor — A2 = `A2B.`, A3 = `A3B.`, A4 = `A4B.` |
| `scrip` | Derived: the scrip BALANCE — `hub_economy.PAYOUTS` summed over completed quests, MINUS `hub_economy.spent_scrip` over the save's `scrip_purchases`, never below zero (`derive_scrip`, code sprint 43). Before sprint 43 this was scrip EARNED only — the Python save recorded no spending, so a converted save started the C++ balance at everything the quests ever paid (200 total) and a re-import refunded spends. `scrip_purchases` itself is NOT derived: it is a stored field that travels in both formats. |

Going UE -> Python the four derived fields are DROPPED (the Python
directors re-derive them on demand) and the label + checksum are
recomputed in the Python format. The UE checksum is stripped first:
it was computed over the UE payload, so it would fail the Python
check — `from_dict` would refuse the file as corrupt.

## Field map (Python -> UE)

| Python key | UE key | Notes |
|---|---|---|
| `save_version` | `save_version` | 6 both ways; newer refused |
| — | `slot_name` | From the `--slot` argument / filename; default `slot_1` |
| `label` | `label` | Recomputed each direction — different formats, see below |
| `chapter` | `chapter` | Unknown -> `P` (tolerant load) |
| `timeline_sid` | `timeline_sid` | Unknown -> `S0` |
| `completed_beats` | `completed_beats` | Sorted list both ways |
| `choices` | `choices` | `{beat: tag}` object |
| `quests_done` | `quests_done` | Sorted list |
| `erased_log` | `erased_log` | `[[quest, from_state, to_state], ...]` |
| `flags` | `flags` | Sorted list |
| `headache` | `headache` | Clamped 0..100 |
| `playtime_seconds` | `playtime_seconds` | Rounded to 1 dp; never negative |
| `dialogue_log` | `dialogue_log` | `[{beat, tag, timed_out}, ...]` in order |
| `scrip_purchases` | `scrip_purchases` | `{item id: times bought}` — stored both ways since code sprint 43; a legacy Python save without it loads as zero purchases |
| `ngplus` | `ngplus` | bool |
| `ngplus_cycles` | `ngplus_cycles` | int |
| `ngplus_chapters` | `ngplus_chapters` | Sorted list, known chapters only |
| — | `ending_lenses_earned` | Derived (see above) |
| — | `trial_progress` | Derived: `{"T1": n, ... "T7": n}` |
| — | `anchor_progress` | Derived: `{"A2": n, "A3": n, "A4": n}` |
| — | `scrip` | Derived: the balance — total payouts earned minus `spent_scrip` over `scrip_purchases`, never below zero |
| `checksum` | `checksum` | Recomputed over each format's own payload |

**The label is a derived field, not round-tripped.** The Python
label reads `Chapter 12 — S3 — 6h 12m`; the C++ label
(`UEchoSaveGame::BuildSlotLabel`) reads `Ch. 12 — S3 — 6h 12m`.
Same numbers, different prefix. Each direction recomputes its own
format, so a round-trip changes the label and that is not a diff.

**The checksum is per-format, not round-tripped.** Each format's
checksum covers its own payload (the UE payload has `slot_name`
and the four derived fields; the Python payload does not). The
converter recomputes it on every conversion.

## What each piece owns

### save_convert.py (Python)

- `python_to_ue(d, slot="slot_1")` — the forward conversion.
  Refuses (ValueError) a newer-than-v6 save and a bad checksum;
  loads tolerantly through `GameState.from_dict` (unknown chapter /
  state -> prologue, headache clamped, defaults for missing fields);
  derives the four UE-only fields; recomputes the C++-format label
  and the checksum.
- `ue_to_python(d)` — the reverse. Refuses a newer-than-v6 save;
  strips the checksum and the derived fields; loads through
  `from_dict`; writes a clean Python save via `to_dict()` (label +
  checksum recomputed in the Python format).
- `round_trip(d)` — Python -> UE -> Python; returns the UE dict, the
  round-tripped Python dict, and the list of core fields that did
  NOT survive. Label, checksum, slot_name, and the derived fields
  are expected to differ / be absent and are not diffs.
- `validate_ue_dict(d)` — the UE-side mirror of
  `validate_save_dict`: version, slot, chapter, state, headache /
  playtime ranges, list and map types, dialogue / erased-log entry
  shapes, derived-field types, checksum when present.
- `build_sample_save()` — a mid-campaign sample (ch. 12, S3,
  Trial 1 done, Trial 2 half done, Anchor 2 part done, two
  scrip-paying hub quests, flags for seven lenses) built through
  `GameState`, so its label + checksum are the real format.
- `validate_round_trip(sample=None)` — the round-trip test
  `cpp_validate.py` calls: zero diffs, UE dict valid, and the
  sample's derived fields checked against the live sources
  (T1 = 12, T2 = 5, A2 = 3, scrip = 40 = 70 earned − 30 spent
  on two bandages, `scrip_purchases` = `{"item_bandage": 2}`,
  eight lenses incl. `quiet_return`).
- `convert_file(src, dst, direction, slot)` + CLI (`--to-ue`,
  `--to-python`, `--round-trip`, `--sample`, `--slot`).

### UEchoSaveLoader (C++)

A UObject with static functions only — no instance state, so a
Blueprint or the game mode can call it anywhere:

- `LoadFromJsonString(JsonString, bOutSuccess, OutError)` — parses
  with `FJsonSerializer`, refuses a newer-than-v6 save (null +
  error, never a crash), verifies the checksum when one is present
  (code sprint 14 — a present-but-wrong checksum refuses the save;
  a missing checksum is a legacy save and loads), builds a
  `UEchoSaveGame` (transient outer) field by field. Unknown chapter
  / state -> prologue; headache clamped; missing fields default; a
  malformed dialogue / erased entry is skipped, not fatal. The
  label is kept when present, else rebuilt via `BuildSlotLabel()`.
- `SaveToJsonString(Save, OutJson)` — writes the UE JSON. The label
  is rebuilt from the live fields (playtime accrues), matching what
  `AEchoGameMode::SaveToSlot` writes. No checksum field is written.
- `LoadFromFile` / `SaveToFile` — the file versions (plain text
  JSON, e.g. in the project's Saved dir). A missing / unreadable
  file is refused the same way as a bad save.
- `ValidateJsonString(JsonString, OutError)` — structural validation
  mirroring `validate_ue_dict`, returning the first problem found —
  including the checksum when one is present (code sprint 14).
- `IsValidSlotName(SlotName)` — the five slot names from
  `SAVE_SLOTS`.

**Why the C++ loader did not verify the checksum (until code
sprint 14):** the Python checksum is SHA-256, which is not in UE's
public crypto API (`FSHAHash` is SHA-1). The Python converter
verified the checksum before writing UE JSON, and the loader
validated structure instead (version, chapter, state, ranges,
types). The checksum still travels in converter-written UE JSON,
recomputed over the UE payload, so the Python side can verify a
converted file again.

**Update, code sprint 13:** SHA-256 now exists in C++
(`FEchoSha256`, self-contained, no external library) and the
loader can *write* a Python save with the correct checksum
(`WritePythonSave` / `WritePythonSaveToFile` — see
`Docs/cpp-pause-savewriter.md`). It still did **not verify**
checksums on load then — only the writer computed them.

**Update, code sprint 14:** the loader now **verifies** the
checksum on load (`VerifySaveChecksum` in `EchoSaveLoader.cpp`,
called from `LoadFromJsonString` and `ValidateJsonString`) — the
rule from `game_state.py validate_save_dict`: no checksum field
means a legacy save (loads), a present-but-wrong checksum refuses
the save with `"checksum mismatch — file may be corrupt or
tampered with"`. A UE JSON sidecar carries no checksum field, so
verification only bites on Python-format saves. See
`Docs/cpp-visuals-gameinstance.md` §4.

## What the Python save contains that the C++ side ignores

- The Python `checksum` — verified on load since code sprint 14
  (present-but-wrong refuses the save; missing means a legacy
  save and loads — see above).
- The Python `label` — kept when present, rebuilt on the next
  C++ save; the two formats spell it differently anyway.
- Any unknown fields — ignored on load, both directions
  (`from_dict` ignores them; the loader only reads keys it knows).

## What the C++ save contains that the Python side ignores

- `slot_name` — the Python save has no slot name (it comes from
  the filename); `ue_to_python` drops it.
- The four derived fields — dropped on the way back; the Python
  directors re-derive them from beats / quests / flags whenever
  they need them. Nothing is lost: lenses, trial/anchor progress,
  and the scrip balance are all functions of the stored fields
  (the balance is earned minus spent, so the purchases field is
  what makes the re-derivation exact since code sprint 43).

**Update, code sprint 43:** the Python save now stores
`scrip_purchases`, `derive_scrip` returns the balance (earned
minus spent, never below zero), the converter carries the field
both ways, `WritePythonSave` writes it, and the C++ loader
derives the balance when a loaded file carries no `scrip`
field — so a Python export and re-import keeps the purchases
and the balance. Full detail:
`Docs/cpp-scrip-purchases-roundtrip.md`. The "derived" rows
above are updated for the new rule; the sprint-4 record of
the converter itself is unchanged.

## First compile (Hunter's laptop)

1. Pull the repo (this commit is local-only on the VM until the next
   bundle/push — it is NOT in the bundle-70 parts).
2. Open `ECHO.uproject` in Unreal Engine 5.8 and build the
   `ECHOEditor` target. Fix whatever UBT/UHT reports, starting with
   "Lines to check first" below.
3. To try the round-trip in the editor: convert a Python save with
   `python3 -m echo_kit.save_convert --to-ue Saved/ECHO_game_state.json Saved/ECHO_save_ue.json`,
   then in a Blueprint (or the game mode) call
   `UEchoSaveLoader::LoadFromFile` on it and adopt the result as
   `CurrentSave`. Check the chapter, state, beats, and the derived
   trial progress in the Output Log.
4. To go back: `SaveToJsonString` (or `SaveToFile`), then
   `python3 -m echo_kit.save_convert --to-python` on the result and
   diff it against the original Python save — only the label and
   checksum should differ.

## Lines to check first

These are the lines the author is least sure will compile as written
in UE 5.8 (no toolchain here to verify). Check them before anything
else if the first build fails:

1. `Source/ECHO/Private/EchoSaveLoader.cpp` —
   `TJsonReaderFactory<TCHAR>::Create(JsonString)` and
   `FJsonSerializer::Deserialize(Reader, JsonObject)`. The factory
   / serializer signatures are the part most likely to be spelled
   differently in 5.8.
2. `Source/ECHO/Private/EchoSaveLoader.cpp` —
   `JsonObject->TryGetArrayField(Field, Array)` with
   `const TArray<TSharedPtr<FJsonValue>>*` as the out parameter,
   and `TryGetObjectField` with `const TSharedPtr<FJsonObject>*`.
   The const-pointer out-param spellings are the risky part.
3. `Source/ECHO/Private/EchoSaveLoader.cpp` —
   `TJsonWriterFactory<TCHAR>::Create(&OutJson)` and
   `FJsonSerializer::Serialize(JsonObject, Writer)` in
   `SaveToJsonString`.
4. `Source/ECHO/Private/EchoSaveLoader.cpp` — `FJsonValueString` /
   `FJsonValueNumber` / `FJsonValueBoolean` / `FJsonValueArray` /
   `FJsonValueObject` constructors via `MakeShareable(new ...)`.
5. `Source/ECHO/Private/EchoSaveLoader.cpp` —
   `NewObject<UEchoSaveGame>(GetTransientPackage())` inside a
   static UObject function.
6. `Source/ECHO/Private/EchoSaveLoader.cpp` —
   `FFileHelper::LoadFileToString(JsonString, *FilePath)` and
   `FFileHelper::SaveStringToFile(JsonString, *FilePath)`.
7. `Source/ECHO/Public/EchoSaveLoader.h` — static `UFUNCTION`s with
   a `bool& bOutSuccess` out parameter plus a `UEchoSaveGame*`
   return value. Static BlueprintCallable functions are fine, but
   confirm UHT accepts the out-ref + object-return combination.
8. `Source/ECHO/Private/EchoSaveLoader.cpp` — iterating
   `(*Object)->Values` (`TMap<FString, TSharedPtr<FJsonValue>>`)
   to read the `choices` / `trial_progress` / `anchor_progress`
   objects.
9. `Source/ECHO/Private/EchoSaveLoader.cpp` — `TSet<FName>::Array()`
   in the `NameArray` helper (used to sort set members for
   deterministic output).
10. `Source/ECHO/ECHO.Build.cs` — `"Json"` in
    `PublicDependencyModuleNames`. The Json module must be public
    because the loader header's functions are called from the game
    mode / Blueprints; if UBT complains, it can move to private —
    but then nothing outside the module may include the loader
    header.

## What is NOT in C++ yet

(Corrected in code sprint 33 — every item this section used to
list as unbuilt has since landed in C++; the section now records
where each one went, so a reader does not take the old list as
current.)

- The incapacitated fall-down pose / ragdoll: in C++ since code
  sprint 15 — `AEchoEnemy::SetIncapacitated` ragdolls the mesh
  when it has a physics asset, pitches it flat by code when it
  does not (see `Docs/cpp-polish-sprint15.md`). A proper fall
  animation / montage is still a laptop step (the hook is code
  sprint 16, `AEchoEnemy::FallMontage`).
- Tool effects on the encounter director (ECHO-CODE-5,
  remainder): flare / smoke are in C++ since code sprint 14 —
  `UEchoToolEffects` spawns the flare light and the smoke
  emitter (see `Docs/cpp-visuals-gameinstance.md`); the
  `P_Smoke` / `NS_Smoke` assets are still laptop steps.
- The full mantle vault (ECHO-CODE-2) is done in code sprint 6
  (see `Docs/cpp-movement.md`): detection + code-driven vault
  interpolation over the ledge.
- Follow / escort / courier behaviours (`Follow`, `Escort`,
  `CourierWalk` in `patrols.py` — companions and the courier, not
  enemies): in C++ since code sprint 8 — `UEchoCompanionComponent`
  (see `Docs/cpp-tools-companions.md`).
- Cinematics / set pieces / camera rails: in C++ since code
  sprint 10 — the cinematic + set-piece directors (see
  `Docs/cpp-cinematics.md`). Menus / UMG save-slot screens: in
  C++ since code sprint 11 — the HUD + save menu code-behind
  (see `Docs/cpp-hud-menus.md`); the widget layouts themselves
  are still a designer step. Timeline Sight: in C++ since code
  sprint 6 (input, movement slow, headache drain) and code
  sprint 14 (the visual effect, `UEchoTimelineSightEffect`).
- The C++ loader WRITES a Python save directly since code sprint
  13 — `UEchoSaveLoader::WritePythonSave` /
  `WritePythonSaveToFile` (see `Docs/cpp-pause-savewriter.md`):
  the Python format (no `slot_name`, none of the derived
  fields), the Python label, and a valid checksum via the
  `FEchoSha256` implementation that sprint added. The Python
  converter is still the way back for a batch conversion, but
  it is no longer the only way.

## Open decisions (unchanged by this sprint)

T1_LOOK stays "night". Design-doc Q1–Q10, Miami High name,
save-Ava/Isabella branching, and ending-lens gating are still
Hunter's calls. No 1939 Germany content. No fixed point is touched
by any C++ here — the converter only moves save data between two
representations of the same campaign; it never changes a chapter,
a state, or a flag.
