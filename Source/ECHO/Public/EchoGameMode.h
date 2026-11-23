// Game mode for ECHO (Unreal 5.8).
//
// Owns the session: which campaign is loaded, which chapter and
// timeline state the player is in, and the save slot. The timeline
// state machine itself is the S0..S5 order from timeline.py; the
// actual SHIFT (validation, ripple recording, headache) lives in
// ATimeTravelManager — the game mode only applies a state once the
// manager has approved it.
//
// Save flow (mirrors game_state.py):
//   BeginPlay -> try the default slot; nothing there -> fresh game.
//   SaveToSlot / LoadSaveFromSlot -> UGameplayStatics slot functions.
//   A save with a version NEWER than this build is refused (logged,
//   fresh game started) — the Python's tolerant-load rule: never
//   crash the game on a bad save, just say so.
// Playtime accrues from the session clock on save (ECHO-CODE-21):
// RecordSessionPlaytime() adds the real time since the session
// started (or was last recorded) into the save — mirroring the
// Python's record_playtime() on save — and SaveToSlot calls it
// before writing, so a saved slot's label reflects real playtime.
// The clock is real time (FPlatformTime::Seconds), so time spent
// in a paused menu still counts; the old per-tick accrual stopped
// while paused and is gone. A crash still loses everything since
// the last save either way — the accrual only matters when a save
// is actually written.
//
// Fail state (ECHO-CODE-7): the game mode owns the
// UEchoFailStateListener component, which binds to every encounter
// director's OnEncounterFailed and replays the checkpoint beat.
// Being seen resets the beat, never a death — see
// Docs/cpp-failstate.md.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/GameModeBase.h"
#include "EchoScripShop.h"
#include "EchoSettings.h"
#include "EchoTimelineTypes.h"
#include "EchoGameMode.generated.h"

class AEchoCharacter;
class AEchoAnchorChapterDirector;
class AEchoCampaignDirector;
class AEchoEpilogueDirector;
class AEchoHubDirector;
class AEchoIntroDirector;
class AEchoAnchorDirector;
class AEchoRescueDirector;
class AEchoCinematicDirector;
class AEchoDialogueDirector;
class AEchoSetPieceDirector;
class AEchoQuestDirector;
class AEchoHistoricDirector;
class AEchoTrialsDirector;
class ATimeTravelManager;
class UEchoAudioDirector;
class UEchoTTSEngine;
class UEchoCollectibleAward;
class UEchoCollectiblesJournal;
class UEchoConversationSession;
class UEchoFailStateListener;
class UEchoPauseMenu;
class UEchoQuestJournal;
class UEchoScripShop;
class UEchoSaveGame;
class UEchoSaveMenu;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnTimelineStateChanged, ETimelineState, OldState, ETimelineState, NewState);

UCLASS()
class ECHO_API AEchoGameMode : public AGameModeBase
{
	GENERATED_BODY()

public:
	AEchoGameMode();

	virtual void BeginPlay() override;
	virtual void Tick(float DeltaTime) override;

	// -- Save slots (game_state.py SAVE_SLOTS) -------------------------
	// Slot names: "slot_1", "slot_2", "slot_3", "autosave", "quick".
	// The quick slot is separate from the manual slots, so a
	// quick-save never overwrites a named save the player cares about.

	// Load a slot into CurrentSave. Missing / corrupt / newer-version
	// -> returns false and CurrentSave is a fresh game.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool LoadSaveFromSlot(const FString& SlotName, int32 UserIndex = 0);

	// Write CurrentSave into a slot. Updates the slot label first.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool SaveToSlot(const FString& SlotName, int32 UserIndex = 0);

	// Quick-save to the dedicated quick slot.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool QuickSave(int32 UserIndex = 0);

	// Quick-load from the dedicated quick slot.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool QuickLoad(int32 UserIndex = 0);

	// Delete a save slot, both formats (ECHO-CODE-33): the
	// USaveGame slot (UGameplayStatics::DeleteGameInSlot) AND
	// the JSON sidecar in the Saved dir (UEchoSaveLoader::
	// DeleteFile), plus the sidecar's .bak / .bak1 / .bak2
	// backups when a Python-written slot left them. A slot
	// that never existed counts as deleted in both formats,
	// so deleting an empty slot succeeds. Two refusals: an
	// unknown slot name (never delete a made-up slot), and the
	// slot CurrentSave was loaded from or last saved to
	// (CurrentSave->SlotName — a fresh game has an empty
	// SlotName, so it refuses nothing). Deleting the loaded
	// slot would strand the session with no file to autosave
	// back to; load or save to another slot first. The save
	// menu calls this and refreshes its list afterwards.
	// Returns false on any refusal or when either format
	// survives the delete.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool DeleteSaveSlot(const FString& SlotName, int32 UserIndex = 0);

	// Accrue this session's elapsed playtime into CurrentSave
	// (ECHO-CODE-21): the real time since the session clock
	// started (or was last recorded), added through
	// UEchoSaveGame::AddPlaytime — the C++ mirror of
	// game_state.py record_playtime, so the same rules apply
	// (negative input ignored, total never goes backwards).
	// Restarts the clock, so no session minute is ever counted
	// twice; a second call at once accrues ~0. No-op with no
	// save loaded. SaveToSlot and WritePythonSaveToSlot call
	// this before writing, so a saved slot's label reflects
	// real playtime; the clock resets whenever a save is loaded
	// or a new game starts.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	void RecordSessionPlaytime();

	// -- Autosave checkpoints (ECHO-CODE-21) -------------------------
	// The checkpoint beats are game_state.py
	// AUTOSAVE_CHECKPOINTS + AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY +
	// AUTOSAVE_CHECKPOINTS_RIVERS, copied verbatim into
	// IsAutosaveCheckpointBeat: one per handoff (S04, B12,
	// T2B.12, T3B.12, T4B.7, T5B.7, T6B.7, T7B.7, J17.4, J19.4),
	// one per Trials 4-7 entry beat (T4B.1, T5B.1, T6B.1,
	// T7B.1 — the gap this sprint closes: before it, a player
	// who quit mid-trial resumed at ch. 6c, T3B.12), and one
	// per Rivers interlude return beat (RV1B.7 .. RV7B.8). The
	// autosave writes the "autosave" slot through SaveToSlot —
	// the same tolerant contract as any save (USaveGame slot +
	// JSON sidecar; a JSON write failure is a warning, not a
	// failed save). No beat content or story changes here —
	// only where autosaves fire.

	// True when BeatId is an autosave checkpoint beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	static bool IsAutosaveCheckpointBeat(FName BeatId);

	// Write the autosave slot when BeatId is a checkpoint beat;
	// false when it is not (nothing is written) or the save
	// itself failed. Directors call this on beat completion —
	// or call OnBeatCompleted, which does the marking too.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool TriggerAutosaveForBeat(FName BeatId);

	// The beat-completion hook for C++ directors (ECHO-CODE-21):
	// mark BeatId complete on CurrentSave, then trigger the
	// autosave check for it. No-op with no save loaded. This is
	// the one place a director reports a finished beat to the
	// save — the encounter director's MarkBeatComplete only
	// clears its own encounter state and does not touch the
	// save, so a director that completes a beat through the
	// encounter director alone never autosaves.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	void OnBeatCompleted(FName BeatId);

	// Adopt a save loaded from outside the USaveGame slots (the
	// save menu's UEchoSaveLoader path): make it the CurrentSave
	// and persist it to the USaveGame slot of the same name, so
	// the JSON file and the USaveGame slot agree afterwards.
	// Returns false on a null save (nothing is adopted).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool AdoptLoadedSave(UEchoSaveGame* LoadedSave, const FString& SlotName, int32 UserIndex = 0);

	// Start over: fresh save in the default slot.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Game")
	void StartNewGame();

	// -- Chapter / timeline state ----------------------------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	ETimelineState GetTimelineState() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	FName GetCurrentChapter() const;

	// True while any placed encounter director is in its Active
	// state (ECHO-CODE-3, headache recovery): the player is "in
	// danger" while a fight is live, and the headache meter does
	// not recover then. No directors placed, or none active, means
	// the player is out of danger.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	bool IsInDanger() const;

	// True while the player character is holding Timeline Sight
	// (ECHO-CODE-3, headache recovery): the meter does not recover
	// while the sight is draining it. False with no player pawn.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	bool IsTimelineSightActive() const;

	// Set the chapter (validated against the chapter order; unknown
	// chapters are rejected, never crash). Does NOT change the
	// timeline state — chapter and state move together through the
	// chapter map, and ApplyTimelineState is the state side.
	// A real chapter change also resets the headache meter to 0
	// (ECHO-CODE-3): a new chapter is a rest point. Setting the
	// same chapter again does not reset it.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Game")
	void SetChapter(FName Chapter);

	// Apply a new timeline state. Called by ATimeTravelManager AFTER
	// it validates the shift; direct calls from anywhere else are a
	// bug (the manager is the gate). Broadcasts OnTimelineStateChanged.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Game")
	void ApplyTimelineState(ETimelineState NewState);

	// The save this session is playing on. Never null after BeginPlay.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Save")
	TObjectPtr<UEchoSaveGame> CurrentSave = nullptr;

	// Slot loaded at BeginPlay when one exists.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Save")
	FString DefaultSaveSlot = TEXT("slot_1");

	// Fired whenever the timeline state actually changes.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Game")
	FOnTimelineStateChanged OnTimelineStateChanged;

	// Headache recovery rate, per second (ECHO-CODE-3). A design
	// value — the Python directors define no recovery rate, and
	// sprint 6 left the meter with no way down at all. 1/s means a
	// full meter takes 100 s of calm play to clear; Timeline Sight
	// drains at 2/s and a shift costs +10, so the meter still
	// bites when it is used hard. Tune it in the editor. Recovery
	// pauses while Timeline Sight is held or an encounter is
	// active, and the meter resets fully on a chapter change
	// (see Tick / SetChapter).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Game")
	float HeadacheRecoveryRate = 1.0f;

	// The fail-state listener (ECHO-CODE-7): binds to every
	// encounter director's OnEncounterFailed and replays the
	// checkpoint beat on a failed encounter. Created with the game
	// mode, so it exists before any level's BeginPlay runs. Read
	// FailCount / LastFailedEncounterId on it for the HUD.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<UEchoFailStateListener> FailStateListener = nullptr;

	// The audio director (ECHO-CODE-17): the one place that
	// plays music, SFX, and ambience, and drives the lighting
	// rig for the set-piece hooks. Created with the game mode,
	// so it exists before any level's BeginPlay runs. The
	// cinematic and set-piece directors find it through
	// GetAudioDirector; with the template game mode there is
	// no audio director, and the cues simply do not play.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	TObjectPtr<UEchoAudioDirector> AudioDirector = nullptr;

	// The audio director, or nullptr when the level runs the
	// template game mode (no audio director). Level and
	// director code null-checks it before playing anything.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	UEchoAudioDirector* GetAudioDirector() const { return AudioDirector; }

	// The TTS engine hook (ECHO-CODE-47): the C++ side of the
	// Python tts_queue (accessibility.py). Created with the
	// game mode, so it exists before any level's BeginPlay
	// runs. The dialogue director and the conversation session
	// feed it the lines they show; a platform synth binds to
	// its OnSpeakRequested delegate to speak them (null until
	// assigned — with no synth bound the lines stay queued,
	// the fallback). With the template game mode there is no
	// TTS engine, and the lines are simply never queued.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	TObjectPtr<UEchoTTSEngine> TTSEngine = nullptr;

	// The TTS engine, or nullptr when the level runs the
	// template game mode (no TTS engine). Director code
	// null-checks it before enqueueing anything.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	UEchoTTSEngine* GetTTSEngine() const { return TTSEngine; }

	// The collectibles journal viewer (ECHO-CODE-37): created
	// in BeginPlay with this game mode as Outer and bound to
	// it (Initialize). A UPROPERTY so the garbage collector
	// keeps it alive with the game mode. Read-only — it never
	// records a collectible, never writes to the save; the
	// awarding code (UEchoCollectibleAward, ECHO-CODE-38)
	// calls NotifyCollectibleFound after it sets the flag.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Collectible")
	TObjectPtr<UEchoCollectiblesJournal> CollectiblesJournal = nullptr;

	// The C++ collection path (ECHO-CODE-38): the one place
	// in C++ that records a collectible as found. Created in
	// BeginPlay right after the journal (it reads the
	// journal's gates and fires its found announcement) and
	// bound to this game mode. A UPROPERTY so the garbage
	// collector keeps it alive with the game mode. The only
	// writer of collectible FoundFlags in the module — the
	// journal never writes, and the directors' beat-effect
	// flags are story flags, never FoundFlags.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Collectible")
	TObjectPtr<UEchoCollectibleAward> CollectibleAward = nullptr;

	// -- Conversation session (ECHO-CODE-39) ---------------------------
	// The C++ conversation session (UEchoConversationSession,
	// code sprint 39, ECHO-CODE-39): the walk-and-talk session
	// — start a conversation by id, walk its lines one at a
	// time, finish (which awards the conversation collectible
	// through the award path above). Created in BeginPlay
	// right after the award path (the finish awards through
	// it) and bound to this game mode; nullptr before
	// BeginPlay. Level code starts a conversation through
	// here; the HUD reads the session through here. The
	// session is a UObject on the game mode, not a placed
	// actor — a conversation is data-driven (any of the 82
	// ids, on any map), so there is nothing per-level to
	// place, the same ownership shape as the journal and the
	// award path. No TActorIterator finder: the owner returns
	// its own member.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Collectible")
	TObjectPtr<UEchoConversationSession> ConversationSession = nullptr;

	// The conversation session, owned by THIS game mode (code
	// sprint 39, ECHO-CODE-39). Null before BeginPlay creates
	// it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	UEchoConversationSession* GetConversationSession();

	// Start a conversation by id through the session:
	// unknown id, non-conversation id, no save loaded,
	// already talked, wrong state, or past its expiry all
	// return false (the log says which). Starting a new
	// conversation cancels the open one first. False when no
	// session exists yet (before BeginPlay).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	bool StartConversation(FName ConversationId);

	// Show the next line of the open conversation. False when
	// no session is open, no session exists yet, or the last
	// line has already been shown (call FinishConversation
	// from there).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	bool AdvanceConversation();

	// Finish the open conversation: award the conversation
	// collectible through the award path and close the
	// session. Returns the award result — true when the
	// talked_<id> flag was newly recorded. False when no
	// session is open, no session exists yet, or the award
	// was refused (the session still closes). A conversation
	// is not a campaign beat: finishing one never calls
	// OnBeatCompleted.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	bool FinishConversation();

	// Cancel the open conversation without finishing: no
	// line, no award. No-op when nothing is open.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	void CancelConversation();

	// -- Cinematics / set pieces (ECHO-CODE-10) -------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed director in the world and starts the sequence or
	// piece by id. False when no director is placed (the level
	// never placed one) or the id is unknown — the log says which.
	// A cinematic takes the view target and player input while it
	// plays and hands both back on finish or skip.

	// Play a cinematic sequence by id.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	bool PlayCinematic(FName SequenceId);

	// Skip the cinematic currently playing. False when none is playing.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	bool SkipCinematic();

	// Play a set piece by id.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool PlaySetPiece(FName PieceId);

	// Play the set piece staged for a beat. False when no piece is
	// staged for that beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool PlaySetPieceForBeat(FName BeatId);

	// -- Dialogue (ECHO-CODE-23) -----------------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed dialogue director in the world and opens the
	// session for a beat. False when no director is placed (the
	// level never placed one) or the beat has no dialogue — the
	// log says which. A session takes move/look input while it
	// is open and hands it back on pick or cancel; the beat
	// reports to OnBeatCompleted through the director.

	// Open a dialogue session for a beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Dialogue")
	bool PlayDialogue(FName BeatId);

	// The placed dialogue director, or nullptr when the level
	// placed none. Level code and the HUD use this to drive the
	// session (ChooseChoice / CancelSession) and to read the
	// offered choices.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Dialogue")
	AEchoDialogueDirector* GetDialogueDirector();

	// -- Quests (ECHO-CODE-24) --------------------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed quest director in the world and accepts the quest
	// on it. False when no director is placed (the level never
	// placed one) or the quest cannot be accepted (unknown id,
	// already done, erased, or not available in the current
	// timeline state) — the log says which. Accepting a new quest
	// replaces the active one; the old quest's progress persists
	// in CompletedBeats.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Quest")
	bool StartQuest(FName QuestId);

	// The placed quest director, or nullptr when the level placed
	// none. Level code and the HUD use this to drive the quest
	// lifecycle (AcceptQuest / AdvanceStage / FailQuest) and to
	// read the tracker (quest name + current stage text).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	AEchoQuestDirector* GetQuestDirector();

	// The quest journal viewer, owned by the placed quest
	// director (code sprint 36, ECHO-CODE-36): the full quest
	// list with per-quest status, current stage, objectives
	// with done / not-done state, rewards, and the scrip
	// balance. Read-only — it never changes quest state. Null
	// when no quest director is placed (the level never placed
	// one) or before the director's BeginPlay creates it. Level
	// code and the HUD read the journal through here; the
	// journal itself lives ON the quest director (not as a
	// separate placed actor), so this finder scans for the
	// director first, the same TActorIterator pattern as
	// GetQuestDirector.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	UEchoQuestJournal* GetQuestJournal();

	// -- Scrip shop (ECHO-CODE-42) ---------------------------------------
	// The scrip shop, owned by the placed quest director (code
	// sprint 42, ECHO-CODE-42): the spend side of the scrip the
	// quests pay in — the hub_economy.py ITEMS catalog (6 items),
	// the buy flow through the save's SpendScrip, and the
	// purchase record. Null when no quest director is placed
	// (the level never placed one) or before the director's
	// BeginPlay creates it. Level code and the HUD read the shop
	// through here; the shop itself lives ON the quest director
	// (not as a separate placed actor), so this finder scans for
	// the director first, the same TActorIterator pattern as
	// GetQuestJournal.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Shop")
	UEchoScripShop* GetScripShop();

	// Buy a shop item through the placed quest director's shop.
	// Returns the purchase result (Success is the only result
	// that moves scrip; AlreadyOwned / InsufficientBalance /
	// UnknownItem / NoSave / NoShop leave the balance and the
	// purchase record untouched). False-shaped results are the
	// enum, not a bool — the caller needs to know WHY the buy
	// was refused (the widget shows "already owned" vs "not
	// enough scrip"). NoShop when no quest director is placed
	// or before the director's BeginPlay creates the shop.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Shop")
	EEchoScripPurchaseResult BuyScripItem(FName ItemId);

	// -- Collectibles (ECHO-CODE-37) -------------------------------------
	// The collectibles journal viewer, owned by THIS game mode
	// (code sprint 37, ECHO-CODE-37): the full 273-entry
	// collectibles list (Echoes / Ledger / Rivers journals /
	// field notes / conversations) with per-entry found state,
	// per-type counts, and the Erased log — read-only, it never
	// changes collectible state. Created in BeginPlay (after
	// the save loads, so CurrentSave exists) and bound to this
	// game mode; nullptr before BeginPlay. Level code and the
	// HUD read the journal through here.
	//
	// Why the game mode owns it, and not a director: there is
	// no collectibles director — the C++ collection path
	// (UEchoCollectibleAward, code sprint 38, ECHO-CODE-38)
	// is the awarding code, and the journal reads everything
	// off the save, which the game mode owns (CurrentSave).
	// Inventing a director actor just to hold a read-only
	// viewer would be the wrong home; the quest journal lives
	// on its director because a quest director exists, and
	// this one lives on the game mode because no director does.
	// No TActorIterator finder is needed: the owner returns
	// its own member.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	UEchoCollectiblesJournal* GetCollectiblesJournal();

	// -- Collection path (ECHO-CODE-38) --------------------------------
	// The C++ collection path (UEchoCollectibleAward, code
	// sprint 38, ECHO-CODE-38): the one place in C++ that
	// records a collectible as found — the write side the
	// journal (above) deliberately does not have. Created in
	// BeginPlay right after the journal (it reads the
	// journal's gates and fires its found announcement) and
	// bound to this game mode; nullptr before BeginPlay.
	// Level code and the interaction component award through
	// here; the journal stays read-only.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	UEchoCollectibleAward* GetCollectibleAward();

	// Award a collectible by id through the collection path:
	// the spec's FoundFlag is recorded on the save, then the
	// journal's NotifyCollectibleFound fires. False when the
	// id is unknown, no save is loaded, the collectible is
	// already found (idempotent — collecting twice never
	// double-awards), or its read gate is closed. False when
	// no award path exists yet (before BeginPlay).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	bool AwardCollectible(FName CollectibleId);

	// Award the collectible a beat awards, if it awards one
	// (the generated beat -> collectible mapping — no beat
	// does today). False when the beat awards nothing or no
	// award path exists yet. Called from OnBeatCompleted,
	// before the autosave, so a checkpoint autosave captures
	// the award.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	bool AwardCollectibleForBeat(FName BeatId);

	// True when the collectible reads found right now — the
	// journal row's bFound, so it agrees with what the
	// widget shows (including the Ledger current-state
	// rule). False for an unknown id or with no save loaded.
	// A collectible actor's CanInteract returns the negation
	// of this, so a found collectible stops being focusable.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	bool IsCollectibleFound(FName CollectibleId) const;

	// -- Historic chapters (ECHO-CODE-26) ---------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed historic director in the world and enters the
	// chapter on it. False when no director is placed (the level
	// never placed one) or the chapter cannot be entered (unknown
	// id, already complete, or not available in the current
	// timeline state) — the log says which. Entering a chapter
	// best-efforts the quest director's accept of the chapter's
	// quest, so the quest tracks the chapter being walked. The
	// jump to the chapter's map is NOT done here: level code
	// calls TravelToAnchor first.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Historic")
	bool StartHistoricChapter(FName ChapterId);

	// The placed historic director, or nullptr when the level
	// placed none. Level code and the HUD use this to drive the
	// chapter walk (EnterChapter / AdvanceBeat /
	// RecordHistoricChoice) and to read the progress (quest name
	// + current beat text + counts).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	AEchoHistoricDirector* GetHistoricDirector();

	// -- Intro chapters (ECHO-CODE-32) ----------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed intro director in the world and enters the
	// chapter on it. False when no director is placed (the level
	// never placed one) or the chapter cannot be entered (unknown
	// id, already complete, or the live timeline state is behind
	// the chapter's entry state — S0 for all six, so the gate
	// can never refuse) — the log says which. No quest is
	// accepted on entry — the data gives no quest link (no intro
	// beat is a quest stage beat). The jump to the chapter's map
	// is NOT done here: level code loads the chapter's map
	// (GetIntroDirector()->GetChapterMap) itself, and the current
	// beat's map (GetBeatMap) for ch. 2, which spans two maps.
	// Completing ch. 5 hands to Trial 1: level code enters it
	// with StartTrial ("T1") on L_Trial1_Riverside2008.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Intro")
	bool StartIntroChapter(FName ChapterId);

	// The placed intro director, or nullptr when the level
	// placed none. Level code and the HUD use this to drive the
	// chapter walk (EnterChapter / AdvanceBeat /
	// RecordIntroChoice) and to read the progress (chapter name
	// + current beat text + counts) and the Trial 1 handoff.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	AEchoIntroDirector* GetIntroDirector();

	// -- Trials (ECHO-CODE-27) -------------------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed trials director in the world and enters the
	// trial on it. False when no director is placed (the level
	// never placed one) or the trial cannot be entered (unknown
	// id, already complete, or the current timeline state is
	// behind the trial's entry state) — the log says which.
	// Entering a trial accepts NO quest — the data gives no
	// quest link (no trial beat is a quest stage beat), so this
	// director never calls StartQuest. The jump to the trial's
	// map is NOT done here: level code calls TravelToAnchor
	// first.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Trials")
	bool StartTrial(FName TrialId);

	// The placed trials director, or nullptr when the level
	// placed none. Level code and the HUD use this to drive the
	// trial walk (EnterTrial / AdvanceBeat / RecordTrialChoice /
	// FailBeat) and to read the progress (trial name + current
	// beat text + counts).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	AEchoTrialsDirector* GetTrialsDirector();

	// -- Anchor chapters (ECHO-CODE-28) --------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed anchor-chapter director in the world and enters
	// the chapter on it. False when no director is placed (the
	// level never placed one) or the chapter cannot be entered
	// (unknown id, already complete, or travel not unlocked —
	// the field rig, ch. 13b) — the log says which. Entering a
	// chapter best-efforts the anchor director's open-flag mark,
	// so the handoff flag tracks the chapter being walked. No
	// quest is accepted on entry — the data gives no quest link
	// (no anchor beat is a quest stage beat). The jump to the
	// chapter's map is NOT done here: level code calls
	// TravelToAnchor first.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AnchorChapter")
	bool StartAnchorChapter(FName ChapterId);

	// The placed anchor-chapter director, or nullptr when the
	// level placed none. Level code and the HUD use this to
	// drive the chapter walk (EnterChapter / AdvanceBeat /
	// RecordAnchorChoice) and to read the progress (chapter
	// name + current beat text + counts).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	AEchoAnchorChapterDirector* GetAnchorChapterDirector();

	// -- Hub chapters (ECHO-CODE-30) -----------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed hub director in the world and enters the chapter
	// on it. False when no director is placed (the level never
	// placed one) or the chapter cannot be entered (unknown id,
	// already complete, a Josh chapter whose entry state is ahead
	// of the live state, or a Rivers chapter whose unlock chapter
	// has not been reached / travel is not unlocked) — the log
	// says which. No quest is accepted on entry — the data gives
	// no quest link (no hub beat is a quest stage beat). The jump
	// to the chapter's map is NOT done here: level code loads the
	// chapter's map (GetHubDirector()->GetChapterMap) itself, and
	// at the four trial joints (after ch. 11, 11b, 13b, 14) it
	// checks the trials director FIRST (the T4–T7 detours).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Hub")
	bool StartHubChapter(FName ChapterId);

	// The placed hub director, or nullptr when the level placed
	// none. Level code and the HUD use this to drive the chapter
	// walk (EnterChapter / AdvanceBeat / RecordHubChoice) and to
	// read the progress (chapter name + current beat text +
	// counts) and the earned ending lenses.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	AEchoHubDirector* GetHubDirector();

	// -- Campaign (ECHO-CODE-31) -------------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed campaign director in the world and starts the
	// campaign on it. False when no director is placed (the level
	// never placed one) or the save already has campaign beats
	// (a started campaign is resumed, never restarted — call
	// ResumeCampaign on the director then) — the log says which.
	// The campaign director never walks a beat itself: it owns
	// the 214-beat order and the chapter transitions, and the
	// chapter directors own the walking.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Campaign")
	bool StartCampaign();

	// The placed campaign director, or nullptr when the level
	// placed none. Level code and the HUD use this to drive the
	// campaign (StartCampaign / ResumeCampaign /
	// NotifyBeatCompleted) and to read the progress (current
	// chapter + current beat text + completed / 214 counts),
	// the chapter transitions, the timeline-state progression,
	// and the earned ending lenses.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	AEchoCampaignDirector* GetCampaignDirector();

	// -- Epilogue (ECHO-CODE-35) -------------------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed epilogue director in the world and enters the
	// walk on it. False when no director is placed (the level
	// never placed one) or the walk cannot be entered (the save
	// is not at chapter E, JE.3 is not complete, or the walk is
	// already complete) — the log says which. The jump to the
	// walk's map is NOT done here: level code loads
	// L_Josh_Riverside itself (GetEpilogueDirector()->
	// GetWalkMap). No quest is accepted on entry — the data
	// gives no quest link (no epilogue beat is a quest stage
	// beat).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Epilogue")
	bool StartEpilogue();

	// The placed epilogue director, or nullptr when the level
	// placed none. Level code and the HUD use this to drive the
	// walk (EnterEpilogue / AdvanceBeat / RecordEpilogueChoice)
	// and to read the progress (current beat text + counts)
	// and the ending (the earned lenses, read off the hub
	// director — never re-derived here).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	AEchoEpilogueDirector* GetEpilogueDirector();

	// -- Anchors (ECHO-CODE-25) -------------------------------------------
	// The placed anchor director, or nullptr when the level
	// placed none. Level code and the HUD use this to read anchor
	// state (availability, travelled flags, micro-ripples) and
	// to drive the anchor lifecycle (MarkAnchorOpen /
	// MarkAnchorComplete / NotifyAnchorArrived /
	// ApplyMicroRipple). The time-travel manager consults it
	// directly for availability — the game mode is not in that
	// path; this finder is the entry point for everything else.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	AEchoAnchorDirector* GetAnchorDirector();

	// -- Rescue (ECHO-CODE-47) ------------------------------------------
	// The placed rescue director, or nullptr when the level
	// placed none. Level code uses this to drive the rescue
	// side quests (StartQuest / CompleteBeat) and to read
	// their state (HasRescued / GetRescuedQuests). The
	// director is a placed actor, like the anchor director —
	// the game mode does not own it, it only finds it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Rescue")
	AEchoRescueDirector* GetRescueDirector();

	// The placed set-piece director, or nullptr when the level
	// placed none. Level code uses this to drive the four state
	// machines the director owns (PortalSurge, BreachRun,
	// TermiteWatch, LockHold — ECHO-CODE-12).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	AEchoSetPieceDirector* GetSetPieceDirector();

	// The placed time-travel manager, or nullptr when the level
	// placed none. Level code uses this for jumps and the level
	// loader (ECHO-CODE-12).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	ATimeTravelManager* GetTimeTravelManager();

	// Jump to an anchor AND load its map, in one call (the
	// loader's LoadAnchorMap): the jump gates run first, then
	// the jump, then the map load. False when the jump is
	// refused or no manager is placed. JumpToAnchor alone (on
	// the manager) jumps without loading when its
	// bLoadLevelOnJump flag is off.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimeTravel")
	bool TravelToAnchor(FName AnchorId);

	// -- HUD + save menu (ECHO-CODE-11) ----------------------------------
	// The HUD class this game mode spawns: AEchoHUD (the in-game
	// HUD code-behind). Set in the constructor — a Blueprint child
	// of this game mode can override HUDClass with a WBP_HUD
	// subclass if it needs a different HUD.
	//
	// The save menu widget class, assigned in the editor (a
	// Blueprint child of UEchoSaveMenu, e.g. WBP_SaveMenu).
	// Null until a designer assigns it — ShowSaveMenu logs and
	// returns false then, it never creates a bare UUserWidget.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Menu")
	TSubclassOf<UEchoSaveMenu> SaveMenuClass = nullptr;

	// The save menu currently open, or nullptr.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Menu")
	TObjectPtr<UEchoSaveMenu> ActiveSaveMenu = nullptr;

	// Open the save menu: create the widget from SaveMenuClass,
	// add it to the viewport, switch input to UI-only, and pause
	// the game. False when no menu class is assigned or there is
	// no player controller. Opening it twice is a no-op (true).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool ShowSaveMenu();

	// Close the save menu: remove it from the viewport, restore
	// game-only input, and unpause — but only when no other menu
	// is open (the pause menu may be open underneath; the game
	// stays paused then — see UpdateMenuPauseState). False when
	// no menu is open.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool HideSaveMenu();

	// True while the save menu is open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Menu")
	bool IsSaveMenuOpen() const { return ActiveSaveMenu != nullptr; }

	// -- Pause menu (ECHO-CODE-13) ---------------------------------------
	// The pause menu widget class, assigned in the editor (a
	// Blueprint child of UEchoPauseMenu, e.g. WBP_PauseMenu).
	// Null until a designer assigns it — ShowPauseMenu logs and
	// returns false then, it never creates a bare UUserWidget.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Menu")
	TSubclassOf<UEchoPauseMenu> PauseMenuClass = nullptr;

	// The pause menu currently open, or nullptr.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Menu")
	TObjectPtr<UEchoPauseMenu> ActivePauseMenu = nullptr;

	// Open the pause menu: create the widget from PauseMenuClass,
	// add it to the viewport, switch input to UI-only, and pause
	// the game. Closes the save menu first (the two menus never
	// stack — the game stays paused throughout). False when no
	// menu class is assigned or there is no player controller.
	// Opening it twice is a no-op (true).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool ShowPauseMenu();

	// Close the pause menu: remove it from the viewport, restore
	// game-only input, and unpause — but only when no other menu
	// is open (see UpdateMenuPauseState). False when no menu is
	// open.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool HidePauseMenu();

	// Toggle the pause menu: open it when closed, close it when
	// open. The Pause action (AEchoCharacter::PauseAction) calls
	// this. While a menu is open the input mode is UI-only, so
	// the action cannot fire then — the widget's Escape key
	// closes the menu instead.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool TogglePauseMenu();

	// True while the pause menu is open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Menu")
	bool IsPauseMenuOpen() const { return ActivePauseMenu != nullptr; }

	// True while any menu is open (pause or save). The game is
	// paused exactly while this is true.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Menu")
	bool IsAnyMenuOpen() const { return ActivePauseMenu != nullptr || ActiveSaveMenu != nullptr; }

	// The title map QuitToTitle opens (UEchoPauseMenu). Empty by
	// default: there is no title level in the project yet (only
	// L_Prologue_Gala, L_Riverside_Ripple and
	// L_Trial1_Riverside2008 exist), so quitting with no map
	// assigned broadcasts OnQuitToTitleRequested instead and the
	// Blueprint child shows the main-menu widget.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Menu")
	FName TitleMapName = NAME_None;

	// -- Player settings (ECHO-CODE-13) ----------------------------------
	// The session settings (FEchoPlayerSettings, mirroring
	// menus.py PlayerSettings): audio volumes, subtitles,
	// difficulty, colour-blind mode, photosensitivity, camera
	// shake, head bob, ... Loaded from ECHO_settings.json in
	// BeginPlay (missing / corrupt file -> the Python defaults),
	// saved on every change. Settings live here, never in the
	// campaign save — the Python rule (menus.py).
	UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "ECHO|Settings")
	FEchoPlayerSettings PlayerSettings;

	// Load the settings from ECHO_settings.json (defaults when
	// the file is missing or corrupt). Called in BeginPlay; the
	// pause menu never calls it (it writes through
	// SavePlayerSettings instead).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void LoadPlayerSettings();

	// Persist the current settings to ECHO_settings.json. False
	// when the write fails.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	bool SavePlayerSettings();

	// The session difficulty (PlayerSettings.Difficulty). The
	// pause menu sets it; the encounter directors keep their
	// per-placement Difficulty, which still wins per encounter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	EEchoDifficultyMode GetDifficulty() const { return PlayerSettings.Difficulty; }

	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetDifficulty(EEchoDifficultyMode Difficulty);

	// Write CurrentSave as a PYTHON save-v6 file to a slot's JSON
	// path (UEchoSaveLoader::WritePythonSaveToFile) — the way back
	// from C++ to Python saves. The file passes
	// game_state.validate_save_dict with zero errors, so the
	// Python directors can load it directly. This is an explicit
	// export, not part of SaveToSlot: SaveToSlot keeps writing
	// the UE JSON sidecar (no checksum, by design).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool WritePythonSaveToSlot(const FString& SlotName);

	// The pause state lives in one place: the game is paused
	// exactly while a menu is open. Every show / hide goes
	// through here, so switching menus (pause -> save, save ->
	// pause) never unpauses mid-switch, and closing the last
	// open menu always unpauses.
	void UpdateMenuPauseState();

	// Chapter -> (map, entry state), mirroring game_state.py
	// CHAPTER_MAP. Convenience accessor for Blueprint / level code.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	static bool GetChapterEntry(FName Chapter, FEchoChapterEntry& OutEntry);

protected:
	// Fresh save with the prologue defaults.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	UEchoSaveGame* CreateFreshSave();

private:
	// Session clock (ECHO-CODE-21): FPlatformTime::Seconds() at
	// the last record (or load / new game). Plain member, not a
	// UPROPERTY — it is session state, never saved. 0.0 means
	// "no session started yet" (RecordSessionPlaytime starts
	// the clock then instead of accruing from 0).
	double SessionPlaytimeStartSeconds = 0.0;

	// Restart the session clock at "now". Called whenever a save
	// is loaded or a new game starts, so the next record accrues
	// only the time played on the new save — never time played
	// on the save that was just replaced.
	void ResetSessionPlaytimeClock();
};
