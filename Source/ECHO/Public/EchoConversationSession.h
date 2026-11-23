// Conversation session for ECHO (Unreal 5.8).
//
// ECHO-CODE-39. The first C++ conversation session — the
// collection path (code sprint 38) named it as still not in
// C++: awarding a conversation IS its finish step
// (UEchoCollectibleAward, through the game mode), but the
// lines themselves were still walked by level code /
// Blueprint — there was no C++ ConversationSession that
// opens a conversation, plays its lines in order, and calls
// the award on the last one. This class is that session.
//
// What this class owns:
//   - the session: StartConversation / AdvanceConversation /
//     FinishConversation / CancelConversation, mirroring
//     collectibles.py open_conversation / ConversationSession
//     .next_line / .finish (see the .cpp — the start gate is
//     conversations_for, the lines walk in table order, the
//     finish awards the conversation collectible through the
//     game mode's award path, which records talked_<id> and
//     fires the journal's found announcement).
//   - the line table: there is NO second generated table.
//     The conversation lines already live in the generated
//     collectibles table (FEchoCollectiblesData, from
//     Kit/tools/gen_collectibles_data.py — the Conversation
//     rows: id, companion, map, states, expiry, prompt, and
//     the (speaker, text) lines in order, 82 conversations /
//     246 lines). This session reads that table through
//     FindCollectible and requires Type == Conversation, so
//     the lines can never drift from the journal rows — a
//     second 82-row copy would be a second source of truth.
//     The validator parses the generated table back and
//     checks every conversation row field-for-field against
//     the Python directors (see cpp_validate.py).
//   - the expiry rule: IsConversationExpired — the
//     conversations_for expiry half on its own (the current
//     state has moved past the spec's ExpiresState), for the
//     widget's "gone" state. The start gate itself is the
//     journal's IsCollectibleAvailableNow (one rule, one
//     place) — state matches, not yet talked, state not past
//     expiry.
//   - the input: while a session is open, movement and look
//     input are ignored — the same pattern as the dialogue
//     director (SetIgnoreMoveInput / SetIgnoreLookInput on
//     the player controller, restored on finish / cancel).
//     Line advance comes through the HUD delegates: the
//     widget reads the current line off the HUD
//     (GetCurrentConversationLineSpeaker /
//     GetCurrentConversationLineText) and calls
//     AdvanceConversation on this session (via the HUD's
//     GetConversationSession). The advance key lives in the
//     widget, not here — the widget owns the look, this class
//     owns the data and the session.
//   - the subtitle path: each line is broadcast with its
//     text (OnConversationLine: id, speaker, text, index,
//     total), and the HUD forwards it as its own
//     OnConversationLine event — the dialogue-response shape
//     (the text travels with the event, because the line
//     belongs to the conversation, not to a beat the widget
//     could look up), not the cinematic-subtitle shape (a
//     beat id the widget looks up in accessibility.py
//     NARRATION — conversation lines have no NARRATION entry).
//
// What it deliberately does NOT own:
//   - the award. Finishing calls the game mode's
//     AwardCollectible (the collection path, code sprint 38)
//     — the one writer of collectible FoundFlags. This class
//     never touches Flags itself: the award path enforces the
//     already-found refusal and the availability gate, records
//     the flag FIRST, and calls the journal's
//     NotifyCollectibleFound SECOND. A finish whose award is
//     refused (the gate closed mid-session — it cannot close
//     while the session is modal, but the check is the award
//     path's, not this class's) still closes the session and
//     reports bAwarded = false; the conversation can be
//     started again.
//   - any beat. A conversation is NOT a campaign beat: there
//     is no beat id for one, so finishing never calls
//     OnBeatCompleted, never marks CompletedBeats, and never
//     triggers an autosave. The award (the talked_<id> flag)
//     is the record — the next checkpoint autosave captures
//     it, like any other flag the save carries. The dialogue
//     director DOES report its beat; this session does not,
//     because a conversation has no beat to report.
//   - VO or ducking. audio.py has no VO lines and no
//     MIX_DUCKING context for conversations (the VO ids live
//     in the dialogue table, "<beat>.<index>", and the ducks
//     are dialogue_choice_open / dialogue_line_playing) — so
//     no PlayVoLine call is made here and no duck is applied.
//     The lines play as subtitles only. If VO is ever
//     recorded for walk-and-talks, the line id and the duck
//     belong in audio.py first, then here.
//   - the widget layout itself — a designer / laptop step,
//     like WBP_DialogueChoice. The HUD exposes the session
//     (conversation, companion, prompt, current line, counts,
//     available list) and forwards this session's events; the
//     widget binds its advance key to AdvanceConversation
//     and its finish to FinishConversation.
//   - the Erased-log write on a ripple. BUILT in code sprint
//     40 (ECHO-CODE-40): when a timeline shift kills a
//     conversation (hub_life.py hub_erased_on_ripple —
//     available in the state left, not in the state landed
//     in, not yet talked), the C++ time-travel manager
//     writes the conversation id into ErasedLog
//     (ATimeTravelManager::RequestTimelineShift, through
//     ErasedConversationsForShift — the same FEchoErasedEntry
//     shape as the quest erasures), and this session reads
//     the log back: IsConversationErased is the ErasedLog
//     rule, and StartConversation refuses an erased
//     conversation as erased — with the ripple named —
//     instead of letting the journal gate refuse it as
//     merely unavailable (wrong state / expired). The
//     journal already shows the log's conversation rows in
//     ErasedLog order (sprint 37), so no second list exists.
//
// One deliberate difference from the Python directors: the
// Python ConversationSession has no cancel — a session is
// just dropped. Here CancelConversation exists (mirroring the
// dialogue director's CancelSession): it restores input and
// reports nothing — no line, no award. Level code calls it
// when the scene moves on without the player finishing (or
// when a new conversation starts — starting one cancels the
// open one first, like a dialogue session already open is
// cancelled first). A second difference, in the other
// direction: the Python finish() records the flag
// unconditionally, with no availability check — the check
// lives in conversations_for, at open time. Here the finish
// awards THROUGH the award path, which re-checks the gate —
// so a finish can be refused where the Python finish could
// not be. The gate cannot close mid-session (the session is
// modal — no ripple can fire while it is open), so the
// refusal is belt-and-braces, not a behaviour change.
//
// A third difference: the dialogue director opens with no
// save loaded (trust 0 — the low-trust list). This session
// refuses to open with no save loaded: the conversation gate
// IS the save's state (current state + talked flag), and
// there is no sensible "trust 0" fallback for it — opening
// with no save would play lines that could never be awarded.
// With the template game mode, StartConversation logs and
// returns false.
//
// Lifetime: this is a UObject owned by the game mode
// (created in BeginPlay right after the award path, bound
// with Initialize), not a placed actor — a conversation is
// data-driven (any of the 82 ids, on any map), so there is
// nothing per-level to place, the same ownership shape as
// the journal and the award path. The game mode's
// StartConversation is the factory / entry point level code
// calls; the HUD reads the session off the game mode. There
// is no EndPlay to restore input in (a UObject has none) —
// input is restored on finish / cancel, and a level torn
// down mid-session takes the player controller with it, so
// there is nobody left to restore input for.

#pragma once

#include "CoreMinimal.h"
#include "EchoCollectiblesData.h"
#include "EchoTimelineTypes.h"
#include "EchoConversationSession.generated.h"

class APlayerController;
class AEchoGameMode;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnConversationStarted, FName, ConversationId, FName, Companion, FString, DisplayTitle);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FiveParams(FOnConversationLine, FName, ConversationId, FString, Speaker, FString, LineText, int32, LineIndex, int32, TotalLines);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnConversationFinished, FName, ConversationId, bool, bAwarded);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnConversationCancelled, FName, ConversationId);

UENUM(BlueprintType)
enum class EEchoConversationState : uint8
{
	Idle,
	Open
};

UCLASS(BlueprintType)
class ECHO_API UEchoConversationSession : public UObject
{
	GENERATED_BODY()

public:
	// Bind this session to its game mode. Called by the game
	// mode in BeginPlay, right after the award path is created
	// (NewObject with the game mode as Outer). The session
	// reads everything through the game mode — the save
	// (CurrentSave), the journal (for the availability gate),
	// and the award path (for the finish) — so it must be
	// bound before any conversation is started; every method
	// returns false / empty while unbound.
	void Initialize(AEchoGameMode* GameMode);

	// True when Initialize has bound a game mode.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	bool IsBound() const { return GameMode != nullptr; }

	// The game mode this session reads from, or nullptr while
	// unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	AEchoGameMode* GetGameMode() const { return GameMode; }

	// Open a conversation by id (collectibles.py
	// open_conversation + conversations_for). Returns false
	// when the id is unknown, when it is not a conversation
	// (an Echo id is not a conversation), when no save is
	// loaded (the gate is the save's state — see the header),
	// when the conversation is already talked, in the wrong
	// state, or past its expiry — the log says which. A
	// session already open is cancelled first (no award),
	// like a dialogue session already open is cancelled
	// first. Opening shows no line: the widget calls
	// AdvanceConversation to show the first one, mirroring
	// the Python caller (open_conversation returns the
	// session; next_line() plays the lines).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Conversation")
	bool StartConversation(FName ConversationId);

	// Show the next line (collectibles.py
	// ConversationSession.next_line). Returns false when no
	// session is open, or when the last line has already been
	// shown — the session stays open on the last line then,
	// and the widget calls FinishConversation. The line is
	// broadcast as OnConversationLine (speaker + text, with
	// its index and the total), which the HUD forwards as the
	// conversation subtitle.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Conversation")
	bool AdvanceConversation();

	// Finish the open conversation (collectibles.py
	// ConversationSession.finish): award the conversation
	// collectible through the game mode's award path (the
	// talked_<id> flag, then the journal's found
	// announcement), restore input, close the session, and
	// broadcast OnConversationFinished. Returns the award
	// result — true when the flag was newly recorded. False
	// when no session is open, or when the award was refused
	// (the session still closes — the lines were walked —
	// and the conversation can be started again). The award
	// is the finish step, not the line count: finishing
	// after any number of lines walked (including none — the
	// widget's skip path) still awards, exactly like the
	// Python finish() records unconditionally. No beat is
	// reported: a conversation is not a campaign beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Conversation")
	bool FinishConversation();

	// Cancel the open conversation without finishing: input
	// is restored, no line is shown, no award is made, no
	// beat is reported. Level code calls this when the scene
	// moves on without the player finishing (or Start-
	// Conversation calls it when a session is already open).
	// A no-op when nothing is open. There is no Python
	// equivalent — the Python session is just dropped — this
	// mirrors the dialogue director's CancelSession.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Conversation")
	void CancelConversation();

	// True while a conversation session is open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	bool IsSessionOpen() const { return ConversationState == EEchoConversationState::Open; }

	// The conversation the open session is for, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	FName GetCurrentConversationId() const { return ConversationState == EEchoConversationState::Open ? CurrentSpec.CollectibleId : NAME_None; }

	// The companion of the open session ("Dylan", "Charlie",
	// "Ava", "FAR leader"), or NAME_None when idle.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	FName GetCurrentCompanion() const { return ConversationState == EEchoConversationState::Open ? CurrentSpec.Companion : NAME_None; }

	// The display title of the open session ("<companion> —
	// <prompt>", menus.py journal_pages builds it), or empty
	// when idle. The raw prompt is the part after " — "; the
	// title is passed whole because the spec stores it whole.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	FString GetCurrentPrompt() const { return ConversationState == EEchoConversationState::Open ? CurrentSpec.Title : FString(); }

	// 0-based index of the last line shown, or -1 when no line
	// has been shown yet (the session just opened). -1 when
	// idle.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	int32 GetCurrentLineIndex() const { return ConversationState == EEchoConversationState::Open ? CurrentLineIndex : -1; }

	// How many lines the open conversation has (3 for every
	// conversation today), or 0 when idle.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	int32 GetTotalLines() const { return ConversationState == EEchoConversationState::Open ? CurrentSpec.Lines.Num() : 0; }

	// True while the open session still has a line to show.
	// False when idle, or when the last line has been shown
	// (the widget shows Finish then, not Advance).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	bool HasMoreLines() const { return ConversationState == EEchoConversationState::Open && CurrentSpec.Lines.IsValidIndex(CurrentLineIndex + 1); }

	// Speaker + text of the last line shown, or empty when no
	// line has been shown yet (or no session is open). The HUD
	// keeps the last line it saw, so the final line stays
	// readable after the session closes.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	FString GetCurrentLineSpeaker() const { return ConversationState == EEchoConversationState::Open && CurrentLineIndex >= 0 ? CurrentLine.Speaker : FString(); }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	FString GetCurrentLineText() const { return ConversationState == EEchoConversationState::Open && CurrentLineIndex >= 0 ? CurrentLine.Text : FString(); }

	// The conversations available right now
	// (collectibles.py conversations_for): every Conversation
	// row whose state matches, that is not yet talked, and
	// whose state has not passed its expiry — in generated
	// table order (which IS CONVERSATIONS order). Empty while
	// unbound, or with no save loaded. The widget's companion
	// list reads this; the journal's IsCollectibleAvailableNow
	// is the per-entry rule behind it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	TArray<FName> GetAvailableConversations() const;

	// True when the conversation can be started right now —
	// the journal's IsCollectibleAvailableNow for a
	// Conversation id (state matches, not yet talked, state
	// not past expiry). False for an unknown id, a
	// non-conversation id, while unbound, or with no save
	// loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	bool IsConversationAvailable(FName ConversationId) const;

	// True when the conversation has expired — the current
	// timeline state has moved past its ExpiresState
	// (collectibles.py conversations_for: TL.ORDER.index(
	// state) > TL.ORDER.index(expires)). False for an unknown
	// id, a non-conversation id, while unbound, with no save
	// loaded, or when the conversation carries no expiry
	// (every conversation today carries one).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	bool IsConversationExpired(FName ConversationId) const;

	// True when the conversation is in the save's ErasedLog —
	// a timeline shift killed it (hub_life.py
	// hub_erased_on_ripple, written by the time-travel
	// manager in code sprint 40, ECHO-CODE-40). False for an
	// unknown id, a non-conversation id (an erased QUEST id
	// is not an erased conversation — the log holds both, and
	// this checks the id against the Conversation rows), while
	// unbound, or with no save loaded. Erased and expired are
	// different rules: an erased conversation is always gone
	// (the journal gate already excludes it), but it is not
	// always "expired" by the index rule — hl_conv_dylan_seam
	// is erased by the S1 -> S1a ripple yet its expiry is
	// S1a, so at S1a it reads erased but not expired. The
	// widget's "gone" state reads this one when it wants the
	// ripple named; the start gate checks this one first so a
	// refused start says "erased", not "unavailable".
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Conversation")
	bool IsConversationErased(FName ConversationId) const;

	// Fired when a session opens: the conversation id, its
	// companion, and its display title. The widget reads the
	// first line off AdvanceConversation.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Conversation")
	FOnConversationStarted OnConversationStarted;

	// Fired when a line is shown: the conversation id, the
	// speaker, the line text, its 0-based index, and the
	// total line count. The HUD forwards this as its own
	// OnConversationLine event — the widget shows the speaker
	// + text as the conversation subtitle.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Conversation")
	FOnConversationLine OnConversationLine;

	// Fired when a session finishes: the conversation id and
	// whether the award landed (the talked_<id> flag was
	// newly recorded). The found notice itself is the
	// journal's OnCollectibleFound, fired by the award path
	// before this — the HUD already forwards that.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Conversation")
	FOnConversationFinished OnConversationFinished;

	// Fired when a session is cancelled with no finish.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Conversation")
	FOnConversationCancelled OnConversationCancelled;

private:
	// The game mode this session reads from. A UPROPERTY so
	// the garbage collector keeps the session's owner link
	// alive with the game mode that created it (NewObject
	// with the game mode as Outer, in the game mode's
	// BeginPlay) — the same ownership shape as the journal
	// and the award path.
	UPROPERTY()
	TObjectPtr<AEchoGameMode> GameMode = nullptr;

	// Current session state.
	EEchoConversationState ConversationState = EEchoConversationState::Idle;

	// The conversation's spec (a copy of the generated table
	// entry — the Conversation row of FEchoCollectiblesData,
	// which carries the lines in order).
	FEchoCollectibleSpec CurrentSpec;

	// 0-based index of the last line shown, or -1 when no
	// line has been shown yet. AdvanceConversation shows
	// CurrentLineIndex + 1 (collectibles.py next_line: the
	// index advances past the line it returns).
	int32 CurrentLineIndex = -1;

	// The last line shown (speaker + text), for the getters.
	// Empty until the first AdvanceConversation.
	FEchoCollectibleLine CurrentLine;

	// The player controller whose move/look input this
	// session borrowed, or nullptr when idle.
	TObjectPtr<APlayerController> SessionController = nullptr;

	// Take move/look input from the player controller
	// (the dialogue-director pattern). False when there is
	// no controller to take it from.
	bool TakePlayerInput();

	// Give move/look input back. No-op when idle.
	void RestorePlayerInput();

	// The game mode's current save, or nullptr when the
	// level runs the template game mode (no save) — the
	// session refuses to open then (the gate is the save's
	// state).
	UEchoSaveGame* FindSaveGame() const;

	// The save's ErasedLog entry for this conversation, or
	// false when there is none. The erased check in one
	// place: IsConversationErased and the StartConversation
	// refusal both call this, so the refusal and the getter
	// can never drift apart. False for an unknown id, a
	// non-conversation id (an erased quest id is not an
	// erased conversation), while unbound, or with no save
	// loaded. The entry is copied out — the caller logs its
	// FromState / ToState (which ripple killed it) without
	// holding a pointer into the save's array.
	bool FindErasedEntry(FName ConversationId, FEchoErasedEntry& OutEntry) const;
};
