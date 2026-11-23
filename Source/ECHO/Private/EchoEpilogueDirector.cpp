// Epilogue director — implementation.

#include "EchoEpilogueDirector.h"
#include "EchoGameMode.h"
#include "EchoHubDirector.h"
#include "EchoSaveGame.h"
#include "EchoTimelineTypes.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoEpilogueDirector::AEchoEpilogueDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoEpilogueDirector::BeginPlay()
{
	Super::BeginPlay();

	// Resume a started-but-unfinished walk (a fresh save
	// enters nothing here and level code calls EnterEpilogue;
	// a walk whose gate is not met — JE.3 not complete —
	// resumes nothing either).
	ResumeStartedWalk();
}

bool AEchoEpilogueDirector::EnterEpilogue()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEpilogueDirector: cannot enter the epilogue walk — no save is loaded."));
		return false;
	}
	// The gate (epilogue_runtime._start_walk): the save must
	// be at chapter E with JE.3 complete — the gala finale,
	// which ends on black. The walk never sets
	// Save->CurrentChapter (the save is already E) and never
	// moves the timeline state (the walk is S5, the state JE.3
	// already left the world in).
	if (Save->CurrentChapter != FEchoEpilogueData::GetWalkChapterId())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEpilogueDirector: cannot enter the epilogue walk — the save is at chapter '%s', not 'E' (finish the gala first)."),
			*Save->CurrentChapter.ToString());
		return false;
	}
	if (!Save->CompletedBeats.Contains(FEchoEpilogueData::GetGateBeatId()))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEpilogueDirector: cannot enter the epilogue walk — JE.3 is not complete (finish the gala first)."));
		return false;
	}
	if (IsEpilogueComplete())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEpilogueDirector: the epilogue walk is already complete — every beat is marked."));
		return false;
	}
	bEpilogueActive = true;
	// No quest is accepted on entry: no quest chain holds an
	// epilogue beat, so this director never accepts a quest
	// here. No flag is written on entry either: the walk READS
	// the save, it never changes the ending.
	OnEpilogueStarted.Broadcast();
	BroadcastProgressChanged();
	return true;
}

bool AEchoEpilogueDirector::LeaveEpilogue()
{
	if (!bEpilogueActive)
	{
		return false;
	}
	// No save write: the completed beats stand in
	// CompletedBeats, so re-entering resumes at the first
	// uncompleted beat (the runtime's EpilogueWalk index).
	bEpilogueActive = false;
	BroadcastProgressChanged();
	return true;
}

bool AEchoEpilogueDirector::AdvanceBeat(FName BeatId)
{
	return AdvanceBeatInternal(BeatId, true);
}

bool AEchoEpilogueDirector::RecordEpilogueChoice(FName BeatId, FName Tag)
{
	if (!bEpilogueActive)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEpilogueDirector: cannot record a choice for beat '%s' — the epilogue walk is not active."),
			*BeatId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEpilogueDirector: cannot record a choice for beat '%s' — no save is loaded."),
			*BeatId.ToString());
		return false;
	}
	// The beat must be the current beat of the walk, and JE.8
	// — the walk's only dialogue beat. Any other beat refuses
	// here — level code completes it with AdvanceBeat instead.
	const int32 BeatIndex = GetBeatIndexFromSave();
	if (BeatIndex < 0 || BeatIndex >= FEchoEpilogueData::GetBeats().Num()
		|| FEchoEpilogueData::GetBeats()[BeatIndex].BeatId != BeatId)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEpilogueDirector: beat '%s' is not the current beat of the epilogue walk."),
			*BeatId.ToString());
		return false;
	}
	const FEchoEpilogueDialogueOption* Option = FEchoEpilogueData::FindDialogueOption(BeatId, Tag);
	if (!Option)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEpilogueDirector: beat '%s' has no choice '%s'."),
			*BeatId.ToString(), *Tag.ToString());
		return false;
	}
	// JE.8 is tone-only: the pick sets NO flag (there is no
	// CHOICE_EFFECTS entry for it anywhere — the variant is in
	// the line the director prints, not in a flag), so the
	// choice fires with Flag NAME_None and the follow-up is
	// the option's response line. The dialogue director owns
	// the session's own save record (RecordDialoguePick) when
	// the session runs through it; this path records nothing
	// on the save except completing the beat.
	OnEpilogueChoiceMade.Broadcast(BeatId, Tag, NAME_None, Option->Response);
	// The choice completes the beat: report + broadcast +
	// finish check, exactly once.
	return AdvanceBeatInternal(BeatId, true);
}

void AEchoEpilogueDirector::NotifyBeatCompleted(FName BeatId)
{
	if (BeatId.IsNone())
	{
		return;
	}
	// The beat is already marked on the save (that is why this
	// was called) — advance without reporting it again. While
	// this director is itself reporting a beat (bReportingBeat),
	// the nested notification is redundant: the outer
	// AdvanceBeatInternal call does the broadcast and the
	// finish check itself once the report returns.
	if (bReportingBeat)
	{
		return;
	}
	AdvanceBeatInternal(BeatId, false);
}

bool AEchoEpilogueDirector::IsEpilogueUnlocked() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	return Save->CurrentChapter == FEchoEpilogueData::GetWalkChapterId()
		&& Save->CompletedBeats.Contains(FEchoEpilogueData::GetGateBeatId());
}

FName AEchoEpilogueDirector::GetCurrentBeat() const
{
	if (!bEpilogueActive)
	{
		return NAME_None;
	}
	const int32 BeatIndex = GetBeatIndexFromSave();
	if (BeatIndex < 0 || BeatIndex >= FEchoEpilogueData::GetBeats().Num())
	{
		return NAME_None;
	}
	return FEchoEpilogueData::GetBeats()[BeatIndex].BeatId;
}

FString AEchoEpilogueDirector::GetCurrentBeatObjective() const
{
	if (!bEpilogueActive)
	{
		return FString();
	}
	const int32 BeatIndex = GetBeatIndexFromSave();
	if (BeatIndex < 0 || BeatIndex >= FEchoEpilogueData::GetBeats().Num())
	{
		return FString();
	}
	return FEchoEpilogueData::GetBeats()[BeatIndex].Objective;
}

int32 AEchoEpilogueDirector::GetCurrentBeatIndex() const
{
	if (!bEpilogueActive)
	{
		return -1;
	}
	return GetBeatIndexFromSave();
}

FString AEchoEpilogueDirector::GetCurrentBeatProgressText() const
{
	if (!bEpilogueActive)
	{
		return FString();
	}
	const int32 BeatIndex = GetBeatIndexFromSave();
	if (BeatIndex < 0 || BeatIndex >= FEchoEpilogueData::GetBeats().Num())
	{
		return FString();
	}
	// 1-based for the widget ("Beat 3 of 6 — The Wall Comes
	// Down").
	return FString::Printf(TEXT("Beat %d of %d — %s"),
		BeatIndex + 1, FEchoEpilogueData::GetBeats().Num(),
		*FEchoEpilogueData::GetBeats()[BeatIndex].Name);
}

FName AEchoEpilogueDirector::GetWalkChapterId() const
{
	return FEchoEpilogueData::GetWalkChapterId();
}

FString AEchoEpilogueDirector::GetWalkChapterName() const
{
	// "Echo" — the ch. E name from Docs/josh-arc-plan.md, the
	// same name the hub director's ch. E carries. A descriptive
	// label from that file, not a Hunter-approved title.
	return FString(TEXT("Echo"));
}

FName AEchoEpilogueDirector::GetWalkMap() const
{
	return FEchoEpilogueData::GetWalkMap();
}

ETimelineState AEchoEpilogueDirector::GetWalkEntryState() const
{
	return FEchoEpilogueData::GetWalkEntryState();
}

FName AEchoEpilogueDirector::GetGateBeatId() const
{
	return FEchoEpilogueData::GetGateBeatId();
}

int32 AEchoEpilogueDirector::GetEpilogueBeatCount() const
{
	return FEchoEpilogueData::GetBeats().Num();
}

int32 AEchoEpilogueDirector::GetCompletedBeatCount() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return 0;
	}
	int32 Count = 0;
	for (const FEchoEpilogueBeatSpec& Beat : FEchoEpilogueData::GetBeats())
	{
		if (Save->CompletedBeats.Contains(Beat.BeatId))
		{
			++Count;
		}
	}
	return Count;
}

bool AEchoEpilogueDirector::IsEpilogueComplete() const
{
	// Completion DETECTION, from CompletedBeats — never from
	// a flag. A walk whose beats were all completed by another
	// director is detected here the next time it is read; the
	// walk has no completion flag at all.
	return GetBeatIndexFromSave() < 0 && FindSaveGame() != nullptr;
}

TArray<FName> AEchoEpilogueDirector::GetChoiceTags(FName BeatId) const
{
	return FEchoEpilogueData::GetDialogueTags(BeatId);
}

FString AEchoEpilogueDirector::GetChoiceLine(FName BeatId, FName Tag) const
{
	const FEchoEpilogueDialogueOption* Option = FEchoEpilogueData::FindDialogueOption(BeatId, Tag);
	return Option ? Option->Line : FString();
}

FString AEchoEpilogueDirector::GetChoiceResponse(FName BeatId, FName Tag) const
{
	const FEchoEpilogueDialogueOption* Option = FEchoEpilogueData::FindDialogueOption(BeatId, Tag);
	return Option ? Option->Response : FString();
}

FString AEchoEpilogueDirector::GetFaceVariantLine() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return FString();
	}
	// The squad_knows_josh line when the Squad saw Josh
	// intervene in a historic quest, the default line when
	// they never did (epilogue.py face_variant). Read only —
	// the line never changes the ending.
	const FName Flag = Save->Flags.Contains(FName(TEXT("squad_knows_josh")))
		? FName(TEXT("squad_knows_josh")) : NAME_None;
	const FEchoEpilogueFaceVariant* Variant = FEchoEpilogueData::FindFaceVariant(Flag);
	if (!Variant)
	{
		Variant = FEchoEpilogueData::GetDefaultFaceVariant();
	}
	return Variant ? Variant->Line : FString();
}

TArray<FString> AEchoEpilogueDirector::GetLibraryLines() const
{
	TArray<FString> Lines;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Lines;
	}
	// One line per figure this save actually saved, in quest
	// order (epilogue.py library_lines). A figure Josh did not
	// save has no line — the shelf is empty where their
	// artefact would have been.
	for (const FEchoEpilogueLibraryLine& Line : FEchoEpilogueData::GetLibraryLines())
	{
		if (Save->Flags.Contains(Line.Flag))
		{
			Lines.Add(Line.Line);
		}
	}
	return Lines;
}

TArray<FString> AEchoEpilogueDirector::GetAnchorLines() const
{
	TArray<FString> Lines;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Lines;
	}
	// One line per anchor choice this save actually made, in
	// anchor order (epilogue.py anchor_lines). Memories, not
	// ripples — no flag here moves a timeline state.
	for (const FEchoEpilogueLibraryLine& Line : FEchoEpilogueData::GetAnchorLibraryLines())
	{
		if (Save->Flags.Contains(Line.Flag))
		{
			Lines.Add(Line.Line);
		}
	}
	return Lines;
}

int32 AEchoEpilogueDirector::GetHistoricSavedCount() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return 0;
	}
	int32 Count = 0;
	for (const FName& Flag : FEchoEpilogueData::GetHistoricSaveFlags())
	{
		if (Save->Flags.Contains(Flag))
		{
			++Count;
		}
	}
	return Count;
}

FVector AEchoEpilogueDirector::GetBeatCheckpointLocation(FName BeatId) const
{
	const FEchoEpilogueBeatSpec* Beat = FEchoEpilogueData::FindBeat(BeatId);
	return Beat ? Beat->CheckpointLocation : FVector::ZeroVector;
}

float AEchoEpilogueDirector::GetBeatCheckpointYaw(FName BeatId) const
{
	const FEchoEpilogueBeatSpec* Beat = FEchoEpilogueData::FindBeat(BeatId);
	return Beat ? Beat->CheckpointYaw : 0.0f;
}

FName AEchoEpilogueDirector::GetBeatMap(FName BeatId) const
{
	const FEchoEpilogueBeatSpec* Beat = FEchoEpilogueData::FindBeat(BeatId);
	return Beat ? Beat->Map : NAME_None;
}

TArray<FName> AEchoEpilogueDirector::GetBeatReadsFlags(FName BeatId) const
{
	const FEchoEpilogueBeatSpec* Beat = FEchoEpilogueData::FindBeat(BeatId);
	return Beat ? Beat->ReadsFlags : TArray<FName>();
}

FName AEchoEpilogueDirector::GetBeatTrigger(FName BeatId) const
{
	const FEchoEpilogueBeatSpec* Beat = FEchoEpilogueData::FindBeat(BeatId);
	return Beat ? Beat->Trigger : NAME_None;
}

bool AEchoEpilogueDirector::IsDialogueBeat(FName BeatId) const
{
	const FEchoEpilogueBeatSpec* Beat = FEchoEpilogueData::FindBeat(BeatId);
	return Beat ? Beat->Mechanic == TEXT("dialogue") : false;
}

bool AEchoEpilogueDirector::IsCampaignCompleteBeat(FName BeatId) const
{
	return BeatId == FEchoEpilogueData::GetFinalBeatId();
}

FName AEchoEpilogueDirector::GetFinalRippleBeatId() const
{
	return FEchoEpilogueData::GetFinalRippleBeatId();
}

FName AEchoEpilogueDirector::GetFinalRippleFlag() const
{
	return FEchoEpilogueData::GetFinalRippleFlag();
}

TArray<FName> AEchoEpilogueDirector::GetEarnedEndingLenses() const
{
	// The hub director's derivation (epilogue.py ending_for,
	// in ENDING_LENSES order) — read off the placed hub
	// director, never re-derived here. The ending-lens gating
	// question stays open and undecided.
	AEchoHubDirector* HubDirector = FindHubDirector();
	return HubDirector ? HubDirector->GetEarnedEndingLenses() : TArray<FName>();
}

FName AEchoEpilogueDirector::GetPrimaryEndingLens() const
{
	AEchoHubDirector* HubDirector = FindHubDirector();
	return HubDirector ? HubDirector->GetPrimaryEndingLens() : NAME_None;
}

FString AEchoEpilogueDirector::GetEndingLensTitle(FName LensId) const
{
	AEchoHubDirector* HubDirector = FindHubDirector();
	return HubDirector ? HubDirector->GetEndingLensTitle(LensId) : FString();
}

FString AEchoEpilogueDirector::GetEndingLensSummary(FName LensId) const
{
	AEchoHubDirector* HubDirector = FindHubDirector();
	return HubDirector ? HubDirector->GetEndingLensSummary(LensId) : FString();
}

FString AEchoEpilogueDirector::GetEndingSummary() const
{
	// epilogue.py ending_for's summary: the earned lenses'
	// summaries joined with " / ", in ENDING_LENSES order.
	AEchoHubDirector* HubDirector = FindHubDirector();
	if (!HubDirector)
	{
		return FString();
	}
	TArray<FName> Earned = HubDirector->GetEarnedEndingLenses();
	TArray<FString> Summaries;
	for (const FName& LensId : Earned)
	{
		const FString Summary = HubDirector->GetEndingLensSummary(LensId);
		if (!Summary.IsEmpty())
		{
			Summaries.Add(Summary);
		}
	}
	return FString::Join(Summaries, TEXT(" / "));
}

UEchoSaveGame* AEchoEpilogueDirector::FindSaveGame() const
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

AEchoGameMode* AEchoEpilogueDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

AEchoHubDirector* AEchoEpilogueDirector::FindHubDirector() const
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

int32 AEchoEpilogueDirector::GetBeatIndexFromSave() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return -1;
	}
	// The runtime's EpilogueWalk.current: the first beat of
	// the walk not in completed_beats, or -1 when the chain is
	// finished (the walk is done).
	const TArray<FEchoEpilogueBeatSpec>& Beats = FEchoEpilogueData::GetBeats();
	for (int32 Index = 0; Index < Beats.Num(); ++Index)
	{
		if (!Save->CompletedBeats.Contains(Beats[Index].BeatId))
		{
			return Index;
		}
	}
	return -1;
}

void AEchoEpilogueDirector::FinishWalk()
{
	// The campaign's OnCampaignCompleted already fired by now:
	// the game mode's forward to the campaign director runs
	// inside the beat report (JE.9 is the campaign's last
	// beat), before this call returns — so a listener reading
	// the save on OnCampaignCompleted sees JE.9 marked. There
	// is NO second completion event here: the campaign's
	// OnCampaignCompleted IS the completion event. FinishWalk
	// only clears the walk and broadcasts the progress change.
	bEpilogueActive = false;
	BroadcastProgressChanged();
}

bool AEchoEpilogueDirector::AdvanceBeatInternal(FName BeatId, bool bReportBeat)
{
	if (!bEpilogueActive)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// The beat must belong to the walk's chain, and every beat
	// before it must already be complete — that is what "the
	// current beat" means once the beat may already be marked
	// (NotifyBeatCompleted runs after the other director marked
	// it; AdvanceBeat runs before it is marked). A beat
	// completed out of order advances nothing — the walk is a
	// walk, not a checklist (epilogue.py EpilogueWalk.advance
	// refuses out-of-order triggers).
	const TArray<FEchoEpilogueBeatSpec>& Beats = FEchoEpilogueData::GetBeats();
	int32 BeatIndex = -1;
	for (int32 Index = 0; Index < Beats.Num(); ++Index)
	{
		if (Beats[Index].BeatId == BeatId)
		{
			BeatIndex = Index;
			break;
		}
	}
	if (BeatIndex < 0)
	{
		// Silent on the notify path: OnBeatCompleted forwards
		// EVERY beat here (P01, B12, J07.1, H1B.1, ...), and
		// most of them belong to no epilogue beat at all.
		return false;
	}
	for (int32 Index = 0; Index < BeatIndex; ++Index)
	{
		if (!Save->CompletedBeats.Contains(Beats[Index].BeatId))
		{
			if (bReportBeat)
			{
				UE_LOG(LogTemp, Warning,
					TEXT("AEchoEpilogueDirector: beat '%s' is not the current beat of the epilogue walk (an earlier beat is still open)."),
					*BeatId.ToString());
			}
			return false;
		}
	}
	// The beat's state is checked BEFORE anything applies: on
	// the report path an already-complete beat refuses
	// (nothing applies twice), and on the notify path a beat
	// the save does not mark complete is a stale forward
	// (nothing applies at all). The walk has no beat effects
	// (no BEAT_EFFECTS table — no flag, no headache, no fixed
	// point, no ripple), so there is nothing else to apply
	// here on either path.
	if (bReportBeat)
	{
		if (Save->CompletedBeats.Contains(BeatId))
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoEpilogueDirector: beat '%s' is already complete — cannot advance the epilogue walk on it again."),
				*BeatId.ToString());
			return false;
		}
	}
	else if (!Save->CompletedBeats.Contains(BeatId))
	{
		// Notify path, and the beat was never actually completed
		// (a stale forward) — nothing to do, silently.
		return false;
	}
	if (bReportBeat)
	{
		// epilogue_runtime._complete: complete_beat first, then
		// the next beat — or the walk, when the chain is
		// finished. The report marks the beat on the save and
		// fires the autosave check (ECHO-CODE-21/22). The
		// nested NotifyBeatCompleted this triggers (the game
		// mode forwards every completed beat here) is skipped
		// via bReportingBeat — the broadcast and finish check
		// below are the ones that count, exactly once. The
		// campaign director's forward runs inside the report
		// too: JE.9 is the campaign's last beat, so
		// OnCampaignCompleted fires there with the primary
		// lens (read off the hub director — never re-derived
		// here), before FinishWalk runs below.
		bReportingBeat = true;
		ReportBeatCompleted(BeatId);
		bReportingBeat = false;
	}
	OnEpilogueBeatCompleted.Broadcast(BeatId);
	BroadcastProgressChanged();
	// The chain is finished when every beat is now complete
	// (GetBeatIndexFromSave reads the live save, so it sees
	// the beat this call just marked).
	if (GetBeatIndexFromSave() < 0)
	{
		FinishWalk();
	}
	return true;
}

void AEchoEpilogueDirector::ResumeStartedWalk()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	// The walk resumes only when its gate is met (chapter E
	// with JE.3 complete) and at least one beat is complete
	// and at least one is still open. A fresh save resumes
	// nothing; level code calls EnterEpilogue. A completed
	// walk resumes nothing either — it is finished.
	if (!IsEpilogueUnlocked())
	{
		return;
	}
	const int32 BeatIndex = GetBeatIndexFromSave();
	if (BeatIndex > 0)
	{
		bEpilogueActive = true;
	}
}

void AEchoEpilogueDirector::BroadcastProgressChanged()
{
	int32 BeatIndex = -1;
	int32 BeatCount = FEchoEpilogueData::GetBeats().Num();
	if (bEpilogueActive)
	{
		BeatIndex = GetBeatIndexFromSave();
	}
	OnEpilogueProgressChanged.Broadcast(BeatIndex, BeatCount);
}

void AEchoEpilogueDirector::ReportBeatCompleted(FName BeatId) const
{
	if (BeatId.IsNone())
	{
		return;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return;
	}
	if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
	{
		GameMode->OnBeatCompleted(BeatId);
	}
}
