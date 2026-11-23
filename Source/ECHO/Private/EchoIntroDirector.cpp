// Intro director — implementation.

#include "EchoIntroDirector.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "EchoTimelineTypes.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoIntroDirector::AEchoIntroDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoIntroDirector::BeginPlay()
{
	Super::BeginPlay();

	// Resume the first started-but-unfinished chapter, in
	// runtime order (a fresh save enters nothing here and
	// level code calls EnterChapter).
	ResumeStartedChapter();
}

bool AEchoIntroDirector::EnterChapter(FName ChapterId)
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoIntroDirector: cannot enter unknown intro chapter '%s'."),
			*ChapterId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoIntroDirector: cannot enter chapter '%s' — no save is loaded."),
			*ChapterId.ToString());
		return false;
	}
	if (IsChapterComplete(ChapterId))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoIntroDirector: chapter '%s' is already complete — every beat is marked."),
			*ChapterId.ToString());
		return false;
	}
	// The enter gate (the trials director's rule, ECHO-CODE-27):
	// the live state must be at or ahead of the chapter's entry
	// state in timeline order — never behind it (arrive through
	// the handoff). Every intro chapter is S0, the first state,
	// so the gate can never refuse — but the check stays, so the
	// rule is one shape across directors.
	const int32 EntryIndex = FEchoTimelineData::GetStateIndex(Spec->EntryState);
	const int32 LiveIndex = FEchoTimelineData::GetStateIndex(Save->TimelineState);
	if (LiveIndex < EntryIndex)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoIntroDirector: cannot enter chapter '%s' — the live state '%s' is behind its entry state '%s' (arrive through the handoff)."),
			*ChapterId.ToString(),
			*FEchoTimelineData::StateToString(Save->TimelineState),
			*FEchoTimelineData::StateToString(Spec->EntryState));
		return false;
	}
	if (!ActiveChapterId.IsNone() && ActiveChapterId != ChapterId)
	{
		UE_LOG(LogTemp, Log,
			TEXT("AEchoIntroDirector: leaving chapter '%s' to enter '%s' — the old chapter's beats stand in CompletedBeats."),
			*ActiveChapterId.ToString(), *ChapterId.ToString());
	}
	ActiveChapterId = ChapterId;
	// An intro chapter sets the save's chapter
	// (intro_runtime.py starts on the chapter the save is in,
	// and handoff_intro_to_trial1 calls gs.set_chapter).
	// Written directly onto the save — NOT through the game
	// mode's chapter setter, which resets the headache meter to
	// 0 on a chapter change, and the Python never resets
	// headache on chapter entry.
	Save->CurrentChapter = ChapterId;
	// There is no quest to accept on entry: no quest chain
	// holds an intro beat, so this director never accepts a
	// quest here.
	OnIntroChapterStarted.Broadcast(ChapterId);
	BroadcastProgressChanged();
	return true;
}

bool AEchoIntroDirector::LeaveChapter()
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	// No save write: the completed beats stand in
	// CompletedBeats, so re-entering resumes at the first
	// uncompleted beat (the runtime's STATE["idx"] walk).
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
	return true;
}

bool AEchoIntroDirector::AdvanceBeat(FName BeatId)
{
	return AdvanceBeatInternal(BeatId, true);
}

bool AEchoIntroDirector::RecordIntroChoice(FName BeatId, FName Tag)
{
	if (ActiveChapterId.IsNone())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoIntroDirector: cannot record a choice for beat '%s' — no intro chapter is active."),
			*BeatId.ToString());
		return false;
	}
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoIntroDirector: cannot record a choice for beat '%s' — no save is loaded."),
			*BeatId.ToString());
		return false;
	}
	// The beat must be the current beat of the active chapter,
	// and a choice beat with this tag. A tone-only beat (P02,
	// P04, P05, R02, T03, S02) has no entries, so any tag for
	// it refuses here — level code completes it with
	// AdvanceBeat instead.
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num() || Spec->Beats[BeatIndex].BeatId != BeatId)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoIntroDirector: beat '%s' is not the current beat of chapter '%s'."),
			*BeatId.ToString(), *ActiveChapterId.ToString());
		return false;
	}
	const FEchoIntroChoiceEffect* Effect = FEchoIntroData::FindChoiceEffect(BeatId, Tag);
	if (!Effect)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoIntroDirector: beat '%s' has no choice '%s'."),
			*BeatId.ToString(), *Tag.ToString());
		return false;
	}
	// The pick's flag sets on the save (dialogue.py
	// CHOICE_EFFECTS). Every intro choice effect sets exactly
	// one flag, so there is no NAME_None case here. The Add
	// is idempotent, so a choice the dialogue director
	// already recorded sets the flag once.
	Save->Flags.Add(Effect->Flag);
	OnIntroChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup);
	// The choice completes the beat: report + broadcast +
	// finish check, exactly once.
	return AdvanceBeatInternal(BeatId, true);
}

void AEchoIntroDirector::NotifyBeatCompleted(FName BeatId)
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

bool AEchoIntroDirector::IsChapterKnown(FName ChapterId) const
{
	return FEchoIntroData::FindChapter(ChapterId) != nullptr;
}

TArray<FName> AEchoIntroDirector::GetChapterIds() const
{
	return FEchoIntroData::GetChapterOrder();
}

FName AEchoIntroDirector::GetCurrentBeat() const
{
	if (ActiveChapterId.IsNone())
	{
		return NAME_None;
	}
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ActiveChapterId);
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

FString AEchoIntroDirector::GetCurrentBeatObjective() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ActiveChapterId);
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

int32 AEchoIntroDirector::GetCurrentBeatIndex() const
{
	if (ActiveChapterId.IsNone())
	{
		return -1;
	}
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return -1;
	}
	return GetBeatIndexFromSave(*Spec);
}

FString AEchoIntroDirector::GetCurrentBeatProgressText() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return FString();
	}
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num())
	{
		return FString();
	}
	// 1-based for the widget ("Beat 3 of 7 — The Reveal").
	return FString::Printf(TEXT("Beat %d of %d — %s"),
		BeatIndex + 1, Spec->Beats.Num(), *Spec->Beats[BeatIndex].Name);
}

FString AEchoIntroDirector::GetActiveChapterName() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ActiveChapterId);
	return Spec ? Spec->Name : FString();
}

FString AEchoIntroDirector::GetChapterName(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	return Spec ? Spec->Name : FString();
}

FName AEchoIntroDirector::GetChapterMap(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	return Spec ? Spec->Map : NAME_None;
}

ETimelineState AEchoIntroDirector::GetChapterEntryState(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	return Spec ? Spec->EntryState : ETimelineState::Invalid;
}

FString AEchoIntroDirector::GetChapterPlayAs(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	return Spec ? Spec->PlayAs : FString();
}

int32 AEchoIntroDirector::GetChapterBeatCount(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	return Spec ? Spec->Beats.Num() : 0;
}

int32 AEchoIntroDirector::GetCompletedBeatCount(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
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
	for (const FEchoIntroBeatSpec& Beat : Spec->Beats)
	{
		if (Save->CompletedBeats.Contains(Beat.BeatId))
		{
			++Count;
		}
	}
	return Count;
}

bool AEchoIntroDirector::IsChapterComplete(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	if (!Spec)
	{
		return false;
	}
	// Completion DETECTION, from CompletedBeats — never from
	// a flag. A chapter whose beats were all completed by
	// another director is detected here the next time it is
	// read; the ch. 5 intro_complete flag is this director's
	// own write (FinishChapter), and no other intro chapter
	// has a completion flag at all.
	return GetBeatIndexFromSave(*Spec) < 0 && FindSaveGame() != nullptr;
}

bool AEchoIntroDirector::IsIntroComplete() const
{
	// The intro is complete when ch. 5 is done — S04 marked,
	// the player through the portal. The check is the chapter
	// detection, not the intro_complete flag: a chapter
	// finished by another director is detected here.
	return IsChapterComplete(FName(TEXT("5")));
}

bool AEchoIntroDirector::IsChapterOpen(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// Intro chapters have no open flag in Python: a chapter is
	// open once the save has reached it (game_state.py
	// chapter_reached).
	return Save->HasReachedChapter(ChapterId);
}

TArray<FName> AEchoIntroDirector::GetAvailableChapters() const
{
	TArray<FName> Available;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Available;
	}
	for (const FName& ChapterId : FEchoIntroData::GetChapterOrder())
	{
		const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
		if (!Spec || IsChapterComplete(ChapterId))
		{
			continue;
		}
		const int32 EntryIndex = FEchoTimelineData::GetStateIndex(Spec->EntryState);
		const int32 LiveIndex = FEchoTimelineData::GetStateIndex(Save->TimelineState);
		if (LiveIndex >= EntryIndex)
		{
			Available.Add(ChapterId);
		}
	}
	return Available;
}

TArray<FName> AEchoIntroDirector::GetCompletedChapters() const
{
	TArray<FName> Completed;
	if (!FindSaveGame())
	{
		return Completed;
	}
	for (const FName& ChapterId : FEchoIntroData::GetChapterOrder())
	{
		if (IsChapterComplete(ChapterId))
		{
			Completed.Add(ChapterId);
		}
	}
	return Completed;
}

TArray<FName> AEchoIntroDirector::GetChoiceTags(FName BeatId) const
{
	return FEchoIntroData::GetChoiceTags(BeatId);
}

FName AEchoIntroDirector::GetChoiceFlag(FName BeatId, FName Tag) const
{
	const FEchoIntroChoiceEffect* Effect = FEchoIntroData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Flag : NAME_None;
}

FString AEchoIntroDirector::GetChoiceFollowup(FName BeatId, FName Tag) const
{
	const FEchoIntroChoiceEffect* Effect = FEchoIntroData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Followup : FString();
}

FString AEchoIntroDirector::GetBeatNote(FName BeatId) const
{
	const FEchoIntroBeatNote* Note = FEchoIntroData::FindBeatNote(BeatId);
	return Note ? Note->Note : FString();
}

bool AEchoIntroDirector::IsShiftBeat(FName BeatId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return false;
	}
	const FEchoIntroBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->Mechanic.StartsWith(TEXT("shift")) : false;
}

FName AEchoIntroDirector::GetShiftBeatId(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	if (!Spec)
	{
		return NAME_None;
	}
	for (const FEchoIntroBeatSpec& Beat : Spec->Beats)
	{
		if (Beat.Mechanic.StartsWith(TEXT("shift")))
		{
			return Beat.BeatId;
		}
	}
	return NAME_None;
}

FVector AEchoIntroDirector::GetBeatCheckpointLocation(FName BeatId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return FVector::ZeroVector;
	}
	const FEchoIntroBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->CheckpointLocation : FVector::ZeroVector;
}

float AEchoIntroDirector::GetBeatCheckpointYaw(FName BeatId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return 0.0f;
	}
	const FEchoIntroBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->CheckpointYaw : 0.0f;
}

FName AEchoIntroDirector::GetBeatMap(FName BeatId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return NAME_None;
	}
	const FEchoIntroBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->Map : NAME_None;
}

TArray<FName> AEchoIntroDirector::GetBeatReadsFlags(FName BeatId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FName>();
	}
	const FEchoIntroBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ReadsFlags : TArray<FName>();
}

FName AEchoIntroDirector::GetBeatChecklistKey(FName BeatId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return NAME_None;
	}
	const FEchoIntroBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ChecklistKey : NAME_None;
}

TArray<FString> AEchoIntroDirector::GetBeatChecklistLabels(FName BeatId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FString>();
	}
	const FEchoIntroBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ChecklistLabels : TArray<FString>();
}

FName AEchoIntroDirector::GetBeatPuzzleKey(FName BeatId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return NAME_None;
	}
	const FEchoIntroBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->PuzzleKey : NAME_None;
}

FName AEchoIntroDirector::GetNextChapter(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	return Spec ? Spec->ReturnChapter : NAME_None;
}

FName AEchoIntroDirector::GetNextChapterMap(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	return Spec ? Spec->ReturnMap : NAME_None;
}

FName AEchoIntroDirector::GetHandoffMethod(FName ChapterId) const
{
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
	return Spec ? Spec->HandoffMethod : NAME_None;
}

UEchoSaveGame* AEchoIntroDirector::FindSaveGame() const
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

AEchoGameMode* AEchoIntroDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

int32 AEchoIntroDirector::GetBeatIndexFromSave(const FEchoIntroChapterSpec& Spec) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return -1;
	}
	// The runtime's STATE["idx"] walk: the first beat of the
	// chapter not in completed_beats, or -1 when the chain is
	// finished (the chapter is done).
	for (int32 Index = 0; Index < Spec.Beats.Num(); ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec.Beats[Index].BeatId))
		{
			return Index;
		}
	}
	return -1;
}

void AEchoIntroDirector::BroadcastBeatNote(FName BeatId) const
{
	const FEchoIntroBeatNote* Note = FEchoIntroData::FindBeatNote(BeatId);
	if (!Note)
	{
		return;
	}
	// Message only, no state change — the widget shows the
	// note. I03's scripted loss is a line, not a fail: the
	// time-travel manager's fixed-point call is never made
	// for an intro beat, and S04's portal is level code's job.
	OnIntroStoryBeatNoted.Broadcast(BeatId, Note->Note);
}

void AEchoIntroDirector::FinishChapter(const FEchoIntroChapterSpec& Spec, UEchoSaveGame* Save)
{
	// The ch. 5 intro_complete flag is already on the save by
	// now: AdvanceBeatInternal writes it before the beat
	// report (the audit-29 ordering — S04 is an autosave
	// checkpoint beat, and Trial 1's director reads the flag
	// on start), so a listener reading the save on
	// OnIntroChapterCompleted sees the chapter complete.
	// (Save is unused here beyond that guarantee — the flag
	// write lives in AdvanceBeatInternal, not here.)
	(void)Save;
	OnIntroChapterCompleted.Broadcast(Spec.ChapterId, Spec.ReturnChapter, Spec.ReturnMap);
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
}

bool AEchoIntroDirector::AdvanceBeatInternal(FName BeatId, bool bReportBeat)
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ActiveChapterId);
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
		// EVERY beat here (B12, J07.1, H1B.1, ...), and most of
		// them belong to no intro chapter at all.
		return false;
	}
	for (int32 Index = 0; Index < BeatIndex; ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec->Beats[Index].BeatId))
		{
			if (bReportBeat)
			{
				UE_LOG(LogTemp, Warning,
					TEXT("AEchoIntroDirector: beat '%s' is not the current beat of chapter '%s' (an earlier beat is still open)."),
					*BeatId.ToString(), *ActiveChapterId.ToString());
			}
			return false;
		}
	}
	// The beat's state is checked BEFORE anything applies: on
	// the report path an already-complete beat refuses
	// (nothing applies twice), and on the notify path a beat
	// the save does not mark complete is a stale forward
	// (nothing applies at all). The intro has no beat effects
	// (no BEAT_EFFECTS table — the only state change is the
	// ch. 5 handoff flag, written just below, before the
	// report). There is nothing else to apply here on either
	// path.
	// The ch. 5 handoff flag (intro_complete) is written here,
	// autosave checkpoint beat, and the game mode fires the
	// autosave inside OnBeatCompleted, so a flag written only
	// in FinishChapter (which runs after the report returns)
	// would miss the autosave (the audit-29 ordering; Trial
	// 1's director reads the flag on start). On the notify
	// path the same write lands before the autosave too — the
	// game mode fires it after all the forwards. The Add is
	// idempotent, so the flag sets once.
	if (Spec->ChapterId == FName(TEXT("5")) && BeatIndex == Spec->Beats.Num() - 1)
	{
		Save->Flags.Add(FName(TEXT("intro_complete")));
	}
	if (bReportBeat)
	{
		if (Save->CompletedBeats.Contains(BeatId))
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoIntroDirector: beat '%s' is already complete — cannot advance chapter '%s' on it again."),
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
	if (bReportBeat)
	{
		// intro_runtime._complete: complete_beat first, then
		// the next beat — or the chapter, when the chain is
		// finished. The report marks the beat on the save
		// and fires the autosave check (ECHO-CODE-21/22). The
		// nested NotifyBeatCompleted this triggers (the game
		// mode forwards every completed beat here) is skipped
		// via bReportingBeat — the broadcast and finish check
		// below are the ones that count, exactly once. S04 is
		// an autosave checkpoint beat, so its report writes
		// the autosave slot after the forwards — the
		// intro_complete flag was written above, before the
		// report, so that autosave captures it (the audit-29
		// ordering).
		bReportingBeat = true;
		ReportBeatCompleted(BeatId);
		bReportingBeat = false;
	}
	OnIntroBeatCompleted.Broadcast(ActiveChapterId, BeatId);
	// The story-beat note broadcasts with the beat (message
	// only, no state change).
	BroadcastBeatNote(BeatId);
	BroadcastProgressChanged();
	// The chain is finished when every beat is now complete
	// (GetBeatIndexFromSave reads the live save, so it sees
	// the beat this call just marked).
	if (GetBeatIndexFromSave(*Spec) < 0)
	{
		FinishChapter(*Spec, Save);
	}
	return true;
}

void AEchoIntroDirector::ResumeStartedChapter()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	// The first chapter with at least one beat complete and
	// at least one still open — in runtime order (P, 1-5). A
	// fresh save resumes nothing; level code calls EnterChapter.
	for (const FName& ChapterId : FEchoIntroData::GetChapterOrder())
	{
		const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ChapterId);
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

void AEchoIntroDirector::BroadcastProgressChanged()
{
	int32 BeatIndex = -1;
	int32 BeatCount = 0;
	if (!ActiveChapterId.IsNone())
	{
		const FEchoIntroChapterSpec* Spec = FEchoIntroData::FindChapter(ActiveChapterId);
		if (Spec)
		{
			BeatIndex = GetBeatIndexFromSave(*Spec);
			BeatCount = Spec->Beats.Num();
		}
	}
	OnIntroProgressChanged.Broadcast(ActiveChapterId, BeatIndex, BeatCount);
}

void AEchoIntroDirector::ReportBeatCompleted(FName BeatId) const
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
