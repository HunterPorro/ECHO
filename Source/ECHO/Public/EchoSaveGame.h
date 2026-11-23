// C++ save for ECHO (Unreal 5.8).
//
// Mirrors save system v6 in game_state.py: named slots, playtime,
// quest flags, trial/anchor progress, ending lenses earned, hub
// economy scrip, and the human-readable slot label. The Python save
// is JSON in the Saved dir; the C++ save is a USaveGame written with
// UGameplayStatics::SaveGameToSlot. They describe the SAME campaign —
// the field names and slot names are kept identical on purpose, and
// the converter between them is built (code sprint 4,
// Docs/cpp-save-converter.md): UEchoSaveLoader loads / writes /
// validates the UE JSON, save_convert.py converts a Python save to
// UE JSON and back, and the game mode's SaveToSlot writes both
// formats on every save.
//
// Slot contract (game_state.py SAVE_SLOTS / SLOT_FILENAMES):
//   slot_1, slot_2, slot_3 — manual slots
//   autosave — autosave slot
//   quick — quick-save slot (never overwrites a manual slot)
// The C++ slot name IS the Unreal slot name; the game mode passes it
// straight to SaveGameToSlot / LoadGameFromSlot.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/SaveGame.h"
#include "EchoTimelineTypes.h"
#include "EchoSaveGame.generated.h"

UCLASS(BlueprintType)
class ECHO_API UEchoSaveGame : public USaveGame
{
	GENERATED_BODY()

public:
	UEchoSaveGame();

	// Save format version. Matches game_state.py SAVE_VERSION (6).
	// A save with a HIGHER version than this build is refused by the
	// game mode (tolerant-load rule from the Python: never crash, just
	// say so); a lower version loads with defaults for missing fields.
	static const int32 SaveVersion = 6;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Save")
	int32 SaveFileVersion = SaveVersion;

	// Which slot this save lives in: "slot_1", "slot_2", "slot_3",
	// "autosave", or "quick". Empty when the save has not been
	// loaded from or saved to any slot yet — a fresh game
	// (AEchoGameMode::CreateFreshSave leaves it unset,
	// ECHO-CODE-33, so DeleteSaveSlot refuses nothing for a
	// fresh game).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	FString SlotName;

	// Human-readable label shown on the menu (chapter + state +
	// playtime), built by BuildSlotLabel().
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	FString SlotLabel;

	// Current story chapter ("P", "1" .. "19", "E", plus "6b", "T4"...).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	FName CurrentChapter = TEXT("P");

	// Current world state (S0 .. S5).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	ETimelineState TimelineState = ETimelineState::S0;

	// Beat ids finished, across all directors ("P01", "B09", ...).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TSet<FName> CompletedBeats;

	// Dialogue picks: beat id -> tone tag.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TMap<FName, FName> Choices;

	// Completed quest ids.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TSet<FName> QuestsDone;

	// Micro-ripple flags ("warned_shopkeeper", ...).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TSet<FName> Flags;

	// The "Erased" log: (quest, from state, to state).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TArray<FEchoErasedEntry> ErasedLog;

	// Headache meter, 0..100. Shared by Timeline Sight and time travel.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	float Headache = 0.0f;

	// Playtime in seconds, all sessions on this save. 0 means unknown.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	float PlaytimeSeconds = 0.0f;

	// Dialogue picks, in order.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TArray<FDialoguePick> DialogueLog;

	// New Game+ (epilogue.py): keeps found flags and chapters reached
	// in earlier cycles, replays from the prologue.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	bool bNewGamePlus = false;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	int32 NewGamePlusCycles = 0;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TSet<FName> NewGamePlusChapters;

	// Ending lenses earned (e.g. "the_witness", "the_uncounted").
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TSet<FName> EndingLensesEarned;

	// Trial progress: trial id ("T1" .. "T7") -> beats completed.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TMap<FName, int32> TrialProgress;

	// Anchor progress: anchor id ("A2" .. "A4") -> beats completed.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TMap<FName, int32> AnchorProgress;

	// FAR scrip (hub_economy.py): paper chits the safe house honours.
	// Earned only from hub quests; spent on recovery items and
	// safe-house upgrades. Never negative.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	int32 Scrip = 0;

	// Scrip purchases (code sprint 42, ECHO-CODE-42; Python
	// round-trip closed in code sprint 43, ECHO-CODE-43): item
	// id -> times bought, through the scrip shop
	// (UEchoScripShop::BuyItem is the only writer). A safehouse
	// item reads 0 / 1 — the shop refuses a second buy — a
	// recovery item counts repeat buys. The record round-trips
	// in the UE JSON sidecar ("scrip_purchases") AND in the
	// Python-format export (game_state.py scrip_purchases,
	// written by UEchoSaveLoader::WritePythonSave): a Python
	// export and re-import keeps the purchases, and the balance
	// is derived as earned minus spent, never below zero
	// (save_convert.py derive_scrip; the loader derives the
	// same way when a loaded file carries no `scrip` field).
	// See Docs/cpp-scrip-shop.md and
	// Docs/cpp-scrip-purchases-roundtrip.md.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	TMap<FName, int32> ScripPurchases;

	// Add headache, clamped 0..100 (game_state.py add_headache).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	void AddHeadache(float Amount);

	// Add playtime; negative input is ignored, total never goes back.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	void AddPlaytime(float Seconds);

	// Add FAR scrip (hub_economy.py PAYOUTS — the quest director
	// pays it on quest completion, code sprint 24). Negative
	// input is ignored, and the total never goes below 0 (the
	// save comment on Scrip: "Never negative"). This is the one
	// writer of scrip coming IN; SpendScrip below is the one
	// writer of scrip going OUT (the scrip shop is its only
	// caller, code sprint 42).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	void AddScrip(int32 Amount);

	// Spend FAR scrip (code sprint 42, ECHO-CODE-42): deduct
	// Amount from the balance. False with a reason when Amount
	// is 0 or negative ("Cannot spend ...") or the balance is
	// below Amount ("Not enough scrip ...") — and the balance
	// is untouched in both cases. True only when the deduction
	// happened, and the balance never goes negative (the
	// deduction runs only after the balance check). The scrip
	// shop (UEchoScripShop::BuyItem) is the only caller — it
	// pre-checks the balance so the refusal names the reason,
	// and this is the backstop. Nothing else in the module
	// deducts scrip.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool SpendScrip(int32 Amount, FString& OutReason);

	// "Ch. 12 — S3 Martial Law — 1h 23m" style label for the menu.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	FString BuildSlotLabel() const;

	// True when the current chapter is at or past the target chapter
	// (game_state.py chapter_reached).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	bool HasReachedChapter(FName Chapter) const;

	// Record a finished beat and, when given, the dialogue pick made.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	void MarkBeatComplete(FName BeatId, FName ChoiceTag = NAME_None);

	// Record a dialogue pick (code sprint 23, ECHO-CODE-23):
	// dialogue.py record_choice, exactly — the beat is marked
	// complete with the choice id, the pick is appended to
	// DialogueLog with its timed-out flag, and the effect flag
	// is added to Flags when one is given (NAME_None for a
	// tone-only pick). The recorded value is the choice ID
	// (the tag when the beat's tags are unique, else
	// "<beat>.<n>") — not the raw tag — because that is what
	// the Python save records (record_choice receives
	// choice["id"]). The dialogue director calls this on
	// every pick, including a timed-out auto-pick.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	void RecordDialoguePick(FName BeatId, FName ChoiceId, bool bTimedOut, FName Flag = NAME_None);

	// FAR trust from the completed quests (game_state.py far_trust
	// -> quests.py far_trust): +2 for each of Q_FAR_RADIO,
	// Q_FAR_CONVOY, Q_FAR_WALL, +1 for any other completed quest in
	// the FAR or Side Labs chains. The 20 quest ids in those chains
	// are listed in the .cpp, copied from quests.py QUESTS.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	int32 GetFarTrust() const;

	// True when the save can enter S3a (game_state.py
	// can_enter_s3a): FAR trust >= 3 (quests.py FAR_TRUST_FOR_S3A).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	bool CanEnterS3a() const;

	// -- Trust-gated dialogue choices (ECHO-CODE-21) ------------------
	// Mirrors dialogue.py TRUST_GATED_CHOICES / available_choices:
	// a (beat, option-tag) pair needs a minimum FAR trust to be
	// offered at all. The gated option is always the SECOND
	// option, never the only one, so a low-trust player still
	// gets a real choice — the dialogue widget (WBP_DialogueChoice,
	// still a designer step) asks per option and hides the ones
	// this returns false for; it never hides the first option.
	// The C++ dialogue director (AEchoDialogueDirector, code
	// sprint 23) owns the sessions; these are still the surface
	// the dialogue widget reads per option — the choice list
	// itself lives in the Python directors (dialogue.py
	// DIALOGUE) as the generated dialogue table.

	// The minimum FAR trust to offer (BeatId, ChoiceTag), or 0
	// when the option is not gated. The table is copied verbatim
	// from dialogue.py TRUST_GATED_CHOICES — if Python changes a
	// threshold, this table is wrong and must be re-mirrored.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	static int32 GetTrustGateThreshold(FName BeatId, FName ChoiceTag);

	// True when (BeatId, ChoiceTag) may be offered to this save:
	// ungated options are always offered; a gated option is
	// offered only when GetFarTrust() >= its threshold.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	bool IsTrustGatedChoiceAvailable(FName BeatId, FName ChoiceTag) const;
};
