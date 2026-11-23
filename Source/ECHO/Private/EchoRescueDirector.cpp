// Rescue director for ECHO (Unreal 5.8) — code sprint 47 (ECHO-CODE-47).
//
// The thin PIE wrapper the QA triage was waiting for (case R-06):
// RescueDirector is pure Python, and there was no Unreal director
// wrapper yet. This class mirrors it beat for beat, reading the
// generated table (Kit/tools/gen_rescue_data.py).

#include "EchoRescueDirector.h"
#include "EchoAnchorDirector.h"
#include "EchoAnchorDirectorData.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "TimeTravelManager.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoRescueDirector::AEchoRescueDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoRescueDirector::BeginPlay()
{
	Super::BeginPlay();
}

bool AEchoRescueDirector::StartQuest(FName QuestId, FString& OutReason)
{
	const FEchoRescueQuestSpec* Quest = FEchoRescueData::FindQuest(QuestId);
	if (!Quest)
	{
		OutReason = FString::Printf(TEXT("unknown rescue quest '%s'"), *QuestId.ToString());
		UE_LOG(LogTemp, Warning, TEXT("ECHO: %s."), *OutReason);
		return false;
	}
	if (!IsTravelUnlocked())
	{
		// rescue_anchors.py RescueDirector.start, verbatim:
		// "rescue quests need the field rig (ch. 13b)".
		OutReason = TEXT("rescue quests need the field rig (ch. 13b)");
		UE_LOG(LogTemp, Warning, TEXT("ECHO: %s."), *OutReason);
		return false;
	}
	if (HasRescued(QuestId))
	{
		OutReason = FString::Printf(TEXT("rescue quest '%s' is already done"), *QuestId.ToString());
		UE_LOG(LogTemp, Warning, TEXT("ECHO: %s."), *OutReason);
		return false;
	}
	if (IsQuestActive())
	{
		// A quest already running is cancelled first (no beats
		// reported), like a dialogue session already open is
		// cancelled first.
		CurrentQuest = NAME_None;
		DoneBeats.Empty();
	}
	CurrentQuest = QuestId;
	DoneBeats.Empty();
	OnRescueStarted.Broadcast(QuestId, Quest->AnchorId);
	return true;
}

FName AEchoRescueDirector::GetNextBeat() const
{
	if (CurrentQuest == NAME_None)
	{
		return NAME_None;
	}
	const TArray<FEchoRescueBeatSpec> Beats = FEchoRescueData::BeatsForQuest(CurrentQuest);
	if (DoneBeats.Num() >= Beats.Num())
	{
		return NAME_None;
	}
	return Beats[DoneBeats.Num()].BeatId;
}

bool AEchoRescueDirector::CompleteBeat(FName BeatId, FString& OutReason)
{
	if (CurrentQuest == NAME_None)
	{
		OutReason = TEXT("no rescue quest is running");
		UE_LOG(LogTemp, Warning, TEXT("ECHO: %s."), *OutReason);
		return false;
	}
	const FName Next = GetNextBeat();
	if (Next == NAME_None)
	{
		OutReason = FString::Printf(TEXT("rescue quest '%s' is already finished"), *CurrentQuest.ToString());
		UE_LOG(LogTemp, Warning, TEXT("ECHO: %s."), *OutReason);
		return false;
	}
	if (BeatId != Next)
	{
		// rescue_anchors.py complete_beat, verbatim:
		// "expected %s next, got %s".
		OutReason = FString::Printf(TEXT("expected %s next, got %s"), *Next.ToString(), *BeatId.ToString());
		UE_LOG(LogTemp, Warning, TEXT("ECHO: %s."), *OutReason);
		return false;
	}
	const FEchoRescueBeatSpec* Beat = FEchoRescueData::FindBeat(BeatId);
	// Report the beat to the game mode (the anchor-chapter /
	// historic director pattern): marked on the save, the
	// autosave check fires for it.
	if (AEchoGameMode* GameMode = FindGameMode())
	{
		GameMode->OnBeatCompleted(BeatId);
	}
	DoneBeats.Add(BeatId);
	OnRescueBeatCompleted.Broadcast(CurrentQuest, BeatId);
	if (DoneBeats.Num() == FEchoRescueData::BeatsForQuest(CurrentQuest).Num())
	{
		OutReason = FinishQuest();
		return true;
	}
	// rescue_anchors.py complete_beat: "Beat done: <on_done>".
	OutReason = Beat ? FString::Printf(TEXT("Beat done: %s"), *Beat->OnDone) : FString();
	return true;
}

bool AEchoRescueDirector::HasRescued(FName QuestId) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	return Save->Flags.Contains(FName(*FString::Printf(TEXT("rescued_%s"), *QuestId.ToString())));
}

TArray<FName> AEchoRescueDirector::GetRescuedQuests() const
{
	TArray<FName> Out;
	for (const FEchoRescueQuestSpec& Quest : FEchoRescueData::GetQuests())
	{
		if (HasRescued(Quest.QuestId))
		{
			Out.Add(Quest.QuestId);
		}
	}
	return Out;
}

FString AEchoRescueDirector::FinishQuest()
{
	const FEchoRescueQuestSpec* Quest = FEchoRescueData::FindQuest(CurrentQuest);
	const FName FinishedQuest = CurrentQuest;
	// The chapter is NOT moved here — the return to 13b is
	// level code's job (game mode SetChapter + the loader).
	CurrentQuest = NAME_None;
	if (!Quest)
	{
		return TEXT("Rescue complete. Back to ch. 13b.");
	}
	UEchoSaveGame* Save = FindSaveGame();
	// The warn flag is set by the dialogue director when the
	// player picks "warn" on R1B.2 / R2B.2 (RecordDialoguePick
	// records the choice's flag — warned_scholar /
	// warned_camp, dialogue.py CHOICE_EFFECTS). R3 has no warn
	// gate (WarnFlag is NAME_None), so its ripple always applies.
	const bool bWarned = Quest->WarnFlag == NAME_None
		|| (Save && Save->Flags.Contains(Quest->WarnFlag));
	FString Message = FString::Printf(TEXT("Rescue complete: %s. "), *Quest->Name);
	FName RippleFlag = NAME_None;
	if (bWarned)
	{
		// The ripple goes through the placed anchor director
		// when there is one (it owns the ripple flags); with
		// no director placed, the same table is read directly
		// so the finish works on a level without one.
		if (AEchoAnchorDirector* AnchorDirector = FindAnchorDirector())
		{
			AnchorDirector->ApplyMicroRipple(Quest->RippleAnchor, Quest->RippleAct);
			Message += AnchorDirector->GetMicroRippleMessage(Quest->RippleAnchor, Quest->RippleAct).ToString();
			Message += TEXT(" ");
			RippleFlag = AnchorDirector->GetMicroRippleFlag(Quest->RippleAnchor, Quest->RippleAct);
		}
		else if (const FEchoMicroRippleSpec* Ripple = FEchoAnchorDirectorData::FindMicroRipple(Quest->RippleAnchor, Quest->RippleAct))
		{
			if (Save)
			{
				const bool bAlreadyDone = Save->Flags.Contains(Ripple->Flag);
				if (!bAlreadyDone)
				{
					Save->Flags.Add(Ripple->Flag);
				}
				// time_travel.py micro_ripple, verbatim:
				// "Micro-ripple: <effect>" for a new ripple,
				// "Already done: <effect>" when its flag is
				// already set.
				Message += bAlreadyDone
					? FString::Printf(TEXT("Already done: %s "), *Ripple->Effect)
					: FString::Printf(TEXT("Micro-ripple: %s "), *Ripple->Effect);
			}
			RippleFlag = Ripple->Flag;
		}
	}
	else
	{
		// rescue_anchors.py _finish, verbatim: the figure
		// lives, but nobody remembers.
		Message += TEXT("The figure lives, but nobody remembers — you never warned them, so no ripple reaches the present. ");
	}
	if (Save)
	{
		Save->Flags.Add(FName(*FString::Printf(TEXT("rescued_%s"), *FinishedQuest.ToString())));
	}
	Message += TEXT("Back to ch. 13b.");
	OnRescueFinished.Broadcast(FinishedQuest, RippleFlag, Message);
	return Message;
}

bool AEchoRescueDirector::IsTravelUnlocked() const
{
	// The placed time-travel manager owns the answer (it
	// consults the anchor director first); with no manager
	// placed, the anchor director; with neither, the
	// identical fallback — time_travel.py travel_unlocked:
	// the "field_rig" flag, or chapter 13b..19/E. The list
	// is copied verbatim, so a Trials detour chapter alone
	// does not unlock travel.
	if (ATimeTravelManager* Manager = FindTimeTravelManager())
	{
		return Manager->IsTravelUnlocked();
	}
	if (AEchoAnchorDirector* Director = FindAnchorDirector())
	{
		return Director->IsTravelUnlocked();
	}
	AEchoGameMode* GameMode = FindGameMode();
	if (!GameMode || !GameMode->CurrentSave)
	{
		return false;
	}
	if (GameMode->CurrentSave->Flags.Contains(FName(TEXT("field_rig"))))
	{
		return true;
	}
	static const TArray<FName> RigChapters = {
		TEXT("13b"), TEXT("13c"), TEXT("14"), TEXT("15"),
		TEXT("16"), TEXT("17"), TEXT("18"), TEXT("19"), TEXT("E")
	};
	return RigChapters.Contains(GameMode->GetCurrentChapter());
}

AEchoGameMode* AEchoRescueDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

UEchoSaveGame* AEchoRescueDirector::FindSaveGame() const
{
	if (AEchoGameMode* GameMode = FindGameMode())
	{
		return GameMode->CurrentSave;
	}
	return nullptr;
}

AEchoAnchorDirector* AEchoRescueDirector::FindAnchorDirector() const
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

ATimeTravelManager* AEchoRescueDirector::FindTimeTravelManager() const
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
