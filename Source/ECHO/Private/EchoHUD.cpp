// In-game HUD — implementation (code sprint 11, ECHO-CODE-11).
//
// The HUD polls the live values every tick and broadcasts only on
// change; the delegate handlers forward director / listener events
// straight to the widget events. It never draws anything itself —
// the UMG widget (WBP_HUD) owns the look.

#include "EchoHUD.h"
#include "EchoAnchorChapterDirector.h"
#include "EchoCampaignDirector.h"
#include "EchoEpilogueDirector.h"
#include "EchoHubDirector.h"
#include "EchoIntroDirector.h"
#include "EchoAnchorData.h"
#include "EchoAnchorDirector.h"
#include "EchoCharacter.h"
#include "EchoCinematicDirector.h"
#include "EchoConversationSession.h"
#include "EchoDialogueDirector.h"
#include "EchoEncounterDirector.h"
#include "EchoFailStateListener.h"
#include "EchoGameMode.h"
#include "EchoInteractionComponent.h"
#include "EchoQuestDirector.h"
#include "EchoQuestJournal.h"
#include "EchoNarrationData.h"
#include "EchoHistoricDirector.h"
#include "EchoTrialsDirector.h"
#include "EchoSaveGame.h"
#include "Blueprint/UserWidget.h"
#include "EngineUtils.h"
#include "Kismet/GameplayStatics.h"

AEchoHUD::AEchoHUD()
{
	PrimaryActorTick.bCanEverTick = true;
}

void AEchoHUD::BeginPlay()
{
	Super::BeginPlay();

	// Create the UMG widget (WBP_HUD) when a class is assigned.
	// The widget binds to this HUD's events in its own Event
	// Construct; the HUD never lays the widget out itself.
	if (HUDWidgetClass && !HUDWidget)
	{
		if (APlayerController* PlayerController = GetOwningPlayerController())
		{
			HUDWidget = CreateWidget<UUserWidget>(PlayerController, HUDWidgetClass);
			if (HUDWidget)
			{
				HUDWidget->AddToViewport();
			}
		}
	}

	ResolveReferences();
	BindWorldActors();
}

void AEchoHUD::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// The HUD can exist before the pawn spawns, and a director can
	// be placed after this HUD's BeginPlay — keep resolving and
	// binding until everything is found.
	ResolveReferences();
	BindWorldActors();

	UpdateMeters();
	UpdateAlertState();
}

void AEchoHUD::ResolveReferences()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return;
	}

	if (!CachedGameMode)
	{
		CachedGameMode = Cast<AEchoGameMode>(UGameplayStatics::GetGameMode(World));
	}
	if (!CachedCharacter)
	{
		CachedCharacter = Cast<AEchoCharacter>(UGameplayStatics::GetPlayerCharacter(World, 0));
	}
	if (!CachedInteraction && CachedCharacter)
	{
		CachedInteraction = CachedCharacter->InteractionComponent;
	}
	if (!CachedFailListener && CachedGameMode)
	{
		CachedFailListener = CachedGameMode->FailStateListener;
	}
}

void AEchoHUD::BindWorldActors()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return;
	}

	// Fail-state listener: one binding, from the game mode.
	if (CachedFailListener && !bBoundFailListener)
	{
		CachedFailListener->OnCheckpointReplayed.AddDynamic(this, &AEchoHUD::HandleCheckpointReplayed);
		bBoundFailListener = true;
	}

	// Cinematic director: bind to the first placed one.
	if (!CachedCinematicDirector && !bBoundCinematicDirector)
	{
		for (TActorIterator<AEchoCinematicDirector> It(World); It; ++It)
		{
			CachedCinematicDirector = *It;
			CachedCinematicDirector->OnCinematicStarted.AddDynamic(this, &AEchoHUD::HandleCinematicStarted);
			CachedCinematicDirector->OnCinematicFinished.AddDynamic(this, &AEchoHUD::HandleCinematicFinished);
			CachedCinematicDirector->OnCinematicSkipped.AddDynamic(this, &AEchoHUD::HandleCinematicSkipped);
			CachedCinematicDirector->OnCinematicShotChanged.AddDynamic(this, &AEchoHUD::HandleCinematicShotChanged);
			CachedCinematicDirector->OnCinematicSubtitle.AddDynamic(this, &AEchoHUD::HandleCinematicSubtitle);
			bBoundCinematicDirector = true;
			break;
		}
	}

	// Dialogue director: bind to the first placed one.
	if (!CachedDialogueDirector && !bBoundDialogueDirector)
	{
		for (TActorIterator<AEchoDialogueDirector> It(World); It; ++It)
		{
			CachedDialogueDirector = *It;
			CachedDialogueDirector->OnDialogueOpened.AddDynamic(this, &AEchoHUD::HandleDialogueOpened);
			CachedDialogueDirector->OnDialogueChoicePicked.AddDynamic(this, &AEchoHUD::HandleDialogueChoicePicked);
			CachedDialogueDirector->OnDialogueClosed.AddDynamic(this, &AEchoHUD::HandleDialogueClosed);
			CachedDialogueDirector->OnDialogueCancelled.AddDynamic(this, &AEchoHUD::HandleDialogueCancelled);
			CachedDialogueDirector->OnDialogueResponse.AddDynamic(this, &AEchoHUD::HandleDialogueResponse);
			bBoundDialogueDirector = true;
			break;
		}
	}

	// Conversation session: bind to the game mode's session.
	// The session is a UObject on the game mode (created in
	// its BeginPlay), not a placed actor, so there is no
	// TActorIterator scan — the HUD reads it off the cached
	// game mode and re-tries while null (BindWorldActors runs
	// every tick until everything is bound), the same shape
	// as the collectibles journal binding below.
	if (!CachedConversationSession && !bBoundConversationSession)
	{
		if (UEchoConversationSession* Session = GetConversationSession())
		{
			CachedConversationSession = Session;
			CachedConversationSession->OnConversationStarted.AddDynamic(this, &AEchoHUD::HandleConversationStarted);
			CachedConversationSession->OnConversationLine.AddDynamic(this, &AEchoHUD::HandleConversationLine);
			CachedConversationSession->OnConversationFinished.AddDynamic(this, &AEchoHUD::HandleConversationFinished);
			CachedConversationSession->OnConversationCancelled.AddDynamic(this, &AEchoHUD::HandleConversationCancelled);
			bBoundConversationSession = true;
		}
	}

	// Quest director: bind to the first placed one.
	if (!CachedQuestDirector && !bBoundQuestDirector)
	{
		for (TActorIterator<AEchoQuestDirector> It(World); It; ++It)
		{
			CachedQuestDirector = *It;
			CachedQuestDirector->OnQuestAccepted.AddDynamic(this, &AEchoHUD::HandleQuestAccepted);
			CachedQuestDirector->OnQuestStageAdvanced.AddDynamic(this, &AEchoHUD::HandleQuestStageAdvanced);
			CachedQuestDirector->OnQuestCompleted.AddDynamic(this, &AEchoHUD::HandleQuestCompleted);
			CachedQuestDirector->OnQuestErased.AddDynamic(this, &AEchoHUD::HandleQuestErased);
			CachedQuestDirector->OnQuestFailed.AddDynamic(this, &AEchoHUD::HandleQuestFailed);
			bBoundQuestDirector = true;
			break;
		}
	}

	// Scrip shop: bind to the quest director's shop. The shop
	// is a UObject on the quest director (created in its
	// BeginPlay, right after the journal), not a placed actor,
	// so there is no TActorIterator scan — the HUD reads it off
	// the cached quest director and re-tries while null
	// (BindWorldActors runs every tick until everything is
	// bound), the same shape as the collectibles journal
	// binding below.
	if (!bBoundScripShop)
	{
		if (UEchoScripShop* Shop = GetScripShop())
		{
			Shop->OnScripItemPurchased.AddDynamic(this, &AEchoHUD::HandleScripItemPurchased);
			bBoundScripShop = true;
		}
	}

	// Collectibles journal: bind to the game mode's journal.
	// The journal is a UObject on the game mode (created in its
	// BeginPlay), not a placed actor, so there is no
	// TActorIterator scan — the HUD reads it off the cached
	// game mode and re-tries while null (BindWorldActors runs
	// every tick until everything is bound).
	if (!CachedCollectiblesJournal && !bBoundCollectiblesJournal)
	{
		if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
		{
			CachedCollectiblesJournal = Journal;
			CachedCollectiblesJournal->OnCollectibleFound.AddDynamic(this, &AEchoHUD::HandleCollectibleFound);
			bBoundCollectiblesJournal = true;
		}
	}

	// Anchor director: bind to the first placed one.
	if (!CachedAnchorDirector && !bBoundAnchorDirector)
	{
		for (TActorIterator<AEchoAnchorDirector> It(World); It; ++It)
		{
			CachedAnchorDirector = *It;
			CachedAnchorDirector->OnAnchorListChanged.AddDynamic(this, &AEchoHUD::HandleAnchorListChanged);
			CachedAnchorDirector->OnMicroRippleApplied.AddDynamic(this, &AEchoHUD::HandleMicroRippleApplied);
			CachedAnchorDirector->OnAnchorArrived.AddDynamic(this, &AEchoHUD::HandleAnchorArrived);
			bBoundAnchorDirector = true;
			break;
		}
	}

	// Historic director: bind to the first placed one.
	if (!CachedHistoricDirector && !bBoundHistoricDirector)
	{
		for (TActorIterator<AEchoHistoricDirector> It(World); It; ++It)
		{
			CachedHistoricDirector = *It;
			CachedHistoricDirector->OnHistoricChapterStarted.AddDynamic(this, &AEchoHUD::HandleHistoricChapterStarted);
			CachedHistoricDirector->OnHistoricBeatCompleted.AddDynamic(this, &AEchoHUD::HandleHistoricBeatCompleted);
			CachedHistoricDirector->OnHistoricChapterCompleted.AddDynamic(this, &AEchoHUD::HandleHistoricChapterCompleted);
			CachedHistoricDirector->OnHistoricChoiceMade.AddDynamic(this, &AEchoHUD::HandleHistoricChoiceMade);
			CachedHistoricDirector->OnHistoricProgressChanged.AddDynamic(this, &AEchoHUD::HandleHistoricProgressChanged);
			bBoundHistoricDirector = true;
			break;
		}
	}

	// Trials director: bind to the first placed one.
	if (!CachedTrialsDirector && !bBoundTrialsDirector)
	{
		for (TActorIterator<AEchoTrialsDirector> It(World); It; ++It)
		{
			CachedTrialsDirector = *It;
			CachedTrialsDirector->OnTrialStarted.AddDynamic(this, &AEchoHUD::HandleTrialStarted);
			CachedTrialsDirector->OnTrialBeatCompleted.AddDynamic(this, &AEchoHUD::HandleTrialBeatCompleted);
			CachedTrialsDirector->OnTrialCompleted.AddDynamic(this, &AEchoHUD::HandleTrialCompleted);
			CachedTrialsDirector->OnTrialChoiceMade.AddDynamic(this, &AEchoHUD::HandleTrialChoiceMade);
			CachedTrialsDirector->OnTrialBeatFailed.AddDynamic(this, &AEchoHUD::HandleTrialBeatFailed);
			CachedTrialsDirector->OnTrialsProgressChanged.AddDynamic(this, &AEchoHUD::HandleTrialsProgressChanged);
			bBoundTrialsDirector = true;
			break;
		}
	}

	// Anchor-chapter director: bind to the first placed one.
	if (!CachedAnchorChapterDirector && !bBoundAnchorChapterDirector)
	{
		for (TActorIterator<AEchoAnchorChapterDirector> It(World); It; ++It)
		{
			CachedAnchorChapterDirector = *It;
			CachedAnchorChapterDirector->OnAnchorChapterStarted.AddDynamic(this, &AEchoHUD::HandleAnchorChapterStarted);
			CachedAnchorChapterDirector->OnAnchorChapterBeatCompleted.AddDynamic(this, &AEchoHUD::HandleAnchorChapterBeatCompleted);
			CachedAnchorChapterDirector->OnAnchorChapterCompleted.AddDynamic(this, &AEchoHUD::HandleAnchorChapterCompleted);
			CachedAnchorChapterDirector->OnAnchorChapterChoiceMade.AddDynamic(this, &AEchoHUD::HandleAnchorChapterChoiceMade);
			CachedAnchorChapterDirector->OnAnchorChapterFixedPointTouched.AddDynamic(this, &AEchoHUD::HandleAnchorChapterFixedPointTouched);
			CachedAnchorChapterDirector->OnAnchorChapterProgressChanged.AddDynamic(this, &AEchoHUD::HandleAnchorChapterProgressChanged);
			bBoundAnchorChapterDirector = true;
			break;
		}
	}

	// Hub director: bind to the first placed one.
	if (!CachedHubDirector && !bBoundHubDirector)
	{
		for (TActorIterator<AEchoHubDirector> It(World); It; ++It)
		{
			CachedHubDirector = *It;
			CachedHubDirector->OnHubChapterStarted.AddDynamic(this, &AEchoHUD::HandleHubChapterStarted);
			CachedHubDirector->OnHubBeatCompleted.AddDynamic(this, &AEchoHUD::HandleHubBeatCompleted);
			CachedHubDirector->OnHubChapterCompleted.AddDynamic(this, &AEchoHUD::HandleHubChapterCompleted);
			CachedHubDirector->OnHubChoiceMade.AddDynamic(this, &AEchoHUD::HandleHubChoiceMade);
			CachedHubDirector->OnHubStoryBeatNoted.AddDynamic(this, &AEchoHUD::HandleHubStoryBeatNoted);
			CachedHubDirector->OnHubProgressChanged.AddDynamic(this, &AEchoHUD::HandleHubProgressChanged);
			CachedHubDirector->OnHubEndingLensEarned.AddDynamic(this, &AEchoHUD::HandleHubEndingLensEarned);
			CachedHubDirector->OnHubEndingLensesChanged.AddDynamic(this, &AEchoHUD::HandleHubEndingLensesChanged);
			bBoundHubDirector = true;
			break;
		}
	}

	// Intro director: bind to the first placed one.
	if (!CachedIntroDirector && !bBoundIntroDirector)
	{
		for (TActorIterator<AEchoIntroDirector> It(World); It; ++It)
		{
			CachedIntroDirector = *It;
			CachedIntroDirector->OnIntroChapterStarted.AddDynamic(this, &AEchoHUD::HandleIntroChapterStarted);
			CachedIntroDirector->OnIntroBeatCompleted.AddDynamic(this, &AEchoHUD::HandleIntroBeatCompleted);
			CachedIntroDirector->OnIntroChapterCompleted.AddDynamic(this, &AEchoHUD::HandleIntroChapterCompleted);
			CachedIntroDirector->OnIntroChoiceMade.AddDynamic(this, &AEchoHUD::HandleIntroChoiceMade);
			CachedIntroDirector->OnIntroStoryBeatNoted.AddDynamic(this, &AEchoHUD::HandleIntroStoryBeatNoted);
			CachedIntroDirector->OnIntroProgressChanged.AddDynamic(this, &AEchoHUD::HandleIntroProgressChanged);
			bBoundIntroDirector = true;
			break;
		}
	}

	// Campaign director: bind to the first placed one.
	if (!CachedCampaignDirector && !bBoundCampaignDirector)
	{
		for (TActorIterator<AEchoCampaignDirector> It(World); It; ++It)
		{
			CachedCampaignDirector = *It;
			CachedCampaignDirector->OnCampaignStarted.AddDynamic(this, &AEchoHUD::HandleCampaignStarted);
			CachedCampaignDirector->OnCampaignResumed.AddDynamic(this, &AEchoHUD::HandleCampaignResumed);
			CachedCampaignDirector->OnCampaignBeatCompleted.AddDynamic(this, &AEchoHUD::HandleCampaignBeatCompleted);
			CachedCampaignDirector->OnCampaignChapterChanged.AddDynamic(this, &AEchoHUD::HandleCampaignChapterChanged);
			CachedCampaignDirector->OnCampaignChapterCompleted.AddDynamic(this, &AEchoHUD::HandleCampaignChapterCompleted);
			CachedCampaignDirector->OnCampaignCompleted.AddDynamic(this, &AEchoHUD::HandleCampaignCompleted);
			CachedCampaignDirector->OnCampaignProgressChanged.AddDynamic(this, &AEchoHUD::HandleCampaignProgressChanged);
			bBoundCampaignDirector = true;
			break;
		}
	}

	// Epilogue director: bind to the first placed one. There is
	// no OnEpilogueCompleted to bind: the campaign's
	// OnCampaignCompleted (bound above) IS the completion event
	// — JE.9 is the campaign's last beat.
	if (!CachedEpilogueDirector && !bBoundEpilogueDirector)
	{
		for (TActorIterator<AEchoEpilogueDirector> It(World); It; ++It)
		{
			CachedEpilogueDirector = *It;
			CachedEpilogueDirector->OnEpilogueStarted.AddDynamic(this, &AEchoHUD::HandleEpilogueStarted);
			CachedEpilogueDirector->OnEpilogueBeatCompleted.AddDynamic(this, &AEchoHUD::HandleEpilogueBeatCompleted);
			CachedEpilogueDirector->OnEpilogueChoiceMade.AddDynamic(this, &AEchoHUD::HandleEpilogueChoiceMade);
			CachedEpilogueDirector->OnEpilogueProgressChanged.AddDynamic(this, &AEchoHUD::HandleEpilogueProgressChanged);
			bBoundEpilogueDirector = true;
			break;
		}
	}

	// Encounter directors: bind to every placed one. The list
	// grows as new directors appear — each is bound exactly once.
	for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
	{
		AEchoEncounterDirector* Director = *It;
		if (!Director || BoundEncounterDirectors.Contains(Director))
		{
			continue;
		}
		Director->OnEncounterStarted.AddDynamic(this, &AEchoHUD::HandleEncounterStarted);
		Director->OnEncounterFailed.AddDynamic(this, &AEchoHUD::HandleEncounterFailed);
		Director->OnEncounterCleared.AddDynamic(this, &AEchoHUD::HandleEncounterCleared);
		BoundEncounterDirectors.Add(Director);
	}

	// Character delegates: Timeline Sight + interaction focus.
	// Each bound once, when its source first resolves.
	if (CachedCharacter && !bBoundTimelineSight)
	{
		CachedCharacter->OnTimelineSightChanged.AddDynamic(this, &AEchoHUD::HandleTimelineSightChanged);
		bBoundTimelineSight = true;
	}
	if (CachedInteraction && !bBoundInteractionPrompt)
	{
		CachedInteraction->OnFocusedInteractableChanged.AddDynamic(this, &AEchoHUD::HandleFocusedInteractableChanged);
		bBoundInteractionPrompt = true;
	}
}

void AEchoHUD::UpdateMeters()
{
	const float Stamina = GetStamina();
	const float MaxStamina = GetMaxStamina();
	const float Headache = GetHeadache();

	if (!FMath::IsNearlyEqual(Stamina, LastStamina, 0.01f) ||
		!FMath::IsNearlyEqual(MaxStamina, LastMaxStamina, 0.01f))
	{
		LastStamina = Stamina;
		LastMaxStamina = MaxStamina;
		OnStaminaChanged(Stamina, MaxStamina);
	}
	if (!FMath::IsNearlyEqual(Headache, LastHeadache, 0.01f))
	{
		LastHeadache = Headache;
		OnHeadacheChanged(Headache);
	}

	// The sight's ramped intensity (code sprint 14): polled like
	// the meters, fired on a real change, so the widget fades its
	// highlight with the ramp instead of snapping on the on/off
	// event.
	const float SightIntensity = GetTimelineSightIntensity();
	if (!FMath::IsNearlyEqual(SightIntensity, LastTimelineSightIntensity, 0.01f))
	{
		LastTimelineSightIntensity = SightIntensity;
		OnTimelineSightIntensityChanged(SightIntensity);
	}

	// The Echo reveal-hold progress (code sprint 41): polled
	// like the intensity, fired on a real change, so the widget
	// drives its hold ring from this. The progress goes to 0 on
	// completion and on cancel — the ring clears either way,
	// and the completion toast comes from OnCollectibleFound.
	const float RevealHoldProgress = GetSightRevealHoldProgress();
	if (!FMath::IsNearlyEqual(RevealHoldProgress, LastSightRevealHoldProgress, 0.01f))
	{
		LastSightRevealHoldProgress = RevealHoldProgress;
		OnSightRevealProgressChanged(RevealHoldProgress);
	}

	// Timeline state / chapter are cheap reads; the widget may
	// show them, so keep the cached copies fresh. No event fires
	// for them here — the game mode already broadcasts
	// OnTimelineStateChanged, and the widget reads the getters.
	if (CachedGameMode)
	{
		LastTimelineState = CachedGameMode->GetTimelineState();
		LastChapter = CachedGameMode->GetCurrentChapter();
	}
}

void AEchoHUD::UpdateAlertState()
{
	const float HighestSuspicion = GetHighestSuspicion();
	const EEchoAlertLevel Level = GetAlertLevel();
	const float WarningSeconds = GetWarningSeconds();

	if (Level != LastAlertLevel ||
		!FMath::IsNearlyEqual(HighestSuspicion, LastHighestSuspicion, 0.01f) ||
		!FMath::IsNearlyEqual(WarningSeconds, LastWarningSeconds, 0.01f))
	{
		LastAlertLevel = Level;
		LastHighestSuspicion = HighestSuspicion;
		LastWarningSeconds = WarningSeconds;
		OnAlertLevelChanged(Level, HighestSuspicion, WarningSeconds);
	}
}

AEchoEncounterDirector* AEchoHUD::FindActiveDirector() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
	{
		if (It->EncounterState == EEchoEncounterState::Active)
		{
			return *It;
		}
	}
	return nullptr;
}

float AEchoHUD::GetStamina() const
{
	return CachedCharacter ? CachedCharacter->CurrentStamina : 0.0f;
}

float AEchoHUD::GetMaxStamina() const
{
	return CachedCharacter ? CachedCharacter->MaxStamina : 0.0f;
}

float AEchoHUD::GetHeadache() const
{
	if (CachedGameMode && CachedGameMode->CurrentSave)
	{
		return CachedGameMode->CurrentSave->Headache;
	}
	return 0.0f;
}

FText AEchoHUD::GetInteractionPrompt() const
{
	return CachedInteraction ? CachedInteraction->GetFocusedPrompt() : FText::GetEmpty();
}

AActor* AEchoHUD::GetFocusedInteractable() const
{
	return CachedInteraction ? CachedInteraction->GetFocusedInteractable() : nullptr;
}

ETimelineState AEchoHUD::GetTimelineState() const
{
	return CachedGameMode ? CachedGameMode->GetTimelineState() : ETimelineState::S0;
}

FName AEchoHUD::GetCurrentChapter() const
{
	return CachedGameMode ? CachedGameMode->GetCurrentChapter() : TEXT("P");
}

bool AEchoHUD::IsTimelineSightActive() const
{
	return CachedCharacter ? CachedCharacter->bIsTimelineSightActive : false;
}

float AEchoHUD::GetTimelineSightIntensity() const
{
	return CachedCharacter ? CachedCharacter->GetTimelineSightIntensity() : 0.0f;
}

float AEchoHUD::GetSightRevealHoldProgress() const
{
	return CachedCharacter ? CachedCharacter->GetSightRevealHoldProgress() : 0.0f;
}

FName AEchoHUD::GetSightRevealHoldCollectibleId() const
{
	return CachedCharacter ? CachedCharacter->GetSightRevealHoldCollectibleId() : NAME_None;
}

float AEchoHUD::GetHighestSuspicion() const
{
	AEchoEncounterDirector* Director = FindActiveDirector();
	if (!Director)
	{
		return 0.0f;
	}
	float Highest = 0.0f;
	for (const FEchoEnemyState& Enemy : Director->Enemies)
	{
		if (Enemy.bAlive)
		{
			Highest = FMath::Max(Highest, Enemy.Suspicion);
		}
	}
	return Highest;
}

EEchoAlertLevel AEchoHUD::GetAlertLevel() const
{
	// The director's own thresholds (EchoEncounterDirector.cpp
	// UpdateEnemyDetection): 100 Hunting, 60 Alerted, 30
	// Suspicious. The HUD restates them, it does not re-decide
	// them — the director is the single source of truth for
	// detection, and this is the same mapping it uses.
	const float Suspicion = GetHighestSuspicion();
	if (Suspicion >= 100.0f)
	{
		return EEchoAlertLevel::Hunting;
	}
	if (Suspicion >= 60.0f)
	{
		return EEchoAlertLevel::Alerted;
	}
	if (Suspicion >= 30.0f)
	{
		return EEchoAlertLevel::Suspicious;
	}
	return EEchoAlertLevel::Calm;
}

float AEchoHUD::GetWarningSeconds() const
{
	AEchoEncounterDirector* Director = FindActiveDirector();
	return Director ? Director->GetWarningSeconds() : 0.0f;
}

FName AEchoHUD::GetActiveEncounterId() const
{
	AEchoEncounterDirector* Director = FindActiveDirector();
	return Director ? Director->EncounterId : NAME_None;
}

FString AEchoHUD::GetEncounterVisibleCue() const
{
	AEchoEncounterDirector* Director = FindActiveDirector();
	return Director ? Director->GetFairness().VisibleCue : FString();
}

FString AEchoHUD::GetEncounterEscapeRoute() const
{
	AEchoEncounterDirector* Director = FindActiveDirector();
	return Director ? Director->GetFairness().EscapeRoute : FString();
}

bool AEchoHUD::IsCinematicPlaying() const
{
	return CachedCinematicDirector ? CachedCinematicDirector->IsPlaying() : false;
}

FName AEchoHUD::GetCurrentCinematicId() const
{
	return CachedCinematicDirector ? CachedCinematicDirector->GetCurrentSequenceId() : NAME_None;
}

FName AEchoHUD::GetCurrentSubtitleBeat() const
{
	return LastSubtitleBeat;
}

FString AEchoHUD::GetNarrationCaption(FName BeatId)
{
	const FString* Caption = FEchoNarrationData::FindCaption(BeatId);
	return Caption ? *Caption : FString();
}

FName AEchoHUD::GetSubtitleFocusActor() const
{
	return LastSubtitleFocusActor;
}

bool AEchoHUD::IsDialogueOpen() const
{
	return CachedDialogueDirector ? CachedDialogueDirector->IsSessionOpen() : false;
}

FName AEchoHUD::GetCurrentDialogueBeat() const
{
	return CachedDialogueDirector ? CachedDialogueDirector->GetCurrentBeatId() : NAME_None;
}

FString AEchoHUD::GetDialogueSpeaker() const
{
	return CachedDialogueDirector ? CachedDialogueDirector->GetCurrentSpeaker() : FString();
}

TArray<FEchoDialogueChoice> AEchoHUD::GetAvailableChoices() const
{
	return CachedDialogueDirector ? CachedDialogueDirector->GetAvailableChoices() : TArray<FEchoDialogueChoice>();
}

float AEchoHUD::GetDialogueSecondsLeft() const
{
	return CachedDialogueDirector ? CachedDialogueDirector->GetSecondsLeft() : -1.0f;
}

UEchoConversationSession* AEchoHUD::GetConversationSession() const
{
	return CachedGameMode ? CachedGameMode->GetConversationSession() : nullptr;
}

bool AEchoHUD::IsConversationOpen() const
{
	return CachedConversationSession ? CachedConversationSession->IsSessionOpen() : false;
}

FName AEchoHUD::GetCurrentConversationId() const
{
	return CachedConversationSession ? CachedConversationSession->GetCurrentConversationId() : NAME_None;
}

FName AEchoHUD::GetCurrentConversationCompanion() const
{
	return CachedConversationSession ? CachedConversationSession->GetCurrentCompanion() : NAME_None;
}

FString AEchoHUD::GetCurrentConversationPrompt() const
{
	return CachedConversationSession ? CachedConversationSession->GetCurrentPrompt() : FString();
}

int32 AEchoHUD::GetCurrentConversationLineIndex() const
{
	return CachedConversationSession ? CachedConversationSession->GetCurrentLineIndex() : -1;
}

int32 AEchoHUD::GetCurrentConversationTotalLines() const
{
	return CachedConversationSession ? CachedConversationSession->GetTotalLines() : 0;
}

bool AEchoHUD::HasMoreConversationLines() const
{
	return CachedConversationSession ? CachedConversationSession->HasMoreLines() : false;
}

FString AEchoHUD::GetCurrentConversationLineSpeaker() const
{
	if (CachedConversationSession && CachedConversationSession->IsSessionOpen()
		&& CachedConversationSession->GetCurrentLineIndex() >= 0)
	{
		return CachedConversationSession->GetCurrentLineSpeaker();
	}
	// After the session closes, the last line the HUD saw
	// stays readable — the session itself clears its line on
	// finish, the same reason the dialogue getters keep
	// LastDialogueResponse.
	return LastConversationSpeaker;
}

FString AEchoHUD::GetCurrentConversationLineText() const
{
	if (CachedConversationSession && CachedConversationSession->IsSessionOpen()
		&& CachedConversationSession->GetCurrentLineIndex() >= 0)
	{
		return CachedConversationSession->GetCurrentLineText();
	}
	return LastConversationLineText;
}

TArray<FName> AEchoHUD::GetAvailableConversations() const
{
	return CachedConversationSession ? CachedConversationSession->GetAvailableConversations() : TArray<FName>();
}

bool AEchoHUD::IsConversationAvailable(FName ConversationId) const
{
	return CachedConversationSession ? CachedConversationSession->IsConversationAvailable(ConversationId) : false;
}

bool AEchoHUD::IsConversationExpired(FName ConversationId) const
{
	return CachedConversationSession ? CachedConversationSession->IsConversationExpired(ConversationId) : false;
}

bool AEchoHUD::IsConversationErased(FName ConversationId) const
{
	return CachedConversationSession ? CachedConversationSession->IsConversationErased(ConversationId) : false;
}

bool AEchoHUD::IsQuestActive() const
{
	return CachedQuestDirector ? !CachedQuestDirector->GetActiveQuestId().IsNone() : false;
}

FName AEchoHUD::GetQuestTrackerQuestId() const
{
	return CachedQuestDirector ? CachedQuestDirector->GetActiveQuestId() : NAME_None;
}

FString AEchoHUD::GetQuestTrackerQuestName() const
{
	return CachedQuestDirector ? CachedQuestDirector->GetActiveQuestName() : FString();
}

// -- Anchor list (code sprint 25) ---------------------------------------

TArray<FName> AEchoHUD::GetKnownAnchors() const
{
	return CachedAnchorDirector ? CachedAnchorDirector->GetKnownAnchors() : TArray<FName>();
}

TArray<FName> AEchoHUD::GetAvailableAnchors() const
{
	return CachedAnchorDirector ? CachedAnchorDirector->GetAvailableAnchors() : TArray<FName>();
}

TArray<FName> AEchoHUD::GetTravelledAnchors() const
{
	return CachedAnchorDirector ? CachedAnchorDirector->GetTravelledAnchors() : TArray<FName>();
}

bool AEchoHUD::IsAnchorTravelled(FName AnchorId) const
{
	return CachedAnchorDirector ? CachedAnchorDirector->HasTravelled(AnchorId) : false;
}

bool AEchoHUD::IsAnchorAvailable(FName AnchorId) const
{
	return CachedAnchorDirector ? CachedAnchorDirector->IsAnchorAvailable(AnchorId) : false;
}

FString AEchoHUD::GetAnchorDisplayName(FName AnchorId) const
{
	const FEchoAnchorSpec* Anchor = FEchoAnchorData::FindAnchor(AnchorId);
	return Anchor ? Anchor->Name : FString();
}

FString AEchoHUD::GetAnchorDisplayDate(FName AnchorId) const
{
	const FEchoAnchorSpec* Anchor = FEchoAnchorData::FindAnchor(AnchorId);
	return Anchor ? Anchor->Date : FString();
}

FString AEchoHUD::GetQuestTrackerStageText() const
{
	return CachedQuestDirector ? CachedQuestDirector->GetCurrentStageObjective() : FString();
}

// -- Quest journal (code sprint 36) -------------------------------------

UEchoQuestJournal* AEchoHUD::GetQuestJournal() const
{
	return CachedQuestDirector ? CachedQuestDirector->GetQuestJournal() : nullptr;
}

bool AEchoHUD::OpenQuestJournal()
{
	if (!GetQuestJournal())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHUD: cannot open the quest journal — no quest director is placed in the level."));
		return false;
	}
	if (bQuestJournalOpen)
	{
		return false;
	}
	bQuestJournalOpen = true;
	OnQuestJournalOpened();
	return true;
}

bool AEchoHUD::CloseQuestJournal()
{
	if (!bQuestJournalOpen)
	{
		return false;
	}
	bQuestJournalOpen = false;
	OnQuestJournalClosed();
	return true;
}

TArray<FEchoQuestJournalRow> AEchoHUD::GetQuestJournalRows() const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetJournalRows();
	}
	return TArray<FEchoQuestJournalRow>();
}

TArray<FEchoQuestJournalRow> AEchoHUD::GetQuestJournalRowsForChain(FName Chain) const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetJournalRowsForChain(Chain);
	}
	return TArray<FEchoQuestJournalRow>();
}

TArray<FEchoQuestJournalRow> AEchoHUD::GetQuestJournalRowsForStatus(EEchoQuestStatus Status) const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetJournalRowsForStatus(Status);
	}
	return TArray<FEchoQuestJournalRow>();
}

TArray<FEchoQuestJournalRow> AEchoHUD::GetQuestJournalRowsFiltered(FName ChainFilter, EEchoQuestJournalStatusFilter StatusFilter) const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetJournalRowsFiltered(ChainFilter, StatusFilter);
	}
	return TArray<FEchoQuestJournalRow>();
}

TArray<FEchoQuestJournalRow> AEchoHUD::GetErasedQuestJournalRows() const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetErasedQuestRows();
	}
	return TArray<FEchoQuestJournalRow>();
}

FEchoQuestJournalRow AEchoHUD::GetQuestJournalRow(FName QuestId) const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetQuestRow(QuestId);
	}
	return FEchoQuestJournalRow();
}

int32 AEchoHUD::GetQuestJournalScripBalance() const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetScripBalance();
	}
	return 0;
}

int32 AEchoHUD::GetQuestJournalFarTrust() const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetFarTrust();
	}
	return 0;
}

int32 AEchoHUD::GetQuestJournalTotalCount() const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetTotalQuestCount();
	}
	return 0;
}

int32 AEchoHUD::GetQuestJournalCountForStatus(EEchoQuestStatus Status) const
{
	if (UEchoQuestJournal* Journal = GetQuestJournal())
	{
		return Journal->GetQuestCountForStatus(Status);
	}
	return 0;
}

// -- Scrip shop (code sprint 42) ----------------------------------------

UEchoScripShop* AEchoHUD::GetScripShop() const
{
	return CachedQuestDirector ? CachedQuestDirector->GetScripShop() : nullptr;
}

bool AEchoHUD::OpenScripShop()
{
	if (!GetScripShop())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHUD: cannot open the scrip shop — no quest director is placed in the level."));
		return false;
	}
	if (bScripShopOpen)
	{
		return false;
	}
	bScripShopOpen = true;
	OnScripShopOpened();
	return true;
}

bool AEchoHUD::CloseScripShop()
{
	if (!bScripShopOpen)
	{
		return false;
	}
	bScripShopOpen = false;
	OnScripShopClosed();
	return true;
}

EEchoScripPurchaseResult AEchoHUD::BuyScripItem(FName ItemId)
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->BuyItem(ItemId);
	}
	return EEchoScripPurchaseResult::NoShop;
}

TArray<FEchoScripShopRow> AEchoHUD::GetScripShopRows() const
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->GetShopRows();
	}
	return TArray<FEchoScripShopRow>();
}

FEchoScripShopRow AEchoHUD::GetScripShopRow(FName ItemId) const
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->GetShopRow(ItemId);
	}
	return FEchoScripShopRow();
}

int32 AEchoHUD::GetScripShopBalance() const
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->GetScripBalance();
	}
	return 0;
}

int32 AEchoHUD::GetScripShopPurchaseCount(FName ItemId) const
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->GetPurchaseCount(ItemId);
	}
	return 0;
}

bool AEchoHUD::IsScripShopItemOwned(FName ItemId) const
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->IsItemOwned(ItemId);
	}
	return false;
}

FName AEchoHUD::GetLastPurchasedScripItemId() const
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->GetLastPurchasedItemId();
	}
	return NAME_None;
}

int32 AEchoHUD::GetLastScripPurchasePrice() const
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->GetLastPurchasePrice();
	}
	return 0;
}

int32 AEchoHUD::GetScripShopItemCount() const
{
	if (UEchoScripShop* Shop = GetScripShop())
	{
		return Shop->GetShopItemCount();
	}
	return 0;
}

// -- Collectibles journal (code sprint 37) ------------------------------

UEchoCollectiblesJournal* AEchoHUD::GetCollectiblesJournal() const
{
	return CachedGameMode ? CachedGameMode->GetCollectiblesJournal() : nullptr;
}

bool AEchoHUD::OpenCollectiblesJournal()
{
	if (!GetCollectiblesJournal())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHUD: cannot open the collectibles journal — no game mode journal is bound (the template game mode has none)."));
		return false;
	}
	if (bCollectiblesJournalOpen)
	{
		return false;
	}
	bCollectiblesJournalOpen = true;
	OnCollectiblesJournalOpened();
	return true;
}

bool AEchoHUD::CloseCollectiblesJournal()
{
	if (!bCollectiblesJournalOpen)
	{
		return false;
	}
	bCollectiblesJournalOpen = false;
	OnCollectiblesJournalClosed();
	return true;
}

TArray<FEchoCollectibleRow> AEchoHUD::GetCollectibleRows() const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetCollectibleRows();
	}
	return TArray<FEchoCollectibleRow>();
}

TArray<FEchoCollectibleRow> AEchoHUD::GetCollectibleRowsForType(EEchoCollectibleType Type) const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetCollectibleRowsForType(Type);
	}
	return TArray<FEchoCollectibleRow>();
}

TArray<FEchoCollectibleRow> AEchoHUD::GetCollectibleRowsForFound(bool bFound) const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetCollectibleRowsForFound(bFound);
	}
	return TArray<FEchoCollectibleRow>();
}

TArray<FEchoCollectibleRow> AEchoHUD::GetCollectibleRowsFiltered(EEchoCollectibleTypeFilter TypeFilter, EEchoCollectibleFoundFilter FoundFilter) const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetCollectibleRowsFiltered(TypeFilter, FoundFilter);
	}
	return TArray<FEchoCollectibleRow>();
}

FEchoCollectibleRow AEchoHUD::GetCollectibleRow(FName CollectibleId) const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetCollectibleRow(CollectibleId);
	}
	return FEchoCollectibleRow();
}

TArray<FEchoErasedCollectibleRow> AEchoHUD::GetErasedCollectibleRows() const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetErasedRows();
	}
	return TArray<FEchoErasedCollectibleRow>();
}

int32 AEchoHUD::GetCollectibleTotalCount() const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetTotalCollectibleCount();
	}
	return 0;
}

int32 AEchoHUD::GetCollectibleTotalCountForType(EEchoCollectibleType Type) const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetTotalCountForType(Type);
	}
	return 0;
}

int32 AEchoHUD::GetCollectibleFoundCount() const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetFoundCount();
	}
	return 0;
}

int32 AEchoHUD::GetCollectibleFoundCountForType(EEchoCollectibleType Type) const
{
	if (UEchoCollectiblesJournal* Journal = GetCollectiblesJournal())
	{
		return Journal->GetFoundCountForType(Type);
	}
	return 0;
}

// -- Historic progress (code sprint 26) ---------------------------------

FName AEchoHUD::GetHistoricProgressChapterId() const
{
	return CachedHistoricDirector ? CachedHistoricDirector->GetActiveChapterId() : NAME_None;
}

FString AEchoHUD::GetHistoricProgressQuestName() const
{
	return CachedHistoricDirector ? CachedHistoricDirector->GetActiveChapterQuestName() : FString();
}

FString AEchoHUD::GetHistoricProgressBeatText() const
{
	return CachedHistoricDirector ? CachedHistoricDirector->GetCurrentBeatProgressText() : FString();
}

FString AEchoHUD::GetHistoricProgressStageText() const
{
	return CachedHistoricDirector ? CachedHistoricDirector->GetCurrentBeatObjective() : FString();
}

int32 AEchoHUD::GetHistoricProgressCompletedBeats() const
{
	if (!CachedHistoricDirector)
	{
		return 0;
	}
	return CachedHistoricDirector->GetCompletedBeatCount(CachedHistoricDirector->GetActiveChapterId());
}

int32 AEchoHUD::GetHistoricProgressTotalBeats() const
{
	if (!CachedHistoricDirector)
	{
		return 0;
	}
	return CachedHistoricDirector->GetChapterBeatCount(CachedHistoricDirector->GetActiveChapterId());
}

// -- Trials progress (code sprint 27) -----------------------------------

FName AEchoHUD::GetTrialsProgressTrialId() const
{
	return CachedTrialsDirector ? CachedTrialsDirector->GetActiveTrialId() : NAME_None;
}

FString AEchoHUD::GetTrialsProgressTrialName() const
{
	return CachedTrialsDirector ? CachedTrialsDirector->GetActiveTrialName() : FString();
}

FString AEchoHUD::GetTrialsProgressBeatText() const
{
	return CachedTrialsDirector ? CachedTrialsDirector->GetCurrentBeatProgressText() : FString();
}

FString AEchoHUD::GetTrialsProgressStageText() const
{
	return CachedTrialsDirector ? CachedTrialsDirector->GetCurrentBeatObjective() : FString();
}

int32 AEchoHUD::GetTrialsProgressCompletedBeats() const
{
	if (!CachedTrialsDirector)
	{
		return 0;
	}
	return CachedTrialsDirector->GetCompletedBeatCount(CachedTrialsDirector->GetActiveTrialId());
}

int32 AEchoHUD::GetTrialsProgressTotalBeats() const
{
	if (!CachedTrialsDirector)
	{
		return 0;
	}
	return CachedTrialsDirector->GetTrialBeatCount(CachedTrialsDirector->GetActiveTrialId());
}

// -- Anchor-chapter progress (code sprint 28) ---------------------------

FName AEchoHUD::GetAnchorChapterProgressChapterId() const
{
	return CachedAnchorChapterDirector ? CachedAnchorChapterDirector->GetActiveChapterId() : NAME_None;
}

FString AEchoHUD::GetAnchorChapterProgressChapterName() const
{
	return CachedAnchorChapterDirector ? CachedAnchorChapterDirector->GetActiveChapterName() : FString();
}

FString AEchoHUD::GetAnchorChapterProgressBeatText() const
{
	return CachedAnchorChapterDirector ? CachedAnchorChapterDirector->GetCurrentBeatProgressText() : FString();
}

FString AEchoHUD::GetAnchorChapterProgressStageText() const
{
	return CachedAnchorChapterDirector ? CachedAnchorChapterDirector->GetCurrentBeatObjective() : FString();
}

int32 AEchoHUD::GetAnchorChapterProgressCompletedBeats() const
{
	if (!CachedAnchorChapterDirector)
	{
		return 0;
	}
	return CachedAnchorChapterDirector->GetCompletedBeatCount(CachedAnchorChapterDirector->GetActiveChapterId());
}

int32 AEchoHUD::GetAnchorChapterProgressTotalBeats() const
{
	if (!CachedAnchorChapterDirector)
	{
		return 0;
	}
	return CachedAnchorChapterDirector->GetChapterBeatCount(CachedAnchorChapterDirector->GetActiveChapterId());
}

// -- Hub progress (code sprint 30) --------------------------------------

FName AEchoHUD::GetHubProgressChapterId() const
{
	return CachedHubDirector ? CachedHubDirector->GetActiveChapterId() : NAME_None;
}

FString AEchoHUD::GetHubProgressChapterName() const
{
	return CachedHubDirector ? CachedHubDirector->GetActiveChapterName() : FString();
}

FString AEchoHUD::GetHubProgressBeatText() const
{
	return CachedHubDirector ? CachedHubDirector->GetCurrentBeatProgressText() : FString();
}

FString AEchoHUD::GetHubProgressStageText() const
{
	return CachedHubDirector ? CachedHubDirector->GetCurrentBeatObjective() : FString();
}

int32 AEchoHUD::GetHubProgressCompletedBeats() const
{
	if (!CachedHubDirector)
	{
		return 0;
	}
	return CachedHubDirector->GetCompletedBeatCount(CachedHubDirector->GetActiveChapterId());
}

int32 AEchoHUD::GetHubProgressTotalBeats() const
{
	if (!CachedHubDirector)
	{
		return 0;
	}
	return CachedHubDirector->GetChapterBeatCount(CachedHubDirector->GetActiveChapterId());
}

// -- Intro progress (code sprint 32) ------------------------------------

FName AEchoHUD::GetIntroProgressChapterId() const
{
	return CachedIntroDirector ? CachedIntroDirector->GetActiveChapterId() : NAME_None;
}

FString AEchoHUD::GetIntroProgressChapterName() const
{
	return CachedIntroDirector ? CachedIntroDirector->GetActiveChapterName() : FString();
}

FString AEchoHUD::GetIntroProgressBeatText() const
{
	return CachedIntroDirector ? CachedIntroDirector->GetCurrentBeatProgressText() : FString();
}

FString AEchoHUD::GetIntroProgressStageText() const
{
	return CachedIntroDirector ? CachedIntroDirector->GetCurrentBeatObjective() : FString();
}

int32 AEchoHUD::GetIntroProgressCompletedBeats() const
{
	if (!CachedIntroDirector)
	{
		return 0;
	}
	return CachedIntroDirector->GetCompletedBeatCount(CachedIntroDirector->GetActiveChapterId());
}

int32 AEchoHUD::GetIntroProgressTotalBeats() const
{
	if (!CachedIntroDirector)
	{
		return 0;
	}
	return CachedIntroDirector->GetChapterBeatCount(CachedIntroDirector->GetActiveChapterId());
}

// -- Campaign progress (code sprint 31) ----------------------------------

FName AEchoHUD::GetCampaignProgressChapterId() const
{
	return CachedCampaignDirector ? CachedCampaignDirector->GetCurrentChapter() : NAME_None;
}

FString AEchoHUD::GetCampaignProgressChapterName() const
{
	return CachedCampaignDirector ? CachedCampaignDirector->GetCurrentChapterName() : FString();
}

FString AEchoHUD::GetCampaignProgressBeatText() const
{
	return CachedCampaignDirector ? CachedCampaignDirector->GetCurrentBeatProgressText() : FString();
}

FString AEchoHUD::GetCampaignProgressStageText() const
{
	return CachedCampaignDirector ? CachedCampaignDirector->GetCurrentBeatObjective() : FString();
}

int32 AEchoHUD::GetCampaignProgressCompletedBeats() const
{
	return CachedCampaignDirector ? CachedCampaignDirector->GetCampaignCompletedBeats() : 0;
}

int32 AEchoHUD::GetCampaignProgressTotalBeats() const
{
	return CachedCampaignDirector ? CachedCampaignDirector->GetCampaignTotalBeats() : 0;
}

float AEchoHUD::GetCampaignProgressPercent() const
{
	return CachedCampaignDirector ? CachedCampaignDirector->GetCampaignProgressPercent() : 0.0f;
}

// -- Epilogue progress (code sprint 35) ----------------------------------

FName AEchoHUD::GetEpilogueProgressChapterId() const
{
	return CachedEpilogueDirector && CachedEpilogueDirector->IsEpilogueActive()
		? CachedEpilogueDirector->GetWalkChapterId() : NAME_None;
}

FString AEchoHUD::GetEpilogueProgressChapterName() const
{
	return CachedEpilogueDirector && CachedEpilogueDirector->IsEpilogueActive()
		? CachedEpilogueDirector->GetWalkChapterName() : FString();
}

FString AEchoHUD::GetEpilogueProgressBeatText() const
{
	return CachedEpilogueDirector ? CachedEpilogueDirector->GetCurrentBeatProgressText() : FString();
}

FString AEchoHUD::GetEpilogueProgressStageText() const
{
	return CachedEpilogueDirector ? CachedEpilogueDirector->GetCurrentBeatObjective() : FString();
}

int32 AEchoHUD::GetEpilogueProgressCompletedBeats() const
{
	return CachedEpilogueDirector ? CachedEpilogueDirector->GetCompletedBeatCount() : 0;
}

int32 AEchoHUD::GetEpilogueProgressTotalBeats() const
{
	return CachedEpilogueDirector ? CachedEpilogueDirector->GetEpilogueBeatCount() : 0;
}

FName AEchoHUD::GetEpiloguePrimaryEndingLens() const
{
	return CachedEpilogueDirector ? CachedEpilogueDirector->GetPrimaryEndingLens() : NAME_None;
}

FString AEchoHUD::GetEpilogueEndingLensTitle() const
{
	if (!CachedEpilogueDirector)
	{
		return FString();
	}
	return CachedEpilogueDirector->GetEndingLensTitle(CachedEpilogueDirector->GetPrimaryEndingLens());
}

FString AEchoHUD::GetEpilogueEndingSummary() const
{
	return CachedEpilogueDirector ? CachedEpilogueDirector->GetEndingSummary() : FString();
}

int32 AEchoHUD::GetFailCount() const
{
	return CachedFailListener ? CachedFailListener->FailCount : 0;
}

FName AEchoHUD::GetLastFailedEncounterId() const
{
	return CachedFailListener ? CachedFailListener->LastFailedEncounterId : NAME_None;
}

FName AEchoHUD::GetLastCheckpointBeat() const
{
	return CachedFailListener ? CachedFailListener->LastCheckpointBeat : NAME_None;
}

void AEchoHUD::HandleFocusedInteractableChanged(AActor* NewFocusedInteractable)
{
	const FText Prompt = GetInteractionPrompt();
	LastPrompt = Prompt;
	OnInteractionPromptChanged(Prompt, NewFocusedInteractable);
}

void AEchoHUD::HandleTimelineSightChanged(bool bActive)
{
	OnTimelineSightChanged(bActive);
}

void AEchoHUD::HandleCinematicStarted(FName SequenceId)
{
	OnCinematicStarted(SequenceId);
}

void AEchoHUD::HandleCinematicFinished(FName SequenceId)
{
	OnCinematicFinished(SequenceId);
}

void AEchoHUD::HandleCinematicSkipped(FName SequenceId)
{
	OnCinematicSkipped(SequenceId);
}

void AEchoHUD::HandleCinematicShotChanged(FName SequenceId, FName ShotLabel)
{
	OnCinematicShotChanged(SequenceId, ShotLabel);
}

void AEchoHUD::HandleCinematicSubtitle(FName SubtitleBeat, FName FocusActor)
{
	LastSubtitleBeat = SubtitleBeat;
	LastSubtitleFocusActor = FocusActor;
	OnCinematicSubtitle(SubtitleBeat, FocusActor);
}

void AEchoHUD::HandleDialogueOpened(FName BeatId, FString Speaker)
{
	LastDialogueBeat = BeatId;
	LastDialogueSpeaker = Speaker;
	OnDialogueOpened(BeatId, Speaker);
}

void AEchoHUD::HandleDialogueChoicePicked(FName BeatId, FName ChoiceId, FName ChoiceTag, FString Followup)
{
	OnDialogueChoicePicked(BeatId, ChoiceId, ChoiceTag, Followup);
}

void AEchoHUD::HandleDialogueClosed(FName BeatId, FName ChoiceId, bool bTimedOut)
{
	OnDialogueClosed(BeatId, ChoiceId, bTimedOut);
}

void AEchoHUD::HandleDialogueCancelled(FName BeatId)
{
	OnDialogueCancelled(BeatId);
}

void AEchoHUD::HandleDialogueResponse(FName BeatId, FString Speaker, FString ResponseText)
{
	LastDialogueBeat = BeatId;
	LastDialogueSpeaker = Speaker;
	LastDialogueResponse = ResponseText;
	OnDialogueResponse(BeatId, Speaker, ResponseText);
}

void AEchoHUD::HandleConversationStarted(FName ConversationId, FName Companion, FString DisplayTitle)
{
	LastConversationId = ConversationId;
	OnConversationStarted(ConversationId, Companion, DisplayTitle);
}

void AEchoHUD::HandleConversationLine(FName ConversationId, FString Speaker, FString LineText, int32 LineIndex, int32 TotalLines)
{
	LastConversationId = ConversationId;
	LastConversationSpeaker = Speaker;
	LastConversationLineText = LineText;
	OnConversationLine(ConversationId, Speaker, LineText, LineIndex, TotalLines);
}

void AEchoHUD::HandleConversationFinished(FName ConversationId, bool bAwarded)
{
	OnConversationFinished(ConversationId, bAwarded);
}

void AEchoHUD::HandleConversationCancelled(FName ConversationId)
{
	OnConversationCancelled(ConversationId);
}

void AEchoHUD::HandleQuestAccepted(FName QuestId)
{
	OnQuestAccepted(QuestId);
	OnQuestTrackerChanged(GetQuestTrackerQuestId(), GetQuestTrackerQuestName(), GetQuestTrackerStageText());
	OnQuestJournalChanged();
}

void AEchoHUD::HandleQuestStageAdvanced(FName QuestId, FName BeatId)
{
	OnQuestStageAdvanced(QuestId, BeatId);
	OnQuestTrackerChanged(GetQuestTrackerQuestId(), GetQuestTrackerQuestName(), GetQuestTrackerStageText());
	OnQuestJournalChanged();
}

void AEchoHUD::HandleQuestCompleted(FName QuestId, int32 FarTrust, int32 ScripPaid)
{
	OnQuestCompleted(QuestId, FarTrust, ScripPaid);
	OnQuestTrackerChanged(GetQuestTrackerQuestId(), GetQuestTrackerQuestName(), GetQuestTrackerStageText());
	OnQuestJournalChanged();
}

void AEchoHUD::HandleQuestErased(FName QuestId, ETimelineState FromState, ETimelineState ToState)
{
	OnQuestErased(QuestId, FromState, ToState);
	OnQuestTrackerChanged(GetQuestTrackerQuestId(), GetQuestTrackerQuestName(), GetQuestTrackerStageText());
	OnQuestJournalChanged();
}

void AEchoHUD::HandleQuestFailed(FName QuestId, FString Reason)
{
	OnQuestFailed(QuestId, Reason);
	OnQuestTrackerChanged(GetQuestTrackerQuestId(), GetQuestTrackerQuestName(), GetQuestTrackerStageText());
	OnQuestJournalChanged();
}

void AEchoHUD::HandleScripItemPurchased(FName ItemId, int32 PricePaid, int32 NewBalance)
{
	OnScripItemPurchased(ItemId, PricePaid, NewBalance);
	OnScripShopChanged();
}

void AEchoHUD::HandleCollectibleFound(FName CollectibleId, EEchoCollectibleType Type)
{
	OnCollectibleFound(CollectibleId, Type);
	OnCollectiblesJournalChanged();
}

void AEchoHUD::HandleAnchorListChanged()
{
	OnAnchorListChanged();
}

void AEchoHUD::HandleMicroRippleApplied(FName AnchorId, FName Act, FName Flag, FString Effect)
{
	OnMicroRippleApplied(AnchorId, Act, Flag, Effect);
}

void AEchoHUD::HandleAnchorArrived(FName AnchorId, FName ArrivalBeat)
{
	OnAnchorArrived(AnchorId, ArrivalBeat);
}

void AEchoHUD::HandleHistoricChapterStarted(FName ChapterId)
{
	OnHistoricChapterStarted(ChapterId);
}

void AEchoHUD::HandleHistoricBeatCompleted(FName ChapterId, FName BeatId)
{
	OnHistoricBeatCompleted(ChapterId, BeatId);
}

void AEchoHUD::HandleHistoricChapterCompleted(FName ChapterId, FName QuestId)
{
	OnHistoricChapterCompleted(ChapterId, QuestId);
}

void AEchoHUD::HandleHistoricChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup)
{
	OnHistoricChoiceMade(BeatId, Tag, Flag, Followup);
}

void AEchoHUD::HandleHistoricProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount)
{
	OnHistoricProgressChanged(ChapterId, BeatIndex, BeatCount);
}

void AEchoHUD::HandleTrialStarted(FName TrialId)
{
	OnTrialStarted(TrialId);
}

void AEchoHUD::HandleTrialBeatCompleted(FName TrialId, FName BeatId)
{
	OnTrialBeatCompleted(TrialId, BeatId);
}

void AEchoHUD::HandleTrialCompleted(FName TrialId, FName ChapterId, FName ReturnChapter, FName ReturnMap)
{
	OnTrialCompleted(TrialId, ChapterId, ReturnChapter, ReturnMap);
}

void AEchoHUD::HandleTrialChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup)
{
	OnTrialChoiceMade(BeatId, Tag, Flag, Followup);
}

void AEchoHUD::HandleTrialBeatFailed(FName BeatId, FName RetryBeat, FString Consequence)
{
	OnTrialBeatFailed(BeatId, RetryBeat, Consequence);
}

void AEchoHUD::HandleTrialsProgressChanged(FName TrialId, int32 BeatIndex, int32 BeatCount)
{
	OnTrialsProgressChanged(TrialId, BeatIndex, BeatCount);
}

void AEchoHUD::HandleAnchorChapterStarted(FName ChapterId)
{
	OnAnchorChapterStarted(ChapterId);
}

void AEchoHUD::HandleAnchorChapterBeatCompleted(FName ChapterId, FName BeatId)
{
	OnAnchorChapterBeatCompleted(ChapterId, BeatId);
}

void AEchoHUD::HandleAnchorChapterCompleted(FName ChapterId)
{
	OnAnchorChapterCompleted(ChapterId);
}

void AEchoHUD::HandleAnchorChapterChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup)
{
	OnAnchorChapterChoiceMade(BeatId, Tag, Flag, Followup);
}

void AEchoHUD::HandleAnchorChapterFixedPointTouched(FName BeatId, FName FixedPoint, FString Message)
{
	OnAnchorChapterFixedPointTouched(BeatId, FixedPoint, Message);
}

void AEchoHUD::HandleAnchorChapterProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount)
{
	OnAnchorChapterProgressChanged(ChapterId, BeatIndex, BeatCount);
}

void AEchoHUD::HandleHubChapterStarted(FName ChapterId)
{
	OnHubChapterStarted(ChapterId);
}

void AEchoHUD::HandleHubBeatCompleted(FName ChapterId, FName BeatId)
{
	OnHubBeatCompleted(ChapterId, BeatId);
}

void AEchoHUD::HandleHubChapterCompleted(FName ChapterId, FName NextChapter, FName NextMap)
{
	OnHubChapterCompleted(ChapterId, NextChapter, NextMap);
}

void AEchoHUD::HandleHubChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup)
{
	OnHubChoiceMade(BeatId, Tag, Flag, Followup);
}

void AEchoHUD::HandleHubStoryBeatNoted(FName BeatId, FString Note)
{
	OnHubStoryBeatNoted(BeatId, Note);
}

void AEchoHUD::HandleHubProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount)
{
	OnHubProgressChanged(ChapterId, BeatIndex, BeatCount);
}

void AEchoHUD::HandleHubEndingLensEarned(FName LensId)
{
	OnHubEndingLensEarned(LensId);
}

void AEchoHUD::HandleHubEndingLensesChanged()
{
	OnHubEndingLensesChanged();
}

void AEchoHUD::HandleIntroChapterStarted(FName ChapterId)
{
	OnIntroChapterStarted(ChapterId);
}

void AEchoHUD::HandleIntroBeatCompleted(FName ChapterId, FName BeatId)
{
	OnIntroBeatCompleted(ChapterId, BeatId);
}

void AEchoHUD::HandleIntroChapterCompleted(FName ChapterId, FName NextChapter, FName NextMap)
{
	OnIntroChapterCompleted(ChapterId, NextChapter, NextMap);
}

void AEchoHUD::HandleIntroChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup)
{
	OnIntroChoiceMade(BeatId, Tag, Flag, Followup);
}

void AEchoHUD::HandleIntroStoryBeatNoted(FName BeatId, FString Note)
{
	OnIntroStoryBeatNoted(BeatId, Note);
}

void AEchoHUD::HandleIntroProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount)
{
	OnIntroProgressChanged(ChapterId, BeatIndex, BeatCount);
}

void AEchoHUD::HandleCampaignStarted(FName ChapterId)
{
	OnCampaignStarted(ChapterId);
}

void AEchoHUD::HandleCampaignResumed(FName ChapterId)
{
	OnCampaignResumed(ChapterId);
}

void AEchoHUD::HandleCampaignBeatCompleted(FName ChapterId, FName BeatId)
{
	OnCampaignBeatCompleted(ChapterId, BeatId);
}

void AEchoHUD::HandleCampaignChapterChanged(FName OldChapter, FName NewChapter)
{
	OnCampaignChapterChanged(OldChapter, NewChapter);
}

void AEchoHUD::HandleCampaignChapterCompleted(FName ChapterId, FName NextChapter, FName NextDirectChapter, FName NextMap)
{
	OnCampaignChapterCompleted(ChapterId, NextChapter, NextDirectChapter, NextMap);
}

void AEchoHUD::HandleCampaignCompleted(FName PrimaryLens)
{
	OnCampaignCompleted(PrimaryLens);
}

void AEchoHUD::HandleCampaignProgressChanged(FName ChapterId, int32 BeatIndex, int32 BeatCount)
{
	OnCampaignProgressChanged(ChapterId, BeatIndex, BeatCount);
}

void AEchoHUD::HandleEpilogueStarted()
{
	OnEpilogueStarted();
}

void AEchoHUD::HandleEpilogueBeatCompleted(FName BeatId)
{
	OnEpilogueBeatCompleted(BeatId);
}

void AEchoHUD::HandleEpilogueChoiceMade(FName BeatId, FName Tag, FName Flag, FString Followup)
{
	OnEpilogueChoiceMade(BeatId, Tag, Flag, Followup);
}

void AEchoHUD::HandleEpilogueProgressChanged(int32 BeatIndex, int32 BeatCount)
{
	OnEpilogueProgressChanged(BeatIndex, BeatCount);
}

void AEchoHUD::HandleCheckpointReplayed(FName EncounterId, FName CheckpointBeat)
{
	OnCheckpointReplayed(EncounterId, CheckpointBeat);
}

void AEchoHUD::HandleEncounterStarted(FName EncounterId)
{
	OnEncounterStarted(EncounterId);
}

void AEchoHUD::HandleEncounterFailed(FName EncounterId, FName CheckpointBeat)
{
	OnEncounterFailed(EncounterId, CheckpointBeat);
}

void AEchoHUD::HandleEncounterCleared(FName EncounterId)
{
	OnEncounterCleared(EncounterId);
}
