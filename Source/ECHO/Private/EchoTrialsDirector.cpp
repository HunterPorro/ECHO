// Trials director — implementation.

#include "EchoTrialsDirector.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoTrialsDirector::AEchoTrialsDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoTrialsDirector::BeginPlay()
{
	Super::BeginPlay();

	// Resume the first started-but-unfinished trial, in
	// T1..T7 order (trials_runtime._reset activates the first
	// chapter with a next beat — this director only resumes
	// one that was STARTED, so a fresh save enters nothing
	// here and level code calls EnterTrial).
	ResumeStartedTrial();
}

bool AEchoTrialsDirector::EnterTrial(FName TrialId)
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: cannot enter unknown trial '%s'."),
			*TrialId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: cannot enter trial '%s' — no save is loaded."),
			*TrialId.ToString());
		return false;
	}
	if (IsTrialComplete(TrialId))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: trial '%s' is already complete — every beat is marked."),
			*TrialId.ToString());
		return false;
	}
	// The entry gate (trials_runtime._activate_chapter): the
	// current timeline state must be at or ahead of the
	// trial's entry state in story order (S0..S5) — never
	// behind it. A save ahead of the entry state keeps its
	// live state (a player arriving via a detour); a save
	// behind it is refused — the Python forwards through the
	// diff then, but that move belongs to the time-travel
	// manager here, so level code must arrive through the
	// handoff (which already moved the state).
	const int32 LiveIndex = FEchoTimelineData::GetStateIndex(Save->TimelineState);
	const int32 EntryIndex = FEchoTimelineData::GetStateIndex(Spec->EntryState);
	if (LiveIndex < 0 || EntryIndex < 0 || LiveIndex < EntryIndex)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: TRIAL NOT OPEN: trial '%s' needs %s, the save is in %s — arrive through the handoff."),
			*TrialId.ToString(), *FEchoTimelineData::StateToString(Spec->EntryState),
			*FEchoTimelineData::StateToString(Save->TimelineState));
		return false;
	}
	if (!ActiveTrialId.IsNone() && ActiveTrialId != TrialId)
	{
		UE_LOG(LogTemp, Log,
			TEXT("AEchoTrialsDirector: leaving trial '%s' to enter '%s' — the old trial's beats stand in CompletedBeats."),
			*ActiveTrialId.ToString(), *TrialId.ToString());
	}
	ActiveTrialId = TrialId;
	// The open flag is this director's write (the game_state
	// handoff methods set trial4_open .. trial7_open when the
	// trial is entered; Trial 1 and Trial 3 have none, and
	// Trial 2's trials_2_3_open is the detour flag, set when
	// B12 completes — see AdvanceBeatInternal). The anchor
	// director's open-flag helper is NOT used here: it only
	// handles anchor ids, and trial flags are not anchors.
	if (!Spec->OpenFlag.IsNone())
	{
		Save->Flags.Add(Spec->OpenFlag);
	}
	OnTrialStarted.Broadcast(TrialId);
	BroadcastProgressChanged();
	return true;
}

bool AEchoTrialsDirector::LeaveTrial()
{
	if (ActiveTrialId.IsNone())
	{
		return false;
	}
	// No save write: the completed beats stand in
	// CompletedBeats, so re-entering resumes at the first
	// uncompleted beat (trials_beats.next_beat).
	ActiveTrialId = NAME_None;
	BroadcastProgressChanged();
	return true;
}

bool AEchoTrialsDirector::AdvanceBeat(FName BeatId)
{
	return AdvanceBeatInternal(BeatId, true);
}

bool AEchoTrialsDirector::RecordTrialChoice(FName BeatId, FName Tag)
{
	if (ActiveTrialId.IsNone())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: cannot record a choice for beat '%s' — no trial is active."),
			*BeatId.ToString());
		return false;
	}
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: cannot record a choice for beat '%s' — no save is loaded."),
			*BeatId.ToString());
		return false;
	}
	// The beat must be the current beat of the active trial,
	// and a choice beat with this tag. A tone-only beat
	// (fourteen of them, incl. three-option T4B.4) has no
	// entries, so any tag for it refuses here — level code
	// completes it with AdvanceBeat instead.
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num() || Spec->Beats[BeatIndex].BeatId != BeatId)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: beat '%s' is not the current beat of trial '%s'."),
			*BeatId.ToString(), *ActiveTrialId.ToString());
		return false;
	}
	const FEchoTrialChoiceEffect* Effect = FEchoTrialsData::FindChoiceEffect(BeatId, Tag);
	if (!Effect)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: beat '%s' has no choice '%s'."),
			*BeatId.ToString(), *Tag.ToString());
		return false;
	}
	// The pick's flag sets on the save (dialogue.py
	// CHOICE_EFFECTS). Every trial choice effect sets one —
	// NAME_None here would mean a data error, so it is
	// guarded rather than silently skipped. The Add is
	// idempotent, so a choice the dialogue director already
	// recorded sets the flag once.
	if (!Effect->Flag.IsNone())
	{
		Save->Flags.Add(Effect->Flag);
	}
	OnTrialChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup);
	// The choice completes the beat: report + broadcast +
	// finish check, exactly once.
	return AdvanceBeatInternal(BeatId, true);
}

void AEchoTrialsDirector::NotifyBeatCompleted(FName BeatId)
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

bool AEchoTrialsDirector::FailBeat(FName BeatId)
{
	if (ActiveTrialId.IsNone())
	{
		return false;
	}
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: cannot fail beat '%s' — no save is loaded."),
			*BeatId.ToString());
		return false;
	}
	// The beat must be the current beat of the active trial,
	// and have a fail state (the eight deepening-6 gameplay
	// beats in trials_beats.FAIL_STATES).
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num() || Spec->Beats[BeatIndex].BeatId != BeatId)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: beat '%s' is not the current beat of trial '%s'."),
			*BeatId.ToString(), *ActiveTrialId.ToString());
		return false;
	}
	const FEchoTrialFailState* FailState = FEchoTrialsData::FindFailState(BeatId);
	if (!FailState)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoTrialsDirector: beat '%s' has no fail state — only the eight deepening-6 gameplay beats fail."),
			*BeatId.ToString());
		return false;
	}
	// A fail is a retry, never a death: the beat is NOT
	// marked complete, so it stays the current beat. The
	// headache cost applies (+5 — the FAIL_STATES cost);
	// the world reaction goes out on the broadcast. The
	// player teleport to the beat's checkpoint is level
	// code's job (GetBeatCheckpointLocation / Yaw).
	Save->AddHeadache(FailState->HeadacheCost);
	OnTrialBeatFailed.Broadcast(BeatId, FailState->RetryFrom, FailState->Consequence);
	BroadcastProgressChanged();
	return true;
}

bool AEchoTrialsDirector::IsTrialKnown(FName TrialId) const
{
	return FEchoTrialsData::FindTrial(TrialId) != nullptr;
}

TArray<FName> AEchoTrialsDirector::GetTrialIds() const
{
	return FEchoTrialsData::GetTrialOrder();
}

FName AEchoTrialsDirector::GetCurrentBeat() const
{
	if (ActiveTrialId.IsNone())
	{
		return NAME_None;
	}
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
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

FString AEchoTrialsDirector::GetCurrentBeatObjective() const
{
	if (ActiveTrialId.IsNone())
	{
		return FString();
	}
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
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

int32 AEchoTrialsDirector::GetCurrentBeatIndex() const
{
	if (ActiveTrialId.IsNone())
	{
		return -1;
	}
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
	if (!Spec)
	{
		return -1;
	}
	return GetBeatIndexFromSave(*Spec);
}

FString AEchoTrialsDirector::GetCurrentBeatProgressText() const
{
	if (ActiveTrialId.IsNone())
	{
		return FString();
	}
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
	if (!Spec)
	{
		return FString();
	}
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num())
	{
		return FString();
	}
	// 1-based for the widget ("Beat 3 of 30 — Rooftop Chase").
	return FString::Printf(TEXT("Beat %d of %d — %s"),
		BeatIndex + 1, Spec->Beats.Num(), *Spec->Beats[BeatIndex].Name);
}

FString AEchoTrialsDirector::GetActiveTrialName() const
{
	if (ActiveTrialId.IsNone())
	{
		return FString();
	}
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
	return Spec ? Spec->Name : FString();
}

FString AEchoTrialsDirector::GetTrialName(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->Name : FString();
}

FName AEchoTrialsDirector::GetChapterForTrial(FName TrialId) const
{
	return FEchoTrialsData::GetChapterForTrial(TrialId);
}

FName AEchoTrialsDirector::GetTrialForChapter(FName ChapterId) const
{
	return FEchoTrialsData::GetTrialForChapter(ChapterId);
}

FName AEchoTrialsDirector::GetTrialMap(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->Map : NAME_None;
}

FString AEchoTrialsDirector::GetTrialPlayAs(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->PlayAs : FString();
}

int32 AEchoTrialsDirector::GetTrialBeatCount(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->Beats.Num() : 0;
}

int32 AEchoTrialsDirector::GetTrialProgress(FName TrialId) const
{
	// The live progress rule (save_convert.py
	// derive_trial_progress): Trial 1 counts only the base
	// beats (B01..B12); Trials 2-7 count every beat with
	// their prefix. 0 with no save loaded or for an unknown
	// trial.
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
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
	for (const FName& BeatId : Save->CompletedBeats)
	{
		if (FEchoTrialsData::IsBeatOfTrial(TrialId, BeatId))
		{
			++Count;
		}
	}
	return Count;
}

int32 AEchoTrialsDirector::GetCompletedBeatCount(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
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
	for (const FEchoTrialBeatSpec& Beat : Spec->Beats)
	{
		if (Save->CompletedBeats.Contains(Beat.BeatId))
		{
			++Count;
		}
	}
	return Count;
}

bool AEchoTrialsDirector::IsTrialComplete(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	if (!Spec)
	{
		return false;
	}
	// Completion DETECTION, from CompletedBeats — never from
	// the trialN_complete flag. A trial whose beats were all
	// completed by another director is detected here the
	// next time it is read; the flag itself is this
	// director's write (FinishTrial), because the data gives
	// no quest link.
	return GetBeatIndexFromSave(*Spec) < 0 && FindSaveGame() != nullptr;
}

bool AEchoTrialsDirector::IsTrialOpen(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	if (!Spec || Spec->OpenFlag.IsNone())
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// READ only here: EnterTrial writes it (Trial 2's
	// trials_2_3_open is written when B12 completes).
	return Save->Flags.Contains(Spec->OpenFlag);
}

TArray<FName> AEchoTrialsDirector::GetAvailableTrials() const
{
	TArray<FName> Available;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Available;
	}
	const int32 LiveIndex = FEchoTimelineData::GetStateIndex(Save->TimelineState);
	for (const FName& TrialId : FEchoTrialsData::GetTrialOrder())
	{
		if (IsTrialComplete(TrialId))
		{
			continue;
		}
		const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
		if (!Spec)
		{
			continue;
		}
		const int32 EntryIndex = FEchoTimelineData::GetStateIndex(Spec->EntryState);
		if (LiveIndex >= 0 && EntryIndex >= 0 && LiveIndex >= EntryIndex)
		{
			Available.Add(TrialId);
		}
	}
	return Available;
}

TArray<FName> AEchoTrialsDirector::GetCompletedTrials() const
{
	TArray<FName> Completed;
	if (!FindSaveGame())
	{
		return Completed;
	}
	for (const FName& TrialId : FEchoTrialsData::GetTrialOrder())
	{
		if (IsTrialComplete(TrialId))
		{
			Completed.Add(TrialId);
		}
	}
	return Completed;
}

TArray<FName> AEchoTrialsDirector::GetChoiceTags(FName BeatId) const
{
	return FEchoTrialsData::GetChoiceTags(BeatId);
}

FName AEchoTrialsDirector::GetChoiceFlag(FName BeatId, FName Tag) const
{
	const FEchoTrialChoiceEffect* Effect = FEchoTrialsData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Flag : NAME_None;
}

FString AEchoTrialsDirector::GetChoiceFollowup(FName BeatId, FName Tag) const
{
	const FEchoTrialChoiceEffect* Effect = FEchoTrialsData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Followup : FString();
}

FString AEchoTrialsDirector::GetBeatFailText(FName BeatId) const
{
	const FEchoTrialFailState* State = FEchoTrialsData::FindFailState(BeatId);
	return State ? State->Fail : FString();
}

FName AEchoTrialsDirector::GetBeatFailRetryBeat(FName BeatId) const
{
	const FEchoTrialFailState* State = FEchoTrialsData::FindFailState(BeatId);
	return State ? State->RetryFrom : NAME_None;
}

FString AEchoTrialsDirector::GetBeatFailConsequence(FName BeatId) const
{
	const FEchoTrialFailState* State = FEchoTrialsData::FindFailState(BeatId);
	return State ? State->Consequence : FString();
}

float AEchoTrialsDirector::GetBeatFailHeadacheCost(FName BeatId) const
{
	const FEchoTrialFailState* State = FEchoTrialsData::FindFailState(BeatId);
	return State ? State->HeadacheCost : 0.0f;
}

FVector AEchoTrialsDirector::GetBeatCheckpointLocation(FName BeatId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrialForBeat(BeatId);
	if (!Spec)
	{
		return FVector::ZeroVector;
	}
	const FEchoTrialBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->CheckpointLocation : FVector::ZeroVector;
}

float AEchoTrialsDirector::GetBeatCheckpointYaw(FName BeatId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrialForBeat(BeatId);
	if (!Spec)
	{
		return 0.0f;
	}
	const FEchoTrialBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->CheckpointYaw : 0.0f;
}

TArray<FName> AEchoTrialsDirector::GetBeatReadsFlags(FName BeatId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrialForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FName>();
	}
	const FEchoTrialBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ReadsFlags : TArray<FName>();
}

TArray<FName> AEchoTrialsDirector::GetBeatChecklistTriggers(FName BeatId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrialForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FName>();
	}
	const FEchoTrialBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ChecklistTriggers : TArray<FName>();
}

TArray<FString> AEchoTrialsDirector::GetBeatChecklistLabels(FName BeatId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrialForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FString>();
	}
	const FEchoTrialBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ChecklistLabels : TArray<FString>();
}

FName AEchoTrialsDirector::GetShiftBeatId(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->ShiftBeatId : NAME_None;
}

ETimelineState AEchoTrialsDirector::GetShiftRippleFrom(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->ShiftFrom : ETimelineState::Invalid;
}

ETimelineState AEchoTrialsDirector::GetShiftRippleTo(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->ShiftTo : ETimelineState::Invalid;
}

float AEchoTrialsDirector::GetShiftSeconds(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->ShiftSeconds : 0.0f;
}

float AEchoTrialsDirector::GetShiftHeadacheCost(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->ShiftHeadacheCost : 0.0f;
}

FString AEchoTrialsDirector::GetTrialHardPart(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->Difficulty.HardPart : FString();
}

FString AEchoTrialsDirector::GetTrialSkill(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->Difficulty.Skill : FString();
}

FName AEchoTrialsDirector::GetTrialRetryFrom(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->Difficulty.RetryFrom : NAME_None;
}

FName AEchoTrialsDirector::GetTrialWorstCaseResume(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->Difficulty.WorstCaseResume : NAME_None;
}

FString AEchoTrialsDirector::GetTrialRetryCost(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->Difficulty.RetryCost : FString();
}

FName AEchoTrialsDirector::GetReturnChapter(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->ReturnChapter : NAME_None;
}

FName AEchoTrialsDirector::GetReturnMap(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->ReturnMap : NAME_None;
}

ETimelineState AEchoTrialsDirector::GetReturnState(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->ReturnState : ETimelineState::Invalid;
}

FName AEchoTrialsDirector::GetDetourChapter(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->DetourChapter : NAME_None;
}

FName AEchoTrialsDirector::GetDetourMap(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->DetourMap : NAME_None;
}

FName AEchoTrialsDirector::GetDetourFromBeat(FName TrialId) const
{
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
	return Spec ? Spec->DetourFromBeat : NAME_None;
}

UEchoSaveGame* AEchoTrialsDirector::FindSaveGame() const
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

AEchoGameMode* AEchoTrialsDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

int32 AEchoTrialsDirector::GetBeatIndexFromSave(const FEchoTrialSpec& Spec) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return -1;
	}
	// trials_beats.next_beat / trial1_beats.beat_index: the
	// first beat of the trial not in completed_beats, or -1
	// when the chain is finished (the trial is done).
	for (int32 Index = 0; Index < Spec.Beats.Num(); ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec.Beats[Index].BeatId))
		{
			return Index;
		}
	}
	return -1;
}

void AEchoTrialsDirector::UpdateTrialProgressOnSave(UEchoSaveGame* Save) const
{
	if (!Save)
	{
		return;
	}
	// The live progress (save_convert.py
	// derive_trial_progress): every trial's count, from
	// CompletedBeats with FEchoTrialsData::IsBeatOfTrial.
	// Trial 1 counts only its twelve base beats; Trials 2-7
	// count every beat of their chain.
	for (const FName& TrialId : FEchoTrialsData::GetTrialOrder())
	{
		int32 Count = 0;
		for (const FName& BeatId : Save->CompletedBeats)
		{
			if (FEchoTrialsData::IsBeatOfTrial(TrialId, BeatId))
			{
				++Count;
			}
		}
		Save->TrialProgress.Add(TrialId, Count);
	}
}

void AEchoTrialsDirector::FinishTrial(const FEchoTrialSpec& Spec, UEchoSaveGame* Save)
{
	// The completion flag is this director's write — there
	// is no quest link, so no quest director writes it (the
	// historic director's flag is the quest director's
	// write; here the trials director owns the trial, so it
	// owns the flag). The flag lands BEFORE the broadcast,
	// so a listener reading the save on OnTrialCompleted
	// sees the trial complete.
	if (Save && !Spec.CompleteFlag.IsNone())
	{
		Save->Flags.Add(Spec.CompleteFlag);
		for (const FName& ExtraFlag : Spec.ExtraCompleteFlags)
		{
			Save->Flags.Add(ExtraFlag);
		}
	}
	OnTrialCompleted.Broadcast(Spec.TrialId, Spec.ChapterId, Spec.ReturnChapter, Spec.ReturnMap);
	ActiveTrialId = NAME_None;
	BroadcastProgressChanged();
}

bool AEchoTrialsDirector::AdvanceBeatInternal(FName BeatId, bool bReportBeat)
{
	if (ActiveTrialId.IsNone())
	{
		return false;
	}
	const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// The beat must belong to the active trial's chain, and
	// every beat before it must already be complete — that is
	// what "the current beat" means once the beat may already
	// be marked (NotifyBeatCompleted runs after the other
	// director marked it; AdvanceBeat runs before it is
	// marked). A beat completed out of order, or from another
	// trial's chain, advances nothing.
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
		// EVERY beat here (P02, H1B.5, ...), and most of them
		// belong to no trial at all.
		return false;
	}
	for (int32 Index = 0; Index < BeatIndex; ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec->Beats[Index].BeatId))
		{
			if (bReportBeat)
			{
				UE_LOG(LogTemp, Warning,
					TEXT("AEchoTrialsDirector: beat '%s' is not the current beat of trial '%s' (an earlier beat is still open)."),
					*BeatId.ToString(), *ActiveTrialId.ToString());
			}
			return false;
		}
	}
	// The beat's state is checked BEFORE anything applies:
	// on the report path an already-complete beat refuses
	// (nothing applies twice), and on the notify path a beat
	// the save does not mark complete is a stale forward
	// (nothing applies at all).
	if (bReportBeat)
	{
		if (Save->CompletedBeats.Contains(BeatId))
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoTrialsDirector: beat '%s' is already complete — cannot advance trial '%s' on it again."),
				*BeatId.ToString(), *ActiveTrialId.ToString());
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
		// trials_runtime._complete / trial1_runtime
		// _finish_beat: complete_beat first, then the next
		// beat — or the trial, when the chain is finished.
		// The report marks the beat on the save and fires the
		// autosave check (ECHO-CODE-21/22). The nested
		// NotifyBeatCompleted this triggers (the game mode
		// forwards every completed beat here) is skipped via
		// bReportingBeat — the broadcast and finish check
		// below are the ones that count, exactly once.
		bReportingBeat = true;
		ReportBeatCompleted(BeatId);
		bReportingBeat = false;
	}
	// Trial 1's detour branch: completing B12 opens Trials
	// 2-3 (handoff_trial1_to_trials2 sets trials_2_3_open
	// when B12 completes). The flag lands here, on the beat
	// — not on entering Trial 2 — so a player who completes
	// B12 and quits still has the trials open.
	if (!Spec->DetourFromBeat.IsNone() && BeatId == Spec->DetourFromBeat)
	{
		Save->Flags.Add(TEXT("trials_2_3_open"));
	}
	// The live trial progress is written after every beat
	// completion, on both paths — the notify path's beat was
	// already marked by the reporting director, so the count
	// includes it either way.
	UpdateTrialProgressOnSave(Save);
	OnTrialBeatCompleted.Broadcast(ActiveTrialId, BeatId);
	BroadcastProgressChanged();
	// The chain is finished when every beat is now complete
	// (GetBeatIndexFromSave reads the live save, so it sees
	// the beat this call just marked).
	if (GetBeatIndexFromSave(*Spec) < 0)
	{
		FinishTrial(*Spec, Save);
	}
	return true;
}

void AEchoTrialsDirector::ResumeStartedTrial()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	// The first trial with at least one beat complete and
	// at least one still open — in T1..T7 order. A fresh
	// save resumes nothing; level code calls EnterTrial.
	for (const FName& TrialId : FEchoTrialsData::GetTrialOrder())
	{
		const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(TrialId);
		if (!Spec)
		{
			continue;
		}
		const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
		if (BeatIndex > 0)
		{
			ActiveTrialId = TrialId;
			return;
		}
	}
}

void AEchoTrialsDirector::BroadcastProgressChanged()
{
	int32 BeatIndex = -1;
	int32 BeatCount = 0;
	if (!ActiveTrialId.IsNone())
	{
		const FEchoTrialSpec* Spec = FEchoTrialsData::FindTrial(ActiveTrialId);
		if (Spec)
		{
			BeatIndex = GetBeatIndexFromSave(*Spec);
			BeatCount = Spec->Beats.Num();
		}
	}
	OnTrialsProgressChanged.Broadcast(ActiveTrialId, BeatIndex, BeatCount);
}

void AEchoTrialsDirector::ReportBeatCompleted(FName BeatId) const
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
