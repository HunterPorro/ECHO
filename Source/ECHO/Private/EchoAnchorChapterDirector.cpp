// Anchor-chapter director — implementation.

#include "EchoAnchorChapterDirector.h"
#include "EchoAnchorDirector.h"
#include "EchoAnchorDirectorData.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoAnchorChapterDirector::AEchoAnchorChapterDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoAnchorChapterDirector::BeginPlay()
{
	Super::BeginPlay();

	// Resume the first started-but-unfinished chapter, in
	// A2..A4 order (anchors_runtime._reset activates the
	// first chapter with a next beat — this director only
	// resumes one that was STARTED, so a fresh save enters
	// nothing here and level code calls EnterChapter).
	ResumeStartedChapter();
}

bool AEchoAnchorChapterDirector::EnterChapter(FName ChapterId)
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoAnchorChapterDirector: cannot enter unknown anchor chapter '%s'."),
			*ChapterId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoAnchorChapterDirector: cannot enter chapter '%s' — no save is loaded."),
			*ChapterId.ToString());
		return false;
	}
	if (IsChapterComplete(ChapterId))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoAnchorChapterDirector: chapter '%s' is already complete — every beat is marked."),
			*ChapterId.ToString());
		return false;
	}
	// The field-rig gate (game_state.py handoff_to_anchor):
	// travel must be unlocked — the current chapter in
	// 13b..19/E, or the field_rig flag. The anchor director
	// owns that computation when one is placed; the fallback
	// below is the identical rule. The entry state in the
	// table (S1 for A2 / A4, S0 for A3) is the era the anchor
	// is set in, never a gate — anchors_runtime.py says so
	// plainly — so it is deliberately NOT checked here.
	if (!IsTravelUnlocked())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoAnchorChapterDirector: cannot enter chapter '%s' — anchors need the field rig (ch. 13b)."),
			*ChapterId.ToString());
		return false;
	}
	if (!ActiveChapterId.IsNone() && ActiveChapterId != ChapterId)
	{
		UE_LOG(LogTemp, Log,
			TEXT("AEchoAnchorChapterDirector: leaving chapter '%s' to enter '%s' — the old chapter's beats stand in CompletedBeats."),
			*ActiveChapterId.ToString(), *ChapterId.ToString());
	}
	ActiveChapterId = ChapterId;
	// The handoff flag is the anchor director's write
	// (MarkAnchorOpen sets anchor_<chapter>_open) — best
	// effort here: with no anchor director placed, the flag
	// is simply not set, and IsChapterOpen reads false until
	// one is placed. The chapter still walks. There is no
	// quest to accept on entry: no quest chain holds an
	// anchor beat, so this director never accepts a quest here.
	if (AEchoAnchorDirector* AnchorDirector = FindAnchorDirector())
	{
		AnchorDirector->MarkAnchorOpen(ChapterId);
	}
	OnAnchorChapterStarted.Broadcast(ChapterId);
	BroadcastProgressChanged();
	return true;
}

bool AEchoAnchorChapterDirector::LeaveChapter()
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	// No save write: the completed beats stand in
	// CompletedBeats, so re-entering resumes at the first
	// uncompleted beat (anchors_beats.next_beat).
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
	return true;
}

bool AEchoAnchorChapterDirector::AdvanceBeat(FName BeatId)
{
	return AdvanceBeatInternal(BeatId, true);
}

bool AEchoAnchorChapterDirector::RecordAnchorChoice(FName BeatId, FName Tag)
{
	if (ActiveChapterId.IsNone())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoAnchorChapterDirector: cannot record a choice for beat '%s' — no anchor chapter is active."),
			*BeatId.ToString());
		return false;
	}
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoAnchorChapterDirector: cannot record a choice for beat '%s' — no save is loaded."),
			*BeatId.ToString());
		return false;
	}
	// The beat must be the current beat of the active chapter,
	// and a choice beat with this tag. A tone-only beat (A3B.4,
	// A4B.6, A4B.7b) has no entries, so any tag for it refuses
	// here — level code completes it with AdvanceBeat instead.
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num() || Spec->Beats[BeatIndex].BeatId != BeatId)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoAnchorChapterDirector: beat '%s' is not the current beat of chapter '%s'."),
			*BeatId.ToString(), *ActiveChapterId.ToString());
		return false;
	}
	const FEchoAnchorChapterChoiceEffect* Effect = FEchoAnchorChapterData::FindChoiceEffect(BeatId, Tag);
	if (!Effect)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoAnchorChapterDirector: beat '%s' has no choice '%s'."),
			*BeatId.ToString(), *Tag.ToString());
		return false;
	}
	// The pick's flag sets on the save (dialogue.py
	// CHOICE_EFFECTS). NAME_None for a tone-only pick (A2B.5
	// stay_silent — the only no-flag entry) sets nothing.
	// Two flags ARE ripple flags too (warned_shopkeeper is the
	// (A2, warn_shopkeeper) ripple flag; spare_key_2010 is the
	// (A2, take_spare_key) ripple flag) — but the choice sets
	// them directly, the way dialogue.py record_choice does,
	// NOT through ApplyMicroRipple: no BEAT_EFFECTS entry
	// covers A2B.5 or A2B.7c, so no OnMicroRippleApplied fires
	// for a choice pick. The Add is idempotent, so a choice
	// the dialogue director already recorded sets the flag once.
	if (!Effect->Flag.IsNone())
	{
		Save->Flags.Add(Effect->Flag);
	}
	OnAnchorChapterChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup);
	// The choice completes the beat: effect + report +
	// broadcast + finish check, exactly once.
	return AdvanceBeatInternal(BeatId, true);
}

void AEchoAnchorChapterDirector::NotifyBeatCompleted(FName BeatId)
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

bool AEchoAnchorChapterDirector::IsChapterKnown(FName ChapterId) const
{
	return FEchoAnchorChapterData::FindChapter(ChapterId) != nullptr;
}

TArray<FName> AEchoAnchorChapterDirector::GetChapterIds() const
{
	return FEchoAnchorChapterData::GetChapterOrder();
}

FName AEchoAnchorChapterDirector::GetCurrentBeat() const
{
	if (ActiveChapterId.IsNone())
	{
		return NAME_None;
	}
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ActiveChapterId);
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

FString AEchoAnchorChapterDirector::GetCurrentBeatObjective() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ActiveChapterId);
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

int32 AEchoAnchorChapterDirector::GetCurrentBeatIndex() const
{
	if (ActiveChapterId.IsNone())
	{
		return -1;
	}
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return -1;
	}
	return GetBeatIndexFromSave(*Spec);
}

FString AEchoAnchorChapterDirector::GetCurrentBeatProgressText() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ActiveChapterId);
	if (!Spec)
	{
		return FString();
	}
	const int32 BeatIndex = GetBeatIndexFromSave(*Spec);
	if (BeatIndex < 0 || BeatIndex >= Spec->Beats.Num())
	{
		return FString();
	}
	// 1-based for the widget ("Beat 3 of 21 — Three Flickers").
	return FString::Printf(TEXT("Beat %d of %d — %s"),
		BeatIndex + 1, Spec->Beats.Num(), *Spec->Beats[BeatIndex].Name);
}

FString AEchoAnchorChapterDirector::GetActiveChapterName() const
{
	if (ActiveChapterId.IsNone())
	{
		return FString();
	}
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ActiveChapterId);
	return Spec ? Spec->Name : FString();
}

FString AEchoAnchorChapterDirector::GetChapterName(FName ChapterId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
	return Spec ? Spec->Name : FString();
}

FName AEchoAnchorChapterDirector::GetChapterMap(FName ChapterId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
	return Spec ? Spec->Map : NAME_None;
}

ETimelineState AEchoAnchorChapterDirector::GetChapterEntryState(FName ChapterId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
	return Spec ? Spec->EntryState : ETimelineState::Invalid;
}

FString AEchoAnchorChapterDirector::GetChapterPlayAs(FName ChapterId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
	return Spec ? Spec->PlayAs : FString();
}

int32 AEchoAnchorChapterDirector::GetChapterBeatCount(FName ChapterId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
	return Spec ? Spec->Beats.Num() : 0;
}

int32 AEchoAnchorChapterDirector::GetCompletedBeatCount(FName ChapterId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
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
	for (const FEchoAnchorChapterBeatSpec& Beat : Spec->Beats)
	{
		if (Save->CompletedBeats.Contains(Beat.BeatId))
		{
			++Count;
		}
	}
	return Count;
}

bool AEchoAnchorChapterDirector::IsChapterComplete(FName ChapterId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
	if (!Spec)
	{
		return false;
	}
	// Completion DETECTION, from CompletedBeats — never from
	// the anchor_<chapter>_complete flag. A chapter whose
	// beats were all completed by another director is detected
	// here the next time it is read; the flag itself is the
	// anchor director's write (MarkAnchorComplete, called
	// best-effort by FinishChapter).
	return GetBeatIndexFromSave(*Spec) < 0 && FindSaveGame() != nullptr;
}

bool AEchoAnchorChapterDirector::IsChapterOpen(FName ChapterId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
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
	return Save->Flags.Contains(Spec->GetAnchorOpenFlag());
}

TArray<FName> AEchoAnchorChapterDirector::GetAvailableChapters() const
{
	TArray<FName> Available;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Available;
	}
	if (!IsTravelUnlocked())
	{
		return Available;
	}
	for (const FName& ChapterId : FEchoAnchorChapterData::GetChapterOrder())
	{
		if (!IsChapterComplete(ChapterId))
		{
			Available.Add(ChapterId);
		}
	}
	return Available;
}

TArray<FName> AEchoAnchorChapterDirector::GetCompletedChapters() const
{
	TArray<FName> Completed;
	if (!FindSaveGame())
	{
		return Completed;
	}
	for (const FName& ChapterId : FEchoAnchorChapterData::GetChapterOrder())
	{
		if (IsChapterComplete(ChapterId))
		{
			Completed.Add(ChapterId);
		}
	}
	return Completed;
}

TArray<FName> AEchoAnchorChapterDirector::GetChoiceTags(FName BeatId) const
{
	return FEchoAnchorChapterData::GetChoiceTags(BeatId);
}

FName AEchoAnchorChapterDirector::GetChoiceFlag(FName BeatId, FName Tag) const
{
	const FEchoAnchorChapterChoiceEffect* Effect = FEchoAnchorChapterData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Flag : NAME_None;
}

FString AEchoAnchorChapterDirector::GetChoiceFollowup(FName BeatId, FName Tag) const
{
	const FEchoAnchorChapterChoiceEffect* Effect = FEchoAnchorChapterData::FindChoiceEffect(BeatId, Tag);
	return Effect ? Effect->Followup : FString();
}

FName AEchoAnchorChapterDirector::GetBeatMicroRippleAnchor(FName BeatId) const
{
	const FEchoAnchorChapterBeatEffect* Effect = FEchoAnchorChapterData::FindBeatEffect(BeatId);
	return Effect ? Effect->MicroRippleAnchor : NAME_None;
}

FName AEchoAnchorChapterDirector::GetBeatMicroRippleAct(FName BeatId) const
{
	const FEchoAnchorChapterBeatEffect* Effect = FEchoAnchorChapterData::FindBeatEffect(BeatId);
	return Effect ? Effect->MicroRippleAct : NAME_None;
}

FName AEchoAnchorChapterDirector::GetBeatFlag(FName BeatId) const
{
	const FEchoAnchorChapterBeatEffect* Effect = FEchoAnchorChapterData::FindBeatEffect(BeatId);
	return Effect ? Effect->Flag : NAME_None;
}

FName AEchoAnchorChapterDirector::GetBeatFixedPoint(FName BeatId) const
{
	const FEchoAnchorChapterBeatEffect* Effect = FEchoAnchorChapterData::FindBeatEffect(BeatId);
	return Effect ? Effect->FixedPoint : NAME_None;
}

FVector AEchoAnchorChapterDirector::GetBeatCheckpointLocation(FName BeatId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return FVector::ZeroVector;
	}
	const FEchoAnchorChapterBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->CheckpointLocation : FVector::ZeroVector;
}

float AEchoAnchorChapterDirector::GetBeatCheckpointYaw(FName BeatId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return 0.0f;
	}
	const FEchoAnchorChapterBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->CheckpointYaw : 0.0f;
}

TArray<FName> AEchoAnchorChapterDirector::GetBeatReadsFlags(FName BeatId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FName>();
	}
	const FEchoAnchorChapterBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ReadsFlags : TArray<FName>();
}

TArray<FName> AEchoAnchorChapterDirector::GetBeatChecklistTriggers(FName BeatId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FName>();
	}
	const FEchoAnchorChapterBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ChecklistTriggers : TArray<FName>();
}

TArray<FString> AEchoAnchorChapterDirector::GetBeatChecklistLabels(FName BeatId) const
{
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapterForBeat(BeatId);
	if (!Spec)
	{
		return TArray<FString>();
	}
	const FEchoAnchorChapterBeatSpec* Beat = Spec->FindBeat(BeatId);
	return Beat ? Beat->ChecklistLabels : TArray<FString>();
}

FName AEchoAnchorChapterDirector::GetReturnChapter()
{
	return FEchoAnchorChapterData::GetReturnChapter();
}

FName AEchoAnchorChapterDirector::GetReturnMap()
{
	return FEchoAnchorChapterData::GetReturnMap();
}

UEchoSaveGame* AEchoAnchorChapterDirector::FindSaveGame() const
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

AEchoGameMode* AEchoAnchorChapterDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

AEchoAnchorDirector* AEchoAnchorChapterDirector::FindAnchorDirector() const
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

bool AEchoAnchorChapterDirector::IsTravelUnlocked() const
{
	// game_state.py handoff_to_anchor: the field rig, or the
	// current chapter in 13b..19/E. The anchor director owns
	// that computation when one is placed (its
	// IsTravelUnlocked is the same rule) — consult it, so
	// the rule lives in exactly one place then. The fallback
	// below is the identical computation, copied verbatim
	// from the anchor director: the field_rig flag, or the
	// game mode's current chapter in the rig-chapter list.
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

int32 AEchoAnchorChapterDirector::GetBeatIndexFromSave(const FEchoAnchorChapterSpec& Spec) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return -1;
	}
	// anchors_beats.next_beat: the first beat of the chapter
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

void AEchoAnchorChapterDirector::ApplyBeatEffect(FName BeatId, UEchoSaveGame* Save)
{
	if (!Save)
	{
		return;
	}
	const FEchoAnchorChapterBeatEffect* Effect = FEchoAnchorChapterData::FindBeatEffect(BeatId);
	if (!Effect)
	{
		return;
	}
	// anchors_runtime._complete's BEAT_EFFECTS step, in the
	// Python's order: fixed point, then micro-ripple, then
	// flag.
	if (!Effect->FixedPoint.IsNone())
	{
		// time_travel.py touch_fixed_point: always snaps back
		// — +25 headache and the message. The beat still
		// completes and the chapter continues: the Python
		// never teleports the player out of the chapter, so
		// the time-travel manager's fixed-point call (which
		// returns the player to the last stable anchor and
		// fires the paradox snap-back event) is deliberately
		// NOT used here. The cost is the anchor director's
		// ParadoxHeadache when one is placed, 25.0 otherwise.
		AEchoAnchorDirector* AnchorDirector = FindAnchorDirector();
		const float Cost = AnchorDirector ? AnchorDirector->ParadoxHeadache : 25.0f;
		Save->AddHeadache(Cost);
		// The headache shown is the meter AFTER the spike, so
		// the spike lands before the message is read — the
		// same order as the anchor director's own message.
		FString Message;
		if (AnchorDirector)
		{
			Message = AnchorDirector->GetFixedPointMessage(Effect->FixedPoint).ToString();
		}
		else
		{
			Message = FString::Printf(TEXT("PARADOX SNAP-BACK: %s is a fixed point. The timeline throws you out. Headache +25 (now %.0f)."),
				*Effect->FixedPoint.ToString(), Save->Headache);
		}
		OnAnchorChapterFixedPointTouched.Broadcast(BeatId, Effect->FixedPoint, Message);
	}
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

void AEchoAnchorChapterDirector::FinishChapter(const FEchoAnchorChapterSpec& Spec)
{
	// The anchor director owns the completion flag
	// (MarkAnchorComplete sets anchor_<chapter>_complete) —
	// best effort here, so with no anchor director placed
	// the flag is simply never written. The flag lands
	// BEFORE the broadcast, so a listener reading the save
	// on OnAnchorChapterCompleted sees the chapter complete.
	if (AEchoAnchorDirector* AnchorDirector = FindAnchorDirector())
	{
		AnchorDirector->MarkAnchorComplete(Spec.ChapterId);
	}
	OnAnchorChapterCompleted.Broadcast(Spec.ChapterId);
	ActiveChapterId = NAME_None;
	BroadcastProgressChanged();
}

bool AEchoAnchorChapterDirector::AdvanceBeatInternal(FName BeatId, bool bReportBeat)
{
	if (ActiveChapterId.IsNone())
	{
		return false;
	}
	const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ActiveChapterId);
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
		// them belong to no anchor chapter at all.
		return false;
	}
	for (int32 Index = 0; Index < BeatIndex; ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec->Beats[Index].BeatId))
		{
			if (bReportBeat)
			{
				UE_LOG(LogTemp, Warning,
					TEXT("AEchoAnchorChapterDirector: beat '%s' is not the current beat of chapter '%s' (an earlier beat is still open)."),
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
				TEXT("AEchoAnchorChapterDirector: beat '%s' is already complete — cannot advance chapter '%s' on it again."),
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
	// BEAT_EFFECTS (anchors_runtime._complete does), so the
	// notify path must apply it here, and the apply is
	// idempotent (a ripple already done changes nothing, a
	// flag Add is a set add, and the fixed-point +25 lands
	// once because the beat completes once — the report path
	// refuses an already-complete beat above).
	ApplyBeatEffect(BeatId, Save);
	if (bReportBeat)
	{
		// anchors_runtime._complete: complete_beat first,
		// then the next beat — or the chapter, when the chain
		// is finished. The report marks the beat on the save
		// and fires the autosave check (ECHO-CODE-21/22). The
		// nested NotifyBeatCompleted this triggers (the game
		// mode forwards every completed beat here) is skipped
		// via bReportingBeat — the broadcast and finish check
		// below are the ones that count, exactly once. Note
		// the effect above already applied BEFORE the report:
		// the finish check below must see the ripple flag set,
		// the way _complete applies the effect before
		// advancing to the next beat.
		bReportingBeat = true;
		ReportBeatCompleted(BeatId);
		bReportingBeat = false;
	}
	OnAnchorChapterBeatCompleted.Broadcast(ActiveChapterId, BeatId);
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

void AEchoAnchorChapterDirector::ResumeStartedChapter()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	// The first chapter with at least one beat complete and
	// at least one still open — in A2..A4 order. A fresh
	// save resumes nothing; level code calls EnterChapter.
	for (const FName& ChapterId : FEchoAnchorChapterData::GetChapterOrder())
	{
		const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ChapterId);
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

void AEchoAnchorChapterDirector::BroadcastProgressChanged()
{
	int32 BeatIndex = -1;
	int32 BeatCount = 0;
	if (!ActiveChapterId.IsNone())
	{
		const FEchoAnchorChapterSpec* Spec = FEchoAnchorChapterData::FindChapter(ActiveChapterId);
		if (Spec)
		{
			BeatIndex = GetBeatIndexFromSave(*Spec);
			BeatCount = Spec->Beats.Num();
		}
	}
	OnAnchorChapterProgressChanged.Broadcast(ActiveChapterId, BeatIndex, BeatCount);
}

void AEchoAnchorChapterDirector::ReportBeatCompleted(FName BeatId) const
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
