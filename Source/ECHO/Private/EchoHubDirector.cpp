// Hub director — implementation.

#include "EchoHubDirector.h"
#include "EchoAnchorDirector.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "EchoTimelineTypes.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoHubDirector::AEchoHubDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoHubDirector::BeginPlay()
{
	Super::BeginPlay();

	// Resume the first started-but-unfinished chapter, in
	// runtime order (josh_runtime._reset activates the saved
	// chapter — this director only resumes one that was
	// STARTED, so a fresh save enters nothing here and level
	// code calls EnterChapter).
	ResumeStartedChapter();
}

bool AEchoHubDirector::EnterChapter(FName ChapterId)
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHubDirector: cannot enter unknown hub chapter '%s'."),
			*ChapterId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHubDirector: cannot enter chapter '%s' — no save is loaded."),
			*ChapterId.ToString());
		return false;
	}
	if (IsChapterComplete(ChapterId))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHubDirector: chapter '%s' is already complete — every beat is marked."),
			*ChapterId.ToString());
		return false;
	}
	if (Spec->bIsRivers)
	{
		// The Rivers unlock (rivers_runtime._unlocked): Josh
		// must have reached the unlock chapter, and travel
		// must be unlocked (the field rig). The entry state
		// in the table (S0 for RV3, S4 for RV5-RV7) is the
		// era the interlude is set in, never a gate — RV3 is
		// entered from ch. 15 in S3a.
		if (!IsRiversUnlocked(*Spec))
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoHubDirector: cannot enter Rivers chapter '%s' — finish Josh chapter '%s' first and build the field rig (ch. 13b)."),
				*ChapterId.ToString(), *Spec->UnlockChapter.ToString());
			return false;
		}
	}
	else
	{
		// The Josh enter gate (josh_runtime._activate_chapter):
		// the live state must be at or ahead of the entry
		// state in timeline order — never behind it (arrive
		// through the handoff). The live state ahead of the
		// entry state is kept, never reset backwards (the
		// Trials 2-3 detour arrives at ch. 7 in S1b, ahead
		// of S1).
		const int32 EntryIndex = FEchoTimelineData::GetStateIndex(Spec->EntryState);
		const int32 LiveIndex = FEchoTimelineData::GetStateIndex(Save->TimelineState);
		if (LiveIndex < EntryIndex)
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoHubDirector: cannot enter chapter '%s' — the live state '%s' is behind its entry state '%s' (arrive through the handoff)."),
				*ChapterId.ToString(),
				*FEchoTimelineData::StateToString(Save->TimelineState),
				*FEchoTimelineData::StateToString(Spec->EntryState));
			return false;
		}
	}
	if (!ActiveChapterId.IsNone() && ActiveChapterId != ChapterId)
	{
		UE_LOG(LogTemp, Log,
			TEXT("AEchoHubDirector: leaving chapter '%s' to enter '%s' — the old chapter's beats stand in CompletedBeats."),
			*ActiveChapterId.ToString(), *ChapterId.ToString());
	}
	ActiveChapterId = ChapterId;
	if (Spec->bIsRivers)
	{
		// The open flag is this director's own write
		// (rivers_runtime._activate_chapter does
		// gs.flags.add("rivers_<id>_open") directly — no
		// anchor-director handoff). The save's chapter is
		// left alone: Josh stays on the chapter that unlocked
		// the interlude.
		Save->Flags.Add(Spec->OpenFlag);
	}
	else
	{
		// A Josh chapter sets the save's chapter
		// (josh_runtime._activate_chapter calls
		// gs.set_chapter). Written directly onto the save —
		// NOT through the game mode's chapter setter, which
		// resets the headache meter to 0 on a chapter change,
		// and the Python never resets headache on chapter
		// entry.
		Save->CurrentChapter = ChapterId;
	}
	// There is no quest to accept on entry: no quest chain
	// holds a hub beat, so this director never accepts a
	// quest here.
	OnHubChapterStarted.Broadcast(ChapterId);
	BroadcastProgressChanged();
	return true;
}

bool AEchoHubDirector::LeaveChapter()
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	// No save write: the completed beats stand in
	// CompletedBeats, so re-entering resumes at the first
	// uncompleted beat (josh_beats.next_beat /
	// rivers_beats.next_beat).
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
	return true;
}

bool AEchoHubDirector::AdvanceBeat(FName BeatId)
{
	return AdvanceBeatInternal(BeatId, true);
}

bool AEchoHubDirector::RecordHubChoice(FName BeatId, FName Tag)
{
	if (ActiveChapterId.IsNone())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHubDirector: cannot record a choice for beat '%s' — no hub chapter is active."),
			*BeatId.ToString());
		return false;
	}
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHubDirector: cannot record a choice for beat '%s' — no save is loaded."),
			*BeatId.ToString());
		return false;
	}
	// The beat must be the current beat of the active chapter,
	// and a choice beat with this tag. A tone-only beat (J19.2,
	// JE.2, and the fourteen others) has no entries, so any tag
	// for it refuses here — level code completes it with
	// AdvanceBeat instead.
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num() || Spec->Beats[BeatIndex].BeatId != BeatId)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHubDirector: beat '%s' is not the current beat of chapter '%s'."),
			*BeatId.ToString(), *ActiveChapterId.ToString());
		return false;
	}
	const FEchoHubChoiceEffect* Effect = FEchoHubData::FindChoiceEffect(BeatId, Tag);
	if (!Effect)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHubDirector: beat '%s' has no choice '%s'."),
			*BeatId.ToString(), *Tag.ToString());
		return false;
	}
	// The pick's flag sets on the save (dialogue.py
	// CHOICE_EFFECTS). Every hub choice effect sets exactly
	// one flag, so there is no NAME_None case here. The Add
	// is idempotent, so a choice the dialogue director
	// already recorded sets the flag once.
	Save->Flags.Add(Effect->Flag);
	OnHubChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup);
	// The choice completes the beat: effect + lens update +
	// report + broadcast + finish check, exactly once.
	return AdvanceBeatInternal(BeatId, true);
}

void AEchoHubDirector::NotifyBeatCompleted(FName BeatId)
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

bool AEchoHubDirector::IsChapterKnown(FName ChapterId) const
{
	return FEchoHubData::FindChapter(ChapterId) != nullptr;
}

TArray<FName> AEchoHubDirector::GetChapterIds() const
{
	return FEchoHubData::GetChapterOrder();
}

TArray<FName> AEchoHubDirector::GetJoshChapterIds() const
{
	return FEchoHubData::GetJoshChapterOrder();
}

TArray<FName> AEchoHubDirector::GetRiversChapterIds() const
{
	return FEchoHubData::GetRiversChapterOrder();
}

bool AEchoHubDirector::IsRiversChapter(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->bIsRivers : false;
}

FName AEchoHubDirector::GetCurrentBeat() const
{
	if (ActiveChapterId.IsNone())
	{
		return NAME_None;
	}
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ActiveChapterId);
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

FString AEchoHubDirector::GetCurrentBeatObjective() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ActiveChapterId);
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

int32 AEchoHubDirector::GetCurrentBeatIndex() const
{
	if (ActiveChapterId.IsNone())
	{
		return -1;
	}
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return -1;
	}
	return GetBeatIndexFromSave(*Spec);
}

FString AEchoHubDirector::GetCurrentBeatProgressText() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return FString();
	}
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num())
	{
		return FString();
	}
	// 1-based for the widget ("Beat 3 of 10 — The Billboard").
	return FString::Printf(TEXT("Beat %d of %d — %s"),
		BeatIndex + 1, Spec->Beats.Num(), *Spec->Beats[BeatIndex].Name);
}

FString AEchoHubDirector::GetActiveChapterName() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ActiveChapterId);
	return Spec ? Spec->Name : FString();
}

FString AEchoHubDirector::GetChapterName(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->Name : FString();
}

FName AEchoHubDirector::GetChapterMap(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->Map : NAME_None;
}

ETimelineState AEchoHubDirector::GetChapterEntryState(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->EntryState : ETimelineState::Invalid;
}

FString AEchoHubDirector::GetChapterPlayAs(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->PlayAs : FString();
}

FName AEchoHubDirector::GetUnlockChapter(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->UnlockChapter : NAME_None;
}

int32 AEchoHubDirector::GetChapterBeatCount(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->Beats.Num() : 0;
}

int32 AEchoHubDirector::GetCompletedBeatCount(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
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
	for (const FEchoHubBeatSpec& Beat : Spec->Beats)
	{
		if (Save->CompletedBeats.Contains(Beat.BeatId))
		{
			++Count;
		}
	}
	return Count;
}

bool AEchoHubDirector::IsChapterComplete(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	if (!Spec)
	{
		return false;
	}
	// Completion DETECTION, from CompletedBeats — never from
	// a flag. A chapter whose beats were all completed by
	// another director is detected here the next time it is
	// read; a Rivers chapter's rivers_<id>_complete flag is
	// this director's own write (FinishChapter), and a Josh
	// chapter has no completion flag at all.
	return GetBeatIndexFromSave(*Spec) < 0 && FindSaveGame() != nullptr;
}

bool AEchoHubDirector::IsChapterOpen(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	if (Spec->bIsRivers)
	{
		// READ only here in the sense that the flag is this
		// director's write elsewhere (EnterChapter) — the
		// open flag is the Rivers chapter's open state.
		return Save->Flags.Contains(Spec->OpenFlag);
	}
	// Josh chapters have no open flag in Python: a Josh
	// chapter is open once the save has reached it
	// (game_state.py chapter_reached).
	return Save->HasReachedChapter(ChapterId);
}

TArray<FName> AEchoHubDirector::GetAvailableChapters() const
{
	TArray<FName> Available;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Available;
	}
	for (const FName& ChapterId : FEchoHubData::GetChapterOrder())
	{
		const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
		if (!Spec || IsChapterComplete(ChapterId))
		{
			continue;
		}
		if (Spec->bIsRivers)
		{
			if (IsRiversUnlocked(*Spec))
			{
				Available.Add(ChapterId);
			}
		}
		else
		{
			const int32 EntryIndex = FEchoTimelineData::GetStateIndex(Spec->EntryState);
			const int32 LiveIndex = FEchoTimelineData::GetStateIndex(Save->TimelineState);
			if (LiveIndex >= EntryIndex)
			{
				Available.Add(ChapterId);
			}
		}
	}
	return Available;
}

TArray<FName> AEchoHubDirector::GetCompletedChapters() const
{
	TArray<FName> Completed;
	if (!FindSaveGame())
	{
		return Completed;
	}
	for (const FName& ChapterId : FEchoHubData::GetChapterOrder())
	{
		if (IsChapterComplete(ChapterId))
		{
			Completed.Add(ChapterId);
		}
	}
	return Completed;
}

TArray<FName> AEchoHubDirector::GetChoiceTags(FName BeatId) const
{
	return FEchoHubData::GetChoiceTags(BeatId);
}

FName AEchoHubDirector::GetChoiceFlag(FName BeatId, FName Tag) const
{
	const FEchoHubChoiceEffect* Effect = FEchoHubData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Flag : NAME_None;
}

FString AEchoHubDirector::GetChoiceFollowup(FName BeatId, FName Tag) const
{
	const FEchoHubChoiceEffect* Effect = FEchoHubData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Followup : FString();
}

FName AEchoHubDirector::GetBeatFlag(FName BeatId) const
{
	const FEchoHubBeatEffect* Effect = FEchoHubData::FindBeatEffect(BeatId);
	return Effect ? Effect->Flag : NAME_None;
}

float AEchoHubDirector::GetBeatHeadacheCost(FName BeatId) const
{
	const FEchoHubBeatEffect* Effect = FEchoHubData::FindBeatEffect(BeatId);
	return Effect ? Effect->HeadacheCost : 0.0f;
}

FString AEchoHubDirector::GetBeatNote(FName BeatId) const
{
	const FEchoHubBeatNote* Note = FEchoHubData::FindBeatNote(BeatId);
	return Note ? Note->Note : FString();
}

bool AEchoHubDirector::IsShiftBeat(FName BeatId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return false;
	}
	const FEchoHubBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->Mechanic.StartsWith(TEXT("shift")) : false;
}

FName AEchoHubDirector::GetShiftBeatId(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	if (!Spec)
	{
		return NAME_None;
	}
	for (const FEchoHubBeatSpec& Beat : Spec->Beats)
	{
		if (Beat.Mechanic.StartsWith(TEXT("shift")))
		{
			return Beat.BeatId;
		}
	}
	return NAME_None;
}

FVector AEchoHubDirector::GetBeatCheckpointLocation(FName BeatId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return FVector::ZeroVector;
	}
	const FEchoHubBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->CheckpointLocation : FVector::ZeroVector;
}

float AEchoHubDirector::GetBeatCheckpointYaw(FName BeatId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return 0.0f;
	}
	const FEchoHubBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->CheckpointYaw : 0.0f;
}

TArray<FName> AEchoHubDirector::GetBeatReadsFlags(FName BeatId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FName>();
	}
	const FEchoHubBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ReadsFlags : TArray<FName>();
}

TArray<FName> AEchoHubDirector::GetBeatChecklistTriggers(FName BeatId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FName>();
	}
	const FEchoHubBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ChecklistTriggers : TArray<FName>();
}

TArray<FString> AEchoHubDirector::GetBeatChecklistLabels(FName BeatId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FString>();
	}
	const FEchoHubBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ChecklistLabels : TArray<FString>();
}

FName AEchoHubDirector::GetNextChapter(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->ReturnChapter : NAME_None;
}

FName AEchoHubDirector::GetNextChapterMap(FName ChapterId) const
{
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
	return Spec ? Spec->ReturnMap : NAME_None;
}

TArray<FName> AEchoHubDirector::GetEarnedEndingLenses() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return TArray<FName>();
	}
	return ComputeEarnedEndingLenses(Save);
}

FName AEchoHubDirector::GetPrimaryEndingLens() const
{
	const TArray<FName> Earned = GetEarnedEndingLenses();
	return Earned.Num() > 0 ? Earned[0] : NAME_None;
}

bool AEchoHubDirector::IsEndingLensEarned(FName LensId) const
{
	return GetEarnedEndingLenses().Contains(LensId);
}

FString AEchoHubDirector::GetEndingLensTitle(FName LensId) const
{
	const FEchoEndingLensSpec* Lens = FEchoHubData::FindEndingLens(LensId);
	return Lens ? Lens->Title : FString();
}

FString AEchoHubDirector::GetEndingLensSummary(FName LensId) const
{
	const FEchoEndingLensSpec* Lens = FEchoHubData::FindEndingLens(LensId);
	return Lens ? Lens->Summary : FString();
}

int32 AEchoHubDirector::GetHistoricSavedCount() const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return 0;
	}
	int32 Count = 0;
	for (const FName& Flag : FEchoHubData::GetHistoricSaveFlags())
	{
		if (Save->Flags.Contains(Flag))
		{
			++Count;
		}
	}
	return Count;
}

UEchoSaveGame* AEchoHubDirector::FindSaveGame() const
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

AEchoGameMode* AEchoHubDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

AEchoAnchorDirector* AEchoHubDirector::FindAnchorDirector() const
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

bool AEchoHubDirector::IsTravelUnlocked() const
{
	// time_travel.py travel_unlocked: the field rig, or the
	// current chapter in 13b..19/E. The anchor director owns
	// that computation when one is placed (its
	// IsTravelUnlocked is the same rule) — consult it, so
	// the rule lives in exactly one place then. The fallback
	// below is the identical computation, copied verbatim
	// from the anchor-chapter director: the field_rig flag,
	// or the game mode's current chapter in the rig-chapter
	// list.
	if (AEchoAnchorDirector* AnchorDirector = FindAnchorDirector())
	{
		return AnchorDirector->IsTravelUnlocked();
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	if (Save->Flags.Contains(FName(TEXT("field_rig"))))
	{
		return true;
	}
	static const TArray<FName> RigChapters = {
		TEXT("13b"), TEXT("13c"), TEXT("14"), TEXT("15"),
		TEXT("16"), TEXT("17"), TEXT("18"), TEXT("19"), TEXT("E")
	};
	if (AEchoGameMode* GameMode = FindGameMode())
	{
		return RigChapters.Contains(GameMode->GetCurrentChapter());
	}
	return false;
}

bool AEchoHubDirector::IsRiversUnlocked(const FEchoHubChapterSpec& Spec) const
{
	if (!Spec.bIsRivers)
	{
		return false;
	}
	// rivers_runtime._unlocked: Josh must have reached the
	// unlock chapter (game_state.py chapter_reached — the
	// save's CurrentChapter at or past it in CHAPTERS order,
	// trials included), AND travel must be unlocked (the
	// field rig). The entry state is never consulted here.
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	if (!Save->HasReachedChapter(Spec.UnlockChapter))
	{
		return false;
	}
	return IsTravelUnlocked();
}

int32 AEchoHubDirector::GetBeatIndexFromSave(const FEchoHubChapterSpec& Spec) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return -1;
	}
	// josh_beats.next_beat / rivers_beats.next_beat: the first
	// beat of the chapter not in completed_beats, or -1 when
	// the chain is finished (the chapter is done).
	for (int32 Index = 0; Index < Spec.Beats.Num(); ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec.Beats[Index].BeatId))
		{
			return Index;
		}
	}
	return -1;
}

void AEchoHubDirector::ApplyBeatEffect(FName BeatId, UEchoSaveGame* Save)
{
	if (!Save)
	{
		return;
	}
	const FEchoHubBeatEffect* Effect = FEchoHubData::FindBeatEffect(BeatId);
	if (!Effect)
	{
		return;
	}
	// The BEAT_EFFECTS step: a Rivers recording flag sets
	// straight onto the save (rivers_runtime._complete does
	// gs.flags.add — memories are not edits, so there is no
	// micro-ripple and no fixed point here); J13B.2 sets
	// field_rig the same way (josh_runtime._complete); J08.9
	// adds +25 headache (the ripple cost). The shift beats'
	// ripple headache is deliberately NOT here: the
	// time-travel manager charges it when it plays the ripple.
	if (!Effect->Flag.IsNone())
	{
		Save->Flags.Add(Effect->Flag);
	}
	if (Effect->HeadacheCost > 0.0f)
	{
		Save->AddHeadache(Effect->HeadacheCost);
	}
}

void AEchoHubDirector::BroadcastBeatNote(FName BeatId) const
{
	const FEchoHubBeatNote* Note = FEchoHubData::FindBeatNote(BeatId);
	if (!Note)
	{
		return;
	}
	// Message only, no state change — the widget shows the
	// note. J15.4's fixed point is a line, not a snap-back:
	// the time-travel manager's fixed-point call is never
	// made for a hub beat.
	OnHubStoryBeatNoted.Broadcast(BeatId, Note->Note);
}

void AEchoHubDirector::UpdateEndingLensesOnSave(UEchoSaveGame* Save)
{
	if (!Save)
	{
		return;
	}
	const TArray<FName> Earned = ComputeEarnedEndingLenses(Save);
	// Build the set explicitly: TSet has no certain
	// from-TArray constructor in this toolchain, and an
	// explicit loop leaves nothing to guess at first compile.
	TSet<FName> EarnedSet;
	EarnedSet.Reserve(Earned.Num());
	for (const FName& LensId : Earned)
	{
		EarnedSet.Add(LensId);
	}
	if (Save->EndingLensesEarned == EarnedSet)
	{
		return;
	}
	// Fire the per-lens event for each lens earned since the
	// last write, in ENDING_LENSES order, then the set event.
	for (const FName& LensId : Earned)
	{
		if (!Save->EndingLensesEarned.Contains(LensId))
		{
			OnHubEndingLensEarned.Broadcast(LensId);
		}
	}
	Save->EndingLensesEarned = EarnedSet;
	OnHubEndingLensesChanged.Broadcast();
}

TArray<FName> AEchoHubDirector::ComputeEarnedEndingLenses(UEchoSaveGame* Save) const
{
	TArray<FName> Earned;
	if (!Save)
	{
		return Earned;
	}
	// epilogue.py ending_for, exactly, in ENDING_LENSES
	// order. The primary is the first earned lens, so the
	// order here is the rule — never sort, never reorder.
	const int32 FarTrust = Save->GetFarTrust();
	// The Erased log counts DISTINCT quests
	// (game_state.py dedupes the Erased log per quest id).
	TSet<FName> ErasedQuests;
	for (const FEchoErasedEntry& Entry : Save->ErasedLog)
	{
		ErasedQuests.Add(Entry.QuestId);
	}
	const int32 ErasedCount = ErasedQuests.Num();
	int32 SavedCount = 0;
	for (const FName& Flag : FEchoHubData::GetHistoricSaveFlags())
	{
		if (Save->Flags.Contains(Flag))
		{
			++SavedCount;
		}
	}
	for (const FEchoEndingLensSpec& Lens : FEchoHubData::GetEndingLenses())
	{
		if (Lens.bAlways)
		{
			Earned.Add(Lens.LensId);
			continue;
		}
		if (Lens.MinSavedCount > 0)
		{
			if (SavedCount >= Lens.MinSavedCount)
			{
				Earned.Add(Lens.LensId);
			}
			continue;
		}
		if (Lens.MinFarTrust > 0)
		{
			// An if / elif in ending_for: trust >= 6 earns
			// "trusted" and NOT "ally" (MaxFarTrust 5).
			if (FarTrust >= Lens.MinFarTrust
				&& (Lens.MaxFarTrust < 0 || FarTrust <= Lens.MaxFarTrust))
			{
				Earned.Add(Lens.LensId);
			}
			continue;
		}
		if (Lens.MinErased > 0)
		{
			if (ErasedCount >= Lens.MinErased)
			{
				Earned.Add(Lens.LensId);
			}
			continue;
		}
		if (!Lens.Flag.IsNone()
			&& (Save->Flags.Contains(Lens.Flag)
				|| (!Lens.AltFlag.IsNone() && Save->Flags.Contains(Lens.AltFlag))))
		{
			Earned.Add(Lens.LensId);
		}
	}
	return Earned;
}

void AEchoHubDirector::FinishChapter(const FEchoHubChapterSpec& Spec, UEchoSaveGame* Save)
{
	// A Rivers chapter's completion flag is this director's
	// own write (rivers_runtime._advance_chapter does
	// gs.flags.add("rivers_<id>_complete") directly). A Josh
	// chapter has no completion flag in Python. The flag
	// lands BEFORE the broadcast, so a listener reading the
	// save on OnHubChapterCompleted sees the chapter complete.
	if (Spec.bIsRivers && Save && !Spec.CompleteFlag.IsNone())
	{
		Save->Flags.Add(Spec.CompleteFlag);
	}
	OnHubChapterCompleted.Broadcast(Spec.ChapterId, Spec.ReturnChapter, Spec.ReturnMap);
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
}

bool AEchoHubDirector::AdvanceBeatInternal(FName BeatId, bool bReportBeat)
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ActiveChapterId);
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
		// EVERY beat here (P02, B12, H1B.1, ...), and most of
		// them belong to no hub chapter at all.
		return false;
	}
	for (int32 Index = 0; Index < BeatIndex; ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec->Beats[Index].BeatId))
		{
			if (bReportBeat)
			{
				UE_LOG(LogTemp, Warning,
					TEXT("AEchoHubDirector: beat '%s' is not the current beat of chapter '%s' (an earlier beat is still open)."),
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
				TEXT("AEchoHubDirector: beat '%s' is already complete — cannot advance chapter '%s' on it again."),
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
	// BEAT_EFFECTS (josh_runtime._complete does), so the
	// notify path must apply it here, and the apply is
	// idempotent (a flag Add is a set add, and the J08.9 +25
	// lands once because the beat completes once — the report
	// path refuses an already-complete beat above).
	ApplyBeatEffect(BeatId, Save);
	// The earned ending lenses are re-derived and written
	// BEFORE the beat report on the report path, so a
	// checkpoint autosave captures a newly earned lens (the
	// audit-29 ordering: the autosave fires after the
	// director forwards inside OnBeatCompleted, and this
	// write must already be on the save by then). On the
	// notify path the autosave has not fired yet either —
	// the game mode fires it after all the forwards — so
	// the lens write lands in time there too.
	UpdateEndingLensesOnSave(Save);
	if (bReportBeat)
	{
		// josh_runtime._complete: complete_beat first, then
		// the next beat — or the chapter, when the chain is
		// finished. The report marks the beat on the save
		// and fires the autosave check (ECHO-CODE-21/22). The
		// nested NotifyBeatCompleted this triggers (the game
		// mode forwards every completed beat here) is skipped
		// via bReportingBeat — the broadcast and finish check
		// below are the ones that count, exactly once. Note
		// the effect above already applied BEFORE the report:
		// the finish check below must see the field_rig flag
		// set, the way _complete applies the effect before
		// advancing to the next beat.
		bReportingBeat = true;
		ReportBeatCompleted(BeatId);
		bReportingBeat = false;
	}
	OnHubBeatCompleted.Broadcast(ActiveChapterId, BeatId);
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

void AEchoHubDirector::ResumeStartedChapter()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	// The first chapter with at least one beat complete and
	// at least one still open — in runtime order (Josh 7..E,
	// then Rivers RV1..RV7). A fresh save resumes nothing;
	// level code calls EnterChapter.
	for (const FName& ChapterId : FEchoHubData::GetChapterOrder())
	{
		const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ChapterId);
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

void AEchoHubDirector::BroadcastProgressChanged()
{
	int32 BeatIndex = -1;
	int32 BeatCount = 0;
	if (!ActiveChapterId.IsNone())
	{
		const FEchoHubChapterSpec* Spec = FEchoHubData::FindChapter(ActiveChapterId);
		if (Spec)
		{
			BeatIndex = GetBeatIndexFromSave(*Spec);
			BeatCount = Spec->Beats.Num();
		}
	}
	OnHubProgressChanged.Broadcast(ActiveChapterId, BeatIndex, BeatCount);
}

void AEchoHubDirector::ReportBeatCompleted(FName BeatId) const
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
