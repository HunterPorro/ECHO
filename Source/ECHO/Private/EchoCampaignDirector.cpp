// Campaign director — implementation.

#include "EchoCampaignDirector.h"
#include "EchoGameMode.h"
#include "EchoHubDirector.h"
#include "EchoSaveGame.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoCampaignDirector::AEchoCampaignDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoCampaignDirector::BeginPlay()
{
	Super::BeginPlay();

	// Resume the first started-but-unfinished chapter, in
	// campaign order (the chapter directors' BeginPlay resume,
	// applied to the campaign order — this director only
	// resumes a campaign that was STARTED, so a fresh save
	// enters nothing here and level code calls StartCampaign).
	ResumeStartedCampaign();
}

bool AEchoCampaignDirector::StartCampaign()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoCampaignDirector: cannot start the campaign — no save is loaded."));
		return false;
	}
	if (!ActiveChapterId.IsNone())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoCampaignDirector: the campaign is already active in chapter '%s' — resume it instead of starting over."),
			*ActiveChapterId.ToString());
		return false;
	}
	// A campaign with any beat complete is resumed, never
	// restarted (campaign_walk.py walk_campaign starts on a
	// fresh GameState — a started campaign is resumed).
	if (GetCampaignCompletedBeats() > 0)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoCampaignDirector: the save already has %d campaign beats complete — call ResumeCampaign instead of StartCampaign."),
			GetCampaignCompletedBeats());
		return false;
	}
	ActiveChapterId = TEXT("P");
	// The save's CurrentChapter is written directly — NOT the
	// game mode's chapter setter, which resets the headache
	// meter (the hub director's rule, ECHO-CODE-30; a fresh
	// save has headache 0 either way, but the write stays
	// direct so the two directors never disagree about it). A
	// fresh save's CurrentChapter is already "P"; the write
	// makes the campaign start explicit rather than assumed.
	Save->CurrentChapter = TEXT("P");
	OnCampaignStarted.Broadcast(ActiveChapterId);
	BroadcastProgressChanged();
	return true;
}

bool AEchoCampaignDirector::ResumeCampaign()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoCampaignDirector: cannot resume the campaign — no save is loaded."));
		return false;
	}
	// The first chapter in campaign order with at least one
	// beat complete and at least one still open (the chapter
	// directors' resume rule, applied to the campaign order).
	// A fresh save resumes nothing; a completed campaign
	// resumes nothing either.
	for (const FName& ChapterId : FEchoCampaignData::GetCampaignChapterOrder())
	{
		const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
		if (!Spec)
		{
			continue;
		}
		if (GetBeatIndexFromSave(*Spec) > 0)
		{
			ActiveChapterId = ChapterId;
			OnCampaignResumed.Broadcast(ActiveChapterId);
			BroadcastProgressChanged();
			return true;
		}
	}
	UE_LOG(LogTemp, Log,
		TEXT("AEchoCampaignDirector: nothing to resume — the save has no started-but-unfinished campaign chapter."));
	return false;
}

bool AEchoCampaignDirector::LeaveCampaign()
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	// No save write: the completed beats stand in
	// CompletedBeats, so resuming picks up at the first
	// unfinished beat (campaign_walk.py CAMPAIGN_BEATS order).
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
	return true;
}

void AEchoCampaignDirector::NotifyBeatCompleted(FName BeatId)
{
	// A beat outside the 214-beat order is a silent no-op: a
	// detour beat, a Rivers beat, an anchor / historic / quest
	// beat — the campaign order never walks them, so completing
	// one changes nothing here. (A detour beat completing
	// while the player is in Trial 4 leaves the campaign's
	// current beat on J11B.1 — the trials director's own
	// progress line shows the detour.)
	const FEchoCampaignBeatSpec* Beat = FEchoCampaignData::FindCampaignBeat(BeatId);
	if (!Beat)
	{
		return;
	}
	// A campaign beat completed while no campaign was started
	// in this session (level code drove intro beats without
	// calling StartCampaign): pick the campaign up from the
	// save, at the beat's chapter.
	if (ActiveChapterId.IsNone())
	{
		ActiveChapterId = Beat->ChapterId;
	}
	OnCampaignBeatCompleted.Broadcast(Beat->ChapterId, BeatId);
	// The chapter's last beat finishes the chapter (the
	// chapter directors' FinishChapter, at campaign level):
	// broadcast with the full-order next chapter, the direct
	// next chapter, and the direct next map (the map the
	// campaign lands on when following the direct path).
	// Level code checks the trials director first at the four
	// trial joints, where the full-order next chapter IS the
	// detour.
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(Beat->ChapterId);
	if (Spec && BeatId == Spec->GetCompletionBeatId())
	{
		OnCampaignChapterCompleted.Broadcast(Spec->ChapterId, Spec->NextChapter,
			Spec->NextDirectChapter, Spec->DirectNextMap);
	}
	// The campaign's last beat (JE.9) completes the campaign:
	// the primary ending lens comes off the hub director —
	// never re-derived here (the ending-lens gating question
	// stays open and undecided).
	if (BeatId == FEchoCampaignData::GetCampaignBeats().Last().BeatId)
	{
		OnCampaignCompleted.Broadcast(GetPrimaryEndingLens());
	}
	UpdateActiveChapterFromSave();
	BroadcastProgressChanged();
}

bool AEchoCampaignDirector::IsChapterKnown(FName ChapterId) const
{
	return FEchoCampaignData::FindChapter(ChapterId) != nullptr;
}

TArray<FName> AEchoCampaignDirector::GetChapterIds() const
{
	return FEchoCampaignData::GetChapterOrder();
}

TArray<FName> AEchoCampaignDirector::GetCampaignChapterIds() const
{
	return FEchoCampaignData::GetCampaignChapterOrder();
}

TArray<FName> AEchoCampaignDirector::GetDetourChapterIds() const
{
	return FEchoCampaignData::GetDetourChapterOrder();
}

bool AEchoCampaignDirector::IsDetourChapter(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec && Spec->bIsDetour;
}

FName AEchoCampaignDirector::GetCurrentChapter() const
{
	return GetCurrentChapterFromSave();
}

FName AEchoCampaignDirector::GetCurrentCampaignBeat() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return NAME_None;
	}
	// campaign_walk.py CAMPAIGN_BEATS order: the first beat
	// not in completed_beats, or NAME_None when the campaign
	// is done. Detour beats are not in the order, so a player
	// on a detour still reads the next direct-path beat here.
	for (const FEchoCampaignBeatSpec& Beat : FEchoCampaignData::GetCampaignBeats())
	{
		if (!Save->CompletedBeats.Contains(Beat.BeatId))
		{
			return Beat.BeatId;
		}
	}
	return NAME_None;
}

int32 AEchoCampaignDirector::GetCurrentBeatIndex() const
{
	return FEchoCampaignData::GetCampaignBeatIndex(GetCurrentCampaignBeat());
}

FString AEchoCampaignDirector::GetCurrentBeatProgressText() const
{
	const FName BeatId = GetCurrentCampaignBeat();
	if (BeatId.IsNone())
	{
		return FString();
	}
	const FEchoCampaignBeatSpec* Beat = FEchoCampaignData::FindCampaignBeat(BeatId);
	if (!Beat)
	{
		return FString();
	}
	return FString::Printf(TEXT("Beat %d of %d — %s"),
		GetCurrentBeatIndex() + 1, FEchoCampaignData::GetCampaignBeats().Num(), *Beat->Name);
}

FString AEchoCampaignDirector::GetCurrentBeatObjective() const
{
	const FEchoCampaignBeatSpec* Beat = FEchoCampaignData::FindCampaignBeat(GetCurrentCampaignBeat());
	return Beat ? Beat->Objective : FString();
}

FString AEchoCampaignDirector::GetCurrentChapterName() const
{
	return GetChapterName(GetCurrentChapter());
}

FString AEchoCampaignDirector::GetChapterName(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->Name : FString();
}

ECampaignChapterOwner AEchoCampaignDirector::GetChapterOwner(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->Owner : ECampaignChapterOwner::Intro;
}

FName AEchoCampaignDirector::GetChapterTrialId(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->TrialId : NAME_None;
}

FName AEchoCampaignDirector::GetChapterMap(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->Map : NAME_None;
}

ETimelineState AEchoCampaignDirector::GetChapterEntryState(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->EntryState : ETimelineState::Invalid;
}

ETimelineState AEchoCampaignDirector::GetChapterArriveState(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->ArriveState : ETimelineState::Invalid;
}

ETimelineState AEchoCampaignDirector::GetChapterSilentEntryMoveFrom(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->SilentEntryMoveFrom : ETimelineState::Invalid;
}

ETimelineState AEchoCampaignDirector::GetChapterDetourEntryState(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->DetourEntryState : ETimelineState::Invalid;
}

FName AEchoCampaignDirector::GetChapterDetourBeat(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->DetourBeat : NAME_None;
}

int32 AEchoCampaignDirector::GetChapterBeatCount(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->Beats.Num() : 0;
}

int32 AEchoCampaignDirector::GetCompletedBeatCount(FName ChapterId) const
{
	UEchoSaveGame* Save = FindSaveGame();
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	if (!Save || !Spec)
	{
		return 0;
	}
	int32 Count = 0;
	for (const FName& BeatId : Spec->Beats)
	{
		if (Save->CompletedBeats.Contains(BeatId))
		{
			++Count;
		}
	}
	return Count;
}

bool AEchoCampaignDirector::IsChapterComplete(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	if (!Spec)
	{
		return false;
	}
	// Detection from CompletedBeats only (the chapter
	// directors' rule): GetBeatIndexFromSave returns -1 both
	// when the chain is finished AND when no save is loaded,
	// so the FindSaveGame check is what distinguishes the two.
	return GetBeatIndexFromSave(*Spec) < 0 && FindSaveGame() != nullptr;
}

bool AEchoCampaignDirector::IsCampaignComplete() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	return GetCurrentCampaignBeat().IsNone();
}

int32 AEchoCampaignDirector::GetCampaignCompletedBeats() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return 0;
	}
	int32 Count = 0;
	for (const FEchoCampaignBeatSpec& Beat : FEchoCampaignData::GetCampaignBeats())
	{
		if (Save->CompletedBeats.Contains(Beat.BeatId))
		{
			++Count;
		}
	}
	return Count;
}

int32 AEchoCampaignDirector::GetCampaignTotalBeats() const
{
	return FEchoCampaignData::GetCampaignBeats().Num();
}

float AEchoCampaignDirector::GetCampaignProgressPercent() const
{
	const int32 Total = GetCampaignTotalBeats();
	if (Total <= 0)
	{
		return 0.0f;
	}
	return 100.0f * static_cast<float>(GetCampaignCompletedBeats()) / static_cast<float>(Total);
}

FName AEchoCampaignDirector::GetChapterForBeat(FName BeatId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapterForBeat(BeatId);
	return Spec ? Spec->ChapterId : NAME_None;
}

bool AEchoCampaignDirector::IsCampaignBeat(FName BeatId) const
{
	return FEchoCampaignData::IsCampaignBeat(BeatId);
}

FName AEchoCampaignDirector::GetChapterFirstBeat(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->GetArrivalBeatId() : NAME_None;
}

FName AEchoCampaignDirector::GetChapterLastBeat(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->GetCompletionBeatId() : NAME_None;
}

FName AEchoCampaignDirector::GetNextChapter(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->NextChapter : NAME_None;
}

FName AEchoCampaignDirector::GetNextDirectChapter(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->NextDirectChapter : NAME_None;
}

FName AEchoCampaignDirector::GetNextChapterMap(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->NextMap : NAME_None;
}

FName AEchoCampaignDirector::GetDirectNextChapterMap(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->DirectNextMap : NAME_None;
}

FName AEchoCampaignDirector::GetHandoffMethod(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->HandoffMethod : NAME_None;
}

FName AEchoCampaignDirector::GetDirectHandoffMethod(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->DirectHandoffMethod : NAME_None;
}

bool AEchoCampaignDirector::IsShiftBeat(FName BeatId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapterForBeat(BeatId);
	return Spec && Spec->ShiftBeat == BeatId;
}

FName AEchoCampaignDirector::GetShiftBeatId(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->ShiftBeat : NAME_None;
}

ETimelineState AEchoCampaignDirector::GetShiftRippleFrom(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->RippleFrom : ETimelineState::Invalid;
}

ETimelineState AEchoCampaignDirector::GetShiftRippleTo(FName ChapterId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
	return Spec ? Spec->RippleTo : ETimelineState::Invalid;
}

ETimelineState AEchoCampaignDirector::GetStateAtBeat(FName BeatId) const
{
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return ETimelineState::Invalid;
	}
	// The chapter's entry state — unless the beat comes AFTER
	// the chapter's shift beat, in which case the ripple has
	// already landed and the beat plays in the To state. The
	// shift beat itself still plays in the From state (B11 in
	// S0, J07.5 in S1): the ripple lands on its completion,
	// and the time-travel manager owns that move (with the
	// GAP-7 rule — skipped when the live state already is the
	// target), never this director.
	if (Spec->ShiftBeat.IsNone() || Spec->RippleTo == ETimelineState::Invalid)
	{
		return Spec->EntryState;
	}
	const int32 ShiftIndex = Spec->Beats.Find(Spec->ShiftBeat);
	const int32 BeatIndex = Spec->Beats.Find(BeatId);
	if (ShiftIndex == INDEX_NONE || BeatIndex == INDEX_NONE)
	{
		return Spec->EntryState;
	}
	return BeatIndex > ShiftIndex ? Spec->RippleTo : Spec->EntryState;
}

ETimelineState AEchoCampaignDirector::GetExpectedTimelineState() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return ETimelineState::Invalid;
	}
	const FName CurrentBeat = GetCurrentCampaignBeat();
	if (CurrentBeat.IsNone())
	{
		// The campaign is complete: the last chapter's entry
		// state (S5 — ch. E, reached at J17.4's portal jump).
		return ETimelineState::S5;
	}
	return GetStateAtBeat(CurrentBeat);
}

bool AEchoCampaignDirector::IsTimelineStateInSync() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// A detour legitimately runs ahead of the direct path:
	// the save's current chapter is a detour chapter (6b, 6c,
	// T4-T7), and its live state is the detour arrival state
	// (S1b for ch. 7 via T3, S2a for 11b via T4, S3a for 13c
	// via T6, S4 for 15 via T7) — expected, not a bug. The
	// detour's own expectation is GetChapterDetourEntryState.
	if (IsDetourChapter(Save->CurrentChapter))
	{
		return true;
	}
	return Save->TimelineState == GetExpectedTimelineState();
}

FName AEchoCampaignDirector::GetNextShiftBeat() const
{
	const int32 CurrentIndex = GetCurrentBeatIndex();
	if (CurrentIndex < 0)
	{
		return NAME_None;
	}
	// The next shift beat at or after the current beat, in the
	// 214-beat order, that carries a ripple. S04 (the portal)
	// and J19.4 (the UNRESOLVED final ripple) carry none, so
	// they never surface here — the next shift after J17.4 is
	// nothing, and the campaign's last shift is J17.4 itself.
	const TArray<FEchoCampaignBeatSpec>& Beats = FEchoCampaignData::GetCampaignBeats();
	for (int32 Index = CurrentIndex; Index < Beats.Num(); ++Index)
	{
		const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(Beats[Index].ChapterId);
		if (!Spec || Spec->ShiftBeat != Beats[Index].BeatId)
		{
			continue;
		}
		if (Spec->RippleTo != ETimelineState::Invalid)
		{
			return Spec->ShiftBeat;
		}
	}
	return NAME_None;
}

ETimelineState AEchoCampaignDirector::GetNextShiftTargetState() const
{
	const FName ShiftBeat = GetNextShiftBeat();
	if (ShiftBeat.IsNone())
	{
		return ETimelineState::Invalid;
	}
	const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapterForBeat(ShiftBeat);
	return Spec ? Spec->RippleTo : ETimelineState::Invalid;
}

ETimelineShiftResult AEchoCampaignDirector::CanShiftToNextState() const
{
	const ETimelineState Target = GetNextShiftTargetState();
	if (Target == ETimelineState::Invalid)
	{
		// No next shift on the direct path (the campaign is
		// done, or only J19.4's rippless final ripple
		// remains).
		return ETimelineShiftResult::UnknownState;
	}
	ATimeTravelManager* Manager = FindTimeTravelManager();
	if (!Manager)
	{
		return ETimelineShiftResult::NoGameMode;
	}
	// The gates live in the manager (ECHO-CODE-3): the beat
	// gate, the FAR-trust gate, and the chapter gate. This
	// director only names the target state — it never
	// re-implements a gate.
	return Manager->CanShiftTo(Target);
}

FText AEchoCampaignDirector::GetNextShiftBlockReason() const
{
	const ETimelineState Target = GetNextShiftTargetState();
	if (Target == ETimelineState::Invalid)
	{
		return FText();
	}
	ATimeTravelManager* Manager = FindTimeTravelManager();
	if (!Manager)
	{
		return FText();
	}
	return Manager->GetShiftBlockReason(Target);
}

TArray<FName> AEchoCampaignDirector::GetEarnedEndingLenses() const
{
	// The ending lenses are the hub director's derivation
	// (epilogue.py ending_for, in ENDING_LENSES order) —
	// reused here, never re-derived. No hub director placed
	// means no lenses to read.
	AEchoHubDirector* HubDirector = FindHubDirector();
	return HubDirector ? HubDirector->GetEarnedEndingLenses() : TArray<FName>();
}

FName AEchoCampaignDirector::GetPrimaryEndingLens() const
{
	AEchoHubDirector* HubDirector = FindHubDirector();
	return HubDirector ? HubDirector->GetPrimaryEndingLens() : NAME_None;
}

UEchoSaveGame* AEchoCampaignDirector::FindSaveGame() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
	{
		return GameMode->CurrentSave;
	}
	return nullptr;
}

AEchoGameMode* AEchoCampaignDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

AEchoHubDirector* AEchoCampaignDirector::FindHubDirector() const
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

ATimeTravelManager* AEchoCampaignDirector::FindTimeTravelManager() const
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

int32 AEchoCampaignDirector::GetBeatIndexFromSave(const FEchoCampaignChapterSpec& Spec) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return -1;
	}
	// The first beat of the chapter not in completed_beats,
	// or -1 when the chain is finished (the chapter is done)
	// — the C++ mirror of josh_beats.next_beat /
	// trials_beats.next_beat.
	for (int32 Index = 0; Index < Spec.Beats.Num(); ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec.Beats[Index]))
		{
			return Index;
		}
	}
	return -1;
}

FName AEchoCampaignDirector::GetCurrentChapterFromSave() const
{
	const FName CurrentBeat = GetCurrentCampaignBeat();
	if (CurrentBeat.IsNone())
	{
		return NAME_None;
	}
	const FEchoCampaignBeatSpec* Beat = FEchoCampaignData::FindCampaignBeat(CurrentBeat);
	return Beat ? Beat->ChapterId : NAME_None;
}

void AEchoCampaignDirector::UpdateActiveChapterFromSave()
{
	const FName DerivedChapter = GetCurrentChapterFromSave();
	if (DerivedChapter == ActiveChapterId)
	{
		return;
	}
	// The derived chapter is the arbiter: when a beat
	// completion lands the campaign in a new chapter (or
	// completes the campaign — NAME_None), the stored active
	// chapter follows it, and the change broadcasts once.
	const FName OldChapter = ActiveChapterId;
	ActiveChapterId = DerivedChapter;
	OnCampaignChapterChanged.Broadcast(OldChapter, ActiveChapterId);
}

void AEchoCampaignDirector::ResumeStartedCampaign()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	// The first chapter in campaign order with at least one
	// beat complete and at least one still open — in P -> E
	// order. A fresh save resumes nothing; level code calls
	// StartCampaign.
	for (const FName& ChapterId : FEchoCampaignData::GetCampaignChapterOrder())
	{
		const FEchoCampaignChapterSpec* Spec = FEchoCampaignData::FindChapter(ChapterId);
		if (!Spec)
		{
			continue;
		}
		if (GetBeatIndexFromSave(*Spec) > 0)
		{
			ActiveChapterId = ChapterId;
			OnCampaignResumed.Broadcast(ActiveChapterId);
			BroadcastProgressChanged();
			return;
		}
	}
}

void AEchoCampaignDirector::BroadcastProgressChanged()
{
	OnCampaignProgressChanged.Broadcast(ActiveChapterId, GetCurrentBeatIndex(), GetCampaignTotalBeats());
}
