// Historic director — implementation.

#include "EchoHistoricDirector.h"
#include "EchoAnchorDirector.h"
#include "EchoAnchorDirectorData.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoHistoricDirector::AEchoHistoricDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoHistoricDirector::BeginPlay()
{
	Super::BeginPlay();

	// Resume the first started-but-unfinished chapter, in
	// H1..H40 order (historic_runtime._reset activates the
	// first chapter with a next beat — this director only
	// resumes one that was STARTED, so a fresh save enters
	// nothing here and level code calls EnterChapter).
	ResumeStartedChapter();
}

bool AEchoHistoricDirector::EnterChapter(FName ChapterId)
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: cannot enter unknown historic chapter '%s'."),
			*ChapterId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: cannot enter chapter '%s' — no save is loaded."),
			*ChapterId.ToString());
		return false;
	}
	if (IsChapterComplete(ChapterId))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: chapter '%s' is already complete — every beat is marked."),
			*ChapterId.ToString());
		return false;
	}
	// The quest director's accept gate, read off the same
	// table it reads (FEchoQuestData): the current timeline
	// state must be in the chapter quest's available_in
	// (S3 / S3a / S4). The two directors can never disagree
	// about it, because there is only one list.
	const FEchoQuestSpec* QuestSpec = FEchoQuestData::FindQuest(Spec->QuestId);
	if (!QuestSpec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: chapter '%s' has no quest spec for '%s'."),
			*ChapterId.ToString(), *Spec->QuestId.ToString());
		return false;
	}
	if (!QuestSpec->AvailableIn.Contains(Save->TimelineState))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: HISTORIC EXPIRED: chapter '%s' is gone in %s."),
			*ChapterId.ToString(), *FEchoTimelineData::StateToString(Save->TimelineState));
		return false;
	}
	if (!ActiveChapterId.IsNone() && ActiveChapterId != ChapterId)
	{
		UE_LOG(LogTemp, Log,
			TEXT("AEchoHistoricDirector: leaving chapter '%s' to enter '%s' — the old chapter's beats stand in CompletedBeats."),
			*ActiveChapterId.ToString(), *ChapterId.ToString());
	}
	ActiveChapterId = ChapterId;
	// The handoff flag is the anchor director's write
	// (MarkAnchorOpen sets historic_<chapter>_open) — best
	// effort here: with no anchor director placed, the flag
	// is simply not set, and IsChapterOpen reads false until
	// one is placed. The chapter still walks.
	if (AEchoAnchorDirector* AnchorDirector = FindAnchorDirector())
	{
		AnchorDirector->MarkAnchorOpen(ChapterId);
	}
	// The quest tracks the chapter being walked: best effort
	// (game mode StartQuest -> quest director AcceptQuest).
	// With no quest director placed this fails silently and
	// the historic_<chapter>_complete flag is never written
	// — the chapter still walks, and IsChapterComplete still
	// reads true when the beats are done (it derives from
	// CompletedBeats, never from the flag).
	if (AEchoGameMode* GameMode = FindGameMode())
	{
		GameMode->StartQuest(Spec->QuestId);
	}
	OnHistoricChapterStarted.Broadcast(ChapterId);
	BroadcastProgressChanged();
	return true;
}

bool AEchoHistoricDirector::LeaveChapter()
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	// No save write: the completed beats stand in
	// CompletedBeats, so re-entering resumes at the first
	// uncompleted beat (historic_beats.next_beat).
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
	return true;
}

bool AEchoHistoricDirector::AdvanceBeat(FName BeatId)
{
	return AdvanceBeatInternal(BeatId, true);
}

bool AEchoHistoricDirector::RecordHistoricChoice(FName BeatId, FName Tag)
{
	if (ActiveChapterId.IsNone())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: cannot record a choice for beat '%s' — no historic chapter is active."),
			*BeatId.ToString());
		return false;
	}
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: cannot record a choice for beat '%s' — no save is loaded."),
			*BeatId.ToString());
		return false;
	}
	// The beat must be the current beat of the active chapter,
	// and a choice beat with this tag. A tone-only beat
	// (H5B.4) has no entries, so any tag for it refuses here
	// — level code completes it with AdvanceBeat instead.
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num() || Spec->Beats[BeatIndex].BeatId != BeatId)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: beat '%s' is not the current beat of chapter '%s'."),
			*BeatId.ToString(), *ActiveChapterId.ToString());
		return false;
	}
	const FEchoHistoricChoiceEffect* Effect = FEchoHistoricData::FindChoiceEffect(BeatId, Tag);
	if (!Effect)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHistoricDirector: beat '%s' has no choice '%s'."),
			*BeatId.ToString(), *Tag.ToString());
		return false;
	}
	// The pick's flag sets on the save (dialogue.py
	// CHOICE_EFFECTS). NAME_None for a tone-only pick sets
	// nothing. The Add is idempotent, so a choice the
	// dialogue director already recorded sets the flag once.
	if (!Effect->Flag.IsNone())
	{
		Save->Flags.Add(Effect->Flag);
	}
	OnHistoricChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup);
	// The choice completes the beat: effect + report +
	// broadcast + finish check, exactly once.
	return AdvanceBeatInternal(BeatId, true);
}

void AEchoHistoricDirector::NotifyBeatCompleted(FName BeatId)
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

bool AEchoHistoricDirector::IsChapterKnown(FName ChapterId) const
{
	return FEchoHistoricData::FindChapter(ChapterId) != nullptr;
}

TArray<FName> AEchoHistoricDirector::GetChapterIds() const
{
	return FEchoHistoricData::GetChapterOrder();
}

FName AEchoHistoricDirector::GetCurrentBeat() const
{
	if (ActiveChapterId.IsNone())
	{
		return NAME_None;
	}
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return NAME_None;
	}
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num())
	{
		return NAME_None;
	}
	return Spec->Beats[BeatIndex].BeatId;
}

FString AEchoHistoricDirector::GetCurrentBeatObjective() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return FString();
	}
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num())
	{
		return FString();
	}
	return Spec->Beats[BeatIndex].Objective;
}

int32 AEchoHistoricDirector::GetCurrentBeatIndex() const
{
	if (ActiveChapterId.IsNone())
	{
		return -1;
	}
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return -1;
	}
	return GetBeatIndexFromSave(*Spec);
}

FString AEchoHistoricDirector::GetCurrentBeatProgressText() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return FString();
	}
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num())
	{
		return FString();
	}
	// 1-based for the widget ("Beat 3 of 10 — The Recipe").
	return FString::Printf(TEXT("Beat %d of %d — %s"),
		BeatIndex + 1, Spec->Beats.Num(), *Spec->Beats[BeatIndex].Name);
}

FString AEchoHistoricDirector::GetActiveChapterQuestName() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return FString();
	}
	const FEchoQuestSpec* QuestSpec = FEchoQuestData::FindQuest(Spec->QuestId);
	return QuestSpec ? QuestSpec->Name : FString();
}

FName AEchoHistoricDirector::GetQuestIdForChapter(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	return Spec ? Spec->QuestId : NAME_None;
}

FString AEchoHistoricDirector::GetChapterFigure(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	return Spec ? Spec->Figure : FString();
}

FString AEchoHistoricDirector::GetChapterYear(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	return Spec ? Spec->Year : FString();
}

FString AEchoHistoricDirector::GetChapterPlace(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	return Spec ? Spec->Place : FString();
}

FString AEchoHistoricDirector::GetChapterThreat(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	return Spec ? Spec->Threat : FString();
}

FName AEchoHistoricDirector::GetChapterMap(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	return Spec ? Spec->Map : NAME_None;
}

int32 AEchoHistoricDirector::GetChapterBeatCount(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	return Spec ? Spec->Beats.Num() : 0;
}

int32 AEchoHistoricDirector::GetCompletedBeatCount(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	if (!Spec)
	{
		return 0;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return 0;
	}
	int32 Count = 0;
	for (const FEchoHistoricBeatSpec& Beat : Spec->Beats)
	{
		if (Save->CompletedBeats.Contains(Beat.BeatId))
		{
			++Count;
		}
	}
	return Count;
}

bool AEchoHistoricDirector::IsChapterComplete(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	if (!Spec)
	{
		return false;
	}
	// Completion DETECTION, from CompletedBeats — never from
	// the historic_<chapter>_complete flag. A chapter whose
	// beats were all completed by another director is detected
	// here the next time it is read; the flag itself is the
	// quest director's write.
	return GetBeatIndexFromSave(*Spec) < 0 && FindSaveGame() != nullptr;
}

bool AEchoHistoricDirector::IsChapterOpen(FName ChapterId) const
{
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// READ only: the anchor director writes this flag
	// (MarkAnchorOpen). This director never writes it.
	return Save->Flags.Contains(Spec->GetHistoricOpenFlag());
}

TArray<FName> AEchoHistoricDirector::GetAvailableChapters() const
{
	TArray<FName> Available;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Available;
	}
	for (const FName& ChapterId : FEchoHistoricData::GetChapterOrder())
	{
		if (IsChapterComplete(ChapterId))
		{
			continue;
		}
		const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
		if (!Spec)
		{
			continue;
		}
		const FEchoQuestSpec* QuestSpec = FEchoQuestData::FindQuest(Spec->QuestId);
		if (QuestSpec && QuestSpec->AvailableIn.Contains(Save->TimelineState))
		{
			Available.Add(ChapterId);
		}
	}
	return Available;
}

TArray<FName> AEchoHistoricDirector::GetCompletedChapters() const
{
	TArray<FName> Completed;
	if (!FindSaveGame())
	{
		return Completed;
	}
	for (const FName& ChapterId : FEchoHistoricData::GetChapterOrder())
	{
		if (IsChapterComplete(ChapterId))
		{
			Completed.Add(ChapterId);
		}
	}
	return Completed;
}

TArray<FName> AEchoHistoricDirector::GetChoiceTags(FName BeatId) const
{
	return FEchoHistoricData::GetChoiceTags(BeatId);
}

FName AEchoHistoricDirector::GetChoiceFlag(FName BeatId, FName Tag) const
{
	const FEchoHistoricChoiceEffect* Effect = FEchoHistoricData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Flag : NAME_None;
}

FString AEchoHistoricDirector::GetChoiceFollowup(FName BeatId, FName Tag) const
{
	const FEchoHistoricChoiceEffect* Effect = FEchoHistoricData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Followup : FString();
}

FName AEchoHistoricDirector::GetBeatMicroRippleAnchor(FName BeatId) const
{
	const FEchoHistoricBeatEffect* Effect = FEchoHistoricData::FindBeatEffect(BeatId);
	return Effect ? Effect->MicroRippleAnchor : NAME_None;
}

FName AEchoHistoricDirector::GetBeatMicroRippleAct(FName BeatId) const
{
	const FEchoHistoricBeatEffect* Effect = FEchoHistoricData::FindBeatEffect(BeatId);
	return Effect ? Effect->MicroRippleAct : NAME_None;
}

FName AEchoHistoricDirector::GetBeatFlag(FName BeatId) const
{
	const FEchoHistoricBeatEffect* Effect = FEchoHistoricData::FindBeatEffect(BeatId);
	return Effect ? Effect->Flag : NAME_None;
}

FName AEchoHistoricDirector::GetReturnChapter()
{
	return FEchoHistoricData::GetReturnChapter();
}

FName AEchoHistoricDirector::GetReturnMap()
{
	return FEchoHistoricData::GetReturnMap();
}

UEchoSaveGame* AEchoHistoricDirector::FindSaveGame() const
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

AEchoGameMode* AEchoHistoricDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

AEchoAnchorDirector* AEchoHistoricDirector::FindAnchorDirector() const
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

int32 AEchoHistoricDirector::GetBeatIndexFromSave(const FEchoHistoricChapterSpec& Spec) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return -1;
	}
	// historic_beats.next_beat: the first beat of the chapter
	// not in completed_beats, or -1 when the chain is finished
	// (the chapter is done).
	for (int32 Index = 0; Index < Spec.Beats.Num(); ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec.Beats[Index].BeatId))
		{
			return Index;
		}
	}
	return -1;
}

void AEchoHistoricDirector::ApplyBeatEffect(FName BeatId, UEchoSaveGame* Save)
{
	if (!Save)
	{
		return;
	}
	const FEchoHistoricBeatEffect* Effect = FEchoHistoricData::FindBeatEffect(BeatId);
	if (!Effect)
	{
		return;
	}
	// historic_runtime._complete's BEAT_EFFECTS step. No
	// historic beat touches a fixed point (the generator
	// asserts that), so there is no snap-back path here.
	if (!Effect->MicroRippleAnchor.IsNone() && !Effect->MicroRippleAct.IsNone())
	{
		// Prefer the anchor director, so its
		// OnMicroRippleApplied broadcast fires and the HUD
		// shows the effect line. With no director placed,
		// set the ripple flag straight onto the save (read
		// from FEchoAnchorDirectorData — the same table the
		// anchor director reads). Either way the flag lands
		// exactly once: ApplyMicroRipple is already-done-safe.
		if (AEchoAnchorDirector* AnchorDirector = FindAnchorDirector())
		{
			AnchorDirector->ApplyMicroRipple(Effect->MicroRippleAnchor, Effect->MicroRippleAct);
		}
		else
		{
			const FEchoMicroRippleSpec* Ripple = FEchoAnchorDirectorData::FindMicroRipple(
				Effect->MicroRippleAnchor, Effect->MicroRippleAct);
			if (Ripple)
			{
				Save->Flags.Add(Ripple->Flag);
			}
		}
	}
	if (!Effect->Flag.IsNone())
	{
		Save->Flags.Add(Effect->Flag);
	}
}

void AEchoHistoricDirector::FinishChapter(const FEchoHistoricChapterSpec& Spec)
{
	// The quest director's FinishQuest already ran on this
	// same beat report (the game mode forwarded the beat to
	// it inside ReportBeatCompleted, before this call) — so
	// the historic_<chapter>_complete flag is already on the
	// save by now, when a quest director is placed. This
	// director only detects the finish and broadcasts it; it
	// never writes the flag itself.
	OnHistoricChapterCompleted.Broadcast(Spec.ChapterId, Spec.QuestId);
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
}

bool AEchoHistoricDirector::AdvanceBeatInternal(FName BeatId, bool bReportBeat)
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// The beat must belong to the active chapter's chain, and
	// every beat before it must already be complete — that is
	// what "the current beat" means once the beat may already
	// be marked (NotifyBeatCompleted runs after the other
	// director marked it; AdvanceBeat runs before it is
	// marked). A beat completed out of order, or from another
	// chapter's chain, advances nothing.
	int32 BeatIndex = -1;
	for (int32 Index = 0; Index < Spec->Beats.Num(); ++Index)
	{
		if (Spec->Beats[Index].BeatId == BeatId)
		{
			BeatIndex = Index;
			break;
		}
	}
	if (BeatIndex < 0)
	{
		// Silent on the notify path: OnBeatCompleted forwards
		// EVERY beat here (P02, B12, ...), and most of them
		// belong to no historic chapter at all.
		return false;
	}
	for (int32 Index = 0; Index < BeatIndex; ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec->Beats[Index].BeatId))
		{
			if (bReportBeat)
			{
				UE_LOG(LogTemp, Warning,
					TEXT("AEchoHistoricDirector: beat '%s' is not the current beat of chapter '%s' (an earlier beat is still open)."),
					*BeatId.ToString(), *ActiveChapterId.ToString());
			}
			return false;
		}
	}
	// The beat's state is checked BEFORE the effect applies:
	// on the report path an already-complete beat refuses
	// (nothing applies twice), and on the notify path a beat
	// the save does not mark complete is a stale forward
	// (nothing applies at all). The effect applies only for a
	// beat that is genuinely completing now.
	if (bReportBeat)
	{
		if (Save->CompletedBeats.Contains(BeatId))
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoHistoricDirector: beat '%s' is already complete — cannot advance chapter '%s' on it again."),
				*BeatId.ToString(), *ActiveChapterId.ToString());
			return false;
		}
	}
	else if (!Save->CompletedBeats.Contains(BeatId))
	{
		// Notify path, and the beat was never actually completed
		// (a stale forward) — nothing to do, silently.
		return false;
	}
	// The beat's effect applies on completion — on BOTH
	// paths. The reporting director does not apply
	// BEAT_EFFECTS (historic_runtime._complete does), so the
	// notify path must apply it here, and the apply is
	// idempotent (a ripple already done changes nothing, a
	// flag Add is a set add).
	ApplyBeatEffect(BeatId, Save);
	if (bReportBeat)
	{
		// historic_runtime._complete: complete_beat first,
		// then the next beat — or the chapter, when the chain
		// is finished. The report marks the beat on the save
		// and fires the autosave check (ECHO-CODE-21/22). The
		// nested NotifyBeatCompleted this triggers (the game
		// mode forwards every completed beat here) is skipped
		// via bReportingBeat — the broadcast and finish check
		// below are the ones that count, exactly once. Note
		// the effect above already applied BEFORE the report:
		// the quest director's NotifyBeatCompleted runs inside
		// the report, and the finish check below must see the
		// ripple flag set, the way _complete applies the
		// effect before advancing to the next beat.
		bReportingBeat = true;
		ReportBeatCompleted(BeatId);
		bReportingBeat = false;
	}
	OnHistoricBeatCompleted.Broadcast(ActiveChapterId, BeatId);
	BroadcastProgressChanged();
	// The chain is finished when every beat is now complete
	// (GetBeatIndexFromSave reads the live save, so it sees
	// the beat this call just marked).
	if (GetBeatIndexFromSave(*Spec) < 0)
	{
		FinishChapter(*Spec);
	}
	return true;
}

void AEchoHistoricDirector::ResumeStartedChapter()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	// The first chapter with at least one beat complete and
	// at least one still open — in H1..H40 order. A fresh
	// save resumes nothing; level code calls EnterChapter.
	for (const FName& ChapterId : FEchoHistoricData::GetChapterOrder())
	{
		const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ChapterId);
		if (!Spec)
		{
			continue;
		}
		const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
		if (BeatIndex > 0)
		{
			ActiveChapterId = ChapterId;
			return;
		}
	}
}

void AEchoHistoricDirector::BroadcastProgressChanged()
{
	int32 BeatIndex = -1;
	int32 BeatCount = 0;
	if (!ActiveChapterId.IsNone())
	{
		const FEchoHistoricChapterSpec* Spec = FEchoHistoricData::FindChapter(ActiveChapterId);
		if (Spec)
		{
			BeatIndex = GetBeatIndexFromSave(*Spec);
			BeatCount = Spec->Beats.Num();
		}
	}
	OnHistoricProgressChanged.Broadcast(ActiveChapterId, BeatIndex, BeatCount);
}

void AEchoHistoricDirector::ReportBeatCompleted(FName BeatId) const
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
