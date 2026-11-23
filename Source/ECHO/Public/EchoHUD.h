// In-game HUD for ECHO (Unreal 5.8) — code sprint 11 (ECHO-CODE-11).
//
// The HUD is the code-behind for the in-game UMG widget: it owns the
// DATA and the EVENTS, the widget Blueprint owns the LOOK. Nothing
// here draws on the canvas — AHUD's DrawHUD is deliberately not
// overridden, because the torn-paper HUD from hud.py is a widget
// layout (WBP_HUD), not canvas text. A designer wires WBP_HUD to
// the BlueprintImplementableEvents below; the C++ only ever says
// "this value changed" and the widget decides how it looks.
//
// What this class owns:
//   - the live meters: stamina (character) and headache (save game),
//     polled every tick and broadcast only when they change.
//   - the interaction prompt: from the interaction component's
//     OnFocusedInteractableChanged (the focused actor + its prompt
//     text), so the widget shows "Hold E — Pick the lock" and hides
//     it when nothing is in focus.
//   - the Timeline Sight indicator: the character's
//     OnTimelineSightChanged / bIsTimelineSightActive, plus the
//     ramped intensity (GetTimelineSightIntensity). The visual
//     itself is in C++ now (code sprint 14: the character's
//     UEchoTimelineSightEffect owns the grade + highlight) —
//     this class only reads the intensity, so the widget can
//     fade its own highlight with the ramp.
//   - the encounter readout: the highest suspicion across the
//     active encounter director's living enemies, mapped to the
//     director's own alert thresholds (30 / 60 / 100), plus the
//     spec's warning seconds, visible cue, and escape route.
//   - the cinematic subtitle line: the cinematic director's
//     OnCinematicSubtitle (subtitle beat id + focus actor). The
//     caption TEXT lives in accessibility.py NARRATION — the HUD
//     hands the widget the beat id and the widget looks the
//     caption up, or calls GetNarrationCaption, which resolves
//     it from the generated FEchoNarrationData table (code
//     sprint 48). The HUD never prints captions itself.
//   - the dialogue session (code sprint 23): the dialogue
//     director's OnDialogueOpened / Picked / Closed /
//     Cancelled / Response. The HUD hands the widget the beat,
//     the speaker, the offered choices, and the seconds left;
//     the response line carries its own text (unlike the
//     cinematic subtitle beat, which the widget looks up by id
//     in accessibility.NARRATION — the response belongs to the
//     picked choice, not to the beat, so the director sends
//     the text with it).
//   - the conversation session (code sprint 39): the session
//     owned by the game mode (UEchoConversationSession —
//     start a conversation by id, walk its 3 lines one at a
//     time, finish, which awards the conversation
//     collectible). The HUD hands the widget the conversation,
//     the companion, the prompt, the current line, and the
//     available list; each line carries its own text (the
//     dialogue-response shape — a conversation line has no
//     NARRATION entry to look up by id, so the session sends
//     the text with the event).
//   - the checkpoint-replay notice: the fail-state listener's
//     OnCheckpointReplayed ("Seen — back to the checkpoint").
//   - the quest tracker (code sprint 24): the quest director's
//     active quest (name + current stage objective text), so the
//     WBP_HUD quest-tracker panel can show it. The layout is
//     the designer's; this class only hands over the two
//     strings and fires OnQuestTrackerChanged whenever the
//     tracked quest or its stage changes (accepted, stage
//     advanced, completed, erased, failed).
//   - the quest journal (code sprint 36): the journal viewer
//     owned by the quest director (the full quest list with
//     per-quest status, current stage, objectives with done /
//     not-done state, rewards, and the scrip balance), so the
//     WBP_Journal screen can show it. The layout is the
//     designer's; this class only hands over the open flag,
//     the filtered lists, and fires OnQuestJournalChanged
//     whenever any quest changes (accepted, stage advanced,
//     completed, erased, failed), plus OnQuestJournalOpened /
//     OnQuestJournalClosed.
//   - the collectibles journal (code sprint 37): the journal
//     viewer owned by the game mode (the full 273-entry
//     collectibles list — Echoes / Ledger / Rivers journals /
//     field notes / conversations — with per-entry found state,
//     per-type found / total counts, and the Erased log), so
//     the WBP_Journal screen can show it. The layout is the
//     designer's; this class only hands over the open flag,
//     the filtered lists, and fires
//     OnCollectiblesJournalChanged whenever a collectible is
//     found, plus OnCollectiblesJournalOpened /
//     OnCollectiblesJournalClosed and the forwarded
//     OnCollectibleFound.
//   - the anchor list (code sprint 25): the anchor director's
//     known anchors (all 54, in ANCHORS order) with their
//     display name / date and travelled state, so the WBP_HUD
//     anchor-list panel can show them. The layout is the
//     designer's; this class only hands over the ids and the
//     travelled / available state and fires OnAnchorListChanged
//     whenever the list changes (a jump landed, the field rig
//     unlocked), plus OnMicroRippleApplied and OnAnchorArrived
//     for the effect and arrival lines.
//   - the historic progress (code sprint 26): the historic
//     director's active chapter (quest name + current beat
//     text + completed / total beat counts), so the WBP_HUD
//     historic-progress panel can show it. The layout is the
//     designer's; this class only hands over the strings and
//     counts and fires OnHistoricProgressChanged whenever the
//     progress moves (chapter entered / left, beat completed,
//     choice made), plus the chapter / beat / choice events.
//   - the trials progress (code sprint 27): the trials
//     director's active trial (trial name + current beat text
//     + completed / total beat counts), so the WBP_HUD
//     trials-progress panel can show it. The layout is the
//     designer's; this class only hands over the strings and
//     counts and fires OnTrialsProgressChanged whenever the
//     progress moves (trial entered / left, beat completed,
//     choice made, beat failed), plus the trial / beat /
//     choice / fail events.
//   - cinematic started / finished / skipped: so the widget can
//     hide the gameplay HUD while a sequence plays.
//
// What it deliberately does NOT own:
//   - a HEALTH meter. There is no player health system in ECHO
//     (ECHO-CODE-7 design: being seen resets the beat, never a
//     death — there is nothing to damage the player with). The
//     HUD exposes stamina and headache as the two live meters;
//     if a health system is designed later, it plugs into the
//     same event pattern (a getter + an OnHealthChanged event).
//     No health value is invented here.
//   - the widget layout itself (WBP_HUD and
//     WBP_DialogueChoice), or any canvas drawing.
//     (The Timeline Sight visual effect and the flare / smoke
//     visuals used to be on this list too — they are in C++ now,
//     code sprint 14, ECHO-CODE-14.)

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/HUD.h"
#include "EchoCombatTypes.h"
#include "EchoCollectiblesJournal.h"
#include "EchoDialogueData.h"
#include "EchoQuestJournal.h"
#include "EchoScripShop.h"
#include "EchoTimelineTypes.h"
#include "EchoHUD.generated.h"

class AEchoCharacter;
class AEchoAnchorChapterDirector;
class AEchoCampaignDirector;
class AEchoEpilogueDirector;
class AEchoHubDirector;
class AEchoIntroDirector;
class AEchoAnchorDirector;
class AEchoCinematicDirector;
class AEchoDialogueDirector;
class AEchoEncounterDirector;
class AEchoGameMode;
class AEchoQuestDirector;
class AEchoHistoricDirector;
class AEchoTrialsDirector;
class UEchoFailStateListener;
class UEchoInteractionComponent;
class UEchoQuestJournal;
class UEchoScripShop;
class UEchoConversationSession;
class UUserWidget;

UCLASS()
class ECHO_API AEchoHUD : public AHUD
{
	GENERATED_BODY()

public:
	AEchoHUD();

	virtual void BeginPlay() override;
	virtual void Tick(float DeltaTime) override;

	// The UMG widget class for this HUD (WBP_HUD), assigned in the
	// editor on a Blueprint child of this HUD. Null until a
	// designer assigns it — the HUD works without it (data +
	// events only), it just has nothing on screen. The widget
	// binds to the events below in its own Event Construct.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|HUD")
	TSubclassOf<UUserWidget> HUDWidgetClass = nullptr;

	// The widget instance, or nullptr when no class is assigned.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|HUD")
	TObjectPtr<UUserWidget> HUDWidget = nullptr;

	// -- Live meters (polled, broadcast on change) -----------------------
	// Stamina 0..MaxStamina, from the player character. 0 when there
	// is no character yet (level loading).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetStamina() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetMaxStamina() const;

	// Headache 0..100, from the game mode's current save. 0 when
	// there is no save yet. Shared by Timeline Sight and time
	// travel (game_state.py add_headache).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetHeadache() const;

	// -- Interaction prompt ----------------------------------------------
	// Prompt text for the focused interactable, or empty when none.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FText GetInteractionPrompt() const;

	// The interactable currently in focus, or nullptr.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AActor* GetFocusedInteractable() const;

	// -- Timeline state / chapter -----------------------------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	ETimelineState GetTimelineState() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetCurrentChapter() const;

	// True while Timeline Sight is held (the character's flag).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsTimelineSightActive() const;

	// The sight effect's ramped intensity, 0..1 (0 when the sight
	// is off, 1 when it has been on for ~0.3 s). The widget reads
	// this to fade its own highlight with the ramp — the on/off
	// flag alone would snap it. 0 when there is no character yet.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetTimelineSightIntensity() const;

	// The Echo reveal-hold progress, 0..1 (code sprint 41,
	// ECHO-CODE-41): 0 when no hold is running, 1 when the hold
	// has run its 3 s on one Echo. The widget draws its hold
	// ring from this — the ring layout itself is a designer
	// step, this is the value it binds. 0 when there is no
	// character yet, and 0 again the moment a hold completes
	// or cancels (the completion itself is announced by the
	// journal's OnCollectibleFound, which this HUD already
	// forwards).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetSightRevealHoldProgress() const;

	// The Echo the running reveal hold is on, or NAME_None when
	// no hold is running. The widget reads the journal row off
	// this id to name the Echo under the hold ring.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetSightRevealHoldCollectibleId() const;

	// -- Encounter readout --------------------------------------------------
	// Highest suspicion across the living enemies of the active
	// encounter director, 0..100. 0 when no encounter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetHighestSuspicion() const;

	// Alert level from the highest suspicion, using the director's
	// own thresholds (30 Suspicious / 60 Alerted / 100 Hunting).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	EEchoAlertLevel GetAlertLevel() const;

	// Warning seconds from the active encounter's fairness spec
	// (combat_fairness.py). 0 when no encounter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetWarningSeconds() const;

	// Encounter id of the active encounter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetActiveEncounterId() const;

	// The active encounter's visible cue ("what the player can see
	// before the fight starts") and escape route, from its fairness
	// spec. Empty when no encounter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetEncounterVisibleCue() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetEncounterEscapeRoute() const;

	// -- Cinematics ---------------------------------------------------------
	// True while a cinematic sequence is playing.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsCinematicPlaying() const;

	// Sequence currently playing, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetCurrentCinematicId() const;

	// Last narration subtitle beat broadcast by the cinematic
	// director, and its focus actor. NAME_None when no shot has
	// played yet. The widget looks the caption up in
	// accessibility.NARRATION by this beat id — or calls
	// GetNarrationCaption, which resolves it from the generated
	// FEchoNarrationData table (code sprint 48).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetCurrentSubtitleBeat() const;

	// The narration caption text for a subtitle beat, brackets
	// included, from the generated FEchoNarrationData table
	// (the mirror of accessibility.py NARRATION, code sprint
	// 48). Empty when the beat has no narration caption — most
	// subtitle beats are dialogue beats, and their text comes
	// from the dialogue director, not here. The widget calls
	// this with GetCurrentSubtitleBeat() instead of carrying
	// its own copy of the caption table.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	static FString GetNarrationCaption(FName BeatId);

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetSubtitleFocusActor() const;

	// -- Fail state -----------------------------------------------------------
	// How many times any encounter has failed since this session
	// began (a failed stealth run — not a death counter, there
	// are no deaths). Read off the game mode's fail-state listener.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetFailCount() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetLastFailedEncounterId() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetLastCheckpointBeat() const;

	// -- Dialogue (code sprint 23) ----------------------------------------
	// The placed dialogue director, or nullptr when the level
	// placed none. The widget calls ChooseChoice on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoDialogueDirector* GetDialogueDirector() const { return CachedDialogueDirector; }

	// True while a dialogue session is open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsDialogueOpen() const;

	// The beat the open dialogue session is for, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetCurrentDialogueBeat() const;

	// The speaker of the open session, or empty when idle.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetDialogueSpeaker() const;

	// The choices the player may pick right now — the
	// trust-filtered offered list, in print order. Empty when
	// no session is open. The WBP_DialogueChoice widget reads
	// the option texts off this.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoDialogueChoice> GetAvailableChoices() const;

	// Seconds left on a timed dialogue session, or -1 when the
	// open session is untimed (or no session is open).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetDialogueSecondsLeft() const;

	// -- Conversation (code sprint 39) ----------------------------------
	// The conversation session, owned by the game mode
	// (created in its BeginPlay), or nullptr when the level
	// runs the template game mode. The widget calls
	// StartConversation / AdvanceConversation /
	// FinishConversation on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	UEchoConversationSession* GetConversationSession() const;

	// True while a conversation session is open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsConversationOpen() const;

	// The conversation the open session is for, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetCurrentConversationId() const;

	// The companion of the open session ("Dylan", "Charlie",
	// "Ava", "FAR leader"), or NAME_None when idle.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetCurrentConversationCompanion() const;

	// The display title of the open session ("<companion> —
	// <prompt>"), or empty when idle.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetCurrentConversationPrompt() const;

	// 0-based index of the last line shown, or -1 when no line
	// has been shown yet (or no session is open).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetCurrentConversationLineIndex() const;

	// How many lines the open conversation has (3 for every
	// conversation today), or 0 when idle.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetCurrentConversationTotalLines() const;

	// True while the open session still has a line to show.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool HasMoreConversationLines() const;

	// Speaker + text of the last line shown. While a session
	// is open and a line has been shown, this is the live
	// line; after the session closes it is the last line the
	// HUD saw, so the final line stays readable on screen.
	// Empty when no line has ever been shown.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetCurrentConversationLineSpeaker() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetCurrentConversationLineText() const;

	// The conversations available right now
	// (collectibles.py conversations_for): state matches, not
	// yet talked, state not past expiry — in generated table
	// order. Empty when no session is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FName> GetAvailableConversations() const;

	// True when the conversation can be started right now.
	// False for an unknown id, a non-conversation id, or when
	// no session is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsConversationAvailable(FName ConversationId) const;

	// True when the conversation has expired — the current
	// timeline state has moved past its ExpiresState. False
	// for an unknown id, a non-conversation id, or when no
	// session is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsConversationExpired(FName ConversationId) const;

	// True when the conversation is in the save's ErasedLog —
	// a timeline shift killed it (ECHO-CODE-40). False for an
	// unknown id, a non-conversation id (an erased quest id
	// is not an erased conversation), or when no session is
	// bound. Erased is not expired: hl_conv_dylan_seam is
	// erased by the S1 -> S1a ripple yet expires after S1a,
	// so at S1a it reads erased but not expired — the widget's
	// "gone" state reads this one when it wants the ripple
	// named.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsConversationErased(FName ConversationId) const;

	// -- Quest tracker (code sprint 24) -----------------------------------
	// The placed quest director, or nullptr when the level placed
	// none. The widget calls AcceptQuest / AdvanceStage on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoQuestDirector* GetQuestDirector() const { return CachedQuestDirector; }

	// True while a quest is active (the director's current quest).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsQuestActive() const;

	// The active quest's id, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetQuestTrackerQuestId() const;

	// The active quest's display name ("The Courier"), or empty
	// when no quest is active. The WBP_HUD quest-tracker panel
	// shows this with the current stage text below it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetQuestTrackerQuestName() const;

	// The active quest's current stage objective ("Photograph
	// the lab door."), or empty when no quest is active. This is
	// the tracker's line — the layout (where it sits, the torn
	// paper, the font) is the designer's WBP_HUD step, this is
	// only the text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetQuestTrackerStageText() const;

	// -- Quest journal (code sprint 36) ---------------------------------
	// The quest journal viewer, owned by the placed quest
	// director (created in its BeginPlay), or nullptr when the
	// level placed no quest director. The widget reads the
	// filtered lists off this — the HUD only forwards them, it
	// owns no journal state of its own except the open flag.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	UEchoQuestJournal* GetQuestJournal() const;

	// Open the journal (WBP_Journal): true when it was closed
	// and is now open. False when there is no journal to open
	// (no quest director placed) or it is already open. The
	// widget binds to OnQuestJournalOpened.
	UFUNCTION(BlueprintCallable, Category = "ECHO|HUD")
	bool OpenQuestJournal();

	// Close the journal: true when it was open and is now
	// closed. False when it was already closed. The widget binds
	// to OnQuestJournalClosed.
	UFUNCTION(BlueprintCallable, Category = "ECHO|HUD")
	bool CloseQuestJournal();

	// True while the journal is open. Plain HUD state — the
	// journal viewer itself (WBP_Journal) is a designer step;
	// this is only the open flag the pause menu / HUD reads.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsQuestJournalOpen() const { return bQuestJournalOpen; }

	// Every quest, in quests.py QUESTS order. Empty when no
	// journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoQuestJournalRow> GetQuestJournalRows() const;

	// The quests of one chain ("Side Labs", "FAR", "World", or
	// "Historic"), in QUESTS order. Empty when no journal is
	// bound, or for an unknown chain.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoQuestJournalRow> GetQuestJournalRowsForChain(FName Chain) const;

	// The quests in one status, in QUESTS order. Empty when no
	// journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoQuestJournalRow> GetQuestJournalRowsForStatus(EEchoQuestStatus Status) const;

	// The combined filter: ChainFilter NAME_None means any
	// chain, StatusFilter All means any status. Availability at
	// the current timeline state is the Available status. Empty
	// when no journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoQuestJournalRow> GetQuestJournalRowsFiltered(FName ChainFilter, EEchoQuestJournalStatusFilter StatusFilter) const;

	// The erased quests, in ErasedLog order — the order they
	// died. Empty when no journal is bound, or when nothing is
	// erased.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoQuestJournalRow> GetErasedQuestJournalRows() const;

	// One quest's row, or the empty row (QuestId NAME_None) for
	// an unknown id. Empty when no journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FEchoQuestJournalRow GetQuestJournalRow(FName QuestId) const;

	// The save's scrip balance (the journal shows it; the spend
	// path is the scrip shop, code sprint 42 — the shop's
	// GetScripBalance reads the same number). 0 when no journal
	// is bound or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetQuestJournalScripBalance() const;

	// The save's FAR trust (the same number the S3a gate reads).
	// 0 when no journal is bound or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetQuestJournalFarTrust() const;

	// How many quests the table holds (97). 0 when no journal
	// is bound — the count is table data, but the HUD only
	// answers through the bound journal.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetQuestJournalTotalCount() const;

	// How many quests are in one status right now. 0 when no
	// journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetQuestJournalCountForStatus(EEchoQuestStatus Status) const;

	// -- Scrip shop (code sprint 42) ------------------------------------
	// The scrip shop, owned by the placed quest director
	// (created in its BeginPlay, right after the journal), or
	// nullptr when the level placed no quest director. The
	// widget reads the rows and buys through this — the HUD
	// only forwards them, it owns no shop state of its own
	// except the open flag.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	UEchoScripShop* GetScripShop() const;

	// Open the shop (WBP_Shop — no menus.py checklist exists
	// for a shop screen yet; the layout is a designer step):
	// true when it was closed and is now open. False when
	// there is no shop to open (no quest director placed) or
	// it is already open. The widget binds to
	// OnScripShopOpened.
	UFUNCTION(BlueprintCallable, Category = "ECHO|HUD")
	bool OpenScripShop();

	// Close the shop: true when it was open and is now closed.
	// False when it was already closed. The widget binds to
	// OnScripShopClosed.
	UFUNCTION(BlueprintCallable, Category = "ECHO|HUD")
	bool CloseScripShop();

	// True while the shop is open. Plain HUD state — the shop
	// screen itself (WBP_Shop) is a designer step; this is
	// only the open flag the pause menu / HUD reads.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsScripShopOpen() const { return bScripShopOpen; }

	// Buy a shop item through the shop: the purchase result
	// (Success is the only result that moves scrip). False
	// when there is no shop to buy from (no quest director
	// placed) — the result then reads NoShop. The widget calls
	// this on the buy button and shows the refusal reason off
	// the result (already owned vs not enough scrip).
	UFUNCTION(BlueprintCallable, Category = "ECHO|HUD")
	EEchoScripPurchaseResult BuyScripItem(FName ItemId);

	// Every shop item, in hub_economy.py ITEMS order, with its
	// live state (owned count, already-owned, can-buy). Empty
	// when no shop is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoScripShopRow> GetScripShopRows() const;

	// One shop item's row, or the empty row (ItemId NAME_None)
	// for an unknown id. Empty when no shop is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FEchoScripShopRow GetScripShopRow(FName ItemId) const;

	// The save's scrip balance — the scrip-balance hook, read
	// off the shop (the same number the quest journal shows).
	// 0 when no shop is bound or no save is loaded. The widget
	// re-reads this on OnScripShopChanged.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetScripShopBalance() const;

	// How many times an item has been bought. 0 for an unknown
	// id, or when no shop is bound, or with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetScripShopPurchaseCount(FName ItemId) const;

	// True when the item has been bought at least once. False
	// for an unknown id, or when no shop is bound, or with no
	// save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsScripShopItemOwned(FName ItemId) const;

	// The last purchase — the second half of the
	// scrip-balance hook. The item id of the most recent
	// successful buy (NAME_None when nothing has been bought
	// yet this session) and the price paid for it (0 then).
	// Runtime only — a reload reads NAME_None / 0 until the
	// next buy. The widget shows these as the "last purchase"
	// line next to the balance.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetLastPurchasedScripItemId() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetLastScripPurchasePrice() const;

	// How many items the catalog holds (6). 0 when no shop is
	// bound — the count is table data, but the HUD only
	// answers through the bound shop.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetScripShopItemCount() const;

	// -- Collectibles journal (code sprint 37) -------------------------
	// The collectibles journal viewer, owned by the game mode
	// (created in its BeginPlay), or nullptr when the level
	// runs the template game mode. The widget reads the
	// filtered lists off this — the HUD only forwards them, it
	// owns no journal state of its own except the open flag.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	UEchoCollectiblesJournal* GetCollectiblesJournal() const;

	// Open the journal (WBP_Journal): true when it was closed
	// and is now open. False when there is no journal to open
	// (the template game mode) or it is already open. The
	// widget binds to OnCollectiblesJournalOpened. The quest
	// journal has its own open flag (IsQuestJournalOpen) —
	// the two journals are two tabs of the one WBP_Journal
	// screen, and each tab tracks its own open state here.
	UFUNCTION(BlueprintCallable, Category = "ECHO|HUD")
	bool OpenCollectiblesJournal();

	// Close the journal: true when it was open and is now
	// closed. False when it was already closed. The widget binds
	// to OnCollectiblesJournalClosed.
	UFUNCTION(BlueprintCallable, Category = "ECHO|HUD")
	bool CloseCollectiblesJournal();

	// True while the collectibles journal is open. Plain HUD
	// state — the journal viewer itself (WBP_Journal) is a
	// designer step; this is only the open flag the pause menu
	// / HUD reads.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsCollectiblesJournalOpen() const { return bCollectiblesJournalOpen; }

	// Every collectible, in menus.py journal_pages order.
	// Empty when no journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoCollectibleRow> GetCollectibleRows() const;

	// The collectibles of one type (Echo / Ledger / Journal /
	// FieldNote / Conversation), in table order. Empty when no
	// journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoCollectibleRow> GetCollectibleRowsForType(EEchoCollectibleType Type) const;

	// The found (true) or not-yet-found (false) collectibles,
	// in table order. Empty when no journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoCollectibleRow> GetCollectibleRowsForFound(bool bFound) const;

	// The combined filter: TypeFilter All means any type,
	// FoundFilter All means any found state. Empty when no
	// journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoCollectibleRow> GetCollectibleRowsFiltered(EEchoCollectibleTypeFilter TypeFilter, EEchoCollectibleFoundFilter FoundFilter) const;

	// One collectible's row, or the empty row (CollectibleId
	// NAME_None) for an unknown id. Empty when no journal is
	// bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FEchoCollectibleRow GetCollectibleRow(FName CollectibleId) const;

	// The erased entries, in ErasedLog order — the order they
	// died (quests AND conversations). Empty when no journal
	// is bound, or when nothing is erased.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FEchoErasedCollectibleRow> GetErasedCollectibleRows() const;

	// How many collectibles the table holds (273). 0 when no
	// journal is bound — the count is table data, but the HUD
	// only answers through the bound journal.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetCollectibleTotalCount() const;

	// How many collectibles are of one type (87 / 10 / 88 /
	// 6 / 82). 0 when no journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetCollectibleTotalCountForType(EEchoCollectibleType Type) const;

	// How many collectibles are found right now. 0 when no
	// journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetCollectibleFoundCount() const;

	// How many collectibles of one type are found right now.
	// 0 when no journal is bound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetCollectibleFoundCountForType(EEchoCollectibleType Type) const;

	// -- Anchor list (code sprint 25) ---------------------------------
	// The placed anchor director, or nullptr when the level
	// placed none. The widget calls MarkAnchorOpen /
	// MarkAnchorComplete / NotifyAnchorArrived /
	// ApplyMicroRipple on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoAnchorDirector* GetAnchorDirector() const { return CachedAnchorDirector; }

	// All 54 anchor ids, in time_travel.py ANCHORS order
	// (A1..A11, R1..R3, H1..H40) — the order the WBP_HUD anchor
	// list shows them in. Empty when no director is placed
	// (the list itself is data, but the travelled state it
	// shows needs the director — without one there is nothing
	// to list).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FName> GetKnownAnchors() const;

	// Anchors Josh can travel to right now (the director's
	// available list). Empty when no director is placed.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FName> GetAvailableAnchors() const;

	// Anchors the save has travelled to, in anchor order.
	// Empty when no director is placed.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	TArray<FName> GetTravelledAnchors() const;

	// True when the save carries the travelled_<anchor> flag.
	// False when no director is placed.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsAnchorTravelled(FName AnchorId) const;

	// True when the anchor is known and available right now.
	// False when no director is placed.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	bool IsAnchorAvailable(FName AnchorId) const;

	// The anchor's display name ("2010, the bodega robbery
	// day") and date ("Jan 22, 2010"), from FEchoAnchorData —
	// the table, not the director, so a row can be named even
	// before any director is placed. Empty for an unknown id.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetAnchorDisplayName(FName AnchorId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetAnchorDisplayDate(FName AnchorId) const;

	// -- Historic progress (code sprint 26) ------------------------------
	// The placed historic director, or nullptr when the level
	// placed none. The widget calls EnterChapter / AdvanceBeat /
	// RecordHistoricChoice on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoHistoricDirector* GetHistoricDirector() const { return CachedHistoricDirector; }

	// The active historic chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetHistoricProgressChapterId() const;

	// The active chapter's quest display name ("Paper, 105
	// CE"), or empty when no chapter is active. The WBP_HUD
	// historic-progress panel shows this with the beat text
	// below it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetHistoricProgressQuestName() const;

	// "Beat 3 of 10 — The Recipe": the active chapter's
	// current beat line, or empty when no chapter is active.
	// This is the progress line — the layout (where it sits,
	// the torn paper, the font) is the designer's WBP_HUD
	// step, this is only the text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetHistoricProgressBeatText() const;

	// The active chapter's current beat objective, or empty
	// when no chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetHistoricProgressStageText() const;

	// How many of the active chapter's beats are complete, and
	// how many the chapter has (0 when no chapter is active).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetHistoricProgressCompletedBeats() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetHistoricProgressTotalBeats() const;

	// -- Trials progress (code sprint 27) --------------------------------
	// The placed trials director, or nullptr when the level
	// placed none. The widget calls EnterTrial / AdvanceBeat /
	// RecordTrialChoice / FailBeat on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoTrialsDirector* GetTrialsDirector() const { return CachedTrialsDirector; }

	// The active trial, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetTrialsProgressTrialId() const;

	// The active trial's display name ("The Fire of '78"), or
	// empty when no trial is active. The WBP_HUD
	// trials-progress panel shows this with the beat text
	// below it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetTrialsProgressTrialName() const;

	// "Beat 3 of 30 — Rooftop Chase": the active trial's
	// current beat line, or empty when no trial is active.
	// This is the progress line — the layout (where it sits,
	// the font) is the designer's WBP_HUD step, this is only
	// the text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetTrialsProgressBeatText() const;

	// The active trial's current beat objective, or empty
	// when no trial is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetTrialsProgressStageText() const;

	// How many of the active trial's beats are complete, and
	// how many the trial has (0 when no trial is active).
	// The completed count counts every beat of the chain
	// (including Trial 1's suffixed beats) — the HUD count,
	// not the TrialProgress save rule.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetTrialsProgressCompletedBeats() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetTrialsProgressTotalBeats() const;

	// -- Anchor-chapter progress (code sprint 28) ----------------------
	// The placed anchor-chapter director, or nullptr when the
	// level placed none. The widget calls EnterChapter /
	// AdvanceBeat / RecordAnchorChoice on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoAnchorChapterDirector* GetAnchorChapterDirector() const { return CachedAnchorChapterDirector; }

	// The active anchor chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetAnchorChapterProgressChapterId() const;

	// The active chapter's display name ("The Robbery Day"),
	// or empty when no chapter is active. The WBP_HUD
	// anchor-chapter-progress panel shows this with the beat
	// text below it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetAnchorChapterProgressChapterName() const;

	// "Beat 3 of 21 — Three Flickers": the active chapter's
	// current beat line, or empty when no chapter is active.
	// This is the progress line — the layout (where it sits,
	// the font) is the designer's WBP_HUD step, this is only
	// the text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetAnchorChapterProgressBeatText() const;

	// The active chapter's current beat objective, or empty
	// when no chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetAnchorChapterProgressStageText() const;

	// How many of the active chapter's beats are complete, and
	// how many the chapter has (0 when no chapter is active).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetAnchorChapterProgressCompletedBeats() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetAnchorChapterProgressTotalBeats() const;

	// -- Hub progress (code sprint 30) ---------------------------------
	// The placed hub director, or nullptr when the level placed
	// none. The widget calls EnterChapter / AdvanceBeat /
	// RecordHubChoice on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoHubDirector* GetHubDirector() const { return CachedHubDirector; }

	// The active hub chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetHubProgressChapterId() const;

	// The active chapter's display name ("Two Worlds"), or empty
	// when no chapter is active. The WBP_HUD hub-progress panel
	// shows this with the beat text below it. The names are
	// descriptive labels from Docs/josh-arc-plan.md and
	// rivers_runtime.py, not Hunter-approved titles.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetHubProgressChapterName() const;

	// "Beat 3 of 10 — The Billboard": the active chapter's
	// current beat line, or empty when no chapter is active.
	// This is the progress line — the layout (where it sits,
	// the font) is the designer's WBP_HUD step, this is only
	// the text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetHubProgressBeatText() const;

	// The active chapter's current beat objective, or empty
	// when no chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetHubProgressStageText() const;

	// How many of the active chapter's beats are complete, and
	// how many the chapter has (0 when no chapter is active).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetHubProgressCompletedBeats() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetHubProgressTotalBeats() const;

	// -- Intro progress (code sprint 32) -------------------------------
	// The placed intro director, or nullptr when the level placed
	// none. The widget calls EnterChapter / AdvanceBeat /
	// RecordIntroChoice on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoIntroDirector* GetIntroDirector() const { return CachedIntroDirector; }

	// The active intro chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetIntroProgressChapterId() const;

	// The active chapter's display name ("The Unveiling"), or
	// empty when no chapter is active. The WBP_HUD
	// intro-progress panel shows this with the beat text below
	// it. The names are descriptive labels from
	// Docs/intro-plan.md, not Hunter-approved titles.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetIntroProgressChapterName() const;

	// "Beat 3 of 7 — The Reveal": the active chapter's current
	// beat line, or empty when no chapter is active. This is
	// the progress line — the layout (where it sits, the font)
	// is the designer's WBP_HUD step, this is only the text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetIntroProgressBeatText() const;

	// The active chapter's current beat objective, or empty
	// when no chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetIntroProgressStageText() const;

	// How many of the active chapter's beats are complete, and
	// how many the chapter has (0 when no chapter is active).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetIntroProgressCompletedBeats() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetIntroProgressTotalBeats() const;

	// -- Campaign progress (code sprint 31) --------------------------
	// The placed campaign director, or nullptr when the level
	// placed none. The widget calls StartCampaign /
	// ResumeCampaign on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoCampaignDirector* GetCampaignDirector() const { return CachedCampaignDirector; }

	// The current campaign chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetCampaignProgressChapterId() const;

	// The current chapter's display name ("The Unveiling"), or
	// empty when the campaign is complete or no save is loaded.
	// The WBP_HUD campaign-progress panel shows this with the
	// beat text below it. The names are descriptive labels from
	// Docs/intro-plan.md, the trials director's names, and
	// Docs/josh-arc-plan.md — not Hunter-approved titles.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetCampaignProgressChapterName() const;

	// "Beat 137 of 214 — The Severed Line": the campaign's
	// current beat line, or empty when the campaign is complete
	// or no save is loaded. This is the progress line — the
	// layout (where it sits, the font) is the designer's
	// WBP_HUD step, this is only the text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetCampaignProgressBeatText() const;

	// The campaign's current beat objective, or empty when the
	// campaign is complete or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetCampaignProgressStageText() const;

	// How many of the 214 campaign beats are complete, and the
	// campaign total (0 when no save is loaded). Detour beats
	// never count — they are not in the order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetCampaignProgressCompletedBeats() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetCampaignProgressTotalBeats() const;

	// Campaign progress, 0.0-100.0 (completed / 214).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	float GetCampaignProgressPercent() const;

	// -- Epilogue progress (code sprint 35) ---------------------------
	// The placed epilogue director, or nullptr when the level placed
	// none. The widget calls EnterEpilogue / AdvanceBeat /
	// RecordEpilogueChoice on it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	AEchoEpilogueDirector* GetEpilogueDirector() const { return CachedEpilogueDirector; }

	// The walk's chapter id ("E"), or NAME_None when the walk is
	// not active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetEpilogueProgressChapterId() const;

	// The walk's display name ("Echo"), or empty when the walk is
	// not active. The WBP_HUD epilogue-progress panel shows this
	// with the beat text below it. The name is a descriptive
	// label from Docs/josh-arc-plan.md, not a Hunter-approved
	// title.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetEpilogueProgressChapterName() const;

	// "Beat 3 of 6 — The Wall Comes Down": the walk's current
	// beat line, or empty when the walk is not active. This is
	// the progress line — the layout (where it sits, the font)
	// is the designer's WBP_HUD step, this is only the text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetEpilogueProgressBeatText() const;

	// The walk's current beat objective, or empty when the walk
	// is not active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetEpilogueProgressStageText() const;

	// How many of the walk's beats are complete, and how many
	// the walk has (0 when the walk is not active).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetEpilogueProgressCompletedBeats() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	int32 GetEpilogueProgressTotalBeats() const;

	// The primary ending lens (the first earned lens, in
	// ENDING_LENSES order), or NAME_None when no epilogue
	// director is placed or no save is loaded. The ending-lens
	// gating question is NOT decided here — this reads the hub
	// director's live rule through the epilogue director.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FName GetEpiloguePrimaryEndingLens() const;

	// The primary lens's title, or empty when there is none.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetEpilogueEndingLensTitle() const;

	// The ending summary (the earned lenses' summaries joined
	// with " / "), or empty when no epilogue director is placed
	// or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|HUD")
	FString GetEpilogueEndingSummary() const;

	// -- Widget events (the WBP_HUD bindings) ------------------------------
	// Fired when stamina changes (throttled: only on a real change).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnStaminaChanged(float CurrentStamina, float MaxStamina);

	// Fired when the headache meter changes.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHeadacheChanged(float Headache);

	// Fired when the focused interactable changes (including to
	// none): show the prompt, or hide it.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnInteractionPromptChanged(FText Prompt, AActor* Target);

	// Fired when Timeline Sight starts (true) or stops (false).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnTimelineSightChanged(bool bActive);

	// Fired when the sight's ramped intensity changes (0.01
	// epsilon — the same throttling as the meters). The widget
	// fades its highlight with this, instead of snapping on the
	// on/off event above.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnTimelineSightIntensityChanged(float Intensity);

	// Fired when the Echo reveal-hold progress changes (code
	// sprint 41, ECHO-CODE-41 — 0.01 epsilon, the same
	// throttling as the meters). The widget drives its hold
	// ring from this; the ring layout itself is a designer
	// step. The progress goes to 0 on completion (the found
	// toast comes from OnCollectibleFound) and on cancel.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnSightRevealProgressChanged(float Progress);

	// Fired when the alert level, the highest suspicion, or the
	// warning seconds change.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAlertLevelChanged(EEchoAlertLevel NewLevel, float HighestSuspicion, float WarningSeconds);

	// Fired when an encounter starts, clears, or fails.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnEncounterStarted(FName EncounterId);

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnEncounterCleared(FName EncounterId);

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnEncounterFailed(FName EncounterId, FName CheckpointBeat);

	// Fired when a cinematic starts, finishes, or is skipped, and
	// when the shot changes. The widget hides the gameplay HUD
	// while a sequence plays and shows it again on finish / skip.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCinematicStarted(FName SequenceId);

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCinematicFinished(FName SequenceId);

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCinematicSkipped(FName SequenceId);

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCinematicShotChanged(FName SequenceId, FName ShotLabel);

	// Fired when the cinematic director broadcasts a narration
	// subtitle beat: the widget looks the caption up by beat id.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCinematicSubtitle(FName SubtitleBeat, FName FocusActor);

	// Fired after a checkpoint replay completes (player restored,
	// encounter re-armed). The widget shows "Seen — back to the
	// checkpoint" (or the checkpoint beat's own text).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCheckpointReplayed(FName EncounterId, FName CheckpointBeat);

	// Fired when a dialogue session opens: the beat and its
	// speaker. The widget reads the choices off
	// GetAvailableChoices.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnDialogueOpened(FName BeatId, FString Speaker);

	// Fired when the player picks (or the timer auto-picks):
	// the beat, the choice id the save records, the option
	// tag, and the effect followup line.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnDialogueChoicePicked(FName BeatId, FName ChoiceId, FName ChoiceTag, FString Followup);

	// Fired when a dialogue session closes with a pick: the
	// beat, the choice id, and whether the pick was a timed-out
	// default.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnDialogueClosed(FName BeatId, FName ChoiceId, bool bTimedOut);

	// Fired when a dialogue session is cancelled with no pick.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnDialogueCancelled(FName BeatId);

	// Fired when a pick is made: the beat, the speaker, and the
	// response line the game shows back. The widget shows this
	// as the dialogue subtitle — the text comes with the event,
	// because the response belongs to the picked choice, not
	// to the beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnDialogueResponse(FName BeatId, FString Speaker, FString ResponseText);

	// -- Conversation events (code sprint 39) ---------------------------
	// Fired when a conversation session opens: the
	// conversation id, its companion, and its display title.
	// The widget reads the first line off
	// AdvanceConversation.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnConversationStarted(FName ConversationId, FName Companion, FString DisplayTitle);

	// Fired when a conversation line is shown: the
	// conversation id, the speaker, the line text, its
	// 0-based index, and the total line count. The widget
	// shows the speaker + text as the conversation subtitle —
	// the text comes with the event, because the line belongs
	// to the conversation, not to a beat the widget could look
	// up.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnConversationLine(FName ConversationId, FString Speaker, FString LineText, int32 LineIndex, int32 TotalLines);

	// Fired when a conversation session finishes: the
	// conversation id and whether the award landed (the
	// talked_<id> flag was newly recorded).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnConversationFinished(FName ConversationId, bool bAwarded);

	// Fired when a conversation session is cancelled with no
	// finish.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnConversationCancelled(FName ConversationId);

	// -- Quest tracker events (code sprint 24) ----------------------------
	// Fired when a quest is accepted: the quest id. The widget
	// reads the name and stage text off the getters.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestAccepted(FName QuestId);

	// Fired when a stage beat completes: the quest and the beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestStageAdvanced(FName QuestId, FName BeatId);

	// Fired when a quest completes: the quest, the save's FAR
	// trust after the completion, and the scrip paid.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestCompleted(FName QuestId, int32 FarTrust, int32 ScripPaid);

	// Fired when a quest expires on a timeline move: the quest
	// and the states moved between ("Erased" notice).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestErased(FName QuestId, ETimelineState FromState, ETimelineState ToState);

	// Fired when the active quest is abandoned (FailQuest).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestFailed(FName QuestId, FString Reason);

	// Fired whenever the tracked quest or its stage changes
	// (accepted, stage advanced, completed, erased, failed):
	// the tracked quest id (NAME_None when nothing is tracked),
	// its name, and its current stage text. The widget shows
	// these three values as the tracker panel; the other quest
	// events above carry the detail for the journal / notices.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestTrackerChanged(FName QuestId, FString QuestName, FString StageText);

	// -- Quest journal events (code sprint 36) --------------------------
	// Fired when the journal opens / closes (OpenQuestJournal /
	// CloseQuestJournal). The widget shows / hides the journal
	// screen (WBP_Journal).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestJournalOpened();

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestJournalClosed();

	// Fired whenever any quest changes (accepted, stage
	// advanced, completed, erased, failed) — the same five
	// moments the quest events above fire, plus the tracker
	// change. The widget re-reads the journal getters on this:
	// the list itself is data, not an event payload. This reuses
	// the quest director's delegates — there is no second event
	// system on the journal.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnQuestJournalChanged();

	// -- Scrip shop events (code sprint 42) ---------------------------
	// Fired when the shop opens / closes (OpenScripShop /
	// CloseScripShop). The widget shows / hides the shop screen
	// (WBP_Shop).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnScripShopOpened();

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnScripShopClosed();

	// Fired when an item is bought: the item, the price paid,
	// and the save's scrip balance AFTER the deduction. The
	// widget shows the purchase notice (and re-reads the shop
	// getters on OnScripShopChanged below). This forwards the
	// shop's OnScripItemPurchased delegate — the shop's one
	// delegate, bound in BindWorldActors.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnScripItemPurchased(FName ItemId, int32 PricePaid, int32 NewBalance);

	// Fired whenever an item is bought — the same moment
	// OnScripItemPurchased above fires. The widget re-reads the
	// shop getters on this: the list itself is data, not an
	// event payload. There is no second event system on the
	// shop: the purchase announcement is the shop's
	// OnScripItemPurchased, and this is the HUD's re-read
	// signal on top of it.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnScripShopChanged();

	// -- Collectibles journal events (code sprint 37) ---------------
	// Fired when the collectibles journal opens / closes
	// (OpenCollectiblesJournal / CloseCollectiblesJournal).
	// The widget shows / hides the journal screen
	// (WBP_Journal).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCollectiblesJournalOpened();

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCollectiblesJournalClosed();

	// Fired when a collectible is found: the collectible id
	// and its type. The widget shows the found notice (and
	// re-reads the journal getters on
	// OnCollectiblesJournalChanged below). This forwards the
	// journal's OnCollectibleFound delegate — the journal's
	// one delegate, bound in BindWorldActors.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCollectibleFound(FName CollectibleId, EEchoCollectibleType Type);

	// Fired whenever a collectible is found — the same moment
	// OnCollectibleFound above fires. The widget re-reads the
	// journal getters on this: the list itself is data, not
	// an event payload. There is no second event system on
	// the journal: the found announcement is the journal's
	// OnCollectibleFound, and this is the HUD's re-read
	// signal on top of it.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCollectiblesJournalChanged();

	// -- Anchor list events (code sprint 25) --------------------------
	// Fired whenever the anchor list changes (a jump landed, the
	// field rig unlocked, an anchor opened / completed). The
	// widget re-reads GetKnownAnchors / GetAvailableAnchors /
	// GetTravelledAnchors on this — the list itself is data,
	// not an event payload.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAnchorListChanged();

	// Fired when a micro-ripple lands: the anchor, the act, the
	// flag set, and the present-state effect text. The widget
	// shows the effect line.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnMicroRippleApplied(FName AnchorId, FName Act, FName Flag, FString Effect);

	// Fired when the player arrives in an anchor map: the anchor
	// and its arrival beat. The widget shows the arrival line.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAnchorArrived(FName AnchorId, FName ArrivalBeat);

	// -- Historic progress events (code sprint 26) ----------------------
	// Fired when a historic chapter is entered: the chapter id.
	// The widget reads the quest name and beat text off the
	// getters.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHistoricChapterStarted(FName ChapterId);

	// Fired when a historic chapter beat completes: the chapter
	// and the beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHistoricBeatCompleted(FName ChapterId, FName BeatId);

	// Fired when a historic chapter's last beat completes: the
	// chapter and its quest id.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHistoricChapterCompleted(FName ChapterId, FName QuestId);

	// Fired when a historic choice is recorded: the beat, the
	// tag, the flag set (NAME_None for a tone-only pick), and
	// the follow-up line. The widget shows the follow-up.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHistoricChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	// Fired whenever the historic progress changes (chapter
	// entered / left, beat completed, choice made): the active
	// chapter (NAME_None when none is active), the current
	// beat's 0-based index (-1 when none), and the chapter's
	// beat count. The widget re-reads the progress getters on
	// this.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHistoricProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	// -- Trials progress events (code sprint 27) ------------------------
	// Fired when a trial is entered: the trial id. The widget
	// reads the trial name and beat text off the getters.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnTrialStarted(FName TrialId);

	// Fired when a trial beat completes: the trial and the
	// beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnTrialBeatCompleted(FName TrialId, FName BeatId);

	// Fired when a trial's last beat completes: the trial, its
	// chapter, the return chapter, and the return map.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnTrialCompleted(FName TrialId, FName ChapterId, FName ReturnChapter, FName ReturnMap);

	// Fired when a trial choice is recorded: the beat, the tag,
	// the flag set, and the follow-up line. The widget shows
	// the follow-up.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnTrialChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	// Fired when a trial beat fails: the beat, the retry beat
	// (always the beat itself), and the world reaction. The
	// widget shows the reaction; the beat stays current, so
	// the player retries it.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnTrialBeatFailed(FName BeatId, FName RetryBeat, FString Consequence);

	// Fired whenever the trials progress changes (trial
	// entered / left, beat completed, choice made, beat
	// failed): the active trial (NAME_None when none is
	// active), the current beat's 0-based index (-1 when
	// none), and the trial's beat count. The widget re-reads
	// the progress getters on this.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnTrialsProgressChanged(FName TrialId, int32 BeatIndex, int32 BeatCount);

	// -- Anchor-chapter progress events (code sprint 28) --------------
	// Fired when an anchor chapter is entered: the chapter id.
	// The widget reads the chapter name and beat text off the
	// getters.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAnchorChapterStarted(FName ChapterId);

	// Fired when an anchor chapter beat completes: the chapter
	// and the beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAnchorChapterBeatCompleted(FName ChapterId, FName BeatId);

	// Fired when an anchor chapter's last beat completes: the
	// chapter.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAnchorChapterCompleted(FName ChapterId);

	// Fired when an anchor choice is recorded: the beat, the
	// tag, the flag set (NAME_None for A2B.5 stay_silent),
	// and the follow-up line. The widget shows the follow-up.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAnchorChapterChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	// Fired when a beat touches a fixed point (A3B.7 only):
	// the beat, the fixed point, and the snap-back message.
	// The widget shows the message; the beat still completes
	// and the chapter continues.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAnchorChapterFixedPointTouched(FName BeatId, FName FixedPoint, FString Message);

	// Fired whenever the anchor-chapter progress changes
	// (chapter entered / left, beat completed, choice made):
	// the active chapter (NAME_None when none is active),
	// the current beat's 0-based index (-1 when none), and
	// the chapter's beat count. The widget re-reads the
	// progress getters on this.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnAnchorChapterProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	// -- Hub progress events (code sprint 30) -------------------------
	// Fired when a hub chapter is entered: the chapter id. The
	// widget reads the chapter name and beat text off the
	// getters.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHubChapterStarted(FName ChapterId);

	// Fired when a hub chapter beat completes: the chapter and
	// the beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHubBeatCompleted(FName ChapterId, FName BeatId);

	// Fired when a hub chapter's last beat completes: the
	// chapter, the next chapter (NAME_None at the epilogue),
	// and the next chapter's map (NAME_None at the epilogue).
	// Level code enters the next chapter via
	// StartHubChapter — and at the four trial joints (after
	// ch. 11, 11b, 13b, 14) it checks the trials director
	// FIRST (the T4–T7 detours).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHubChapterCompleted(FName ChapterId, FName NextChapter, FName NextMap);

	// Fired when a hub choice is recorded: the beat, the tag,
	// the flag set, and the follow-up line. The widget shows
	// the follow-up.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHubChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	// Fired when a story-beat note is broadcast (J08.4, J08.8,
	// J08.9, J13B.2, J15.4, J19.4): the beat and the note.
	// The widget shows the note; nothing else changes.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHubStoryBeatNoted(FName BeatId, FString Note);

	// Fired whenever the hub progress changes (chapter entered
	// / left, beat completed, choice made): the active chapter
	// (NAME_None when none is active), the current beat's
	// 0-based index (-1 when none), and the chapter's beat
	// count. The widget re-reads the progress getters on this.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHubProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	// Fired when an ending lens is newly earned: the lens id.
	// The widget reads the lens title and summary off the
	// director (GetEndingLensTitle / GetEndingLensSummary).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHubEndingLensEarned(FName LensId);

	// Fired when the earned ending-lens set changes. The
	// widget re-reads GetEarnedEndingLenses on the director.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnHubEndingLensesChanged();

	// -- Intro progress events (code sprint 32) -----------------------
	// Fired when an intro chapter is entered: the chapter id.
	// The widget reads the chapter name and beat text off the
	// getters.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnIntroChapterStarted(FName ChapterId);

	// Fired when an intro chapter beat completes: the chapter
	// and the beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnIntroBeatCompleted(FName ChapterId, FName BeatId);

	// Fired when an intro chapter's last beat completes: the
	// chapter, the next chapter ("6" for ch. 5 — Trial 1), and
	// the next chapter's map (L_Trial1_Riverside2008 for ch.
	// 5). Level code enters the next chapter via
	// StartIntroChapter — or StartTrial for ch. 5.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnIntroChapterCompleted(FName ChapterId, FName NextChapter, FName NextMap);

	// Fired when an intro choice is recorded: the beat, the
	// tag, the flag set, and the follow-up line. The widget
	// shows the follow-up.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnIntroChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	// Fired when a story-beat note is broadcast (I03, S04):
	// the beat and the note. The widget shows the note;
	// nothing else changes.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnIntroStoryBeatNoted(FName BeatId, FString Note);

	// Fired whenever the intro progress changes (chapter
	// entered / left, beat completed, choice made): the active
	// chapter (NAME_None when none is active), the current
	// beat's 0-based index (-1 when none), and the chapter's
	// beat count. The widget re-reads the progress getters on
	// this.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnIntroProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	// -- Campaign progress events (code sprint 31) --------------------
	// Fired when the campaign starts: the chapter id ("P"). The
	// widget reads the chapter name and beat text off the
	// getters.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCampaignStarted(FName ChapterId);

	// Fired when the campaign resumes from a save: the chapter
	// resumed at.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCampaignResumed(FName ChapterId);

	// Fired when a campaign beat completes: the chapter and
	// the beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCampaignBeatCompleted(FName ChapterId, FName BeatId);

	// Fired when the derived current chapter moves: the old
	// chapter and the new one (NAME_None when the campaign
	// just completed).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCampaignChapterChanged(FName OldChapter, FName NewChapter);

	// Fired when a chapter's last beat completes: the chapter,
	// the next chapter in the full order (via the detour),
	// the next chapter on the direct path, and the direct next
	// map (the map the campaign lands on when following the
	// direct path — level code checks the trials director
	// first at the four trial joints).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCampaignChapterCompleted(FName ChapterId, FName NextChapter, FName NextDirectChapter, FName NextMap);

	// Fired when the campaign's last beat (JE.9) completes:
	// the primary ending lens. The widget reads the earned
	// set off the director (GetEarnedEndingLenses).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCampaignCompleted(FName PrimaryLens);

	// Fired whenever the campaign progress changes (campaign
	// started / resumed / left, beat completed, chapter
	// changed): the active chapter (NAME_None when none is
	// active), the current beat's 0-based index in the
	// 214-beat order (-1 when the campaign is complete), and
	// the campaign's total beat count (214). The widget
	// re-reads the progress getters on this.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnCampaignProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	// -- Epilogue progress events (code sprint 35) --------------------
	// Fired when the epilogue walk is entered. The widget reads
	// the chapter name and beat text off the getters.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnEpilogueStarted();

	// Fired when an epilogue walk beat completes: the beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnEpilogueBeatCompleted(FName BeatId);

	// Fired when the JE.8 choice is recorded: the beat, the
	// tag, the flag set (NAME_None — JE.8 is tone-only, it sets
	// no flag), and the follow-up line (the option's response).
	// The widget shows the response.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnEpilogueChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	// Fired whenever the epilogue progress changes (walk
	// entered / left, beat completed, choice made): the current
	// beat's 0-based index (-1 when none) and the walk's beat
	// count (6). The widget re-reads the progress getters on
	// this. There is NO OnEpilogueCompleted event here: the
	// campaign's OnCampaignCompleted (above) IS the completion
	// event — JE.9 is the campaign's last beat.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|HUD")
	void OnEpilogueProgressChanged(int32 BeatIndex, int32 BeatCount);

protected:
	// Resolve the game mode / character / interaction component.
	// Called from BeginPlay and re-tried in Tick while anything
	// is null (the HUD can exist before the pawn spawns).
	void ResolveReferences();

	// Bind to the placed directors and the fail-state listener.
	// Called from BeginPlay and re-tried in Tick while anything
	// is unbound — a director placed after the HUD's BeginPlay
	// still gets bound. Each source is bound exactly once
	// (AddDynamic does not dedupe, so a second bind would fire
	// the handler twice); the encounter-director list grows as
	// new directors appear in the world.
	void BindWorldActors();

	// Poll the meters and the alert state; fire the change events.
	void UpdateMeters();
	void UpdateAlertState();

	// The active encounter director in this world (first one in
	// Active state), or nullptr. Mirrors
	// AEchoGameMode::IsInDanger, which scans the same way.
	AEchoEncounterDirector* FindActiveDirector() const;

	// Delegate handlers (bound with AddDynamic — they must be
	// UFUNCTIONs, and they forward to the Blueprint events above).
	UFUNCTION()
	void HandleFocusedInteractableChanged(AActor* NewFocusedInteractable);

	UFUNCTION()
	void HandleTimelineSightChanged(bool bActive);

	UFUNCTION()
	void HandleCinematicStarted(FName SequenceId);

	UFUNCTION()
	void HandleCinematicFinished(FName SequenceId);

	UFUNCTION()
	void HandleCinematicSkipped(FName SequenceId);

	UFUNCTION()
	void HandleCinematicShotChanged(FName SequenceId, FName ShotLabel);

	UFUNCTION()
	void HandleCinematicSubtitle(FName SubtitleBeat, FName FocusActor);

	UFUNCTION()
	void HandleDialogueOpened(FName BeatId, FString Speaker);

	UFUNCTION()
	void HandleDialogueChoicePicked(FName BeatId, FName ChoiceId, FName ChoiceTag, FString Followup);

	UFUNCTION()
	void HandleDialogueClosed(FName BeatId, FName ChoiceId, bool bTimedOut);

	UFUNCTION()
	void HandleDialogueCancelled(FName BeatId);

	UFUNCTION()
	void HandleDialogueResponse(FName BeatId, FString Speaker, FString ResponseText);

	UFUNCTION()
	void HandleConversationStarted(FName ConversationId, FName Companion, FString DisplayTitle);

	UFUNCTION()
	void HandleConversationLine(FName ConversationId, FString Speaker, FString LineText, int32 LineIndex, int32 TotalLines);

	UFUNCTION()
	void HandleConversationFinished(FName ConversationId, bool bAwarded);

	UFUNCTION()
	void HandleConversationCancelled(FName ConversationId);

	UFUNCTION()
	void HandleQuestAccepted(FName QuestId);

	UFUNCTION()
	void HandleQuestStageAdvanced(FName QuestId, FName BeatId);

	UFUNCTION()
	void HandleQuestCompleted(FName QuestId, int32 FarTrust, int32 ScripPaid);

	UFUNCTION()
	void HandleQuestErased(FName QuestId, ETimelineState FromState, ETimelineState ToState);

	UFUNCTION()
	void HandleQuestFailed(FName QuestId, FString Reason);

	UFUNCTION()
	void HandleScripItemPurchased(FName ItemId, int32 PricePaid, int32 NewBalance);

	UFUNCTION()
	void HandleCollectibleFound(FName CollectibleId, EEchoCollectibleType Type);

	UFUNCTION()
	void HandleAnchorListChanged();

	UFUNCTION()
	void HandleMicroRippleApplied(FName AnchorId, FName Act, FName Flag, FString Effect);

	UFUNCTION()
	void HandleAnchorArrived(FName AnchorId, FName ArrivalBeat);

	UFUNCTION()
	void HandleHistoricChapterStarted(FName ChapterId);

	UFUNCTION()
	void HandleHistoricBeatCompleted(FName ChapterId, FName BeatId);

	UFUNCTION()
	void HandleHistoricChapterCompleted(FName ChapterId, FName QuestId);

	UFUNCTION()
	void HandleHistoricChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	UFUNCTION()
	void HandleHistoricProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	UFUNCTION()
	void HandleTrialStarted(FName TrialId);

	UFUNCTION()
	void HandleTrialBeatCompleted(FName TrialId, FName BeatId);

	UFUNCTION()
	void HandleTrialCompleted(FName TrialId, FName ChapterId, FName ReturnChapter, FName ReturnMap);

	UFUNCTION()
	void HandleTrialChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	UFUNCTION()
	void HandleTrialBeatFailed(FName BeatId, FName RetryBeat, FString Consequence);

	UFUNCTION()
	void HandleTrialsProgressChanged(FName TrialId, int32 BeatIndex, int32 BeatCount);

	UFUNCTION()
	void HandleAnchorChapterStarted(FName ChapterId);

	UFUNCTION()
	void HandleAnchorChapterBeatCompleted(FName ChapterId, FName BeatId);

	UFUNCTION()
	void HandleAnchorChapterCompleted(FName ChapterId);

	UFUNCTION()
	void HandleAnchorChapterChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	UFUNCTION()
	void HandleAnchorChapterFixedPointTouched(FName BeatId, FName FixedPoint, FString Message);

	UFUNCTION()
	void HandleAnchorChapterProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	UFUNCTION()
	void HandleHubChapterStarted(FName ChapterId);

	UFUNCTION()
	void HandleHubBeatCompleted(FName ChapterId, FName BeatId);

	UFUNCTION()
	void HandleHubChapterCompleted(FName ChapterId, FName NextChapter, FName NextMap);

	UFUNCTION()
	void HandleHubChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	UFUNCTION()
	void HandleHubStoryBeatNoted(FName BeatId, FString Note);

	UFUNCTION()
	void HandleHubProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	UFUNCTION()
	void HandleHubEndingLensEarned(FName LensId);

	UFUNCTION()
	void HandleHubEndingLensesChanged();

	UFUNCTION()
	void HandleIntroChapterStarted(FName ChapterId);

	UFUNCTION()
	void HandleIntroBeatCompleted(FName ChapterId, FName BeatId);

	UFUNCTION()
	void HandleIntroChapterCompleted(FName ChapterId, FName NextChapter, FName NextMap);

	UFUNCTION()
	void HandleIntroChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	UFUNCTION()
	void HandleIntroStoryBeatNoted(FName BeatId, FString Note);

	UFUNCTION()
	void HandleIntroProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	UFUNCTION()
	void HandleCampaignStarted(FName ChapterId);

	UFUNCTION()
	void HandleCampaignResumed(FName ChapterId);

	UFUNCTION()
	void HandleCampaignBeatCompleted(FName ChapterId, FName BeatId);

	UFUNCTION()
	void HandleCampaignChapterChanged(FName OldChapter, FName NewChapter);

	UFUNCTION()
	void HandleCampaignChapterCompleted(FName ChapterId, FName NextChapter, FName NextDirectChapter, FName NextMap);

	UFUNCTION()
	void HandleCampaignCompleted(FName PrimaryLens);

	UFUNCTION()
	void HandleCampaignProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount);

	UFUNCTION()
	void HandleEpilogueStarted();

	UFUNCTION()
	void HandleEpilogueBeatCompleted(FName BeatId);

	UFUNCTION()
	void HandleEpilogueChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup);

	UFUNCTION()
	void HandleEpilogueProgressChanged(int32 BeatIndex, int32 BeatCount);

	UFUNCTION()
	void HandleCheckpointReplayed(FName EncounterId, FName CheckpointBeat);

	UFUNCTION()
	void HandleEncounterStarted(FName EncounterId);

	UFUNCTION()
	void HandleEncounterFailed(FName EncounterId, FName CheckpointBeat);

	UFUNCTION()
	void HandleEncounterCleared(FName EncounterId);

	// Cached references (re-resolved while null).
	UPROPERTY()
	TObjectPtr<AEchoGameMode> CachedGameMode = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoCharacter> CachedCharacter = nullptr;

	UPROPERTY()
	TObjectPtr<UEchoInteractionComponent> CachedInteraction = nullptr;

	UPROPERTY()
	TObjectPtr<UEchoFailStateListener> CachedFailListener = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoCinematicDirector> CachedCinematicDirector = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoDialogueDirector> CachedDialogueDirector = nullptr;

	// The conversation session, owned by the game mode
	// (created in its BeginPlay). Cached from CachedGameMode
	// — the session is a UObject on the game mode, not a
	// placed actor, so there is no TActorIterator scan for it;
	// the HUD re-resolves it in BindWorldActors while null,
	// the same way it re-resolves the collectibles journal.
	UPROPERTY()
	TObjectPtr<UEchoConversationSession> CachedConversationSession = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoQuestDirector> CachedQuestDirector = nullptr;

	// The collectibles journal, owned by the game mode (created
	// in its BeginPlay). Cached from CachedGameMode — the
	// journal is a UObject on the game mode, not a placed
	// actor, so there is no TActorIterator scan for it; the
	// HUD re-resolves it in BindWorldActors while null, the
	// same way it re-resolves the directors.
	UPROPERTY()
	TObjectPtr<UEchoCollectiblesJournal> CachedCollectiblesJournal = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoAnchorDirector> CachedAnchorDirector = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoHistoricDirector> CachedHistoricDirector = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoTrialsDirector> CachedTrialsDirector = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoAnchorChapterDirector> CachedAnchorChapterDirector = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoHubDirector> CachedHubDirector = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoIntroDirector> CachedIntroDirector = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoCampaignDirector> CachedCampaignDirector = nullptr;

	UPROPERTY()
	TObjectPtr<AEchoEpilogueDirector> CachedEpilogueDirector = nullptr;

	// Encounter directors this HUD is already bound to. The list
	// grows as new directors appear in the world (BindWorldActors
	// binds each one exactly once — AddDynamic does not dedupe).
	UPROPERTY()
	TArray<TObjectPtr<AEchoEncounterDirector>> BoundEncounterDirectors;

	// Last broadcast values, so the change events fire only on a
	// real change (not every tick).
	float LastStamina = -1.0f;
	float LastMaxStamina = -1.0f;
	float LastHeadache = -1.0f;
	float LastTimelineSightIntensity = -1.0f;
	float LastSightRevealHoldProgress = -1.0f;
	FText LastPrompt;
	ETimelineState LastTimelineState = ETimelineState::Invalid;
	FName LastChapter;
	EEchoAlertLevel LastAlertLevel = EEchoAlertLevel::Calm;
	float LastHighestSuspicion = -1.0f;
	float LastWarningSeconds = -1.0f;

	// Last subtitle beat / focus actor from the cinematic director.
	FName LastSubtitleBeat;
	FName LastSubtitleFocusActor;

	// True while the quest journal (WBP_Journal) is open. Plain
	// HUD state — the journal viewer itself is a designer step;
	// this flag is the only journal state the HUD owns.
	bool bQuestJournalOpen = false;

	// True while the scrip shop (WBP_Shop) is open. Plain HUD
	// state — the shop screen itself is a designer step; this
	// flag is the only shop state the HUD owns.
	bool bScripShopOpen = false;

	// True while the collectibles journal (WBP_Journal) is
	// open. A separate flag from the quest journal's: the two
	// journals are two tabs of the one WBP_Journal screen, and
	// each tab tracks its own open state here.
	bool bCollectiblesJournalOpen = false;

	// Last dialogue beat / speaker / response from the dialogue
	// director. NAME_None / empty when no session has opened yet.
	FName LastDialogueBeat;
	FString LastDialogueSpeaker;
	FString LastDialogueResponse;

	// Last conversation line from the session. The getters
	// read the live line while a session is open and a line
	// has been shown; after the session closes they fall back
	// to these, so the final line stays readable on screen.
	FName LastConversationId;
	FString LastConversationSpeaker;
	FString LastConversationLineText;

	// Bind-once flags, one per source (AddDynamic does not dedupe).
	bool bBoundFailListener = false;
	bool bBoundCinematicDirector = false;
	bool bBoundDialogueDirector = false;
	bool bBoundConversationSession = false;
	bool bBoundQuestDirector = false;
	bool bBoundScripShop = false;
	bool bBoundCollectiblesJournal = false;
	bool bBoundAnchorDirector = false;
	bool bBoundHistoricDirector = false;
	bool bBoundTrialsDirector = false;
	bool bBoundAnchorChapterDirector = false;
	bool bBoundHubDirector = false;
	bool bBoundIntroDirector = false;
	bool bBoundCampaignDirector = false;
	bool bBoundEpilogueDirector = false;
	bool bBoundTimelineSight = false;
	bool bBoundInteractionPrompt = false;
};
