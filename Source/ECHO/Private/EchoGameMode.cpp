// Game mode — implementation.

#include "EchoGameMode.h"
#include "EchoAnchorChapterDirector.h"
#include "EchoCampaignDirector.h"
#include "EchoEpilogueDirector.h"
#include "EchoHubDirector.h"
#include "EchoIntroDirector.h"
#include "EchoAnchorDirector.h"
#include "EchoAudioDirector.h"
#include "EchoCharacter.h"
#include "EchoCinematicDirector.h"
#include "EchoCollectibleAward.h"
#include "EchoCollectiblesJournal.h"
#include "EchoConversationSession.h"
#include "EchoDialogueDirector.h"
#include "EchoEncounterDirector.h"
#include "EchoFailStateListener.h"
#include "EchoHistoricDirector.h"
#include "EchoHUD.h"
#include "EchoLevelLoader.h"
#include "EchoPauseMenu.h"
#include "EchoQuestDirector.h"
#include "EchoRescueDirector.h"
#include "EchoSaveGame.h"
#include "EchoSaveLoader.h"
#include "EchoSaveMenu.h"
#include "EchoScripShop.h"
#include "EchoSetPieceDirector.h"
#include "EchoTTSEngine.h"
#include "EchoTrialsDirector.h"
#include "TimeTravelManager.h"
#include "Blueprint/UserWidget.h"
#include "EngineUtils.h"
#include "GameFramework/PlayerController.h"
#include "HAL/PlatformTime.h"
#include "Kismet/GameplayStatics.h"

AEchoGameMode::AEchoGameMode()
{
	PrimaryActorTick.bCanEverTick = true;

	// The C++ character is the default pawn. The template Blueprint
	// character stays in the project as a fallback until this class
	// is proven in PIE (see Docs/cpp-module.md).
	DefaultPawnClass = AEchoCharacter::StaticClass();

	// The HUD is the C++ code-behind (ECHO-CODE-11): the game mode
	// spawns AEchoHUD, and the WBP_HUD widget binds to its events.
	HUDClass = AEchoHUD::StaticClass();

	// The fail-state listener (ECHO-CODE-7): a component on the
	// game mode, so it exists before any level's BeginPlay and can
	// bind to every placed encounter director in its own BeginPlay.
	FailStateListener = CreateDefaultSubobject<UEchoFailStateListener>(TEXT("FailStateListener"));

	// The audio director (ECHO-CODE-17): a component on the game
	// mode, so it exists before any level's BeginPlay and the
	// cinematic / set-piece directors can find it through
	// GetAudioDirector. It plays nothing on its own — the
	// directors call into it.
	AudioDirector = CreateDefaultSubobject<UEchoAudioDirector>(TEXT("AudioDirector"));

	// The TTS engine hook (ECHO-CODE-47): a component on the
	// game mode, so it exists before any level's BeginPlay and
	// the dialogue director / conversation session can find it
	// through GetTTSEngine. It speaks nothing on its own — the
	// directors feed it lines, and a bound platform synth
	// speaks them (null until assigned).
	TTSEngine = CreateDefaultSubobject<UEchoTTSEngine>(TEXT("TTSEngine"));
}

void AEchoGameMode::BeginPlay()
{
	Super::BeginPlay();

	// Settings first (ECHO-CODE-13): the pause menu reads them,
	// and the session difficulty comes from the file (or the
	// Python defaults when the file is missing / corrupt).
	LoadPlayerSettings();

	// Continue if a save exists, fresh game if not. LoadSaveFromSlot
	// already falls back to a fresh save on any failure.
	LoadSaveFromSlot(DefaultSaveSlot);

	// The collectibles journal (ECHO-CODE-37): created here,
	// after the save loads, so CurrentSave exists when the
	// journal first reads it — though the journal reads the save
	// lazily on every getter, so the order is belt-and-braces,
	// not load-bearing. The game mode owns the journal (there
	// is no collectibles director to own it — see the header);
	// it is created once, with this game mode as Outer, and
	// bound to it.
	if (!CollectiblesJournal)
	{
		CollectiblesJournal = NewObject<UEchoCollectiblesJournal>(this, TEXT("CollectiblesJournal"));
		if (CollectiblesJournal)
		{
			CollectiblesJournal->Initialize(this);
		}
	}

	// The C++ collection path (ECHO-CODE-38): created here,
	// right after the journal, so the journal exists when the
	// award path first reads its gates (and fires its found
	// announcement). Same ownership shape as the journal —
	// created once, with this game mode as Outer, bound to it.
	if (!CollectibleAward)
	{
		CollectibleAward = NewObject<UEchoCollectibleAward>(this, TEXT("CollectibleAward"));
		if (CollectibleAward)
		{
			CollectibleAward->Initialize(this);
		}
	}

	// The C++ conversation session (ECHO-CODE-39): created
	// here, right after the award path, so the award path
	// exists when the session first finishes a conversation
	// (the finish awards through it). Same ownership shape
	// as the journal and the award path — created once, with
	// this game mode as Outer, bound to it.
	if (!ConversationSession)
	{
		ConversationSession = NewObject<UEchoConversationSession>(this, TEXT("ConversationSession"));
		if (ConversationSession)
		{
			ConversationSession->Initialize(this);
		}
	}

	// Level-load finish (ECHO-CODE-12, GameInstance home since
	// ECHO-CODE-14): a hard OpenLevel destroys the old level's
	// time-travel manager, so the loader's pending map survives
	// on the GameInstance (process-lifetime statics on the loader
	// class are only the fallback when a world runs the default
	// GameInstance). The new level's manager reports the load
	// finished here — a non-matching map is a normal level start
	// and does nothing.
	if (ATimeTravelManager* Manager = GetTimeTravelManager())
	{
		if (Manager->LevelLoader)
		{
			Manager->LevelLoader->NotifyLevelLoaded(FName(*GetWorld()->GetMapName()));
		}
	}
}

void AEchoGameMode::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// Headache recovery (ECHO-CODE-3) — the only thing Tick
	// accrues now. Playtime used to accrue here too (one
	// DeltaTime per tick), but that stopped while the game was
	// paused and never matched the Python rule
	// (record_playtime, called on save); since ECHO-CODE-21
	// the session clock accrues it on save instead
	// (RecordSessionPlaytime, called by SaveToSlot), so Tick
	// no longer touches playtime at all — one accrual path,
	// no double counting.
	if (CurrentSave && DeltaTime > 0.0f)
	{
		if (CurrentSave->Headache > 0.0f && !IsInDanger() && !IsTimelineSightActive())
		{
			CurrentSave->AddHeadache(-HeadacheRecoveryRate * DeltaTime);
		}
	}
}

bool AEchoGameMode::PlayCinematic(FName SequenceId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoCinematicDirector> It(World); It; ++It)
	{
		return It->PlaySequence(SequenceId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no cinematic director is placed in the level — cannot play '%s'."),
		*SequenceId.ToString());
	return false;
}

bool AEchoGameMode::SkipCinematic()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoCinematicDirector> It(World); It; ++It)
	{
		if (It->IsPlaying())
		{
			It->SkipSequence();
			return true;
		}
		return false;
	}
	return false;
}

bool AEchoGameMode::PlaySetPiece(FName PieceId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoSetPieceDirector> It(World); It; ++It)
	{
		return It->PlayPiece(PieceId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no set-piece director is placed in the level — cannot play '%s'."),
		*PieceId.ToString());
	return false;
}

bool AEchoGameMode::PlaySetPieceForBeat(FName BeatId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoSetPieceDirector> It(World); It; ++It)
	{
		return It->TriggerForBeat(BeatId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no set-piece director is placed in the level — cannot trigger the piece for beat '%s'."),
		*BeatId.ToString());
	return false;
}

AEchoSetPieceDirector* AEchoGameMode::GetSetPieceDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoSetPieceDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::PlayDialogue(FName BeatId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoDialogueDirector> It(World); It; ++It)
	{
		return It->OpenSession(BeatId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no dialogue director is placed in the level — cannot open dialogue for beat '%s'."),
		*BeatId.ToString());
	return false;
}

AEchoDialogueDirector* AEchoGameMode::GetDialogueDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoDialogueDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::StartQuest(FName QuestId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoQuestDirector> It(World); It; ++It)
	{
		return It->AcceptQuest(QuestId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no quest director is placed in the level — cannot start quest '%s'."),
		*QuestId.ToString());
	return false;
}

AEchoQuestDirector* AEchoGameMode::GetQuestDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoQuestDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

UEchoQuestJournal* AEchoGameMode::GetQuestJournal()
{
	// The journal lives on the quest director (created in its
	// BeginPlay), so the finder scans for the director first —
	// the same TActorIterator pattern as GetQuestDirector.
	// Null when no director is placed, or before the director's
	// BeginPlay creates the journal.
	if (AEchoQuestDirector* QuestDirector = GetQuestDirector())
	{
		return QuestDirector->GetQuestJournal();
	}
	return nullptr;
}

UEchoScripShop* AEchoGameMode::GetScripShop()
{
	// The shop lives on the quest director (created in its
	// BeginPlay, right after the journal), so the finder scans
	// for the director first — the same TActorIterator pattern
	// as GetQuestJournal. Null when no director is placed, or
	// before the director's BeginPlay creates the shop.
	if (AEchoQuestDirector* QuestDirector = GetQuestDirector())
	{
		return QuestDirector->GetScripShop();
	}
	return nullptr;
}

EEchoScripPurchaseResult AEchoGameMode::BuyScripItem(FName ItemId)
{
	UEchoScripShop* Shop = GetScripShop();
	if (!Shop)
	{
		return EEchoScripPurchaseResult::NoShop;
	}
	return Shop->BuyItem(ItemId);
}

UEchoCollectiblesJournal* AEchoGameMode::GetCollectiblesJournal()
{
	// The journal lives ON this game mode (created in
	// BeginPlay) — no finder is needed, the owner returns its
	// own member. Null before BeginPlay creates it.
	return CollectiblesJournal;
}

UEchoCollectibleAward* AEchoGameMode::GetCollectibleAward()
{
	// The award path lives ON this game mode (created in
	// BeginPlay, right after the journal) — no finder is
	// needed, the owner returns its own member. Null before
	// BeginPlay creates it.
	return CollectibleAward;
}

bool AEchoGameMode::AwardCollectible(FName CollectibleId)
{
	if (!CollectibleAward)
	{
		return false;
	}
	return CollectibleAward->AwardCollectible(CollectibleId);
}

bool AEchoGameMode::AwardCollectibleForBeat(FName BeatId)
{
	if (!CollectibleAward)
	{
		return false;
	}
	return CollectibleAward->AwardCollectibleForBeat(BeatId);
}

bool AEchoGameMode::IsCollectibleFound(FName CollectibleId) const
{
	if (!CollectibleAward)
	{
		return false;
	}
	return CollectibleAward->IsCollectibleFound(CollectibleId);
}

UEchoConversationSession* AEchoGameMode::GetConversationSession()
{
	// The session lives ON this game mode (created in
	// BeginPlay, right after the award path) — no finder is
	// needed, the owner returns its own member. Null before
	// BeginPlay creates it.
	return ConversationSession;
}

bool AEchoGameMode::StartConversation(FName ConversationId)
{
	if (!ConversationSession)
	{
		return false;
	}
	return ConversationSession->StartConversation(ConversationId);
}

bool AEchoGameMode::AdvanceConversation()
{
	if (!ConversationSession)
	{
		return false;
	}
	return ConversationSession->AdvanceConversation();
}

bool AEchoGameMode::FinishConversation()
{
	if (!ConversationSession)
	{
		return false;
	}
	return ConversationSession->FinishConversation();
}

void AEchoGameMode::CancelConversation()
{
	if (!ConversationSession)
	{
		return;
	}
	ConversationSession->CancelConversation();
}

bool AEchoGameMode::StartHistoricChapter(FName ChapterId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoHistoricDirector> It(World); It; ++It)
	{
		return It->EnterChapter(ChapterId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no historic director is placed in the level — cannot enter chapter '%s'."),
		*ChapterId.ToString());
	return false;
}

AEchoHistoricDirector* AEchoGameMode::GetHistoricDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoHistoricDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::StartIntroChapter(FName ChapterId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoIntroDirector> It(World); It; ++It)
	{
		return It->EnterChapter(ChapterId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no intro director is placed in the level — cannot enter chapter '%s'."),
		*ChapterId.ToString());
	return false;
}

AEchoIntroDirector* AEchoGameMode::GetIntroDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoIntroDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::StartTrial(FName TrialId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoTrialsDirector> It(World); It; ++It)
	{
		return It->EnterTrial(TrialId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no trials director is placed in the level — cannot enter trial '%s'."),
		*TrialId.ToString());
	return false;
}

AEchoTrialsDirector* AEchoGameMode::GetTrialsDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoTrialsDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::StartAnchorChapter(FName ChapterId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoAnchorChapterDirector> It(World); It; ++It)
	{
		return It->EnterChapter(ChapterId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no anchor-chapter director is placed in the level — cannot enter chapter '%s'."),
		*ChapterId.ToString());
	return false;
}

AEchoAnchorChapterDirector* AEchoGameMode::GetAnchorChapterDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoAnchorChapterDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::StartHubChapter(FName ChapterId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoHubDirector> It(World); It; ++It)
	{
		return It->EnterChapter(ChapterId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no hub director is placed in the level — cannot enter chapter '%s'."),
		*ChapterId.ToString());
	return false;
}

AEchoHubDirector* AEchoGameMode::GetHubDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoHubDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::StartCampaign()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoCampaignDirector> It(World); It; ++It)
	{
		return It->StartCampaign();
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no campaign director is placed in the level — cannot start the campaign."));
	return false;
}

AEchoCampaignDirector* AEchoGameMode::GetCampaignDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoCampaignDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::StartEpilogue()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoEpilogueDirector> It(World); It; ++It)
	{
		return It->EnterEpilogue();
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no epilogue director is placed in the level — cannot enter the epilogue walk."));
	return false;
}

AEchoEpilogueDirector* AEchoGameMode::GetEpilogueDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoEpilogueDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

AEchoAnchorDirector* AEchoGameMode::GetAnchorDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoAnchorDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

AEchoRescueDirector* AEchoGameMode::GetRescueDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoRescueDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

ATimeTravelManager* AEchoGameMode::GetTimeTravelManager()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<ATimeTravelManager> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::TravelToAnchor(FName AnchorId)
{
	ATimeTravelManager* Manager = GetTimeTravelManager();
	if (!Manager)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoGameMode: no time-travel manager is placed in the level — cannot travel to '%s'."),
			*AnchorId.ToString());
		return false;
	}
	if (!Manager->LevelLoader)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoGameMode: the time-travel manager has no level loader — cannot travel to '%s'."),
			*AnchorId.ToString());
		return false;
	}
	return Manager->LevelLoader->LoadAnchorMap(AnchorId);
}

bool AEchoGameMode::IsInDanger() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
	{
		if (It->EncounterState == EEchoEncounterState::Active)
		{
			return true;
		}
	}
	return false;
}

bool AEchoGameMode::IsTimelineSightActive() const
{
	APawn* PlayerPawn = UGameplayStatics::GetPlayerCharacter(GetWorld(), 0);
	AEchoCharacter* Character = Cast<AEchoCharacter>(PlayerPawn);
	return Character && Character->bIsTimelineSightActive;
}

UEchoSaveGame* AEchoGameMode::CreateFreshSave()
{
	UEchoSaveGame* FreshSave = Cast<UEchoSaveGame>(UGameplayStatics::CreateSaveGameObject(UEchoSaveGame::StaticClass()));
	if (FreshSave)
	{
		// ECHO-CODE-33: SlotName stays EMPTY — a fresh save has
		// not been loaded from or saved to any slot yet, so
		// DeleteSaveSlot refuses nothing for it. (Before this
		// sprint it defaulted to DefaultSaveSlot, which made a
		// fresh game refuse deleting slot_1 — including a
		// corrupt slot_1 whose load had just failed.) Load /
		// save / adopt set SlotName to the real slot; the label
		// is built from chapter / state / playtime, not the
		// slot, so it is unaffected.
		FreshSave->SlotLabel = FreshSave->BuildSlotLabel();
	}
	return FreshSave;
}

void AEchoGameMode::StartNewGame()
{
	CurrentSave = CreateFreshSave();
	ResetSessionPlaytimeClock();
}

void AEchoGameMode::RecordSessionPlaytime()
{
	if (!CurrentSave)
	{
		return;
	}
	const double NowSeconds = FPlatformTime::Seconds();
	if (SessionPlaytimeStartSeconds <= 0.0)
	{
		// No session started yet — start the clock, accrue nothing.
		SessionPlaytimeStartSeconds = NowSeconds;
		return;
	}
	// game_state.py record_playtime, same rules: AddPlaytime
	// ignores a negative or zero elapsed time, and the total
	// never goes backwards. The clock restarts here, so the
	// next record accrues only the time since this one.
	CurrentSave->AddPlaytime(static_cast<float>(NowSeconds - SessionPlaytimeStartSeconds));
	SessionPlaytimeStartSeconds = NowSeconds;
}

void AEchoGameMode::ResetSessionPlaytimeClock()
{
	SessionPlaytimeStartSeconds = FPlatformTime::Seconds();
}

bool AEchoGameMode::IsAutosaveCheckpointBeat(FName BeatId)
{
	// game_state.py AUTOSAVE_CHECKPOINTS +
	// AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY +
	// AUTOSAVE_CHECKPOINTS_RIVERS, copied verbatim. If Python
	// adds, renames, or removes a checkpoint, this table is
	// wrong and must be re-mirrored (cpp_validate.py compares
	// the two sets and fails on any drift).
	static const TSet<FName> CheckpointBeats = {
		// Handoff checkpoints (AUTOSAVE_CHECKPOINTS).
		TEXT("S04"), TEXT("B12"), TEXT("T2B.12"), TEXT("T3B.12"),
		TEXT("T4B.7"), TEXT("T5B.7"), TEXT("T6B.7"), TEXT("T7B.7"),
		TEXT("J17.4"), TEXT("J19.4"),
		// Trials 4-7 entry checkpoints
		// (AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY, ECHO-CODE-21).
		TEXT("T4B.1"), TEXT("T5B.1"), TEXT("T6B.1"), TEXT("T7B.1"),
		// Rivers interlude return checkpoints
		// (AUTOSAVE_CHECKPOINTS_RIVERS).
		TEXT("RV1B.7"), TEXT("RV2B.7"), TEXT("RV3B.7"), TEXT("RV4B.7"),
		TEXT("RV5B.8"), TEXT("RV6B.8"), TEXT("RV7B.8")
	};
	return CheckpointBeats.Contains(BeatId);
}

bool AEchoGameMode::TriggerAutosaveForBeat(FName BeatId)
{
	if (!IsAutosaveCheckpointBeat(BeatId))
	{
		return false;
	}
	// SaveToSlot records the session playtime first, so the
	// autosave's label carries the real playtime too.
	return SaveToSlot(TEXT("autosave"));
}

void AEchoGameMode::OnBeatCompleted(FName BeatId)
{
	if (!CurrentSave)
	{
		return;
	}
	CurrentSave->MarkBeatComplete(BeatId);
	// A quest stage beat completed by another director advances
	// the quest chain (ECHO-CODE-24): the placed quest director
	// picks it up through NotifyBeatCompleted — which advances
	// WITHOUT re-reporting the beat (it is already marked), so
	// this cannot loop. No director placed, or the beat belongs
	// to no active quest chain, is a silent no-op there.
	if (AEchoQuestDirector* QuestDirector = GetQuestDirector())
	{
		QuestDirector->NotifyBeatCompleted(BeatId);
	}
	// A historic chapter beat completed by another director
	// advances the chapter (ECHO-CODE-26): the placed historic
	// director picks it up through NotifyBeatCompleted — which
	// advances WITHOUT re-reporting the beat (it is already
	// marked), so this cannot loop. No director placed, or the
	// beat belongs to no historic chapter, is a silent no-op
	// there. The quest director above runs first, so the
	// historic quest's stage — and its completion flag, when
	// the beat was the chain's last — lands before the historic
	// director detects the finish.
	if (AEchoHistoricDirector* HistoricDirector = GetHistoricDirector())
	{
		HistoricDirector->NotifyBeatCompleted(BeatId);
	}
	// A trial beat completed by another director advances the
	// trial (ECHO-CODE-27): the placed trials director picks
	// it up through NotifyBeatCompleted — which advances
	// WITHOUT re-reporting the beat (it is already marked), so
	// this cannot loop. No director placed, or the beat belongs
	// to no trial, is a silent no-op there. The historic
	// director above runs first, so the order stays uniform
	// across directors (quest -> historic -> trials); a trial
	// beat is a no-op in the first two, and there is no quest
	// link for it to disturb.
	if (AEchoTrialsDirector* TrialsDirector = GetTrialsDirector())
	{
		TrialsDirector->NotifyBeatCompleted(BeatId);
	}
	// An anchor chapter beat completed by another director
	// advances the chapter (ECHO-CODE-28): the placed
	// anchor-chapter director picks it up through
	// NotifyBeatCompleted — which advances WITHOUT re-reporting
	// the beat (it is already marked), so this cannot loop. No
	// director placed, or the beat belongs to no anchor chapter,
	// is a silent no-op there. The trials director above runs
	// first, so the order stays uniform across directors (quest
	// -> historic -> trials -> anchor chapter); an anchor beat
	// is a no-op in the first three, and there is no quest link
	// for it to disturb. The arrival beat the anchor director
	// reports on NotifyAnchorArrived arrives here too, and the
	// chapter advances on it.
	if (AEchoAnchorChapterDirector* AnchorChapterDirector = GetAnchorChapterDirector())
	{
		AnchorChapterDirector->NotifyBeatCompleted(BeatId);
	}
	// A hub chapter beat completed by another director advances
	// the chapter (ECHO-CODE-30): the placed hub director picks
	// it up through NotifyBeatCompleted — which advances WITHOUT
	// re-reporting the beat (it is already marked), so this
	// cannot loop. No director placed, or the beat belongs to no
	// hub chapter, is a silent no-op there. The anchor-chapter
	// director above runs first, so the order stays uniform
	// across directors (quest -> historic -> trials -> anchor
	// chapter -> hub); a hub beat is a no-op in the first four,
	// and there is no quest link for it to disturb. The hub
	// director's own report path is guarded by its
	// bReportingBeat, so the nested forward here is skipped.
	if (AEchoHubDirector* HubDirector = GetHubDirector())
	{
		HubDirector->NotifyBeatCompleted(BeatId);
	}
	// An intro chapter beat completed by another director
	// advances the chapter (ECHO-CODE-32): the placed intro
	// director picks it up through NotifyBeatCompleted — which
	// advances WITHOUT re-reporting the beat (it is already
	// marked), so this cannot loop. No director placed, or the
	// beat belongs to no intro chapter, is a silent no-op
	// there. The hub director above runs first, so the order
	// stays uniform across directors (quest -> historic ->
	// trials -> anchor chapter -> hub -> intro); an intro beat
	// is a no-op in the first five, and there is no quest link
	// for it to disturb. The intro director's own report path
	// is guarded by its bReportingBeat, so the nested forward
	// here is skipped. The ch. 5 intro_complete flag is
	// written before the report (the audit-29 ordering), so
	// the S04 checkpoint autosave below captures it.
	if (AEchoIntroDirector* IntroDirector = GetIntroDirector())
	{
		IntroDirector->NotifyBeatCompleted(BeatId);
	}
	// An epilogue beat completed by another director advances
	// the walk (ECHO-CODE-35): the placed epilogue director
	// picks it up through NotifyBeatCompleted — which advances
	// WITHOUT re-reporting the beat (it is already marked), so
	// this cannot loop. No director placed, or the beat belongs
	// to no epilogue beat, is a silent no-op there. The intro
	// director above runs first, so the order stays uniform
	// across directors (quest -> historic -> trials -> anchor
	// chapter -> hub -> intro -> epilogue); an epilogue beat is
	// a no-op in the first six, and there is no quest link for
	// it to disturb. The epilogue director's own report path is
	// guarded by its bReportingBeat, so the nested forward here
	// is skipped. The walk writes no save state of its own (it
	// READS the save — no flag, no headache, no fixed point, no
	// ripple), so its position relative to the autosave below
	// cannot stale anything; the campaign forward after it is
	// the one that fires OnCampaignCompleted for JE.9.
	if (AEchoEpilogueDirector* EpilogueDirector = GetEpilogueDirector())
	{
		EpilogueDirector->NotifyBeatCompleted(BeatId);
	}
	// A campaign beat completed by another director advances
	// the campaign order (ECHO-CODE-31): the placed campaign
	// director picks it up through NotifyBeatCompleted — which
	// advances WITHOUT re-reporting the beat (it is already
	// marked), so this cannot loop. No director placed, or the
	// beat belongs to no campaign chapter, is a silent no-op
	// there. The epilogue director above runs first, so the
	// order stays uniform across directors (quest -> historic ->
	// trials -> anchor chapter -> hub -> intro -> epilogue ->
	// campaign); an epilogue beat advances its walk in the
	// epilogue director and then the campaign order here — and
	// JE.9, the campaign's last beat, fires OnCampaignCompleted
	// with the primary lens (read off the hub director — never
	// re-derived here). Detour beats, Rivers beats, anchor /
	// historic / quest beats are all silent no-ops here (they
	// are not in the 214-beat order).
	if (AEchoCampaignDirector* CampaignDirector = GetCampaignDirector())
	{
		CampaignDirector->NotifyBeatCompleted(BeatId);
	}
	// The beat-award check (ECHO-CODE-38): the completed beat
	// may award a journal collectible (the generated beat ->
	// collectible mapping — no beat does today, so this is a
	// silent no-op for every beat). It runs AFTER the director
	// forwards above and BEFORE the autosave below, for the
	// same reason the forwards do (ECHO-CODE-29): the award
	// writes a FoundFlag to the save, and a checkpoint
	// autosave must capture it — firing the autosave first
	// would write the slot one award behind. The award is
	// idempotent, and the directors' forwards never re-report,
	// so this cannot loop.
	AwardCollectibleForBeat(BeatId);
	// The autosave fires AFTER the director forwards, not before
	// them (ECHO-CODE-29): the directors' NotifyBeatCompleted
	// paths write state the autosave must capture — the trials
	// director's live TrialProgress + the B12 detour flag
	// (trials_2_3_open), the quest director's FinishQuest
	// (QuestsDone / scrip / the historic completion flag), the
	// historic / anchor-chapter beat effects, and the hub
	// director's beat effects + earned ending lenses
	// (EndingLensesEarned). The epilogue director's forward
	// (ECHO-CODE-35) and the campaign director's forward
	// (ECHO-CODE-31) write no save state — the epilogue walk
	// READS the save and the campaign director only tracks the
	// order and broadcasts — so their positions relative to the
	// autosave cannot stale anything. Firing it
	// first wrote the autosave one beat behind on every trial
	// checkpoint (B12, T2B.12, T3B.12, T4B.7–T7B.7, T4B.1–T7B.1):
	// TrialProgress read one lower, and at B12 the detour flag
	// was missing — a crash-and-resume from that autosave left
	// Trials 2–3 locked until B12 was replayed. The forwards
	// never re-report (each director's bReportingBeat guard),
	// so moving the save later cannot loop.
	TriggerAutosaveForBeat(BeatId);
}

bool AEchoGameMode::LoadSaveFromSlot(const FString& SlotName, int32 UserIndex)
{
	USaveGame* Loaded = UGameplayStatics::LoadGameFromSlot(SlotName, UserIndex);
	UEchoSaveGame* EchoSave = Cast<UEchoSaveGame>(Loaded);

	if (!EchoSave)
	{
		// Missing or corrupt (or a save from another game): fresh
		// game, never a crash. Mirrors game_state.py GameState.load()
		// falling back through the backup chain to a fresh state.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: no usable save in slot '%s'; starting fresh."), *SlotName);
		CurrentSave = CreateFreshSave();
		ResetSessionPlaytimeClock();
		return false;
	}

	if (EchoSave->SaveFileVersion > UEchoSaveGame::SaveVersion)
	{
		// Newer than this build. The Python loads tolerantly and says
		// so; the C++ refuses the slot (a newer save may carry fields
		// this build cannot honour) and starts fresh instead.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: save in slot '%s' is version %d, newer than this build (%d); starting fresh."),
			*SlotName, EchoSave->SaveFileVersion, UEchoSaveGame::SaveVersion);
		CurrentSave = CreateFreshSave();
		ResetSessionPlaytimeClock();
		return false;
	}

	CurrentSave = EchoSave;
	CurrentSave->SlotName = SlotName;
	ResetSessionPlaytimeClock();
	return true;
}

bool AEchoGameMode::SaveToSlot(const FString& SlotName, int32 UserIndex)
{
	if (!CurrentSave)
	{
		return false;
	}

	// Record the session playtime BEFORE building the label
	// (ECHO-CODE-21): the label is built from the live fields,
	// so recording first is what makes it reflect real
	// playtime. Recording here — the one place every save goes
	// through — also covers QuickSave, the save menu, autosaves
	// (TriggerAutosaveForBeat), and AdoptLoadedSave.
	RecordSessionPlaytime();
	CurrentSave->SlotName = SlotName;
	CurrentSave->SlotLabel = CurrentSave->BuildSlotLabel();
	const bool bSaved = UGameplayStatics::SaveGameToSlot(CurrentSave, SlotName, UserIndex);
	if (!bSaved)
	{
		return false;
	}

	// Dual-format save (ECHO-CODE-11): the USaveGame slot above is
	// the C++ runtime's format, and the JSON slot file is the
	// Python directors' format (game_state.py SLOT_FILENAMES).
	// Writing both here — the one place every save goes through —
	// keeps them in sync, so the save menu lists what the game
	// actually saved and the Python directors can read it back.
	// A JSON write failure is a warning, not a failed save: the
	// USaveGame slot is authoritative for the C++ game.
	if (!UEchoSaveLoader::SaveToFile(CurrentSave, UEchoSaveMenu::GetSlotFilePath(SlotName)))
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: saved slot '%s' as a USaveGame, but the JSON sidecar failed to write."), *SlotName);
	}
	return true;
}

bool AEchoGameMode::AdoptLoadedSave(UEchoSaveGame* LoadedSave, const FString& SlotName, int32 UserIndex)
{
	if (!LoadedSave)
	{
		return false;
	}
	CurrentSave = LoadedSave;
	CurrentSave->SlotName = SlotName;
	// Restart the session clock on the ADOPTED save, before
	// SaveToSlot records: the time played on the save this one
	// replaces must not accrue into it.
	ResetSessionPlaytimeClock();
	CurrentSave->SlotLabel = CurrentSave->BuildSlotLabel();

	// Persist it through SaveToSlot, so the USaveGame slot and
	// the JSON sidecar are both written from this same save.
	return SaveToSlot(SlotName, UserIndex);
}

bool AEchoGameMode::DeleteSaveSlot(const FString& SlotName, int32 UserIndex)
{
	if (!UEchoSaveLoader::IsValidSlotName(SlotName))
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: unknown save slot '%s' — refusing to delete a made-up slot."), *SlotName);
		return false;
	}

	// The loaded-slot refusal (ECHO-CODE-33): never delete the
	// save this session is playing on. CurrentSave->SlotName is
	// the slot it was loaded from or last saved to (a fresh
	// game has an empty SlotName — CreateFreshSave leaves it
	// unset — so a fresh game refuses nothing).
	if (CurrentSave && !CurrentSave->SlotName.IsEmpty() && CurrentSave->SlotName == SlotName)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: refusing to delete slot '%s' — it is the save currently loaded. Load or save to another slot first."), *SlotName);
		return false;
	}

	// USaveGame slot first: gone afterwards counts as deleted,
	// so a slot that never existed is not a failure here.
	UGameplayStatics::DeleteGameInSlot(SlotName, UserIndex);
	const bool bSaveGameGone = !UGameplayStatics::DoesSaveGameExist(SlotName, UserIndex);
	if (!bSaveGameGone)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: could not delete the USaveGame slot '%s'."), *SlotName);
	}

	// JSON sidecar + the backup chain a Python-written slot may
	// have left (.bak / .bak1 / .bak2 — game_state.py
	// rotate_backups). The C++ writer never rotates backups, so
	// a C++-only slot has just the one file.
	const FString SidecarPath = UEchoSaveMenu::GetSlotFilePath(SlotName);
	bool bSidecarGone = true;
	if (!SidecarPath.IsEmpty())
	{
		static const TCHAR* BackupSuffixes[] = { TEXT(""), TEXT(".bak"), TEXT(".bak1"), TEXT(".bak2") };
		for (const TCHAR* Suffix : BackupSuffixes)
		{
			if (!UEchoSaveLoader::DeleteFile(SidecarPath + Suffix))
			{
				bSidecarGone = false;
			}
		}
	}
	if (!bSidecarGone)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: could not delete the JSON sidecar for slot '%s'."), *SlotName);
	}

	return bSaveGameGone && bSidecarGone;
}

bool AEchoGameMode::ShowSaveMenu()
{
	if (ActiveSaveMenu)
	{
		return true;
	}
	// The two menus never stack: opening the save menu from the
	// pause menu closes the pause menu first. The game stays
	// paused throughout (UpdateMenuPauseState, below).
	if (ActivePauseMenu)
	{
		ActivePauseMenu->RemoveFromParent();
		ActivePauseMenu = nullptr;
	}
	if (!SaveMenuClass)
	{
		UE_LOG(LogTemp, Warning, TEXT("AEchoGameMode: no save menu class assigned (SaveMenuClass) — assign a WBP_SaveMenu Blueprint child of UEchoSaveMenu in the editor."));
		return false;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	APlayerController* PlayerController = World->GetFirstPlayerController();
	if (!PlayerController)
	{
		return false;
	}

	UEchoSaveMenu* Menu = CreateWidget<UEchoSaveMenu>(PlayerController, SaveMenuClass);
	if (!Menu)
	{
		return false;
	}
	ActiveSaveMenu = Menu;
	ActiveSaveMenu->AddToViewport();
	ActiveSaveMenu->RefreshSlotList();

	// UI-only input while the menu is open, and the game paused
	// while any menu is open (UpdateMenuPauseState). The pause
	// menu is the other screen that pauses the game (ECHO-CODE-13);
	// the two menus never stack.
	FInputModeUIOnly InputMode;
	InputMode.SetWidgetToFocus(ActiveSaveMenu->TakeWidget());
	PlayerController->SetInputMode(InputMode);
	PlayerController->bShowMouseCursor = true;
	UpdateMenuPauseState();
	return true;
}

bool AEchoGameMode::HideSaveMenu()
{
	if (!ActiveSaveMenu)
	{
		return false;
	}
	ActiveSaveMenu->RemoveFromParent();
	ActiveSaveMenu = nullptr;

	UWorld* World = GetWorld();
	if (World)
	{
		if (APlayerController* PlayerController = World->GetFirstPlayerController())
		{
			PlayerController->SetInputMode(FInputModeGameOnly());
			PlayerController->bShowMouseCursor = false;
		}
		// Unpause only when no other menu is open (the pause
		// menu may still be up — it never is here, since
		// ShowSaveMenu closed it, but the rule is the same
		// everywhere: see UpdateMenuPauseState).
		UpdateMenuPauseState();
	}
	return true;
}

bool AEchoGameMode::ShowPauseMenu()
{
	if (ActivePauseMenu)
	{
		return true;
	}
	// The two menus never stack: opening the pause menu from the
	// save menu closes the save menu first. The game stays paused
	// throughout.
	if (ActiveSaveMenu)
	{
		ActiveSaveMenu->RemoveFromParent();
		ActiveSaveMenu = nullptr;
	}
	if (!PauseMenuClass)
	{
		UE_LOG(LogTemp, Warning, TEXT("AEchoGameMode: no pause menu class assigned (PauseMenuClass) — assign a WBP_PauseMenu Blueprint child of UEchoPauseMenu in the editor."));
		return false;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	APlayerController* PlayerController = World->GetFirstPlayerController();
	if (!PlayerController)
	{
		return false;
	}

	UEchoPauseMenu* Menu = CreateWidget<UEchoPauseMenu>(PlayerController, PauseMenuClass);
	if (!Menu)
	{
		return false;
	}
	ActivePauseMenu = Menu;
	ActivePauseMenu->AddToViewport();

	// UI-only input while the menu is open (same pattern as the
	// save menu); the game pauses while any menu is open.
	FInputModeUIOnly InputMode;
	InputMode.SetWidgetToFocus(ActivePauseMenu->TakeWidget());
	PlayerController->SetInputMode(InputMode);
	PlayerController->bShowMouseCursor = true;
	UpdateMenuPauseState();
	return true;
}

bool AEchoGameMode::HidePauseMenu()
{
	if (!ActivePauseMenu)
	{
		return false;
	}
	ActivePauseMenu->RemoveFromParent();
	ActivePauseMenu = nullptr;

	UWorld* World = GetWorld();
	if (World)
	{
		if (APlayerController* PlayerController = World->GetFirstPlayerController())
		{
			PlayerController->SetInputMode(FInputModeGameOnly());
			PlayerController->bShowMouseCursor = false;
		}
		UpdateMenuPauseState();
	}
	return true;
}

bool AEchoGameMode::TogglePauseMenu()
{
	if (ActivePauseMenu)
	{
		return HidePauseMenu();
	}
	return ShowPauseMenu();
}

void AEchoGameMode::UpdateMenuPauseState()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return;
	}
	// Paused exactly while a menu is open. Switching menus
	// (pause -> save, save -> pause) passes through here with
	// one menu still open, so the game never unpauses
	// mid-switch; closing the last open menu unpauses.
	UGameplayStatics::SetGamePaused(World, IsAnyMenuOpen());
}

void AEchoGameMode::LoadPlayerSettings()
{
	PlayerSettings = FEchoPlayerSettings::LoadFromFile();
}

bool AEchoGameMode::SavePlayerSettings()
{
	return PlayerSettings.SaveToFile();
}

void AEchoGameMode::SetDifficulty(EEchoDifficultyMode Difficulty)
{
	PlayerSettings.Difficulty = Difficulty;
	SavePlayerSettings();
}

bool AEchoGameMode::WritePythonSaveToSlot(const FString& SlotName)
{
	if (!CurrentSave)
	{
		return false;
	}
	if (!UEchoSaveLoader::IsValidSlotName(SlotName))
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: unknown save slot '%s' — refusing to write a Python save."), *SlotName);
		return false;
	}
	// The C++ save writer path records the session playtime
	// too (ECHO-CODE-21): WritePythonSave builds the Python
	// label from the live fields, so recording first is what
	// makes the exported file's label and playtime_seconds
	// reflect real playtime.
	RecordSessionPlaytime();
	// The Python directors read this exact path (SLOT_FILENAMES).
	return UEchoSaveLoader::WritePythonSaveToFile(CurrentSave, UEchoSaveMenu::GetSlotFilePath(SlotName));
}

bool AEchoGameMode::QuickSave(int32 UserIndex)
{
	return SaveToSlot(TEXT("quick"), UserIndex);
}

bool AEchoGameMode::QuickLoad(int32 UserIndex)
{
	return LoadSaveFromSlot(TEXT("quick"), UserIndex);
}

ETimelineState AEchoGameMode::GetTimelineState() const
{
	return CurrentSave ? CurrentSave->TimelineState : ETimelineState::S0;
}

FName AEchoGameMode::GetCurrentChapter() const
{
	return CurrentSave ? CurrentSave->CurrentChapter : TEXT("P");
}

void AEchoGameMode::SetChapter(FName Chapter)
{
	if (!CurrentSave)
	{
		return;
	}
	if (FEchoTimelineData::GetChapterIndex(Chapter) < 0)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: unknown chapter '%s'; ignoring SetChapter."), *Chapter.ToString());
		return;
	}
	if (Chapter == CurrentSave->CurrentChapter)
	{
		return;
	}
	CurrentSave->CurrentChapter = Chapter;

	// A new chapter is a rest point: the headache meter resets
	// fully (ECHO-CODE-3). The shift cost and the Timeline Sight
	// drain still apply within a chapter, so the meter keeps its
	// bite where the story wants it.
	CurrentSave->Headache = 0.0f;
}

void AEchoGameMode::ApplyTimelineState(ETimelineState NewState)
{
	if (!CurrentSave)
	{
		return;
	}
	if (NewState == ETimelineState::Invalid || NewState == CurrentSave->TimelineState)
	{
		return;
	}

	const ETimelineState OldState = CurrentSave->TimelineState;
	CurrentSave->TimelineState = NewState;
	OnTimelineStateChanged.Broadcast(OldState, NewState);
}

bool AEchoGameMode::GetChapterEntry(FName Chapter, FEchoChapterEntry& OutEntry)
{
	const TMap<FName, FEchoChapterEntry>& ChapterMap = FEchoTimelineData::GetChapterMap();
	const FEchoChapterEntry* Entry = ChapterMap.Find(Chapter);
	if (!Entry)
	{
		return false;
	}
	OutEntry = *Entry;
	return true;
}
