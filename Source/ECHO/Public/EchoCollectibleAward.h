// The C++ collection path for ECHO (Unreal 5.8).
//
// ECHO-CODE-38. The collectibles journal (code sprint 37) was
// read-only by design: it showed the found state but nothing
// in C++ could award one — the Python directors' find_echo /
// read_ledger / read_journal / read_historic_note /
// read_anchor_note / ConversationSession.finish were the
// awarding code, and the C++ interaction component had no
// collectible branch and no director called
// NotifyCollectibleFound. This class is the write side: the
// one place in C++ that records a collectible as found. The
// journal stays read-only — this is the only writer.
//
// What this class owns:
//   - AwardCollectible: the single award call. It looks the id
//     up in the generated table (FEchoCollectiblesData — the
//     spec carries the exact FoundFlag, so this class never
//     re-derives one of the six flag rules), refuses an
//     already-found collectible (idempotent — collecting twice
//     never double-awards, never re-broadcasts), enforces the
//     Python read gate for the entry's type (see the .cpp —
//     the state half for Echoes, the lock for journals and
//     notes, the state + expiry for conversations, no gate
//     for Ledger pages, exactly as the Python read functions
//     do), then records the flag on the save FIRST and calls
//     the journal's NotifyCollectibleFound SECOND (the journal
//     warns when the flag is not recorded yet, so the order
//     is load-bearing). True only when the flag was newly
//     recorded and the found event fired.
//   - AwardCollectibleForBeat: the beat path. It consults the
//     generated beat -> collectible mapping
//     (FEchoCollectibleAwardData, from
//     Kit/tools/gen_collectible_awards.py) and awards the
//     collectible the beat names — or refuses silently when
//     the beat awards none, which is every beat today: no
//     Python beat awards a journal collectible (the mapping
//     is empty by ground truth, not by omission — see the
//     generated header). The game mode calls this from
//     OnBeatCompleted, before the autosave, so a checkpoint
//     autosave captures the award.
//   - IsCollectibleFound: the found check Blueprints read —
//     the journal row's bFound, so it agrees with what the
//     widget shows (including the Ledger current-state rule,
//     which is display-only: the page reads found in its own
//     state even before it is read). A collectible actor's
//     CanInteract returns false on this, so a found
//     collectible stops being focusable — the interface's
//     "spent interactable returns false forever" rule.
//
// What it deliberately does NOT own:
//   - the journal rows, filters, counts, or the Erased log —
//     the journal (UEchoCollectiblesJournal) owns those, and
//     this class reads its gates (IsCollectibleUnlocked /
//     IsCollectibleAvailableNow) instead of re-implementing
//     them. One rule, one place.
//   - the Timeline Sight hold that reveals an Echo. The
//     Python find_echo checks only the state + already-found;
//     the sight hold is the actor's visibility rule (the Echo
//     is hidden until Sight is held), not the award
//     function's — the award enforces the state half, and the
//     level / sight system enforces the hold. The hold's
//     completion hook is in C++ since code sprint 41
//     (ECHO-CODE-41): UEchoTimelineSightEffect owns the 3 s
//     hold on the focused Echo and calls AwardCollectible on
//     completion (see Docs/cpp-sight-reveal-hook.md); today
//     the interactable actor is the other entry point.
//   - the conversation walk itself (the lines, in order) —
//     that is UEchoConversationSession (code sprint 39,
//     ECHO-CODE-39), owned by the game mode like this class.
//     Awarding a conversation IS its finish step: the session
//     walks the lines and calls AwardCollectible when the
//     player finishes. The state + expiry gate here is the
//     conversations_for rule.
//   - the scrip shop spend path (UEchoScripShop, code sprint
//     42 — SpendScrip on the save, the only caller of which is
//     the shop's BuyItem).
//   - its own delegate. The found announcement is the
//     journal's OnCollectibleFound, fired by
//     NotifyCollectibleFound — this class never broadcasts
//     directly, so there is exactly one "a collectible was
//     found" event in the module, and the HUD's existing
//     binding (sprint 37) fires OnCollectiblesJournalChanged
//     on it with no change.

#pragma once

#include "CoreMinimal.h"
#include "EchoCollectibleAward.generated.h"

class AEchoGameMode;
class UEchoCollectiblesJournal;
class UEchoSaveGame;

UCLASS(BlueprintType)
class ECHO_API UEchoCollectibleAward : public UObject
{
	GENERATED_BODY()

public:
	// Bind this award path to its game mode. Called by the
	// game mode in BeginPlay, right after the journal is
	// created (NewObject with the game mode as Outer). The
	// award path reads everything through the game mode —
	// the save (CurrentSave) and the journal (for the gates
	// and the found announcement) — so it must be bound
	// before any award is made; every method returns false
	// while unbound.
	void Initialize(AEchoGameMode* GameMode);

	// True when Initialize has bound a game mode.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	bool IsBound() const { return GameMode != nullptr; }

	// The game mode this award path reads from, or nullptr
	// while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	AEchoGameMode* GetGameMode() const { return GameMode; }

	// Award a collectible by id — the one writer in C++.
	// Unknown id: false (a warning). No save loaded: false
	// (a warning). Already found: false (idempotent — the
	// flag is already there, so nothing is recorded and
	// nothing is announced; collecting twice never
	// double-awards). Gate refused (an Echo in the wrong
	// state, a locked journal / note, a conversation in the
	// wrong state or past its expiry): false (a warning —
	// the caller tried to award something the player could
	// not have found yet). Success: the spec's FoundFlag is
	// added to the save, then the journal's
	// NotifyCollectibleFound fires (flag first, announce
	// second — the journal warns when the flag is missing),
	// and true is returned. The interaction component calls
	// this through the game mode for collectible
	// interactables; level code calls it for reads and
	// conversation finishes.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	bool AwardCollectible(FName CollectibleId);

	// Award the collectible a beat awards, if it awards
	// one. The generated beat -> collectible mapping
	// (FEchoCollectibleAwardData) is consulted; a beat with
	// no entry returns false silently (every beat today —
	// no Python beat awards a journal collectible). The
	// game mode calls this from OnBeatCompleted, before the
	// autosave. A mapped beat awards through
	// AwardCollectible, so the idempotency and gates apply
	// there too.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	bool AwardCollectibleForBeat(FName BeatId);

	// True when the collectible reads found right now — the
	// journal row's bFound, so it agrees with what the
	// widget shows (including the Ledger current-state rule:
	// the current state's page reads found even before it
	// is read). False for an unknown id, while unbound, or
	// with no save loaded. A collectible actor's CanInteract
	// returns the negation of this, so a found collectible
	// stops being focusable.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	bool IsCollectibleFound(FName CollectibleId) const;

private:
	// The game mode this award path reads from. A UPROPERTY
	// so the garbage collector keeps the award path's owner
	// link alive with the game mode that created it
	// (NewObject with the game mode as Outer, in the game
	// mode's BeginPlay) — the same ownership shape as the
	// journal.
	UPROPERTY()
	TObjectPtr<AEchoGameMode> GameMode = nullptr;

	// The game mode's current save, or nullptr with no game
	// mode bound or no save loaded.
	UEchoSaveGame* FindSaveGame() const;

	// The game mode's collectibles journal, or nullptr
	// while unbound (the journal is created before this
	// object in the game mode's BeginPlay, so null here
	// means the award path is unbound).
	UEchoCollectiblesJournal* FindJournal() const;
};
