# ECHO C++ — fifth full-module compile-readiness audit (ECHO-CODE-44)

Code sprint 44, Nov 23, 2026. Audit 4 (`Docs/cpp-compile-readiness-4.md`)
is stale — sprints 35–43 added the epilogue director, two journals
(quest, collectibles), the collection path, the conversation session,
the ripple erasure for conversations, the Timeline Sight hold
completion hook, the scrip shop, and the scrip-purchases round-trip,
and touched the game mode, the HUD, the save game, the save loader,
the quest director, the interaction component, and the sight effect.
This is the pass that re-checks the whole module against that new
surface, so the first compile on Hunter's laptop is worked from a
list that is current, not from one written before a third of the
module's wiring existed.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see "Lines to check
first" below (§4), which is now the single first-compile list for the
module (it supersedes `Docs/cpp-compile-readiness-4.md` §4; that doc
and `Docs/cpp-beat-hook-audit2.md` stay as the sprint-34 and
sprint-22 records).

**Current state:** 125 total commits (124 Cooper + Hunter's initial
repo commit), tree clean, `Source/ECHO/` 73 headers / 73 sources.
No gameplay counts changed (audit + pin cleanup, not content):
1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72
encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces,
54 anchors, 258 dialogue beats, 520 dialogue choices, 634 quest
beats, 332 historic beats, 169 trial beats, 64 anchor-chapter beats,
207 hub beats, 214 campaign beats, 33 intro beats, 6 epilogue beats,
57 micro-ripples, 48 beat effects, 54 arrival beats, 273
collectibles (87 Echoes / 10 Ledger / 88 journals / 6 field notes /
82 conversations, 246 conversation lines), 520 QA cases all NOT RUN.

## 1. Method

Three passes, in order — the same method as sprints 19, 22, 29,
and 34, re-run against the current tree:

1. **Mechanical scan** (`/tmp/echo_audit45.py`, run against the
   committed tree — not kept in the repo, it is a one-off audit
   harness like sprint 19's, sprint 22's, sprint 29's, and
   sprint 34's): every `.h` has a matching `.cpp` and vice versa;
   every `.cpp` includes its own header first; `GENERATED_BODY()`
   present for every `UCLASS`/`USTRUCT`/`UINTERFACE`; every
   `UFUNCTION` declaration matched to a `ClassName::` definition
   and vice versa (skipping `BlueprintImplementableEvent`,
   interface functions, and engine lifecycle overrides); every
   dynamic multicast delegate's `Broadcast` arg count matched to
   its declaration — resolved per class, by the member's declared
   delegate type (see §1.1); every `AddDynamic` / `RemoveDynamic`
   binding matched to a `UFUNCTION` handler; every
   forward-declared type checked for by-value use; brace/paren/
   bracket balance with a proper scanner (block comments, then
   line comments, then strings, then char literals). Raw output:
   **0 findings in all nine categories** after the two scanner
   bugs below were fixed and re-run (§1.1) — the real findings
   are §2. The scan also produced inventories for the audit's
   focus areas: every `FName(*FString::Printf(...))` site (19),
   every `.ToString().ToLower()` site (9), every `TActorIterator`
   scan in the game mode and HUD (64), every
   `ReportBeatCompleted` / `NotifyBeatCompleted` /
   `bReportingBeat` site (146 / 46), every `IsPlaying()` call,
   every static `TArray`/`TSet`/`TMap` initializer list (104
   matching lines across 45 files), and every `\u` escape
   (1,876 real `\u2014` escapes in the generated data files,
   plus one `\u007f` mention in a loader comment — see §1.5).
2. **Manual re-check of every flagged line from sprints 19–43.**
   Every "lines to check first" entry in
   `Docs/cpp-compile-readiness.md` (§3, sprint 19),
   `Docs/cpp-mix-ripple-rotor.md` (§6, sprint 20),
   `Docs/cpp-director-hooks.md` ("Lines to check first", sprint 21),
   `Docs/cpp-beat-hook-audit2.md` (§4, sprint 22),
   `Docs/cpp-dialogue-director.md` (§5, sprint 23),
   `Docs/cpp-quest-director.md` (§5, sprint 24),
   `Docs/cpp-anchor-director.md` (§5, sprint 25),
   `Docs/cpp-historic-director.md` (§5, sprint 26),
   `Docs/cpp-trials-director.md` (§5, sprint 27),
   `Docs/cpp-anchor-chapter-director.md` (§5, sprint 28),
   `Docs/cpp-hub-director.md` (§5, sprint 30),
   `Docs/cpp-campaign-director.md` (§5, sprint 31),
   `Docs/cpp-intro-director.md` (§5, sprint 32),
   `Docs/cpp-save-delete.md` (§5, sprint 33),
   `Docs/cpp-epilogue-director.md` (§5, sprint 35),
   `Docs/cpp-quest-journal.md` (§5, sprint 36),
   `Docs/cpp-collectibles-journal.md` (§5, sprint 37),
   `Docs/cpp-collection-path.md` (§5, sprint 38),
   `Docs/cpp-conversation-session.md` (§5, sprint 39),
   `Docs/cpp-ripple-erasure.md` (§5, sprint 40),
   `Docs/cpp-sight-reveal-hook.md` (§5, sprint 41),
   `Docs/cpp-scrip-shop.md` (§5, sprint 42), and
   `Docs/cpp-scrip-purchases-roundtrip.md` (§5, sprint 43) was
   re-read against the current code and marked resolved / still
   open / fixed in this sprint (see §3). Where a line could be
   settled by reading the code (counts, uniqueness, signatures,
   include presence, access specifiers, literal-vs-table
   agreement), it was settled here; where it needs UBT/UHT, it
   stays open and lands in the consolidated list in §4.
3. **Cross-director wiring check + cross-file API grep + doc-pin
   sweep.** The eight `TActorIterator` scans per beat in
   `OnBeatCompleted`, the broadcast-mid-`OnBeatCompleted` chains,
   the delegate signatures across all ten directors and three
   journals plus the shop and the session, the generated-table
   pointer returns, the static `TArray`/`TMap` initializer lists,
   the save loader's serializer changes (the sprint-43 bare-int
   rule), and the shop / journal / award ownership chains (game
   mode vs quest director vs game mode) were each checked as a
   system, not as isolated lines (see §1.2–§1.7). Every function
   the new wiring calls from another file was grepped for its
   declaration. Every doc pin on commit counts, file counts, and
   escape counts was re-checked against the live tree (see §2.2).

### 1.1 Scanner false positives — two harness bugs found and fixed in this audit

The first run reported 7 `[ufn-rev]` and 2 `[deleg]` findings.
All 9 were harness bugs, not code bugs, and the harness was
fixed and re-run clean (0 in all nine categories). They are
documented here so the next audit does not re-litigate them:

- **[deleg] `EchoSoundMix.cpp:154` / `:173` —
  `OnDuckingChanged.Broadcast` with 4 args against a 3-param
  delegate — WRONG READING.** The scanner resolved the delegate
  by member name (`OnDuckingChanged` → `FOnDuckingChanged`,
  the audio director's 3-param delegate). But the SoundMix's
  member is declared `FOnSoundMixDuckingChanged OnDuckingChanged`
  (`EchoSoundMix.h:112`) — a FOUR-param delegate
  (`FOnSoundMixDuckingChanged`, `EchoSoundMix.h:52`) carrying
  the crowd dB. The two SoundMix broadcasts (4 args) are
  correct against their own member's type, and the three
  audio-director broadcasts (`EchoAudioDirector.cpp:396` /
  `:406` / `:427`, 3 args) are correct against theirs. The
  header comment says it outright (`EchoSoundMix.h:108–111`):
  "The audio director's OnDuckingChanged still fires too — a
  Blueprint listener can bind to either; the mix's broadcast
  carries the crowd dB the director's does not." Two different
  delegates sharing one member name in two different classes
  is the design, not a collision — nothing in C++ binds them
  (no `AddDynamic` for either exists in the module; both are
  `BlueprintAssignable` for Blueprint listeners). The scanner
  now resolves each `Broadcast` by the member's declared type
  in the broadcasting class's header, and checks 155 broadcast
  calls (was 135 under the name-only lookup — the 20 newly
  resolved calls are the per-class ones the old lookup
  skipped).
- **[ufn-rev] the seven `Initialize` / `NativeConstruct`
  "definitions with no header declaration" — REGEX BUG.** The
  header-declaration regex `Name\s*\([^;{}]*\)` let the
  `[^;{}]*` span across a `UFUNCTION(...)` macro and swallow
  the following declaration whole (the macro's `(` to the
  declaration's `)` contains no `;` `{` `}`, so one match
  consumed both and the real name never entered the set). The
  regex now forbids nested parens (one level allowed, for
  `TFunction<void(...)>` params) and the category is 0. All
  seven are declared: `Initialize` in `EchoCollectibleAward.h:108`,
  `EchoCollectiblesJournal.h:288`,
  `EchoConversationSession.h:192`,
  `EchoQuestJournal.h:267`, `EchoScripShop.h:205`, and
  `NativeConstruct` in `EchoPauseMenu.h:62` /
  `EchoSaveMenu.h:116`.
- **The two known interface false positives from audit 4 stand:**
  `[ufn] EchoInteractableInterface.h` / `EchoCollectibleInteractable.h`
  interface functions with no definition (correct — implemented
  by implementers), and `[ufn-rev] EchoInteractionComponent.cpp`
  defining `IEchoInteractable::Execute_Interact` with no header
  declaration (correct — UHT-generated dispatch). The second
  interface adds the same shape a second time
  (`IEchoCollectibleInteractable::Execute_GetCollectibleId`,
  called from `EchoInteractionComponent.cpp:117` and
  `EchoTimelineSightEffect.cpp:661`).

### 1.2 The eight TActorIterator scans per beat

`AEchoGameMode::OnBeatCompleted` calls `GetQuestDirector()`,
`GetHistoricDirector()`, `GetTrialsDirector()`,
`GetAnchorChapterDirector()`, `GetHubDirector()`,
`GetIntroDirector()`, `GetEpilogueDirector()`, and
`GetCampaignDirector()` on every completed beat — eight
`TActorIterator` scans, in that order, after `MarkBeatComplete`
(`EchoGameMode.cpp:813`) and before `TriggerAutosaveForBeat`
(`:978`): quest `:822`, historic `:836`, trials `:850`,
anchor-chapter `:867`, hub `:883`, intro `:902`, epilogue `:923`,
campaign `:943`. Each getter returns the first actor of its class
in the world (`GetWorld()` null-guarded, like every other finder
in the game mode). Cost: eight iterator constructions per beat
completion. Beats complete a few times a minute in play; each scan
is O(actors in the level). Negligible — the same cost as the
`IsInDanger` per-tick scan the module already ships, and far
below one frame. No caching was added: the directors are
level-placed actors, and a cached pointer would go stale on a
level load; the scan is the correct shape here. One
level-authoring note, not a compile risk: the first actor wins,
so a level that accidentally places two directors of the same
class silently uses the first. The HUD binds the same way in
`BindWorldActors` (re-tried in `Tick` while unbound).

Between the campaign forward and the autosave sits the award
call (`AwardCollectibleForBeat(BeatId)`, `:956`) — a bare call
with its return value discarded, in the middle of the forward
chain. The award table is 0 rows (no Python beat awards a journal
collectible), so today it is always a no-op lookup; the
`TriggerAutosaveForBeat` call below it discards its `bool` the
same way, so the shape is in-module. Its position matters if
the table ever gains rows: the award writes a found flag, and
the autosave after it captures that flag.

### 1.3 The broadcast-mid-OnBeatCompleted chains

Every `NotifyBeatCompleted` path was traced for a way back into
`OnBeatCompleted` (recursion) and for a state write that the
autosave must capture:

- **No recursion path exists.** Each director's notify path calls
  its `*Internal(BeatId, false)` — the `bReportBeat=false` form
  never calls `ReportBeatCompleted`. The `bReportingBeat` guard
  covers the director's own report (the nested forward the game
  mode fires while the director is mid-report is skipped, and the
  outer call does the broadcast and finish check exactly once).
  The campaign director has no report path at all — it never
  calls `ReportBeatCompleted`, so it has no `bReportingBeat`
  guard to need one, and its forward can never re-enter. The
  epilogue director's forward writes no save state at all (it
  READS the save), so its position relative to the autosave
  cannot stale anything — but it must run BEFORE the campaign
  forward, because the campaign forward is the one that fires
  `OnCampaignCompleted` for JE.9, and the epilogue walk's own
  bookkeeping (`FinishWalk`) runs after the report. The
  broadcasts inside the forwards (`OnQuestCompleted`,
  `OnHistoricChapterCompleted`, `OnTrialCompleted`,
  `OnAnchorChapterCompleted`, `OnMicroRippleApplied`,
  `OnHubChapterCompleted` / `OnHubEndingLensesChanged`,
  `OnIntroChapterCompleted`, `OnEpilogueBeatCompleted` /
  `OnEpilogueProgressChanged`, `OnCampaignChapterCompleted` /
  `OnCampaignCompleted`) go to the HUD and to widgets; no
  listener in the module calls `OnBeatCompleted`. The anchor
  director's `ApplyMicroRipple` (called from the historic /
  anchor-chapter effect paths) broadcasts only. The time-travel
  manager's shift report and the anchor director's arrival-beat
  report enter `OnBeatCompleted` from outside, never from inside
  a forward.
- **The state-write order is the audit-29 rule, and all eight
  forwards now comply.** The autosave fires after all eight
  forwards (`EchoGameMode.cpp:978`). The epilogue forward's
  position was checked one by one against the same rule: the
  epilogue director writes no save state in its notify path, so
  there is nothing for the autosave to miss; the campaign
  forward after it is the one that fires `OnCampaignCompleted`
  for JE.9, so the order matters and is epilogue-first,
  campaign-last. The dialogue director's own report path is
  unaffected in ordering (its flag is set in `RecordDialoguePick`
  before the report), and the encounter / cinematic / set-piece
  directors report after their own state changes, as sprint 22
  established.
- **One ordering nit, checked and left alone (carried from audit
  4).** The intro director's `intro_complete` write sits before
  the already-complete / stale-forward check in
  `AdvanceBeatInternal` (`EchoIntroDirector.cpp:704`, check at
  `:708`). On the report path that is harmless — the flag is
  idempotent (`TSet::Add`) and the beat is complete, so the flag
  is earned anyway. On the notify path a stale forward would
  write the flag for a beat that never completed — but the only
  caller of `NotifyBeatCompleted` is `OnBeatCompleted`, which
  marks the beat before forwarding, so a stale S04 forward is
  unreachable in practice. No change made; the next audit should
  re-check this line if `NotifyBeatCompleted` ever gains a
  second caller.

### 1.4 Delegate signatures across directors and journals

Ten directors plus the session, the shop, and the two journals
declare 121 dynamic multicast delegates (dialogue 5, quest 5,
anchor 5, historic 5, trials 6, anchor-chapter 6, hub 8, intro 6,
campaign 7, epilogue 4, conversation 4, sight effect 4, shop 1,
collectibles journal 1, quest journal 0 — the quest journal
announces through the quest director's delegates and the HUD's
re-read event, by design). The module total is 121
`DECLARE_DYNAMIC_MULTICAST_DELEGATE*` sites (scanner count, up
from 109 in audit 4: epilogue 4, conversation 4, sight 2 new,
shop 1, collectibles journal 1). Every `Broadcast` call in the
module was checked against its declaration for arity by the
per-class member-type resolution (§1.1): 155 calls, 0
mismatches. The 12 new delegates were spot-checked for types
against their HUD `BlueprintImplementableEvent` twins — all
match: `FOnEpilogueStarted` (zero params) ↔
`OnEpilogueStarted`; `FOnEpilogueChoiceMade` (three `FName` +
`FString`) ↔ `OnEpilogueChoiceMade`;
`FOnConversationLine` (five params: `FName` + two `FString` +
two `int32` — the module's first five-param delegate) ↔
`OnConversationLine`; `FOnSightRevealCancelled` (two `FName`)
↔ `OnSightRevealCancelled`; `FOnSightRevealProgressChanged`
(one `float`) ↔ `OnSightRevealProgressChanged`;
`FOnScripItemPurchased` (one `FName` + two `int32`) ↔
`OnScripItemPurchased`; `FOnCollectibleFound` (one `FName` +
one `EEchoCollectibleType`) ↔ `OnCollectibleFound`. All new
HUD bindings (`AddDynamic` in `BindWorldActors`: epilogue 4 at
`EchoHUD.cpp:344–347`, conversation 4 at `:160–163`, shop 1 at
`:196`, collectibles journal 1 — the `OnCollectibleFound`
bind) match declared `UFUNCTION` handlers — the scanner's
[dyn] category is clean (72 `AddDynamic` / `RemoveDynamic`
sites total, including the four `RemoveDynamic` sites from
audit 4). The quest journal binds nothing new: it is read off
the cached quest director the HUD already binds.

### 1.5 Generated-table pointer returns, static initializer lists, and escapes

- **Pointer returns.** Every `Find*` that returns a pointer does
  so into a function-local static table built exactly once by a
  `Build*()` call and returned by `const&` — `GetTrials()` /
  `GetChapters()` / `GetQuests()` / `GetDialogues()` /
  `GetMicroRipples()` / `GetBeatEffects()` / `GetArrivalBeats()` /
  `GetCampaignBeats()` / `GetChapterOrder()` are all that shape,
  and no table is ever appended to after construction. The five
  new data headers follow it exactly (`EchoEpilogueData.h:205`
  `FindBeat`, `:234` `FindFaceVariant`; `EchoCollectiblesData.h:198`
  `FindCollectible`; `EchoScripShopData.h:80` `FindItem`;
  `EchoCollectibleAwardData.cpp:15` `FindAwardedCollectible`
  returning `GetBeatAwards().Find(BeatId)` — a `const FName*`
  into the static map, which is empty as generated and still a
  valid map). `EchoRippleErasureData.h:57`
  `GetErasedConversationsForRipple` returns `const TArray<FName>&`
  into function-local statics (`EchoRippleErasureData.cpp:16–19`,
  including the empty `None` list). A pointer into one stays
  valid for the caller's use; the risk would only appear if a
  table were ever rebuilt after first use, and nothing does that.
  This is one shared assumption across ~40 `return &` sites, not
  forty separate risks; it stays as a watch item, not a ranked
  item.
- **Static initializer lists.** The shape appears in 104
  matching lines across 45 files (up from "30+ places" in audit
  4 — the count grew with the new tables and the new static
  locals): `CheckpointBeats` (`TSet`, game mode,
  `EchoGameMode.cpp:780`), `FarQuests` / `DoubleTrustQuests`
  (save game, `EchoSaveGame.cpp:100` / `:109`), the seven order
  tables (`EchoQuestData.cpp:19`, `EchoHistoricData.cpp:20`,
  `EchoTrialsData.cpp:23`, `EchoAnchorChapterData.cpp:23`,
  `EchoHubData.cpp:25` / `:57` / `:82`,
  `EchoCampaignData.cpp:23` / `:61` / `:93`,
  `EchoIntroData.cpp:22`), the four `RigChapters` lists
  (`EchoAnchorDirector.cpp:122`,
  `EchoAnchorChapterDirector.cpp:577`,
  `TimeTravelManager.cpp:343`, `EchoHubDirector.cpp:724`), the
  erased-quest and beat-requirement lists
  (`EchoTimelineTypes.cpp`), the ripple-erasure statics
  (`EchoRippleErasureData.cpp:16–19`), the quest journal's
  `DoubleTrustQuests` (`EchoQuestJournal.cpp:314`), the scrip
  shop data's static `TArray` built from a builder call, and
  the `UPROPERTY` member-init form (`EchoDestruction.h:193`,
  `RippleLabels`). It is bog-standard C++ (`TArray`/`TSet` have
  `initializer_list` constructors) and either compiles everywhere
  or nowhere — the one exception is the `UPROPERTY` member-init
  form (`RippleLabels`), which is why the cluster stays ranked
  (§4 #8) rather than dropped. The safe shape is already in the
  module: the anchor director's `BuildAnchorOrder` builds its
  list with plain `Add` calls, the hub data's three order lists
  use the explicit `FName(TEXT(...))` form per element, and the
  game mode's `IsAutosaveCheckpointBeat` could switch to `Add`
  calls the same way.
- **Escapes.** 1,876 real `\u2014` escapes across the eleven
  generated data files (anchor-chapter 70, anchor-director-data
  39, campaign 15, collectibles 276, dialogue 244, epilogue 39,
  historic 496, hub 195, intro 6, quest 297, trials 199), all
  `\u2014`, zero raw non-ASCII bytes in code lines of the
  generated files. One further `\u` match sits in
  `EchoSaveLoader.cpp:156` — the comment `so 0x7F becomes
  \u007f`, describing the JSON string escaper, not a string
  literal. The epilogue count is 39, not 38 as the sprint-35
  doc pinned (§2.2). The hand-written `.cpp` files carry 359
  raw-non-ASCII code lines (comments stripped) — all inside
  string literals: literal em dashes in `Printf` format strings
  and log lines (the hub / campaign / intro / epilogue progress
  texts, the anchor names like `"105 CE, Luoyang — Cai Lun and
  paper"`), plus 25 en dashes, 11 arrows, 1 ellipsis, 1
  plus-minus, 1 section sign across the whole tree including
  comments (2,695 raw non-ASCII characters total). One shared
  UTF-8 source assumption, unchanged in kind since audit 4.

### 1.6 The save loader's serializer changes (sprint 43, re-verified)

The bare-int rule reads coherently end to end, and the audit
re-read it rather than trusting the sprint-43 doc:

- `PythonIntObjectFields` (`EchoSaveLoader.cpp:147`) is the
  one-field set `{"scrip_purchases"}` at anonymous-namespace
  scope, defined before the serializer functions that reference
  it.
- `AppendCanonicalObject` / `AppendPrettyObject` carry the
  `bool bIntValues = false` default parameter (`:412` / `:540`);
  the two existing call sites inside `AppendCanonicalValue` /
  `AppendPrettyValue` pass four / five arguments and still
  resolve to the default.
- The int-object branch (`:448` / `:578`) recurses with
  `AppendCanonicalObject(Out, ChildObject ? *ChildObject :
  nullptr, TSet<FString>(), false, true)` — the explicit
  `TSet<FString>()` temporary for the root-int-fields
  parameter, the same shape the `EJson::Object` case already
  uses with four arguments.
- The number branch writes bare ints via
  `FString::FromInt(FMath::RoundToInt(Number))` (`:440` /
  `:571`), so `"2"` not `"2.0"` — the form Python's
  `json.dumps` produces and the checksum covers.
- `DeriveScripBalance` (`:827`) clamps per-item counts at 0
  (`FMath::Max(0, Pair.Value)`) and the balance at 0; the load
  path clamps negative counts the same way (`:1103`,
  `Save->ScripPurchases.Add(FName(Pair.Key), FMath::Max(0,
  Pair.Value))`), and derives the balance only when no `scrip`
  field is present (`:1111–1113`, `bHasScripField` set at
  `:1086`). The `Progress` map is reused for the third read
  (`trial_progress` `:1060`, `anchor_progress` `:1068`,
  `scrip_purchases` `:1098`, with `Empty()` at `:1067` /
  `:1097` between reads).
- The loader's new includes (`EchoQuestData.h`,
  `EchoScripShopData.h` at `:4` / `:6`) are data headers only;
  neither pulls the loader back in, so the chain terminates.

### 1.7 The shop / journal / award ownership chains

The three ownership shapes in the module were checked as a
system, because a wrong Outer or a creation-order slip is a
null-pointer crash at `BeginPlay`, not a compile error — and
because the compile question (the `TObjectPtr` forward
declarations) rides on them:

- **Game mode owns three `UObject`s, created in `BeginPlay` in
  dependency order:** the collectibles journal
  (`NewObject<UEchoCollectiblesJournal>(this,
  TEXT("CollectiblesJournal"))`, `EchoGameMode.cpp:86`), then
  the award path (`NewObject<UEchoCollectibleAward>(this,
  TEXT("CollectibleAward"))`, `:100` — its `Initialize(this)`
  reads the journal, so it must come second), then the
  conversation session (`NewObject<UEchoConversationSession>(
  this, TEXT("ConversationSession"))`, `:115` — its
  `Initialize(this)` reads the award path, so it must come
  third). All three take the game mode as Outer and are held as
  `UPROPERTY() TObjectPtr<...>` members with only a forward
  declaration of `AEchoGameMode` in their headers
  (`EchoCollectiblesJournal.h:416`,
  `EchoCollectibleAward.h:170`,
  `EchoConversationSession.h:389`) — the same UHT question
  asked three times over one type (§4 #4-adjacent; the HUD's
  cached directors are the proven in-module pattern for the
  same shape).
- **Quest director owns two `UObject`s, created in `BeginPlay`
  in dependency order:** the quest journal
  (`NewObject<UEchoQuestJournal>(this, TEXT("QuestJournal"))`,
  `EchoQuestDirector.cpp:46`), then the scrip shop
  (`NewObject<UEchoScripShop>(this, TEXT("ScripShop"))`, `:59`
  — the shop reads the journal's balance, so it must come
  second). Both are `UPROPERTY() TObjectPtr<...>` members with
  only a forward declaration (`EchoQuestDirector.h:360` journal,
  `:352` shop).
- **The game mode's forwards to them are thin:** `GetQuestJournal`
  (`EchoGameMode.cpp:307`, chained finder through the placed
  quest director), `GetScripShop` (`EchoGameMode.h:442`,
  non-const) / `BuyScripItem` (`:454`), `GetCollectiblesJournal`
  (returns the owned member directly, no finder),
  `AwardCollectible` / `AwardCollectibleForBeat` /
  `IsCollectibleFound` (`:502` / `:511` / `:520`, the last
  const). The HUD's const getters call the non-const game-mode
  getters through the non-const `CachedGameMode` pointer — the
  same shape in the quest journal, collectibles journal, shop,
  and conversation session getters (§4 also-watch). The journal
  reads the save lazily on every getter, so the creation order
  is belt-and-braces for the journal and load-bearing for the
  award and the session.

## 2. What the audit found and fixed

### 2.1 No new real compile bugs — and two scanner artifacts resolved by fixing the harness

**No new real compile bugs.** The mechanical scan is clean in
all nine categories after the harness fixes (§1.1), and every
flagged line from sprints 19–43 re-reads as either still open
(needs UBT/UHT, §4) or resolved by reading (§3). The nine new
surfaces introduce no new API shape beyond the ones listed in
§4 #12 and the also-watch: their `ReportBeatCompleted` helpers
(epilogue) reuse the exact
`Cast<AEchoGameMode>(World->GetAuthGameMode())` shape sprint 22
already uses, the conversation session's `GameMode->GetWorld()`
is the first `GetWorld` through a game-mode pointer (sprint 39
#7), the shop's `FindOrAdd` increment is the first in-place map
increment (sprint 42 #5), and the loader's five-argument
serializer recurse is the first default-parameter extension in
an anonymous namespace (sprint 43 #3/#4).

**Two items resolved by reading in this audit:**

- **The SoundMix ducking broadcasts are correct, not a bug
  (§1.1).** The first scan run flagged `EchoSoundMix.cpp:154`
  / `:173` as 4-arg broadcasts against a 3-param delegate. The
  member's declared type is the 4-param
  `FOnSoundMixDuckingChanged`, so both calls are correct — and
  the header comment documents the two-delegate design. This
  closes a question the sprint-20 doc left open (whether the
  mix's broadcast carries the crowd dB — it does, by design)
  and the audit-4 record, which counted broadcasts by member
  name and never saw the distinction.
- **The `FName` inline-builder count is eight header sites, not
  nine.** Audit 4 §4 #7 says "now nine sites" but lists eight
  (dialogue 1, quest 1, historic 2, anchor-chapter 2, hub 2);
  the live tree has exactly eight (`EchoDialogueData.h:122`,
  `EchoQuestData.h:154`, `EchoHistoricData.h:138` / `:150`,
  `EchoAnchorChapterData.h:207` / `:220`, `EchoHubData.h:255` /
  `:266`). The ninth was a miscount, not a missing site — the
  scanner's inventory (§1) counts 19 `FName(*FString::Printf`
  sites total: the 8 header forms plus 11 `.cpp` forms, all
  using named locals or no `ToLower()` (the safe form).

### 2.2 Stale doc pins (fixed)

- `Docs/cpp-compile-readiness-3.md` pinned "124 total commits"
  (§1.1 note, §5 table header, "Current state" line) — audit-4
  tree, two sprints stale. Updated to 125 total commits (124
  Cooper + Hunter's initial repo commit), with the refresh
  history in the superseded note extended to sprint 44. Its §3
  per-sprint status text is the audit-3 record and was left
  untouched.
- `Docs/cpp-compile-readiness-4.md` pinned "124 total commits"
  ("Current state" line) — updated to 125. Its §6 "not yet in
  C++" list named three things sprints 35–42 built; the three
  bullets are annotated BUILT below (the rest of the doc is the
  audit-4 record and was left untouched):
  - the scrip shop ("no spend path") — BUILT in sprint 42
    (`UEchoScripShop`, `Docs/cpp-scrip-shop.md`);
  - the quest journal viewer ("no C++ journal widget or viewer
    exists") — BUILT in sprint 36 (`UEchoQuestJournal`,
    `Docs/cpp-quest-journal.md`);
  - the epilogue runtime ("no C++ epilogue director walks the
    last six yet") — BUILT in sprint 35 (`AEchoEpilogueDirector`,
    `Docs/cpp-epilogue-director.md`).
- `Docs/cpp-epilogue-director.md` §5 #1 pinned "38 occurrences"
  for the `\u2014` escapes in `EchoEpilogueData.cpp` — the file
  has 39, all `\u2014`. Corrected to 39 (a miscount in the
  sprint-35 doc, not a code change; no validator pins the
  count).
- `Docs/cpp-quest-journal.md` §2.3 said "There is no spend path:
  `hub_economy.py ITEMS` … has no C++ shop UI" — annotated
  BUILT in sprint 42, with the shop named.
- The same stale "no spend path — no C++ shop UI" bullet in
  `Docs/cpp-collectibles-journal.md` §6,
  `Docs/cpp-collection-path.md` §6,
  `Docs/cpp-conversation-session.md` §6,
  `Docs/cpp-ripple-erasure.md` §6, and
  `Docs/cpp-sight-reveal-hook.md` §6 — each annotated BUILT in
  sprint 42. (Sprint 42 corrected the same sentence in the
  Source headers and sprint 43 corrected it in the quest
  director doc; the five journal/session §6 bullets are the
  ones neither sprint reached.)
- `Docs/UNREAL-BUILD-GUIDE.md` said "after code sprint 43 …
  124 local commits" and "code sprints 1–43" — now sprint 44,
  125 local commits, sprints 1–44, with this audit named in the
  module summary.
- `Docs/GROK-HANDOFF.md` said "all forty-three" and its sprint
  list stopped at sprint 43 — now "all forty-four", with sprint
  44 (this audit) named.
- `Docs/cpp-module.md` gains the ECHO-CODE-44 ticket entry.
- `Content/Python/echo_kit/echo_validate.py` `_vo_script()`
  printed the stale label \"258 beats / 517 lines\" — the live
  checks in the same function assert `len(VO_SCRIPT) == 263`
  and `scripted_lines() == 527`, and the VO doc and QA docs pin
  263 / 527. Corrected the label to 263 / 527 (a stale print
  string, not a data change).
- Deliberately left: the per-sprint docs pin their own sprint's
  counts (e.g. `Docs/cpp-anchor-chapter-director.md` says 55
  headers / 55 sources — sprint 28's count at its time, and
  `Docs/cpp-beat-hook-audit2.md` says 103 commits / 43 headers).
  Those are historical records of what the tree looked like when
  the sprint landed, the same way audit 2's and audit 4's pins
  were left alone by later audits. Only the documents the
  validators enforce as current (this audit doc, audit 3's and
  audit 4's docs, the build guide, the Grok handoff) are
  refreshed. The per-sprint docs' §6 "not yet in C++" bullets
  that name things a later sprint built were annotated in place
  (above), following the collectibles-journal doc's own
  precedent ("BUILT in code sprint 38") — the annotation, not
  the original wording, is what changed.

### 2.3 The sprint-19 fixes are still in place

Verified by reading, not by trusting the old docs:

- `EchoAudioDirector.cpp:168` — `PlaySoundAtLocation(World, Sound,
  Location, FRotator::ZeroRotator, GetSfxVolumeFactor())` (the
  line has not moved since audit 3). The pre-fix 4-argument call
  is gone. `cpp_validate.py` also checks both the fixed call and
  the absence of the old call.
- `EchoCombatComponent.cpp:13` still includes
  `GameFramework/DamageType.h` (checked by `cpp_validate.py`).
- `EchoEncounterDirector.cpp` still does **not** include the
  unused `EchoPatrolData.h` (checked by `cpp_validate.py`).

### 2.4 The sprint-29 fix is still in place

Verified by reading `EchoGameMode.cpp:796–978` in full — all
of this is inside `AEchoGameMode::OnBeatCompleted` (defined
`:807`); `MarkBeatComplete` at `:813` is the
`CurrentSave->MarkBeatComplete(BeatId)` call at the top of
that body, not a separate function. Order inside the body:
`MarkBeatComplete` first (`:813`), then the eight director
forwards in order (quest `:822`, historic `:836`, trials `:850`,
anchor-chapter `:867`, hub `:883`, intro `:902`, epilogue `:923`,
campaign `:943`), then the award call (`:956`), then
`TriggerAutosaveForBeat` exactly once at `:978`, after all of
them. The comment above the autosave call now names the
audit-29 rule and the trial-checkpoint history. The audit-5
validator checks all eight forwards (the audit-4 validator
checked seven — the epilogue forward is new in this audit's
validator).

### 2.5 The sprint-43 fixes are still in place

Verified by reading, not by trusting the sprint-43 doc:

- `EchoSaveLoader.cpp:147` — `PythonIntObjectFields =
  {TEXT("scrip_purchases")}` in the anonymous namespace,
  before the serializer functions.
- The `bIntValues` default parameter on `AppendCanonicalObject`
  (`:412`) and `AppendPrettyObject` (`:540`), the int-object
  branch recursing with `bIntValues=true` (`:448` / `:578`),
  and the bare-int write (`FString::FromInt(
  FMath::RoundToInt(Number))`, `:440` / `:571`).
- `DeriveScripBalance` (`:827`) with the per-item and balance
  clamps, called at `:1113` when no `scrip` field is present.
- The Python side: `game_state.py` still carries
  `scrip_purchases` in `to_dict` / `from_dict` /
  `validate_save_dict`, and `derive_scrip` still returns earned
  minus spent, never below zero. `cpp_validate.py` checks the
  C++ side; `echo_validate.py` checks the Python side.

## 3. Per-sprint flagged-line status

"Resolved" means settled by reading the current code or by a fix in
this sprint. "Still open" means it needs UBT/UHT on Hunter's laptop
and is in §4 (or noted as a runtime/PIE check, not a compile risk).
Sprint 19's §5 already covers sprints 1–18; audit 4's §3 covers
19–33 in full and 23–33 in detail. This section covers 19–34
briefly (line-number updates only — nothing moved except the
lines noted), and 35–43 in full.

- **Sprint 19 (consolidated 12):** #1 `FString(1, ANSICHAR)` —
  still open (§4 #1, now `EchoSaveLoader.cpp:308` / `:313`).
  #2 `Payload->Values.Add` — still open (§4 #2, now `:799`).
  #3 `PlaySoundAtLocation` fix — **still fixed** (§2.3; verify
  the fix compiles). #4 `TMap<FName, TObjectPtr<...>>`
  UPROPERTYs — still open (§4 #4; still six sites — see sprint
  30 note below). #5 static `FName` definitions in
  `EchoLevelLoader.cpp:19–21` — still open as a check; the
  definitions match the header declarations at
  `EchoLevelLoader.h:200–202`. #6 sight post-process members +
  `AddOrUpdateBlendable` — still open (§4 #5; the blendable call
  is now at `EchoTimelineSightEffect.cpp:244`). #7
  `CreateLevelSequencePlayer` + playback-settings fields — still
  open (§4 #6; the call is still at
  `EchoCinematicDirector.cpp:238`). #8
  `SpawnSystemAtLocation` 9 args — still open (the call at
  `EchoToolEffects.cpp:127` still passes 9 args in the documented
  order). #9 state-machine `UFUNCTION` overrides + `FString&`
  out param — still open (also-watch). #10 `TSet<FName>` /
  `TMap<FName, int32>` UPROPERTYs — still open
  (`EchoSaveGame.h` now has five `TSet<FName>` members and four
  `TMap` members — `ScripPurchases` joined in sprint 42). #11
  out-ref params on `UFUNCTION`s — still open (§4 #11;
  `EchoSaveLoader.h:54` / `:66`, `EchoCharacter.h:149`,
  `EchoGameMode.h:865`). #12 fall montage hook — still open
  (also-watch; `Montage_Play` at `EchoEnemy.cpp:179`,
  `AddDynamic` / `RemoveDynamic` still present at `:187` /
  `:208`).
- **Sprint 20 (12 items):** #1/#2 `SoundMix->SoundClassEffects`
  + `FSoundClassAdjuster` fields — still open (§4 #3; push at
  `EchoSoundMix.cpp:33`, pop at `:46`, member access at `:61` /
  `:73`). #3 `PushSoundMixModifier` / `PopSoundMixModifier` +
  pop-then-re-push — still open (folded into §4 #3's text and
  also-watch). #4 `CreateDefaultSubobject<UEchoSoundMix>` —
  still open (cluster; still 12 plain-`UObject` sites — the
  scanner counts 16 `CreateDefaultSubobject<UEcho*>` calls
  total, of which 4 are actor components on the character /
  enemy and 12 are the plain-`UObject` cluster; no new sites in
  sprints 35–43). #5
  `CreateDefaultSubobject<UEchoPaperTearRipple>` — still open
  (same cluster). #6 `TArray<FName> RippleLabels` initializer
  list in the header — still open (§4 #8, at
  `EchoDestruction.h:193`). #7 timer binding to `AdvanceRipple`
  — resolved (audit 2). #8 `Mesh->GetNumMaterials()` — resolved
  (audit 2). #9 `UMaterialInstanceDynamic::Create` — resolved
  (audit 2). #10 `SpawnSystemAttached` 8-arg order — resolved
  (audit 2). #11 `SetFloatParameter` — resolved as far as reading
  can take it (audit 2; behaviour is a PIE check). #12
  `TObjectPtr<UNiagaraSystem>` / `TObjectPtr<UNiagaraComponent>`
  with only forward declarations — still open (cluster;
  `EchoConvoyVehicles.h:264` / `:271`).
- **Sprint 21 (12 items):** #1 plain `double` member — still open
  (now at `EchoGameMode.h:878`; also-watch). #2 the `private:`
  section after `protected:` — still open (now at
  `EchoGameMode.h:867` `protected:` / `:872` `private:`; also-
  watch). #3 `HAL/PlatformTime.h` + `FPlatformTime::Seconds()` —
  still open (include at `EchoGameMode.cpp:29`, calls at `:752`
  and `:769` — the calls moved when sprints 35–43 edited the
  file). #4 `static_cast<float>` double-to-float narrowing —
  still open (at `:763`). #5 static local `TSet<FName>`
  initializer list — still open (§4 #8, at
  `EchoGameMode.cpp:780`; the same shape as the
  `DoubleTrustQuests` set in `EchoSaveGame.cpp:109`). #6
  `RecordSessionPlaytime()` called from `SaveToSlot` and
  `WritePythonSaveToSlot` — still open (calls at `:1028` and
  `:1326`; neither caller is const). #7
  `ResetSessionPlaytimeClock()` on every path that assigns
  `CurrentSave` — **resolved** (audit 4; re-verified here: five
  assignments at `:742`, `:992`, `:1004`, `:1009`, `:1058`,
  each followed by a reset at `:743`, `:993`, `:1005`, `:1011`,
  `:1063`). #8 `FName == TEXT(...)` in
  `GetTrustGateThreshold` — still open (at
  `EchoSaveGame.cpp:137` / `:141`). #9 static `UFUNCTION
  (BlueprintCallable, BlueprintPure)` on a `USaveGame` — still
  open (§4 #10; `GetTrustGateThreshold` at
  `EchoSaveGame.h:238`). #10 static `UFUNCTION(BlueprintCallable,
  BlueprintPure)` on the game mode — still open (§4 #10; the
  declaration is at `EchoGameMode.h:154`). #11
  `SaveToSlot(TEXT("autosave"))` with the default `UserIndex = 0`
  — still open (at `EchoGameMode.cpp:804`). #12 the removed
  per-tick accrual — resolved (audit 2).
- **Sprint 22 (consolidated 12):** superseded by §4 below. The
  two deliberate non-reports (referenced sequences, anchor jumps)
  are unchanged and still enforced by `cpp_validate.py`. The
  `ReportBeatCompleted` helpers are unchanged in shape; the
  campaign director is the first director with no report path at
  all (§1.3).
- **Sprint 23 (dialogue, 12 items):** #1 `GetVoLineId` inline
  `FName(*FString::Printf(...))` — still open (§4 #7, at
  `EchoDialogueData.h:116` — the line moved when the file was
  re-read; the construction is unchanged). #2 `\u2014` escapes
  in `TEXT()` literals (244) — **resolved as far as reading can
  take it** (audit 3; the total is now 1,876 across eleven files,
  all `\u2014`, zero raw non-ASCII bytes in code lines of the
  generated files — see §1.5). #3 `TArray<FEchoDialogueChoice>`
  by value from `UFUNCTION(BlueprintCallable, BlueprintPure)` —
  still open (§4 #9; the director's getter is inline in the
  header at `EchoDialogueDirector.h:177`, the HUD's is now at
  `EchoHUD.cpp:532`, header `EchoHUD.h:270`). #4
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams` with an
  `FString` (`FOnDialogueChoicePicked`) — still open (also-watch;
  the module now has nine four-param delegates with an
  `FString`, all broadcast-arity-verified). #5 static
  `UFUNCTION` `GetEffectiveTimedSeconds` taking
  `EEchoDifficultyMode` — still open (§4 #10; the declaration
  is at `EchoDialogueDirector.h:192`). #6 `TMap<FName,
  TObjectPtr<USoundBase>>` `VoLineSounds` — still open (§4 #4,
  the sixth `TMap` site, at `EchoAudioDirector.h:372`). #7
  `VoAudio->IsPlaying()` — resolved as far as reading can take
  it (audit 3; PIE check only). #8 `ApplyDucking` contexts —
  resolved (audit 3). #9 `RecordDialoguePick` USTRUCT assignment
  — resolved (audit 3). #10 `EndPlay` override signature —
  resolved (audit 3). #11 `GetAvailableChoices` empty temporary
  — resolved (audit 3). #12 double `Cast<AEchoGameMode>` —
  resolved (audit 3).
- **Sprint 24 (quest, 8 items):** #1 `GetHistoricCompleteFlag`
  inline `FName(*FString::Printf(...))` with
  `ToString().ToLower()` — still open (§4 #7, at
  `EchoQuestData.h:148`). #2 `GetQuestOrder` static `TArray`
  initializer list — still open (§4 #8, at
  `EchoQuestData.cpp:19`). #3 `FOnQuestErased` ThreeParams with
  an `ETimelineState` — resolved as far as reading can take it
  (audit 3). #4 `GetAvailableQuests` `TArray<FName>` by value
  from `UFUNCTION` — still open (§4 #9, at
  `EchoQuestDirector.h:207`). #5 `RemoveDynamic` in `EndPlay` —
  resolved (audit 3). #6 `OnBeatCompleted` calls
  `GetQuestDirector()` per beat; broadcast safety — resolved in
  full (audit 3 + §1.2–§1.3 here: eight scans now, still
  negligible; no recursion path; autosave after all forwards).
  #7 `Save->QuestsDone.Add` / `Flags.Add` / `ErasedLog.Add` —
  resolved (audit 3). #8 `GetStageIndexFromSave(const
  FEchoQuestSpec& Spec) const` — resolved (audit 3).
- **Sprint 25 (anchor, 12 items):** #1 `FindMicroRipple` /
  `FindBeatEffect` returning a pointer into a `static TArray` —
  still open as a watch (§1.5; the declarations live in
  `EchoAnchorDirectorData.h:76` / `:86`). #2 `BuildAnchorOrder`
  static `TArray` built with `Add` calls — resolved as far as
  reading can take it (audit 3). #3 `FOnMicroRippleApplied`
  FourParams with an `FString` — still open (also-watch;
  broadcast verified). #4 static `UFUNCTION` `GetReturnChapter`
  / `GetReturnMap` — still open (§4 #10, at
  `EchoAnchorDirector.h:236` / `:241`). #5 `IdString[0] !=
  TEXT('H')` — resolved (audit 3). #6 `FCString::Atoi` after
  `IsNumeric()` — resolved (audit 3). #7 `LowerId.StartsWith`
  after `ToString().ToLower()` — resolved (audit 3). #8
  `Director->ParadoxHeadache` — resolved (audit 3). #9
  `RemoveDynamic` in `EndPlay` — resolved (audit 3). #10 HUD
  `GetKnownAnchors` / `GetAvailableAnchors` /
  `GetTravelledAnchors` returning `TArray<FName>` by value —
  still open (§4 #9; now at `EchoHUD.cpp:559` / `:564` /
  `:569`). #11 `TObjectPtr<ATimeTravelManager> CachedManager`
  as a `UPROPERTY`-less plain member — resolved (audit 3). #12
  a generated header with two plain structs, only
  `CoreMinimal.h` — still open (also-watch; the same shape now
  in nine data headers).
- **Sprint 26 (historic, 12 items):** #1
  `GetHistoricOpenFlag` / `GetHistoricCompleteFlag` inline +
  `ToLower()` — still open (§4 #7, at
  `EchoHistoricData.h:136` / `:148`). #2 `GetChapterOrder`
  static `TArray` initializer list — still open (§4 #8, at
  `EchoHistoricData.cpp:20`). #3 `FindBeat` pointer into a
  `TArray`; `FindChapterForBeat` pointer into a `static TMap`
  value — still open as a watch (§1.5). #4
  `FOnHistoricChoiceMade` FourParams with an `FString` — still
  open (also-watch). #5 `FOnHistoricProgressChanged` ThreeParams
  with two `int32` — still open (also-watch). #6 static
  `UFUNCTION` `GetReturnChapter` / `GetReturnMap` — still open
  (§4 #10, at `EchoHistoricDirector.h:407` / `:412`). #7
  `Printf` em dash literal — resolved as far as reading can
  take it (audit 3). #8 `FindAnchorDirector` / `FindGameMode`
  includes — resolved (audit 3). #9 `OnBeatCompleted` calls
  `GetHistoricDirector()` per beat — resolved (audit 3 + §1.2
  here). #10 HUD progress getters chained call — resolved
  (audit 3). #11 `GetBeatIndexFromSave(const
  FEchoHistoricChapterSpec& Spec) const` — resolved (audit 3).
  #12 generated header with four plain structs — still open
  (also-watch).
- **Sprint 27 (trials, 12 items):** #1 `FindTrialForBeat`
  iterating a `static const TMap` — half resolved (audit 3);
  pointer half stays a watch (§1.5; the declaration is at
  `EchoTrialsData.h:347`). #2 `GetTrialOrder` static `TArray`
  initializer list — still open (§4 #8, at
  `EchoTrialsData.cpp:23`). #3 `FOnTrialChoiceMade` /
  `FOnTrialCompleted` FourParams with an `FString` — still open
  (also-watch). #4 `FOnTrialsProgressChanged` (two `int32`) and
  `FOnTrialBeatFailed` (two `FName` + `FString`) — still open
  (also-watch). #5 `Printf` em dash literal — resolved (audit
  3). #6 `IsTrialComplete`'s `-1` ambiguity — resolved (audit
  3). #7 `Save->Flags.Add(TEXT("trials_2_3_open"))` literal vs
  the spec's `OpenFlag` — resolved as matching (audit 3). #8
  `GetBeatIndexFromSave(const FEchoTrialSpec& Spec) const` —
  resolved (audit 3). #9 generated header with four plain
  structs — still open (also-watch). #10 `OnBeatCompleted`
  calls `GetTrialsDirector()` per beat — resolved (audit 3 +
  §1.2 here). #11 HUD progress getters chained call — resolved
  (audit 3). #12 `FindSaveGame` / `FindGameMode` `Cast`
  includes — resolved (audit 3).
- **Sprint 28 (anchor-chapter, 14 items):** #1
  `GetAnchorOpenFlag` / `GetAnchorCompleteFlag` inline +
  `ToLower()` — still open (§4 #7, at
  `EchoAnchorChapterData.h:205` / `:218`). #2 `GetChapterOrder`
  static `TArray` initializer list — still open (§4 #8, at
  `EchoAnchorChapterData.cpp:23`). #3 `FindBeat` pointer into a
  `TArray`; `FindChapterForBeat` pointer into a `static TMap`
  value — still open as a watch (§1.5). #4
  `FOnAnchorChapterChoiceMade` FourParams with an `FString` —
  still open (also-watch). #5 `FOnAnchorChapterProgressChanged`
  (two `int32`) and `FOnAnchorChapterFixedPointTouched` (two
  `FName` + `FString`) — still open (also-watch). #6 static
  `UFUNCTION` `GetReturnChapter` / `GetReturnMap` — still open
  (§4 #10, at `EchoAnchorChapterDirector.h:460` / `:465`). #7
  `Printf` em dash literal — resolved (audit 3). #8 fallback
  message `Printf` rounding — resolved (audit 3). #9
  `IsTravelUnlocked` fallback static `RigChapters` initializer
  list — still open as a shape (§4 #8); resolved as matching
  the anchor director's list verbatim (`EchoAnchorChapterDirector.cpp:577`).
  #10 `FindAnchorDirector` / `FindGameMode` includes — resolved
  (audit 3). #11 `OnBeatCompleted` calls
  `GetAnchorChapterDirector()` per beat — resolved (audit 3 +
  §1.2 here; eight scans now). #12 HUD progress getters chained
  call — resolved (audit 3). #13 `GetBeatIndexFromSave(const
  FEchoAnchorChapterSpec& Spec) const` — resolved (audit 3). #14
  generated header with four plain structs — still open
  (also-watch).
- **Sprint 29 (third audit, 1 fix):** the autosave fired before
  the director forwards — **fixed in that sprint and still
  fixed** (§2.4: the autosave is at `EchoGameMode.cpp:978`,
  after all eight forwards, exactly once).
- **Sprint 30 (hub, 12 items):** #1 `UpdateEndingLensesOnSave`:
  the explicit `EarnedSet.Reserve` / `Add` loop and the
  `Save->EndingLensesEarned == EarnedSet` comparison — still
  open as a watch (also-watch; the loop is at
  `EchoHubDirector.cpp:832`, the comparison at `:837`; the
  `TSet` `operator==` is the unverified API half — if UHT/UBT
  rejects it, compare `Num()` + `Contains` per element
  instead). #2 `IsTravelUnlocked`: the fallback `static const
  TArray<FName> RigChapters` initializer list — still open as a
  shape (§4 #8, at `EchoHubDirector.cpp:724`); **resolved as
  matching**: the list is verbatim the anchor director's
  (`EchoAnchorDirector.cpp:122` — 13b, 13c, 14, 15, 16, 17, 18,
  19, E), and the anchor director is consulted first when one
  is placed. #3 `EnterChapter`: the
  `*FEchoTimelineData::StateToString(…)` dereferences inside
  `UE_LOG` — still open as a watch (at
  `EchoHubDirector.cpp:85–86`; the function returns `FString`,
  verified in `EchoTimelineTypes.h` — but the log call is the
  only place this director calls it, same shape as the intro
  director's). #4 `GetCurrentBeatProgressText`:
  `FString::Printf(TEXT("Beat %d of %d — %s"), …)` with an
  em-dash literal — **resolved as far as reading can take it**
  (same as sprint 26 #7: the file is UTF-8, the generated data
  file already carries `\u` escapes for the same characters).
  #5 `ComputeEarnedEndingLenses`: the `Lens.MaxFarTrust < 0`
  sentinel check and the `continue` chain — still open as a
  watch (at `EchoHubDirector.cpp:901`; a misplaced `continue`
  would silently drop a lens — a logic risk, not a compile
  one, and the validator's test hook 2 exercises the lens
  derivation in Python). #6 `EchoHUD.cpp` — the eight
  `AddDynamic` binds — **resolved**: all eight are present
  (`EchoHUD.cpp:231–238`) and the scanner's [dyn] category is
  clean, including the zero-parameter
  `OnHubEndingLensesChanged` bind. #7 `EchoGameMode.cpp` — the
  fifth forward in `OnBeatCompleted` — **resolved**: the
  forward is at `:883`, after the anchor-chapter forward and
  before `TriggerAutosaveForBeat` at `:978` (audit-29 order;
  the validator now checks all eight forwards). #8
  `EchoHubData.cpp` (generated) — the `\u2014` / `\u2019`
  escapes — **resolved as far as reading can take it**: 195
  occurrences, all `\u2014`, zero raw non-ASCII bytes in code
  lines, and the validator's test hook 1 decodes them back and
  compares field-for-field. #9 `EchoHubDirector.h` — the eight
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` declarations —
  **resolved**: all eight broadcast arities verified by the
  scanner and their HUD event twins checked for matching
  parameter counts (§1.4). #10 `EchoHubDirector.cpp` —
  `ResumeStartedChapter`: the `BeatIndex > 0` resume test —
  still open as a watch (at `:1086`; a `>= 0` would resume a
  fresh chapter and a finished one — a logic risk, not a
  compile one). #11 `EchoHubDirector.cpp` — `RecordHubChoice`:
  the `Save->Flags.Add(Effect->Flag)` before
  `AdvanceBeatInternal(BeatId, true)` — **resolved**: the Add
  is at `:194`, the advance call follows it, so the autosave
  captures the flag. #12 `EchoHubDirector.h` —
  `GetEarnedEndingLenses()` is `const` but reads the save
  through `FindSaveGame()` — still open as a watch (the
  declaration is at `:570`; a `const`-correctness slip anywhere
  in that chain is a compile error).
- **Sprint 31 (campaign, 13 items):** #1 `NotifyBeatCompleted`:
  `FEchoCampaignData::GetCampaignBeats().Last().BeatId` — still
  open as a watch (at `EchoCampaignDirector.cpp:156`; `.Last()`
  on an empty table would crash rather than return — the
  generator asserts 214, so it cannot be empty as generated).
  #2 `GetStateAtBeat`: the `Spec->Beats.Find(Spec->ShiftBeat)` /
  `Find(BeatId)` calls with the `INDEX_NONE` guards, and the
  strict `BeatIndex > ShiftIndex` comparison — still open as a
  watch (at `:486` / `:492`; a `>=` would put B11 in S1 and
  J07.5 in S2 a beat early — a logic risk, not a compile one).
  #3 `IsChapterComplete`: the `GetBeatIndexFromSave(*Spec) < 0
  && FindSaveGame() != nullptr` form — **resolved**: the
  `FindSaveGame()` half is present at `:338`, so a save-less
  level does not report every chapter complete. #4
  `FOnCampaignChapterCompleted` (`DECLARE_DYNAMIC_MULTICAST_
  DELEGATE_FourParams`, four `FName` params) and the matching
  `BlueprintImplementableEvent` — **resolved**: the delegate is
  at `EchoCampaignDirector.h:159`, the HUD event at
  `EchoHUD.h:979`, both four `FName` params (§1.4). #5
  `StartCampaign`: the direct `Save->CurrentChapter =
  TEXT("P")` write and the `GetCampaignCompletedBeats() > 0`
  refuse — **resolved**: the refuse is at `:46`, the write at
  `:61` — refuse before write, and the write stays direct
  (never the game mode's chapter setter). #6 `EchoGameMode.cpp`
  — the sixth forward in `OnBeatCompleted` — **resolved**: the
  forward is at `:943`, after the epilogue forward and before
  the autosave (the validator now checks all eight). #7
  `EchoCampaignDirector.h` — the `#include
  "TimeTravelManager.h"` — **resolved**: the include is at
  `:148`, and `TimeTravelManager.h` includes only
  `GameFramework/Actor.h`, `EchoAnchorData.h`, and
  `EchoTimelineTypes.h` — nothing in that chain includes the
  campaign director, so there is no circular include. #8
  `CanShiftToNextState` / `GetNextShiftBlockReason`: the
  `Manager->CanShiftTo(Target)` / `Manager->
  GetShiftBlockReason(Target)` calls — **resolved**: the calls
  are at `:590` / `:605`, passing the `ETimelineState` target
  straight through, and the manager declares both with that
  signature (`TimeTravelManager.h` — verified by grep, and the
  campaign director's include of that header is what makes the
  type visible). #9 `EchoHUD.cpp` — the seven `AddDynamic`
  binds — **resolved**: all seven are present
  (`EchoHUD.cpp:267–273`) and the scanner's [dyn] category is
  clean. #10 `UpdateActiveChapterFromSave`: the
  `OnCampaignChapterChanged` broadcast passing `NAME_None` —
  still open as a watch (HUD handlers and Blueprint listeners
  must tolerate a `None` chapter id there — a runtime contract,
  not a compile risk). #11 `GetNextShiftBeat`: the loop skipping
  non-shift beats and rippless shifts — **resolved**: the
  `RippleTo == ETimelineState::Invalid` check is at
  `EchoCampaignDirector.cpp:532–560`, so S04 and J19.4 never
  surface. #12 `ECampaignChapterOwner` (`Intro` / `Trials` /
  `Hub`) — **resolved**: the generated data file writes
  `ECampaignChapterOwner::Intro` etc., and the enum is declared
  in `EchoCampaignDirector.h` — the generator and the header
  agree (the validator's test hook 1 compares the table
  field-for-field). #13 `GetCurrentBeatProgressText`:
  `FString::Printf` em-dash literal — resolved as far as
  reading can take it (same as sprint 30 #4).
- **Sprint 32 (intro, 12 items):** #1 `EchoIntroData.cpp`
  (generated) — the `\u2014` / `\u2019` escapes — **resolved as
  far as reading can take it**: 6 occurrences, all `\u2014`,
  zero raw non-ASCII bytes in code lines. #2
  `AdvanceBeatInternal`: the `Spec->ChapterId ==
  FName(TEXT("5")) && BeatIndex == Spec->Beats.Num() - 1` guard
  for the `intro_complete` write — **resolved**: the guard is
  at `EchoIntroDirector.cpp:704`, the write at `:706`, before
  the already-complete check and before the beat report — with
  the one ordering nit noted in §1.3 (the write sits before the
  stale-forward check; the stale path is unreachable from the
  only caller). #3 `GetCurrentBeatProgressText`:
  `FString::Printf` em-dash literal — resolved as far as
  reading can take it (same as sprint 30 #4). #4 `EchoHUD.cpp`
  — the six `AddDynamic` binds — **resolved**: all six are
  present (`EchoHUD.cpp:250–255`) and the scanner's [dyn]
  category is clean. #5 `EchoGameMode.cpp` — the seventh
  forward in `OnBeatCompleted` — **resolved**: the forward is
  at `:902`, after the hub forward and before the epilogue
  forward and the autosave (the validator now checks all
  eight). #6 `EchoIntroDirector.h` — the six
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` declarations —
  **resolved**: all six broadcast arities verified by the
  scanner and their HUD event twins checked (§1.4). #7
  `EnterChapter`: the `*FEchoTimelineData::StateToString(…)`
  dereferences inside `UE_LOG` — still open as a watch (same
  shape as the hub director's, §1.4 sprint 30 #3). #8
  `EchoIntroData.h` — `FEchoIntroData::FindChapterForBeat`:
  the `for (const TPair<FName, FEchoIntroChapterSpec>& Pair :
  GetChapters())` iteration and the `&Pair.Value` return —
  **resolved as far as reading can take it**: the iteration is
  over `GetChapters()`, which returns `const TMap&` (no copy),
  and the pointer return is the §1.5 shape. #9
  `ResumeStartedChapter`: the `BeatIndex > 0` resume test —
  still open as a watch (at `EchoIntroDirector.cpp:776`; same
  logic risk as the hub director's). #10 `RecordIntroChoice`:
  the `Save->Flags.Add(Effect->Flag)` before
  `AdvanceBeatInternal(BeatId, true)` — **resolved**: the Add
  is at `:157`, the advance call follows it. #11
  `GetCurrentBeat()` and the other progress getters are `const`
  but read the save through `FindSaveGame()` — still open as a
  watch (a `const`-correctness slip anywhere in that chain is a
  compile error). #12 `IsShiftBeat` / `GetShiftBeatId`:
  `Beat.Mechanic.StartsWith(TEXT("shift"))` — **resolved**:
  the table has exactly one `"shift"` mechanic (S04), and the
  validator's test hook 1 pins that count.
- **Sprint 33 (save delete, 8 items):** #1 `EchoSaveLoader.cpp`
  — `IFileManager::Get().Delete(*FilePath)` — still open as a
  watch (the call is now at `:1294`, reached only after the
  `FileExists` guard at `:1289` — the `Delete` overloads in 5.8
  — `RequireExists` defaults true, so a missing file returns
  false; the guard above it is what makes a missing file
  count as gone). #2 `EchoSaveLoader.cpp` — `#include
  "HAL/FileManager.h"` — **resolved**: the include is present
  at `:10`. #3 `EchoGameMode.cpp` —
  `UGameplayStatics::DeleteGameInSlot(SlotName, UserIndex)` —
  still open as a watch (now at `:1092`; the code does not
  trust the return value and re-checks with
  `DoesSaveGameExist` at `:1093`, so a signature that returns
  void would fail at `:1092`, not at the call). #4
  `EchoGameMode.cpp` —
  `UGameplayStatics::DoesSaveGameExist(SlotName, UserIndex)` —
  still open as a watch (at `:1093`; confirm it reports on the
  `.sav` file, not the JSON sidecar — the sidecar is checked
  separately through `DeleteFile`). #5 `EchoGameMode.cpp` —
  `SidecarPath + Suffix` where `Suffix` is a `const TCHAR*` —
  still open as a watch (at `:1110`; `FString + const TCHAR*`
  concatenation — a missing overload would fail here). #6
  `EchoGameMode.cpp` — `static const TCHAR* BackupSuffixes[]`
  inside the function — **resolved as far as reading can take
  it**: a function-local static array of string literals is
  plain C++, not a UPROPERTY, so UHT never sees it (now at
  `:1107`). #7 `EchoSaveMenu.h` — `OnSlotDeleted(const FString&
  SlotName, bool bSuccess)` as a `BlueprintImplementableEvent`
  — still open as a watch (at `:208`; a signature drift from
  `OnSlotLoaded` / `OnSlotSaved` is a compile error in the
  generated glue, not in this header). #8 `EchoGameMode.cpp` —
  `CreateFreshSave` no longer sets `SlotName` — **resolved**:
  the empty `SlotName` is documented in `EchoSaveGame.h`, the
  label is built from chapter / state / playtime, and
  `SaveToSlot` sets the slot before any file is written, so no
  file is ever written with an empty `slot_name`.
- **Sprint 34 (fourth audit):** superseded by §4 below. Its one
  resolved-by-reading item (`ResetSessionPlaytimeClock` on
  every `CurrentSave` path) was re-verified here (§3 sprint 21
  #7: five assignments, five resets). Its §4 list is superseded
  by this doc's §4; its §5 table stands for the files sprints
  35–43 did not touch.

- **Sprint 35 (epilogue, 12 items):** #1 `EchoEpilogueData.cpp`
  (generated) — the `\u2014` escapes in beat and library text:
  **39 occurrences, all `\u2014`** (the sprint-35 doc pinned 38
  — a miscount, corrected in §2.2), zero raw non-ASCII bytes in
  code lines. The generator writes them as C++ `\u` escapes
  inside `TEXT("…")` string literals, which the compiler must
  decode — the validator's test hook 1 decodes them back and
  compares field-for-field, so a mismatch would fail validation
  before compile, but if the compiler rejects a `\u` escape in
  a `TEXT()` literal, the whole generated file fails at once.
  #2 `EchoEpilogueDirector.h` — the four
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` declarations —
  **resolved**: all four broadcast arities verified by the
  scanner and their HUD event twins checked (§1.4), including
  `FOnEpilogueStarted` (zero params) and
  `FOnEpilogueChoiceMade` (four params with an `FString`). #3
  `EchoEpilogueDirector.cpp` — `GetEndingSummary`:
  `FString::Join(Summaries, TEXT(" / "))` over a
  `TArray<FString>` — still open as a watch (at `:483`;
  confirm the `Join` overload taking a `TArray<FString>` and a
  `const TCHAR*` separator exists in 5.8 — if it does not,
  build the string with a loop and `+=` instead). #4
  `EchoGameMode.cpp` — the eighth forward in `OnBeatCompleted`:
  `EpilogueDirector->NotifyBeatCompleted(BeatId)` — **resolved**:
  placed at `:923`, after the intro forward and before the
  campaign forward and `TriggerAutosaveForBeat` (§1.2–§1.3).
  #5 `EchoHUD.cpp` — the four `AddDynamic` binds in
  `BindWorldActors` — **resolved**: all four are present
  (`:344–347`) and the scanner's [dyn] category is clean,
  including `OnEpilogueStarted` (zero-parameter) and
  `OnEpilogueChoiceMade` (three `FName` + `FString`). #6
  `EchoEpilogueDirector.cpp` — `GetCurrentBeatProgressText`:
  `FString::Printf(TEXT("Beat %d of %d — %s"), …)` with an
  em-dash literal — resolved as far as reading can take it
  (at `:221`; same as sprint 30 #4). #7
  `EchoEpilogueDirector.cpp` — `GetFaceVariantLine`: the
  `Save->Flags.Contains(FName(TEXT("squad_knows_josh"))) ?
  FName(TEXT("squad_knows_josh")) : NAME_None` ternary —
  **resolved as far as reading can take it**: both arms are
  `FName`, and the lookup falls back to the default variant
  when `FindFaceVariant` returns null (`:316–320`,
  `GetDefaultFaceVariant()`). #8
  `EchoEpilogueDirector.cpp` — `RecordEpilogueChoice`: the
  `FEchoEpilogueData::GetBeats()[BeatIndex].BeatId` indexing on
  a `const TArray&` return — **resolved as far as reading can
  take it**: the same shape as the intro director's
  `Spec->Beats[BeatIndex]`, and the indexing appears at
  `:112` / `:182` / `:196` / `:223` across the walk getters.
  #9 `EchoEpilogueDirector.h` — `GetEarnedEndingLenses()` and
  the other ending getters are `const` but read the hub director
  through `FindHubDirector()` — still open as a watch (the
  consults are at `:436–460`; a `const`-correctness slip
  anywhere in that chain is a compile error, not a runtime
  one). #10 `EchoEpilogueDirector.cpp` — `ResumeStartedWalk`:
  the `BeatIndex > 0` resume test combined with the
  `IsEpilogueUnlocked()` gate — still open as a watch (at
  `:680`; a `>= 0` would resume a fresh walk; a missing gate
  check would resume the walk on a save that never finished
  the gala). #11 `EchoEpilogueDirector.cpp` — `EnterEpilogue`:
  the deliberate absence of a `Save->CurrentChapter` write —
  **resolved**: the only `CurrentChapter` mentions are reads
  (the gate at `:42`, the progress getter at `:167`); no write
  exists. #12 `EchoEpilogueDirector.cpp` —
  `AdvanceBeatInternal`: the `GetBeatIndexFromSave() < 0`
  finish check after the report — still open as a watch (the
  campaign director's `OnCampaignCompleted` fires inside the
  report, before `FinishWalk` runs; a listener on
  `OnCampaignCompleted` reading this director's progress
  getters still sees the walk on JE.9 until the epilogue
  broadcast lands immediately after — see the sprint-35 doc
  §2.8).
- **Sprint 36 (quest journal, 12 items):** #1
  `EchoQuestJournal.h` — `TArray<FEchoQuestJournalRow>`
  returned by value from `UFUNCTION(BlueprintCallable,
  BlueprintPure)` (`GetJournalRows` and the three filtered
  getters) — still open (§4 #9; the declarations are at
  `:281` / `:288` / `:293` / `:302`). #2
  `EchoQuestJournal.h` — `FEchoQuestJournalRow` returned by
  value from `UFUNCTION(BlueprintCallable, BlueprintPure)`
  (`GetQuestRow`) — still open (§4 #9; at `:316`). #3
  `EchoQuestDirector.h` — `UPROPERTY() TObjectPtr<
  UEchoQuestJournal> QuestJournal` with only a forward
  declaration of `UEchoQuestJournal` — still open (at `:360`;
  the first `TObjectPtr` to a `UObject` — not an `AActor` —
  held this way). #4 `EchoQuestDirector.h` — the inline
  `GetQuestJournal()` returning the `TObjectPtr` member, and
  the inline `GetSaveGame()` calling the private
  `FindSaveGame()` — still open (at `:262` — the getter is
  inline in the header — and `:280`; the `TObjectPtr`-to-raw-
  pointer conversion in an inline body with only the forward
  declaration visible). #5 `EchoQuestDirector.cpp` —
  `NewObject<UEchoQuestJournal>(this, TEXT("QuestJournal"))`
  in `BeginPlay` — still open (at `:46`; the two-argument form
  (Outer, Name) for a `UObject` created on an actor, and the
  creation must precede `AutoActivate()`'s broadcast). #6
  `EchoQuestJournal.cpp` — `GetJournalRowsFiltered`: the
  `switch` over `EEchoQuestJournalStatusFilter` with a
  `default:` arm — still open (at `:103`; confirm UHT / the
  compiler accepts a `default:` on a `UENUM`-typed switch that
  is otherwise exhaustive). #7 `EchoQuestJournal.cpp` —
  `Spec.Chain != TEXT("FAR")` in `GetTrustOnCompletion` — still
  open (at `:310`; an `FName` compared directly with a
  `TEXT()` literal — the `!=` form). #8
  `EchoQuestJournal.cpp` — `static const TSet<FName>
  DoubleTrustQuests = { TEXT(...), ... }` inside
  `GetTrustOnCompletion` — still open (§4 #8; at `:314`; a
  static local `TSet` built from an initializer list — the same
  shape as the save's `GetFarTrust`). #9 `EchoHUD.h` —
  `#include "EchoQuestJournal.h"` (which includes
  `EchoQuestDirector.h`) — **resolved**: the include is at
  `:134`, and the chain terminates (the journal header includes
  the director header, the director header does NOT include
  the journal header — forward declaration only). #10
  `EchoHUD.cpp` — `if (UEchoQuestJournal* Journal =
  GetQuestJournal())` in every journal getter — still open
  (the first is at `:783`; an `if`-initializer with a pointer
  declaration — the `GetQuestJournal()` const call inside the
  const getter must resolve). #11 `EchoQuestJournal.h` —
  `UFUNCTION(BlueprintCallable, BlueprintPure)` on
  `GetQuestRow` returning `FEchoQuestJournalRow` with
  `EEchoQuestStatus Status = EEchoQuestStatus::Unavailable` as
  a default member initializer — still open (at `:186`; an
  enum default initializer on a `USTRUCT` field). #12
  `EchoGameMode.cpp` — `GetQuestJournal()` calling
  `GetQuestDirector()->GetQuestJournal()` — still open (at
  `:307–316`; two chained finder calls, no dereference of the
  journal itself — the game mode's `UFUNCTION` returning
  `UEchoQuestJournal*` with only a forward declaration in the
  header).
- **Sprint 37 (collectibles journal, 12 items):** #1
  `EchoCollectiblesJournal.h` — `TArray<FEchoCollectibleRow>`
  returned by value from `UFUNCTION(BlueprintCallable,
  BlueprintPure)` — still open (§4 #9; the declarations are at
  `:305` / `:310` / `:315` / `:321`). #2
  `EchoCollectiblesJournal.h` — `FEchoCollectibleRow` returned
  by value from `UFUNCTION(BlueprintCallable, BlueprintPure)`
  (`GetCollectibleRow`) — still open (§4 #9; at `:326`). #3
  `EchoCollectiblesJournal.h` — `UPROPERTY()
  TObjectPtr<AEchoGameMode> GameMode` with only a forward
  declaration of `AEchoGameMode` — still open (at `:416`; the
  first `TObjectPtr` to an `AGameModeBase` subclass held this
  way — now one of three, §1.7). #4
  `EchoCollectiblesJournal.h` — the inline `GetGameMode()`
  returning the `TObjectPtr` member — still open (at `:297`).
  #5 `EchoCollectiblesJournal.cpp` — `GetCollectibleTypes()`
  returning a braced initializer list of enum values — still
  open (at `:164–172`; a `TArray<Enum>` built from an
  initializer list in a return statement). #6
  `EchoCollectiblesJournal.cpp` — `IsSpecUnlocked`: `const
  FString FlagPrefix = Spec.FoundFlag.ToString().Left(5);`
  and `FlagPrefix == TEXT("note_")` — still open (at `:376`;
  an `FString` built from a `Left()` slice, compared with a
  `TEXT()` literal). #7 `EchoCollectiblesJournal.cpp` —
  `IsSpecUnlocked`: the `FName(*FString::Printf(TEXT(
  "anchor_%s_complete"), *UnlockLower))` construction — still
  open (§4 #7; at `:385` / `:389` / `:402` / `:403` — all four
  use the named local `UnlockLower`, the safe form, but the
  `FName`-from-`Printf` construction itself is the §4 #7
  shape). #8 `EchoCollectiblesJournal.cpp` —
  `IsSpecAvailableNow`: `const FName CurrentState(
  *FEchoTimelineData::StateToString(Save->TimelineState));`
  — still open (at `:416`; an `FName` built from a
  returned-by-value `FString` temporary). #9
  `EchoCollectiblesJournal.cpp` — `IsSpecAvailableNow`: the
  expiry comparison `static_cast<int32>(Save->TimelineState)
  <= static_cast<int32>(FEchoTimelineData::StateFromString(
  Spec.ExpiresState.ToString()))` — still open (at `:452`;
  two `static_cast<int32>` on enum values, one through a
  `StateFromString` call — and `StateFromString` must return
  `Invalid`, not crash, for an empty expiry). #10
  `EchoGameMode.cpp` — `NewObject<UEchoCollectiblesJournal>(
  this, TEXT("CollectiblesJournal"))` in `BeginPlay` — still
  open (at `:86`; the two-argument form for a `UObject`
  created on the game mode, after `LoadSaveFromSlot`). #11
  `EchoHUD.cpp` — `if (UEchoCollectiblesJournal* Journal =
  GetCollectiblesJournal())` in every collectibles getter, and
  the same shape in `BindWorldActors` — still open (the first
  is at `:209`; the HUD's `GetCollectiblesJournal` is const,
  the game mode's is not — the call goes through the non-const
  `CachedGameMode` pointer). #12 `EchoHUD.h` — `#include
  "EchoCollectiblesJournal.h"` — **resolved**: the include is
  at `:132`, and the chain terminates (the journal header
  includes the data + timeline-types headers, neither of which
  includes the HUD header; the game mode header does NOT
  include the journal header — forward declaration only).
- **Sprint 38 (collection path, 12 items):** #1
  `EchoCollectibleAwardData.h` — the generated header with an
  empty `BuildBeatAwards` body — still open (also-watch; a
  `TMap<FName, FName>` built with zero `Add` calls — the first
  empty generated table in the module; `BuildBeatAwards` at
  `EchoCollectibleAwardData.cpp:23–27` returns an empty map).
  #2 `EchoCollectibleAwardData.cpp` — `FindAwardedCollectible`
  returning `GetBeatAwards().Find(BeatId)` — still open
  (also-watch; at `:15–18` — a `const FName*` from a `const
  TMap` `Find`, the first `FName`-valued map in the module).
  #3 `EchoCollectibleAward.h` — `UPROPERTY() TObjectPtr<
  AEchoGameMode> GameMode` with only a forward declaration of
  `AEchoGameMode` — still open (at `:170`; the second of three
  — §1.7). #4 `EchoCollectibleAward.cpp` — `AwardCollectible`:
  the `switch (Spec->Type)` over `EEchoCollectibleType` with a
  `default:` arm that sets `bGateOpen = false` — still open
  (at `:96`; a switch over an enum class with all five cases
  plus a default — confirm no `-Werror` / UBT warning fires
  for the default-covered switch). #5
  `EchoCollectibleAward.cpp` — `IsCollectibleFound` (const)
  calling `GameMode->GetCollectiblesJournal()` (non-const)
  through the `TObjectPtr` member — still open (at `:157`;
  a const method calling a non-const method on the pointed-to
  game mode — the `TObjectPtr` const `operator->` must return
  a non-const pointer here). #6 `EchoCollectibleAward.cpp` —
  `Journal->GetCollectibleRow(CollectibleId).bFound` in the
  const `IsCollectibleFound` — still open (at `:157`; a
  `USTRUCT` returned by value from a const `UFUNCTION`,
  member-read in the same expression). #7
  `EchoCollectibleInteractable.h` — a second
  `UINTERFACE(MinimalAPI, BlueprintType)` in the module, with
  a single `BlueprintNativeEvent` returning `FName` — still
  open (§4 #12; the interface is at `:38`; confirm a second
  `UINTERFACE` generates cleanly and `Execute_GetCollectibleId`
  resolves for a Blueprint implementer). #8
  `EchoInteractionComponent.cpp` — `FocusedInteractable->
  Implements<UEchoCollectibleInteractable>()` — still open
  (§4 #12; at `:115`; the first second-interface check on one
  actor). #9 `EchoInteractionComponent.cpp` —
  `IEchoCollectibleInteractable::Execute_GetCollectibleId(
  FocusedInteractable)` returning `FName`, then
  `CollectibleId.IsNone()` — still open (§4 #12; at `:117`;
  the generated `Execute_` for a `BlueprintNativeEvent` with a
  `const` qualifier). #10 `EchoGameMode.cpp` —
  `NewObject<UEchoCollectibleAward>(this,
  TEXT("CollectibleAward"))` in `BeginPlay`, right after the
  journal creation — still open (at `:100`; two back-to-back
  `NewObject` calls with distinct names, and the second
  object's `Initialize(this)` must see the journal already
  created — §1.7). #11 `EchoGameMode.cpp` —
  `OnBeatCompleted`: the `AwardCollectibleForBeat(BeatId);`
  call between the campaign forward and
  `TriggerAutosaveForBeat(BeatId);` — still open (at `:956`;
  a bare call with its return value discarded — the
  `TriggerAutosaveForBeat` call below it discards its `bool`
  the same way). #12 `EchoGameMode.h` — `IsCollectibleFound`
  declared const while `AwardCollectible` /
  `AwardCollectibleForBeat` are non-const, all three forwarding
  to the award path — still open (at `:502` / `:511` / `:520`;
  the const forward through a `TObjectPtr` member).
- **Sprint 39 (conversation session, 12 items):** #1
  `EchoConversationSession.h` — `UPROPERTY()
  TObjectPtr<AEchoGameMode> GameMode` with only a forward
  declaration of `AEchoGameMode` — still open (at `:389`; the
  third of three — §1.7). #2 `EchoConversationSession.h` —
  `FEchoCollectibleSpec CurrentSpec` as a plain member (not a
  `UPROPERTY`) — still open (at `:397`; a `USTRUCT` with nested
  `TArray` members held as a plain C++ member on a `UObject`
  — the struct copy and the `CurrentSpec =
  FEchoCollectibleSpec()` reset must compile, and the garbage
  collector must not need the member tracked — it holds no
  `UObject` pointers). #3 `EchoConversationSession.h` —
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_FiveParams` with an
  `FString` + two `int32` parameters (`FOnConversationLine`) —
  still open (also-watch; at `:167` — the module's first
  five-param delegate; broadcast arity verified, §1.4). #4
  `EchoConversationSession.h` — the inline getters
  `GetCurrentConversationId()` / `GetCurrentCompanion()` /
  `GetCurrentPrompt()` reading `CurrentSpec` members in a
  ternary — still open (at `:265` and neighbours; the `FName`
  / `FString` returns in an inline body with the full
  `FEchoCollectibleSpec` type visible). #5
  `EchoConversationSession.h` — `GetCurrentLineSpeaker()` /
  `GetCurrentLineText()` inline: `CurrentLine.Speaker` read
  through a ternary with a `CurrentLineIndex >= 0` guard —
  still open (at `:301` and neighbours). #6
  `EchoConversationSession.cpp` — `CurrentSpec =
  FEchoCollectibleSpec()` in `FinishConversation` /
  `CancelConversation` — still open (at `:212` / `:229`; a
  default-constructed `USTRUCT` assigned over a spec that
  holds `TArray` members). #7 `EchoConversationSession.cpp` —
  `GameMode->GetWorld()` on the `TObjectPtr<AEchoGameMode>`
  member — still open (at `:124`; the first `GetWorld` through
  a game-mode pointer in the module). #8
  `EchoConversationSession.cpp` — `GameMode->
  AwardCollectible(FinishedId)` in `FinishConversation` —
  still open (at `:201`; a `UObject` calling a `UFUNCTION` on
  the game mode through its `TObjectPtr` member — the `bool`
  return must propagate). #9 `EchoConversationSession.cpp` —
  `GameMode->GetCollectiblesJournal()` in `StartConversation` /
  `GetAvailableConversations` / `IsConversationAvailable` —
  still open (at `:83` / `:244` / `:278`; the session's
  `GetAvailableConversations` / `IsConversationAvailable` are
  `BlueprintPure` const methods calling a non-const getter
  through the non-const `TObjectPtr` member). #10 `EchoHUD.h` —
  `UPROPERTY() TObjectPtr<UEchoConversationSession>
  CachedConversationSession` with only a forward declaration
  of `UEchoConversationSession` — still open (at `:1868`;
  the HUD header already does this for its cached directors).
  #11 `EchoHUD.cpp` — `GetConversationSession()` called inside
  `BindWorldActors` (a non-const method) while the HUD getter
  itself is const — still open (at `:157`; the const HUD getter
  calling the non-const game-mode getter through the non-const
  `CachedGameMode` pointer). #12 `EchoGameMode.cpp` —
  `NewObject<UEchoConversationSession>(this,
  TEXT("ConversationSession"))` in `BeginPlay`, right after the
  award-path creation — still open (at `:115`; three
  back-to-back `NewObject` calls with distinct names, and the
  third object's `Initialize(this)` must see the award path
  already created — §1.7).
- **Sprint 40 (ripple erasure, 10 items):** #1
  `EchoRippleErasureData.h` — a generated header with no
  `UCLASS` / `USTRUCT` at all, only a plain struct with one
  static function, plus a `.generated.h` include — still open
  (also-watch; the include is at `:41`; UHT must skip a header
  whose only struct has no `GENERATED_BODY` and no `UPROPERTY`
  members — the timeline-types header does the same shape).
  #2 `EchoRippleErasureData.cpp` — the nested switch: an outer
  `switch (FromState)` whose cases open an inner `switch
  (ToState)` with `default: break;`, then `break;` before the
  outer `default` — still open (also-watch; the outer switch
  is at `:23`, the inner switches at `:26` / `:40` / `:51` /
  `:60` / `:68` — confirm the inner `break` exits the inner
  switch and the outer `break` after the inner switch is
  reached). #3 `EchoRippleErasureData.cpp` — `static const
  TArray<FName> S1Erased = { TEXT(...) };` function-local
  statics built from initializer lists, returned by `const
  TArray<FName>&` — still open (§4 #8; at `:16–19`). #4
  `TimeTravelManager.cpp` — `ErasedConversationsForShift`
  declared `const` in the header and defined `const` in the
  .cpp, calling the `const` `GetEchoGameMode()` — still open
  (at `:49`; a const member function reading the save through
  the game mode). #5 `TimeTravelManager.cpp` —
  `FName(*FString::Printf(TEXT("talked_%s"),
  *ConversationId.ToString()))` — still open (§4 #7; at `:68`;
  building a flag name from a temporary `FString`). #6
  `TimeTravelManager.cpp` — the shift log line with five
  format verbs (`%s -> %s`, source beat `%s`, `%d quest(s)
  and %d conversation(s) erased`) — **resolved as far as
  reading can take it**: the line is at `:282` and the five
  arguments (two `StateToString` results, the source beat,
  `LastErasedQuests.Num()`, `LastErasedConversations.Num()`)
  match the verbs in order and type. #7
  `EchoConversationSession.cpp` — `FindErasedEntry(FName,
  FEchoErasedEntry& OutEntry) const` with `OutEntry = Entry;`
  inside a range-for over `Save->ErasedLog` — still open (at
  `:314`; a `USTRUCT` copy-assign over a struct holding an
  `FName` + two enums, and the entry taken by const reference
  from the save's array — no `Add` happens during the scan).
  #8 `EchoConversationSession.h` — the added `#include
  "EchoTimelineTypes.h"` for `FEchoErasedEntry` in the private
  `FindErasedEntry` declaration — **resolved**: the include is
  at `:159`, and `EchoTimelineTypes.h` includes nothing from
  this module beyond its own generated header, so there is no
  circular include. #9 `EchoConversationSession.cpp` — the
  erased-first check in `StartConversation` calling
  `FindErasedEntry` before the journal gate, with
  `FEchoErasedEntry ErasedEntry;` default-constructed on the
  stack — still open (at `:66`; the default-constructed struct
  — an `FName` defaulting to `NAME_None`, two enums defaulting
  to `Invalid` — must compile as a local). #10 `EchoHUD.cpp` —
  `IsConversationErased` calling the session's
  `IsConversationErased` through `CachedConversationSession` —
  still open (at `:717–719`; the const HUD getter calling the
  const session getter through the cached pointer).
- **Sprint 41 (sight reveal, 12 items):** #1
  `EchoTimelineSightEffect.h` —
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(
  FOnSightRevealCancelled, FName, Reason, FName, CollectibleId)`
  — **resolved**: the declaration is at `:132`, its broadcast
  arity is verified by the scanner, and its HUD event twin
  matches (§1.4) — the first two-`FName` delegate in the
  module. #2 `EchoTimelineSightEffect.h` — `UPROPERTY()
  TObjectPtr<AActor> RevealHoldTarget` — still open (at `:370`;
  a second `TObjectPtr<AActor>` member with only the `AActor`
  forward declaration the header already relies on). #3
  `EchoTimelineSightEffect.h` — `AEchoGameMode*
  FindEchoGameMode() const;` with the new `class AEchoGameMode;`
  forward declaration — still open (at `:388`; the header
  already forward-declares `AEchoCharacter` the same way). #4
  `EchoTimelineSightEffect.cpp` —
  `Focused->Implements<UEchoCollectibleInteractable>()` — still
  open (§4 #12; at `:653`; the include of
  `EchoCollectibleInteractable.h` must resolve it from this
  component too). #5 `EchoTimelineSightEffect.cpp` —
  `IEchoCollectibleInteractable::Execute_GetCollectibleId(
  Focused)` returning `FName` — still open (§4 #12; at `:661`;
  the static `Execute_` call from this component too). #6
  `EchoTimelineSightEffect.cpp` —
  `FEchoCollectiblesData::FindCollectible(FocusedId)` returning
  `const FEchoCollectibleSpec*` — still open (at `:677`; the
  generated data header's include must resolve from this
  component). #7 `EchoTimelineSightEffect.cpp` —
  `GameMode->GetCollectiblesJournal()` then `Journal->
  IsCollectibleAvailableNow(FocusedId)` — still open (at
  `:711`; a const `UFUNCTION` on the journal called through a
  pointer returned by a non-const game-mode getter, from a
  `TickComponent`-driven path). #8
  `EchoTimelineSightEffect.cpp` — `GameMode->IsCollectibleFound(
  ...)` (const) and `GameMode->AwardCollectible(...)`
  (non-const) called from `UpdateRevealHold` /
  `CompleteRevealHold` (non-const) — still open (at `:725` /
  `:792`; the non-const award call from a component method).
  #9 `EchoTimelineSightEffect.cpp` — `FVector::Dist(Character->
  GetActorLocation(), RevealHoldStartLocation)` — **resolved
  as far as reading can take it**: the call is at `:634`,
  plain `FVector::Dist` on two `FVector`s, the lockpick does
  exactly this. #10 `EchoCharacter.cpp` —
  `GetSightRevealHoldProgress()` /
  `GetSightRevealHoldCollectibleId()` calling into
  `TimelineSightEffect` — still open (at `:514` / `:519`,
  headers `:210` / `:216`; the same forward shape as
  `GetTimelineSightIntensity()` directly above them). #11
  `EchoHUD.cpp` — `UpdateMeters` polling
  `GetSightRevealHoldProgress()` and firing
  `OnSightRevealProgressChanged` — still open (at `:417` /
  `:421`; the `BlueprintImplementableEvent` with one `float`
  param — the intensity event is the same shape). #12
  `EchoTimelineSightEffect.cpp` — `SetSightActive(false)`
  calling `CancelRevealHoldWithReason` while `bSightActive` is
  being set — still open as a watch (at `:136–139`; the cancel
  broadcasts two delegates from inside a setter — no
  re-entrancy issue arises if a listener calls `SetSightActive`
  again from the cancel broadcast, and no in-module listener
  does).
- **Sprint 42 (scrip shop, 12 items):** #1
  `EchoScripShopData.h` — `bool IsOneTime() const { return Kind
  == TEXT("safehouse"); }` as an inline method on a `USTRUCT`
  — still open (at `:70`; an `FName` compared directly with a
  `TEXT()` literal, plus an inline method body on a
  generated-table struct). #2 `EchoScripShopData.cpp` —
  `static TArray<FEchoScripShopItem> ShopItems =
  BuildShopItems();` in `GetShopItems()` — still open (§4 #8;
  a static local `TArray` built from a builder call). #3
  `EchoScripShop.h` — `DECLARE_DYNAMIC_MULTICAST_DELEGATE_
  ThreeParams` with two `int32` parameters
  (`FOnScripItemPurchased`) — **resolved**: the declaration is
  at `:189`, its broadcast arity is verified by the scanner,
  and its HUD event twin matches (§1.4). #4
  `EchoScripShop.h` — `TArray<FEchoScripShopRow>` returned by
  value from `UFUNCTION(BlueprintCallable, BlueprintPure)`
  (`GetShopRows`) — still open (§4 #9; at `:235`). #5
  `EchoScripShop.cpp` — `Save->ScripPurchases.FindOrAdd(
  ItemId) += 1;` — still open (at `:79`; `FindOrAdd`
  returning a reference to the map value, incremented in
  place). #6 `EchoSaveGame.h` — `bool SpendScrip(int32 Amount,
  FString& OutReason);` as a `UFUNCTION(BlueprintCallable)` —
  still open (§4 #11; at `:177`; a non-const reference
  out-parameter without an explicit `UPARAM(ref)` annotation).
  #7 `EchoGameMode.h` — `#include "EchoScripShop.h"` (which
  includes `EchoScripShopData.h`) — **resolved**: the include
  is at `:37`, and the chain terminates (the shop header
  includes the data header only, and neither includes the game
  mode header). #8 `EchoQuestDirector.h` — `UPROPERTY()
  TObjectPtr<UEchoScripShop> ScripShop` with only a forward
  declaration of `UEchoScripShop` — still open (at `:352`;
  the second forward-declared `UObject` on the same actor).
  #9 `EchoQuestDirector.cpp` — `NewObject<UEchoScripShop>(
  this, TEXT("ScripShop"))` in `BeginPlay` — still open (at
  `:59`; the two-argument form for the second `UObject`
  created on the same actor — §1.7). #10 `EchoHUD.cpp` —
  `if (UEchoScripShop* Shop = GetScripShop())` in every shop
  getter — still open (the first is at `:194`; the HUD's
  `GetScripShop` is const, the director's is const — the
  chain is `EchoHUD.cpp:908–910`, through the cached quest
  director). #11 `EchoSaveLoader.cpp` — `Progress.Empty();`
  then a second `GetIntMap` into the same `TMap<FString,
  int32> Progress` for `scrip_purchases` — **resolved as far
  as reading can take it**: the reuse is at `:1097–1098`
  (the third read, after `trial_progress` `:1060` and
  `anchor_progress` `:1068`, with `Empty()` at `:1067` /
  `:1097` between reads) and compiles in the same function
  scope. #12 `EchoHUD.h` — `EEchoScripPurchaseResult
  BuyScripItem(FName ItemId)` as a `UFUNCTION(BlueprintCallable)`
  returning a `UENUM` by value — still open (at `:569`; an
  enum return by value — the quest journal already returns
  `EEchoQuestStatus` by value from a `UFUNCTION`).
- **Sprint 43 (scrip purchases round-trip, 10 items):** #1
  `EchoSaveLoader.cpp` — the new includes
  (`EchoQuestData.h`, `EchoScripShopData.h`) — **resolved**:
  the includes are at `:4` / `:6`, both data headers, and the
  chain terminates (§1.6). #2 `EchoSaveLoader.cpp` — `const
  TSet<FString> PythonIntObjectFields = {TEXT(
  "scrip_purchases")};` in the anonymous namespace, defined
  before the serializer functions that reference it — still
  open (§4 #8; at `:147`; a `TSet` with a braced initializer
  at namespace scope). #3 `EchoSaveLoader.cpp` — the new `bool
  bIntValues = false` default parameter on
  `AppendCanonicalObject` / `AppendPrettyObject` — still open
  (also-watch; at `:412` / `:540`; default arguments on
  functions in an anonymous namespace, and the two existing
  call sites still resolve to the default). #4
  `EchoSaveLoader.cpp` — the int-object branch calling
  `AppendCanonicalObject(Out, ChildObject ? *ChildObject :
  nullptr, TSet<FString>(), false, true)` with five arguments
  — still open (also-watch; at `:451` / `:581`; the explicit
  `TSet<FString>()` temporary for the root-int-fields
  parameter). #5 `EchoSaveLoader.cpp` — `Value->TryGetObject(
  ChildObject)` with `const TSharedPtr<FJsonObject>*
  ChildObject = nullptr` — still open (at `:448` / `:578`;
  the const-pointer out-param spelling, the second use in the
  file). #6 `EchoSaveLoader.cpp` — `DeriveScripBalance`: `const
  FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId);`
  and `const FEchoScripShopItem* Item =
  FEchoScripShopData::FindItem(Pair.Key);` — still open (at
  `:827–852`; static accessors returning pointers into
  generated tables, and `TMap::Find` returning null for an
  unknown id). #7 `EchoSaveLoader.cpp` — `for (const
  TPair<FName, int32>& Pair : Save->ScripPurchases)` ranging
  over the save's `TMap<FName, int32>` — still open (at `:841`;
  range-for over a `TMap` with a `const TPair&`). #8
  `EchoSaveLoader.cpp` — `bool bHasScripField = false;`
  declared mid-function in `LoadFromJsonString`, set inside
  the `TryGetNumberField` arm, read after the purchases block
  — **resolved as far as reading can take it**: the declaration
  is at `:1082`, set at `:1086`, read at `:1111`; there is no
  other `bHasScripField` in the function, and the derive call
  sits after `ScripPurchases` is populated. #9
  `EchoSaveLoader.cpp` — `Save->Scrip =
  DeriveScripBalance(Save);` calling a file-local
  (anonymous-namespace) helper from a member function defined
  later in the same translation unit — still open (also-watch;
  at `:1113`; the helper is defined before
  `LoadFromJsonString`, so the call resolves — the
  anonymous-namespace lookup from a `UEchoSaveLoader::`
  member-function scope). #10 `EchoSaveGame.h` /
  `EchoScripShop.h` / `EchoSaveLoader.h` — comment-only changes
  — **resolved**: no declarations moved (verified by reading
  the three headers against the sprint-43 doc's wording pins).

## 4. Consolidated ranked list — lines to check first on Hunter's laptop

Merged from sprints 19–43, de-duplicated, re-verified against the
current files. Ranked by likelihood of breaking the first compile.
This is the single first-compile list now — it supersedes
`Docs/cpp-compile-readiness-4.md` §4. Items marked RESOLVED in §3 are
not repeated here. Two changes from audit 4's list: the fall
montage hook drops to also-watch (unchanged since audit 4, same
risk as four audits ago) to make room for the second `UINTERFACE`
(#12, new surface from sprint 38), and the `FName` builder count
is corrected from nine header sites to eight (§2.1).

1. **`EchoSaveLoader.cpp:308` / `:313` — `FString(1,
   static_cast<ANSICHAR>(Buffer[0]))`.** (Sprint 19 #1.) The
   `(count, char)` `FString` constructor with an `ANSICHAR`
   widened to `TCHAR` — the single most likely first error.
   Fallback: `FString::Chr(Buffer[0])`.
2. **`EchoSaveLoader.cpp:799` — `Payload->Values.Add(Pair.Key,
   Pair.Value)`.** (Sprint 19 #2.) `FJsonObject::Values` is a
   public `TMap<FString, TSharedPtr<FJsonValue>>` in UE 5.x, so
   this should hold — but direct map writes into a JSON object
   are the unusual part. If UBT rejects it, build the object
   through `SetStringField` / `SetObjectField` instead.
3. **`EchoSoundMix.cpp` — `SoundMix->SoundClassEffects` (the
   `TArray<FSoundClassAdjuster>` member on `USoundMix`) and the
   `FSoundClassAdjuster` fields set here (`SoundClass`,
   `VolumeAdjuster`, `PitchAdjuster`), plus
   `UGameplayStatics::PushSoundMixModifier(World, SoundMix)` /
   `PopSoundMixModifier(World, SoundMix)`.** (Sprint 20 #1/#2/#3.)
   Confirm the member is public and writable at runtime, the
   field names in 5.8, whether the struct needs
   `VoiceCenterChannelVolumeAdjuster` / `bApplyToChildren` set
   explicitly or defaults hold, that the 5.8 push/pop signatures
   take the world context object first, and that popping then
   re-pushing the same mix is the way to re-apply edited
   adjusters — if the engine ignores a re-push of an
   already-pushed mix, the pop-then-push in
   `ApplyDuckingContext` is load-bearing. (Push at `:33`, pop at
   `:46`, member access at `:61` / `:73`.) The two
   `OnDuckingChanged` broadcasts on this class are NOT the
   risk they looked like in the first scan run: the member is
   the 4-param `FOnSoundMixDuckingChanged`, and both calls pass
   4 args (§1.1).
4. **The `TMap<FName, TObjectPtr<...>>` UPROPERTYs with only a forward
   declaration of the value type, and the `TObjectPtr<AEchoGameMode>`
   UPROPERTYs with only a forward declaration of the game mode.**
   (Sprint 19 #4, sprint 23 #6, sprints 37–39 #3.) The six
   `TMap` sites are unchanged: `EchoAudioDirector.h`
   (`MusicCueSounds` / `SfxSounds` / `AmbienceSounds` /
   `VoLineSounds` — `USoundBase`, at `:348` / `:354` / `:362` /
   `:372`), `EchoCinematicDirector.h`
   (`ReferencedSequenceAssets` — `ULevelSequence`, at `:230`),
   `EchoDestruction.h` (`DestructionCollections` —
   `UGeometryCollectionComponent`, at `:159`). Plain
   `TObjectPtr` UPROPERTYs with forward declarations are the
   module-wide pattern and UHT accepts them; the `TMap` value
   form is the one to watch. New since audit 4, same question
   asked three times over one type: `EchoCollectiblesJournal.h:416`,
   `EchoCollectibleAward.h:170`, and
   `EchoConversationSession.h:389` each hold a
   `TObjectPtr<AEchoGameMode>` with only `class AEchoGameMode;`
   in the header, plus `EchoQuestDirector.h:360` /
   `:352` holding `TObjectPtr<UEchoQuestJournal>` /
   `TObjectPtr<UEchoScripShop>` the same way. If UHT complains,
   add the full include to the header (`Sound/SoundBase.h`,
   `LevelSequence.h`,
   `GeometryCollection/GeometryCollectionComponent.h`,
   `EchoGameMode.h`).
5. **`EchoTimelineSightEffect.cpp` — `SightCamera->PostProcessSettings`
   members (`ColorSaturation` / `FilmGrainIntensity` /
   `VignetteIntensity` / `WhiteTemp` + the `bOverride_*` flags) and
   `SightCamera->AddOrUpdateBlendable(SightOutlineInstance)`
   (at `:244`).** (Sprint 19 #6.) The member names are the thing
   to verify against `PostProcessSettings` in 5.8; the blendable
   must be a `UMaterialInterface`.
6. **`EchoCinematicDirector.cpp:238` —
   `ULevelSequencePlayer::CreateLevelSequencePlayer(this,
   SequenceAsset, Settings, SequenceActor)` and the
   `FMovieSceneSequencePlaybackSettings` fields (`bAutoPlay`,
   `PlayRate`, `bDisableMovementInput`, `bDisableLookAtInput`,
   `bHidePlayer`, `bHideHud`).** (Sprint 19 #7.) Argument order
   and field names to confirm in 5.8.
7. **The `FName(*FString::Printf(...))` inline builders with
   `.ToLower()` on a temporary.** (Sprints 23 #1, 24 #1, 26 #1,
   28 #1, 30 — two new sites, 37 #7, 40 #5, 41.) Eight header
   sites, corrected from nine (§2.1): `EchoDialogueData.h:116`
   (`GetVoLineId`, no `ToLower()` — `FName(*FString::Printf(
   TEXT("%s.%d"), *BeatId.ToString(), InChoiceIndex))`),
   `EchoQuestData.h:148` (`GetHistoricCompleteFlag`),
   `EchoHistoricData.h:136` / `:148` (`GetHistoricOpenFlag` /
   `GetHistoricCompleteFlag`),
   `EchoAnchorChapterData.h:205` / `:218` (`GetAnchorOpenFlag` /
   `GetAnchorCompleteFlag`), and `EchoHubData.h:255` / `:266`
   (`GetRiversOpenFlag` / `GetRiversCompleteFlag`, the same
   `FName(*FString::Printf(
   TEXT("rivers_%s_open"), *ChapterId.ToString().ToLower()))`
   shape). The construction itself is sound (`FString::Printf`
   returns a value, `FName(const TCHAR*)` copies it into the
   name table, the temporary lives to the end of the full
   expression), and calling the non-const `ToLower()` on an
   rvalue is legal C++ — the only way this breaks is if UE
   5.8's `FString::ToLower` is lvalue-ref-qualified, which it
   is not in 5.x as far as can be checked from this VM. The
   `.cpp` forms of the same construction
   (`EchoAnchorDirector.cpp:212` / `:283` / `:286`,
   `TimeTravelManager.cpp:68`, `EchoDestruction.cpp:21` / `:54`,
   `EchoCollectiblesJournal.cpp:385` / `:389` / `:402` / `:403`,
   `EchoTimelineSightEffect.cpp:479`) use named locals or no
   `ToLower()` and are unambiguously fine — the four
   collectibles-journal sites and the sight-effect site are new
   since audit 4, and all four journal sites build the lower
   string into a named local first. If UBT rejects the header
   forms, build the name in the `.cpp` instead (or in a named
   local first).
8. **Static `TArray` / `TSet` / `TMap` initializer lists.**
   (Sprints 7 #1/#2, 9 #4, 20 #6, 21 #5, 24 #2, 25 #9, 26 #2,
   27 #2, 28 #2/#9, 30 #2, 36 #8, 40 #3, 42 #2, 43 #2.) One
   shared assumption in 104 matching lines across 45 files
   (up from "30+ places" in audit 4):
   `EchoGameMode.cpp:780` (`CheckpointBeats`, `TSet`),
   `EchoSaveGame.cpp:100` / `:109` (`FarQuests` /
   `DoubleTrustQuests`), the seven order tables
   (`EchoQuestData.cpp:19`, `EchoHistoricData.cpp:20`,
   `EchoTrialsData.cpp:23`, `EchoAnchorChapterData.cpp:23`,
   `EchoHubData.cpp:25` / `:57` / `:82`,
   `EchoCampaignData.cpp:23` / `:61` / `:93`,
   `EchoIntroData.cpp:22`), the four `RigChapters` lists
   (`EchoAnchorDirector.cpp:122`,
   `EchoAnchorChapterDirector.cpp:577`,
   `TimeTravelManager.cpp:343`, `EchoHubDirector.cpp:724`), the
   erased-quest and beat-requirement lists
   (`EchoTimelineTypes.cpp`), the ripple-erasure statics
   (`EchoRippleErasureData.cpp:16–19`), the quest journal's
   `DoubleTrustQuests` (`EchoQuestJournal.cpp:314`), the scrip
   shop data's static `TArray` built from a builder call, the
   namespace-scope `PythonIntObjectFields`
   (`EchoSaveLoader.cpp:147`), and the `UPROPERTY` member-init
   form (`EchoDestruction.h:193`, `RippleLabels`).
   `TArray`/`TSet` have `initializer_list` constructors, so this
   should hold — but if it does not, it breaks everywhere at
   once. The safe shape is already in the module: the anchor
   director's `BuildAnchorOrder` builds its list with plain
   `Add` calls, the hub data's three order lists use the
   explicit `FName(TEXT(...))` form per element, and the game
   mode's `IsAutosaveCheckpointBeat` could switch to `Add` calls
   the same way.
9. **`TArray` / single `USTRUCT` returned by value from
   `UFUNCTION(BlueprintCallable, BlueprintPure)`.** (Sprints 23
   #3, 24 #4, 25 #10, 36 #1/#2, 37 #1/#2, 42 #4.) Now four
   classes ask the question, not one:
   `EchoDialogueDirector.h:177` (`GetAvailableChoices`,
   `TArray<FEchoDialogueChoice>` — the first `TArray<USTRUCT>`
   return in the module; the HUD's copy at
   `EchoHUD.cpp:532`, header `EchoHUD.h:270`),
   `EchoQuestDirector.h:207` (`GetAvailableQuests`,
   `TArray<FName>`), `EchoQuestJournal.h:281` / `:288` / `:293` /
   `:302` (`GetJournalRows` and the three filtered getters,
   `TArray<FEchoQuestJournalRow>` — a struct with a nested
   `TArray<FEchoQuestJournalStage>`) and `:316` (`GetQuestRow`,
   a single struct carrying two `TArray` members),
   `EchoCollectiblesJournal.h:305` / `:310` / `:315` / `:321`
   (the four `TArray<FEchoCollectibleRow>` getters — a struct
   with a nested `TArray<FEchoCollectibleLine>`) and `:326`
   (`GetCollectibleRow`, a single struct carrying five `TArray`
   members), `EchoScripShop.h:235` (`GetShopRows`,
   `TArray<FEchoScripShopRow>` — scalars + `FString`s only, no
   nested arrays, the easiest case), and `EchoHUD.cpp`
   (`GetKnownAnchors` / `GetAvailableAnchors` /
   `GetTravelledAnchors`, `TArray<FName>`, at `:559` / `:564` /
   `:569`). A `TArray` return by value should hold; the
   `USTRUCT`-array form with a nested array inside the returned
   struct is the one to watch.
10. **`static UFUNCTION(BlueprintCallable, BlueprintPure)`.**
    (Sprints 21 #9/#10, 23 #5, 25 #4, 26 #6, 28 #6.)
    `GetTrustGateThreshold` (save game, `EchoSaveGame.h:238`),
    `IsAutosaveCheckpointBeat` (game mode,
    `EchoGameMode.h:154`), `GetEffectiveTimedSeconds`
    (dialogue director — takes an `EEchoDifficultyMode`, which
    is `UENUM(BlueprintType)`, at `EchoDialogueDirector.h:192`),
    `GetReturnChapter` / `GetReturnMap` (anchor, historic, and
    anchor-chapter directors — `FName` returns, at
    `EchoAnchorDirector.h:236` / `:241`,
    `EchoHistoricDirector.h:407` / `:412`, and
    `EchoAnchorChapterDirector.h:460` / `:465`). Static
    `UFUNCTION`s are used across the module; confirm UHT picks
    each one up the same way. No new static `UFUNCTION` was
    added in sprints 35–43 (the new static accessors —
    `FindItem`, `FindCollectible`, `FindBeat`,
    `GetErasedConversationsForRipple` — are plain statics, not
    `UFUNCTION`s).
11. **Out-ref params on `UFUNCTION`s.** (Sprints 4 #7, 6 #6, 12 #8,
    40 #7, 42 #6.) `EchoSaveLoader.h` — static `UFUNCTION`s with
    `bool& bOutSuccess` + `FString& OutError` alongside a return
    value (at `:54` / `:66`); `EchoCharacter.h` —
    `FindMantleTarget(FVector& OutStandLocation, float&
    OutLedgeHeight)` (at `:149`); `EchoGameMode.h` —
    `GetChapterEntry(FName, FEchoChapterEntry& OutEntry)` (at
    `:865`); and new since audit 4 — `EchoSaveGame.h:177`
    `SpendScrip(int32 Amount, FString& OutReason)` (a non-const
    reference out-parameter without an explicit `UPARAM(ref)`
    annotation). UHT should generate out pins for these; if it
    complains, mark the params `UPARAM(ref)` or drop the
    `UFUNCTION`.
12. **`EchoCollectibleInteractable.h` — the second `UINTERFACE`
    in the module, and the two `Execute_` call sites.**
    (Sprint 38 #7/#8/#9, sprint 41 #4/#5.) A second
    `UINTERFACE(MinimalAPI, BlueprintType)` (at `:38`), with a
    single `BlueprintNativeEvent` returning `FName`, called via
    `IEchoCollectibleInteractable::Execute_GetCollectibleId`
    from `EchoInteractionComponent.cpp:117` and
    `EchoTimelineSightEffect.cpp:661`, after
    `Implements<UEchoCollectibleInteractable>()` checks at
    `:115` and `:653`. The interactable interface is the proven
    pattern, but confirm a second `UINTERFACE` in the same
    module generates cleanly, that `Execute_GetCollectibleId`
    resolves for a Blueprint implementer (the
    `BlueprintNativeEvent` return-by-value shape is the prompt
    getter's shape on `IEchoInteractable`), and that the
    `Implements` template resolves for the second interface on
    the same pointer.

Also watch (one notch below the twelve): the `CreateDefaultSubobject`
cluster for plain `UObject` subobjects — still 12 sites
(`UEchoFailStateListener` + `UEchoAudioDirector` on the game mode,
`UEchoLevelLoader` on the manager, `UEchoToolEffects` on the
encounter director, `UEchoConvoyChase` + the four state machines +
`UEchoDestruction` on the set-piece director, `UEchoSoundMix` on
the audio director, `UEchoPaperTearRipple` on the destruction hook)
— the same shape in twelve places, so it compiles or breaks
everywhere at once; the `NewObject` cluster is the same shape one
notch down (three back-to-back `NewObject` calls on the game mode
at `EchoGameMode.cpp:86` / `:100` / `:115`, two on the quest
director at `EchoQuestDirector.cpp:46` / `:59` — the two-argument
(Outer, Name) form, five times over); the hub director's `TSet`
`operator==` (`Save->EndingLensesEarned == EarnedSet`,
`EchoHubDirector.cpp:837` — sprint 30 #1, the unverified API half
of the lens write; if UBT rejects it, compare `Num()` +
`Contains` per element instead); the campaign director's
`GetCampaignBeats().Last()` JE.9 test
(`EchoCampaignDirector.cpp:156` — sprint 31 #1, the generator
asserts 214, so the table cannot be empty as generated); the
intro director's `intro_complete` write sitting before the
stale-forward check (`EchoIntroDirector.cpp:704–707` — §1.3, the
stale path is unreachable from the only caller); the new delegate
shapes (12 new delegates — the first five-param delegate
(`FOnConversationLine`, sprint 39 #3), the first two-`FName`
delegate (`FOnSightRevealCancelled`, sprint 41 #1), nine
four-param delegates with an `FString` in total, three
three-param delegates with two `int32`, one with an
`ETimelineState`, two with two `FName`s and an `FString`, one
zero-parameter delegate — all broadcast-arity-verified, §1.4);
the pointer returns into the static generated tables (§1.5); the
eleven generated data headers with plain structs and no
`.generated.h` include (sprints 9 #11, 25 #12, 26 #12, 27 #9,
28 #14) plus the twelfth data header with no `USTRUCT` at all
(`EchoRippleErasureData.h`, sprint 40 #1 — UHT must skip a
header whose only struct has no `GENERATED_BODY`); the `double
SessionPlaytimeStartSeconds` plain member (`EchoGameMode.h:878`)
and the `private:` after `protected:` layout (`:867` / `:872`);
`EchoToolEffects.cpp:127` `SpawnSystemAtLocation` with 9 arguments
(verified against the documented 5.8 order — kept here because a
nine-argument call is one typo from a different overload);
`EchoStateMachines.h` — `UFUNCTION` virtual methods overridden in
subclasses *without* re-marking `UFUNCTION`; `VoAudio->IsPlaying()`
(`EchoAudioDirector.cpp:254`); the `\u2014` escapes (1,876 across
the eleven generated data files — dialogue 244, quest 297,
anchor-director-data 39, historic 496, trials 199,
anchor-chapter 70, hub 195, campaign 15, intro 6, epilogue 39,
collectibles 276, all `\u2014`, zero raw non-ASCII bytes in code
lines of the generated files) and the literal em dashes in
`Printf` format strings (now in the hub, campaign, intro, and
epilogue progress texts too) and in `EchoAnchorData.cpp` string
literals (one shared UTF-8 source assumption); `HAL/PlatformTime.h`
+ `FPlatformTime::Seconds()` (`EchoGameMode.cpp:29`, calls at
`:752` / `:769`); the `static_cast<float>` double-to-float
narrowing at `:763`; `RecordSessionPlaytime()` called from
`SaveToSlot` (`:1028`) and `WritePythonSaveToSlot` (`:1326`);
`FName == TEXT(...)` in `GetTrustGateThreshold`
(`EchoSaveGame.cpp:137` / `:141`); `SaveToSlot(TEXT("autosave"))`
with the default `UserIndex = 0` (`EchoGameMode.cpp:804`); the
save-delete watch items (sprint 33 #1/#3/#4/#5/#7 — `Delete`
overloads, `DeleteGameInSlot` return, `DoesSaveGameExist`
scope, `SidecarPath + Suffix`, `OnSlotDeleted` signature); and
the `TMap<TObjectPtr<ULightComponent>, float>` private member on
the audio director (sprint 17 #9); the empty generated award
table (sprint 38 #1/#2 — a `TMap` built with zero `Add` calls,
`FindAwardedCollectible` returning `const FName*` into it);
the nested switch in the ripple-erasure data (sprint 40 #2);
`FString::Join` over a `TArray<FString>` (sprint 35 #3,
`EchoEpilogueDirector.cpp:483`); the `bIntValues` default
parameter and five-argument recurse in the save loader's
serializer (sprint 43 #3/#4, `EchoSaveLoader.cpp:412` / `:451` /
`:540` / `:581`); the const-through-`TObjectPtr` cluster (the
award's `IsCollectibleFound` calling the non-const journal
getter, the session's const getters calling the non-const
journal getter, the HUD's const getters calling the non-const
game-mode getters through `CachedGameMode`); and the
`EchoEnemy.h` / `EchoEnemy.cpp` fall montage hook (audit-4 §4
#12, demoted here — `Montage_Play` at `EchoEnemy.cpp:179`,
`AddDynamic` / `RemoveDynamic` at `:187` / `:208`, unchanged
since audit 4); and the generated data files are now twelve, not
eleven — the ripple-erasure table joins them
(`EchoRippleErasureData`, 19 non-empty pairs; the beat-award
table is `EchoCollectibleAwardData`, 0 rows; the collectibles
table is `EchoCollectiblesData`, 276 `\u2014` escapes).

## 5. Per-file findings table

73 headers / 73 sources. "Fwd" = forward-declared types in that
header (the module-wide pattern — see §4 #4 for the `TMap` subset
that is actually risky). "New" = added in sprints 35–43.
"Changed" = touched by sprints 35–43. Everything not listed here
was re-scanned clean by the mechanical pass and is unchanged since
audit 4 (its §5 table still stands for those files). "Fixed" =
changed in this sprint.

| File | Fwd | Findings |
|---|---|---|
| EchoEpilogueData.h/.cpp | 0 | New (sprint 35). GENERATED table: 6 beats, 6 triggers, 2 dialogue options, 2 face variants, 40 library lines, 6 anchor lines, 40 historic-save flags, 39 `\u2014` escapes (the sprint-35 doc pinned 38 — corrected in §2.2). |
| EchoEpilogueDirector.h/.cpp | 3 | New (sprint 35). 4 delegates (§1.4); `FString::Join` (also-watch); `BeatIndex > 0` resume test (watch); `intro_complete`-style ordering nit does not apply (no flag write at all); JE.9 fires `OnCampaignCompleted` through the campaign forward (§1.3). |
| EchoQuestJournal.h/.cpp | 0 | New (sprint 36). Read-only viewer: 97 rows in QUESTS order, `TArray<FEchoQuestJournalRow>` + single-row returns (§4 #9), `DoubleTrustQuests` static `TSet` (§4 #8), enum default member initializer (watch). |
| EchoCollectiblesData.h/.cpp | 0 | New (sprint 37). GENERATED table: 273 collectibles in journal order, 276 `\u2014` escapes. |
| EchoCollectiblesJournal.h/.cpp | 2 | New (sprint 37). Read-only viewer: 273 rows, `TArray<FEchoCollectibleRow>` + single-row returns (§4 #9), `TObjectPtr<AEchoGameMode>` forward-declared (§4 #4), braced-list `GetCollectibleTypes()` return, `Left(5)` / `Printf` / `StateToString` / `StateFromString` constructions, four new `FName(*Printf)` `.cpp` sites (§4 #7). |
| EchoCollectibleAwardData.h/.cpp | 0 | New (sprint 38). GENERATED table: 0 rows — the first empty generated table; `FindAwardedCollectible` returns `const FName*` into it (also-watch). |
| EchoCollectibleAward.h/.cpp | 3 | New (sprint 38). The one writer of collectible found flags; `TObjectPtr<AEchoGameMode>` forward-declared (§4 #4); `switch` with `default:` arm; const `IsCollectibleFound` through the non-const journal getter (also-watch). |
| EchoCollectibleInteractable.h | 0 | New (sprint 38). Second `UINTERFACE` in the module (§4 #12). |
| EchoConversationSession.h/.cpp | 3 | New (sprint 39). 4 delegates incl. the first five-param delegate (§1.4); `TObjectPtr<AEchoGameMode>` forward-declared (§4 #4); plain `FEchoCollectibleSpec CurrentSpec` member; `GameMode->GetWorld()` (first through a game-mode pointer); erased-first refusal via `FindErasedEntry` (sprint 40). |
| EchoRippleErasureData.h/.cpp | 0 | New (sprint 40). GENERATED table: 19 non-empty pairs, 11 erasable hub conversations; no `UCLASS` / `USTRUCT` in the header (also-watch); nested switch (also-watch); function-local static `TArray` lists returned by `const&`. |
| EchoScripShopData.h/.cpp | 0 | New (sprint 42). GENERATED catalog: 6 items; `IsOneTime()` inline `FName == TEXT` (§4 #7-adjacent); static `TArray` built from a builder call (§4 #8). |
| EchoScripShop.h/.cpp | 2 | New (sprint 42). 1 delegate; `TArray<FEchoScripShopRow>` return (§4 #9); `FindOrAdd(ItemId) += 1` (also-watch); `SpendScrip` the one writer of scrip out. |
| EchoGameMode.h/.cpp | 24 | Changed. **Verified:** eight forwards + award call + autosave last (§2.4). `CheckpointBeats` static `TSet` now at `:780` (§4 #8). `double` member now at `:878`, `protected:` `:867` / `private:` `:872` (also-watch). `ResetSessionPlaytimeClock()` on all five `CurrentSave` paths (resolved, §3 sprint 21 #7). Three `NewObject` creations in `BeginPlay` in dependency order (§1.7). `DeleteSaveSlot` + `DeleteGameInSlot` / `DoesSaveGameExist` (sprint 33 watch items). `GetScripShop` / `BuyScripItem` forwards (sprint 42). |
| EchoHUD.h/.cpp | 20 | Changed. Binds the epilogue (4), conversation (4), shop (1), and collectibles-journal (1) delegates in `BindWorldActors` (§1.4); `TArray<FName>` progress getters (§4 #9); `GetScripShop` / `BuyScripItem` + shop rows (§4 #9/#11); `if`-initializer getters through `CachedGameMode` (also-watch). 72 `AddDynamic` / `RemoveDynamic` sites total, all matched. |
| EchoSaveGame.h/.cpp | 0 | Changed. Five `TSet<FName>` + four `TMap` UPROPERTYs (audit-19 #10, still open — `ScripPurchases` joined in sprint 42). `SpendScrip` with `FString& OutReason` (§4 #11). `SlotName` empty-means-fresh comment (sprint 33, resolved). |
| EchoSaveLoader.h/.cpp | 1 | Changed. `DeleteFile` + `HAL/FileManager.h` include (sprint 33 #2 resolved, #1 still a watch). Out-ref `UFUNCTION` params (§4 #11). The sprint-43 bare-int serializer (§1.6, §2.5). `DeriveScripBalance` with clamps (§2.5). |
| EchoQuestDirector.h/.cpp | 4 | Changed. Owns the quest journal (`NewObject` at `:46`) and the scrip shop (`NewObject` at `:59`) in `BeginPlay` (§1.7); `TObjectPtr` members with forward declarations (§4 #4); `GetQuestStageIndex` / `GetSaveGame` public wrappers for the journal. |
| EchoInteractionComponent.cpp | 1 | Changed. Second-interface check + `Execute_GetCollectibleId` (§4 #12). |
| EchoTimelineSightEffect.h/.cpp | 5 | Changed. Two new delegates (§1.4); `RevealHoldTarget`; `FindEchoGameMode`; the hold completion calling the award path (`:792`); `Implements` + `Execute_` (§4 #12). Post-process members + blendable (§4 #5, unchanged). |
| EchoCharacter.h/.cpp | 7 | Changed. Sight-reveal-hold progress forwards (`:514` / `:519`); `FindMantleTarget` out-refs (§4 #11, unchanged). |
| TimeTravelManager.h/.cpp | 3 | Changed. `ErasedConversationsForShift` + the `ErasedLog` write alongside the erased quests (sprint 40); `RigChapters` list now at `:343`; the five-verb shift log line (resolved, §3 sprint 40 #6). |
| ECHO.Build.cs | — | Clean. Modules unchanged since audit 2: Core, CoreUObject, Engine, InputCore, EnhancedInput, GameplayTasks, AIModule, UMG, Json, Niagara, LevelSequence, MovieScene, GeometryCollectionEngine. The new directors, journals, shop, and session need no new module. |
| ECHO.uproject / Config/DefaultEngine.ini | — | Clean. Engine 5.8, module `ECHO` Runtime/Default. `GameInstanceClass=/Script/ECHO.EchoGameInstance` set (sprint 14). `GlobalDefaultGameMode` still the template Blueprint until after a successful compile + PIE movement test (deliberate). |

## 6. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD` — including the
  dialogue-choice, quest-tracker, anchor-list, historic-progress,
  trials-progress, anchor-chapter-progress, hub-progress,
  intro-progress, epilogue-progress, and campaign-progress panels
  — `WBP_SaveMenu`, `WBP_DialogueChoice`, `WBP_PauseMenu`,
  `WBP_Journal`, the loading screen) — designer/laptop steps;
  the C++ code-behind is done (sprints 11, 13, 23–32, 35–42) and
  `ShowSaveMenu` / `ShowPauseMenu` return false until the widget
  classes are assigned on a game-mode Blueprint child.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded. `PlayVoLine` broadcasts the line id when no sound
  is assigned; the `VoLineSounds` map is empty by default.
  Conversations add no VO ids: `audio.py` has no conversation VO
  lines, so the 246 conversation lines are subtitle-only by
  data, not by omission.
- The asset list for Hunter's laptop: `M_SightOutline`
  (post-process material, stencil 1, `"SightIntensity"` scalar),
  `P_Smoke` (Cascade particle system, ~20 s, ~800 cm), `NS_Smoke`
  (Niagara system), `M_EnemyFall` (fall montage —
  `AEchoEnemy::FallMontage`, null until assigned), the 29 MRQ
  preset assets, the 4 `LevelSequence` assets, the SoundMix asset
  (`M_ECHO_Mix`), geometry-collection assets (StationPlatform 40
  pieces, station roof, ElevatedTrack, Chicago flat door panel,
  lab door panel), `BP_Convoy` / `BP_RamCar` / helicopter meshes,
  the four tool `.ogg` files (`S_FlareIgnition` /
  `S_FlareBurnLoop` / `S_SmokePop` / `S_SmokeHiss` — the
  `SFX_EVENTS` entries exist since sprint 18, the files are still
  to pull), `M_RippleTear`, `NS_RotorWash`, and the 108 sourced
  Poly Haven assets + their Material Instances.
- A proper fall animation/montage beyond the hook (the hook is
  done; the montage asset is not).
- Mechanical item effects: the shop deducts scrip and records the
  purchase, but no mechanical effect is applied — the Python
  effects are prose only and there is no player-health or
  safehouse-upgrade system in Python or C++ to apply one to.
  The deduction + the record IS the effect today; whether items
  should do anything mechanical is a design decision for Hunter,
  not a missing wiring step.
- New Game+ (`epilogue.py new_game_plus` / `game_state.py
  start_new_game_plus`): the carry-over list lives in Python and
  no C++ starts a NG+ run yet — level code does, through the save.
- The final ripple itself (J19.4, `handoff_miami_to_epilogue`):
  UNRESOLVED (design doc Q1). The epilogue director names it and
  exposes its flag; playing it is the time-travel manager's /
  campaign director's job once Hunter decides it.
- Every chapter type now has a C++ director (intro / trial / Josh
  / historic / trials / anchor-chapter / hub / campaign /
  epilogue, plus the dialogue, quest, and anchor directors that
  serve them), and the read side is now built too (quest journal,
  collectibles journal, collection path, conversation session,
  scrip shop). What remains unbuilt in C++ is the play layer
  underneath them, not another director: the UMG widget layouts,
  the vehicle / weapon / spider / elevator assets, and the
  recorded VO.

## 7. First-compile steps for the laptop

1. Pull all 125 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on Hunter's
   go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list in §4 top-down — start with §4 #1
   (`FString(1, ANSICHAR)`) and #2 (`Payload->Values.Add`), then
   the SoundMix member/fields (#3), then the `TMap` UPROPERTYs
   and the three `TObjectPtr<AEchoGameMode>` members (#4), then
   the sight post-process members (#5) and the sequence-player
   call (#6), then the `FName` builders (#7 — eight header
   sites, corrected from nine), then the static initializer
   lists (#8 — now 104 lines across 45 files), then the
   `TArray<USTRUCT>` returns (#9 — now four classes), then the
   static `UFUNCTION`s (#10) and the out-ref params (#11 —
   now including `SpendScrip`), then the second `UINTERFACE`
   (#12 — new since audit 4).
   The autosave ordering (§2.4) should already compile — it is
   moved calls, not new API — but verify the behaviour it fixes:
   clear a trial checkpoint beat and confirm the autosave slot
   holds the post-beat `TrialProgress`.
4. If UBT reports a missing module, enable the plugin first
   (Niagara and Geometry Collection are already enabled in the
   `.uproject`; LevelSequence/MovieScene ship with Sequencer).
5. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays the
   fallback until then).
6. PIE-test the autosave fix (§2.4): load a save at S0, complete
   Trial 1 through B12 — the autosave slot must hold
   `TrialProgress["T1"]` = 12 (not 11) and the
   `trials_2_3_open` flag. Complete T2B.12 — the autosave must
   hold `TrialProgress["T2"]` = 20 (T2B.12 is the 20th beat of
   the 30-beat T2 chain in table order; the pre-fix autosave
   read 19). Then PIE-test the hub lens write (a hub beat that
   earns a lens must show it in the autosave slot), the intro
   flag (the S04 autosave slot must hold `intro_complete`), and
   every flow in the sprint docs' "Still needs the laptop"
   sections and all 520 QA cases in `Docs/qa-playtest.md` (all NOT RUN).
7. PIE-test the sprint 35–43 surfaces: the epilogue walk JE.4–JE.9
   with `OnCampaignCompleted` firing on JE.9 and no second
   completion event; the quest journal's 97 rows and the
   collectibles journal's 273 rows on a sample save; the award
   path (a found Echo writes the flag, then the journal
   announces); a conversation walked to completion (the
   `talked_<id>` flag lands through the award path); the sight
   hold (3 s awards, release cancels); the shop (a 40-scrip
   balance cannot buy the 120-scrip radio battery; 200 scrip
   buys the extra cot once and the second buy is refused
   without double-charging); and the scrip round-trip (a save
   with two bandages bought reads scrip 40 = 70 earned − 30
   spent, and the checksum verifies with bare-int counts).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany
content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No
push (no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
