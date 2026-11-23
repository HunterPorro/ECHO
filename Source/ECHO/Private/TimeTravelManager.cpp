// Time-travel manager — implementation.

#include "TimeTravelManager.h"
#include "EchoAnchorDirector.h"
#include "EchoGameMode.h"
#include "EchoLevelLoader.h"
#include "EchoRippleErasureData.h"
#include "EchoSaveGame.h"
#include "Engine/World.h"

ATimeTravelManager::ATimeTravelManager()
{
	PrimaryActorTick.bCanEverTick = false;

	// The level loader (ECHO-CODE-12): a UObject this manager
	// owns, so it exists before any level's BeginPlay runs.
	LevelLoader = CreateDefaultSubobject<UEchoLevelLoader>(TEXT("LevelLoader"));
}

AEchoGameMode* ATimeTravelManager::GetEchoGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

AEchoAnchorDirector* ATimeTravelManager::GetAnchorDirector() const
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

TArray<FName> ATimeTravelManager::ErasedQuestsForShift(ETimelineState ToState) const
{
	return FEchoTimelineData::GetErasedQuestsForState(ToState);
}

TArray<FName> ATimeTravelManager::ErasedConversationsForShift(ETimelineState FromState, ETimelineState ToState) const
{
	TArray<FName> Erased;
	AEchoGameMode* GameMode = GetEchoGameMode();
	UEchoSaveGame* Save = GameMode ? GameMode->CurrentSave : nullptr;
	if (!Save)
	{
		return Erased;
	}
	// The raw table list for this ripple (generated from
	// hub_life.py hub_erased_on_ripple — available in the
	// state left, not in the state landed in).
	for (const FName& ConversationId : FEchoRippleErasureData::GetErasedConversationsForRipple(FromState, ToState))
	{
		// Already talked: the Python talked filter
		// (game_state.advance_timeline passes the save's
		// talked_* flags in). A talked conversation
		// survived the ripple — the player had it — so it
		// is never erased.
		const FName TalkedFlag(*FString::Printf(TEXT("talked_%s"), *ConversationId.ToString()));
		if (Save->Flags.Contains(TalkedFlag))
		{
			continue;
		}
		// Already in the ErasedLog: the game_state.py
		// dedupe-by-id rule. A hub conversation is
		// available in exactly one state, so the table
		// can only return it on the one ripple out of
		// that state — this is belt-and-braces, not a
		// behaviour change — but the rule is the same
		// one the quest director applies for quests, so
		// it lives here too instead of relying on it.
		bool bAlreadyLogged = false;
		for (const FEchoErasedEntry& Entry : Save->ErasedLog)
		{
			if (Entry.QuestId == ConversationId)
			{
				bAlreadyLogged = true;
				break;
			}
		}
		if (bAlreadyLogged)
		{
			continue;
		}
		Erased.Add(ConversationId);
	}
	return Erased;
}

ETimelineShiftResult ATimeTravelManager::CanShiftTo(ETimelineState TargetState) const
{
	FName MissingBeat;
	return CheckShift(TargetState, MissingBeat);
}

FText ATimeTravelManager::GetShiftBlockReason(ETimelineState TargetState) const
{
	FName MissingBeat;
	const ETimelineShiftResult Result = CheckShift(TargetState, MissingBeat);

	switch (Result)
	{
	case ETimelineShiftResult::Success:
		return FText::GetEmpty();
	case ETimelineShiftResult::UnknownState:
		return FText::FromString(TEXT("That timeline does not exist."));
	case ETimelineShiftResult::SameState:
		return FText::FromString(TEXT("You are already in that timeline."));
	case ETimelineShiftResult::NotForward:
		return FText::FromString(TEXT("Time only moves forward. The past stays past."));
	case ETimelineShiftResult::BeatGate:
		// MissingBeat is the first unmet requirement, in table order.
		return FText::Format(
			NSLOCTEXT("ECHO", "ShiftBlockedBeat", "The timeline is not ready yet — finish {0} first."),
			FText::FromName(MissingBeat));
	case ETimelineShiftResult::FarTrustGate:
	{
		AEchoGameMode* GameMode = GetEchoGameMode();
		const int32 Trust = (GameMode && GameMode->CurrentSave) ? GameMode->CurrentSave->GetFarTrust() : 0;
		return FText::Format(
			NSLOCTEXT("ECHO", "ShiftBlockedTrust", "The F.A.R. does not trust you enough yet — trust {0} of {1}. Help them first."),
			FText::AsNumber(Trust),
			FText::AsNumber(FEchoTimelineData::GetFarTrustThreshold()));
	}
	case ETimelineShiftResult::ChapterGate:
	{
		const FName RequiredChapter = FEchoTimelineData::GetRequiredChapterForState(TargetState);
		return FText::Format(
			NSLOCTEXT("ECHO", "ShiftBlockedChapter", "Not yet — the story reaches that timeline in chapter {0}."),
			FText::FromName(RequiredChapter));
	}
	case ETimelineShiftResult::NoGameMode:
	default:
		return FText::FromString(TEXT("No save loaded."));
	}
}

ETimelineShiftResult ATimeTravelManager::CheckShift(ETimelineState TargetState, FName& OutMissingBeat) const
{
	OutMissingBeat = NAME_None;

	if (TargetState == ETimelineState::Invalid)
	{
		return ETimelineShiftResult::UnknownState;
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	if (!GameMode || !GameMode->CurrentSave)
	{
		return ETimelineShiftResult::NoGameMode;
	}

	const ETimelineState CurrentState = GameMode->GetTimelineState();
	if (TargetState == CurrentState)
	{
		return ETimelineShiftResult::SameState;
	}

	// Rule 2: forward only, in the story order.
	if (FEchoTimelineData::GetStateIndex(TargetState) <= FEchoTimelineData::GetStateIndex(CurrentState))
	{
		return ETimelineShiftResult::NotForward;
	}

	// Rules 3–5: the state gates (shared with the anchor jump).
	return CheckStateGates(TargetState, OutMissingBeat);
}

ETimelineShiftResult ATimeTravelManager::CheckStateGates(ETimelineState TargetState, FName& OutMissingBeat) const
{
	OutMissingBeat = NAME_None;

	AEchoGameMode* GameMode = GetEchoGameMode();
	if (!GameMode || !GameMode->CurrentSave)
	{
		return ETimelineShiftResult::NoGameMode;
	}

	// Rule 3: the beat-level gate. Every required beat must already
	// be in the save's CompletedBeats. The first missing beat, in
	// table order, is the one the reason names.
	for (const FName& RequiredBeat : FEchoTimelineData::GetBeatRequirementsForState(TargetState))
	{
		if (!GameMode->CurrentSave->CompletedBeats.Contains(RequiredBeat))
		{
			OutMissingBeat = RequiredBeat;
			return ETimelineShiftResult::BeatGate;
		}
	}

	// Rule 4: the FAR-trust gate (S3a only).
	if (FEchoTimelineData::StateRequiresFarTrust(TargetState) &&
		!GameMode->CurrentSave->CanEnterS3a())
	{
		return ETimelineShiftResult::FarTrustGate;
	}

	// Rule 5: the chapter gate for the target state.
	const FName RequiredChapter = FEchoTimelineData::GetRequiredChapterForState(TargetState);
	if (!RequiredChapter.IsNone() &&
		!FEchoTimelineData::HasReachedChapter(GameMode->GetCurrentChapter(), RequiredChapter))
	{
		return ETimelineShiftResult::ChapterGate;
	}

	return ETimelineShiftResult::Success;
}

bool ATimeTravelManager::RequestTimelineShift(ETimelineState TargetState, FName SourceBeat)
{
	ETimelineShiftResult Result = CanShiftTo(TargetState);
	if (Result != ETimelineShiftResult::Success)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: timeline shift to %s refused (%d: %s). Source beat: %s"),
			*FEchoTimelineData::StateToString(TargetState),
			static_cast<int32>(Result),
			*GetShiftBlockReason(TargetState).ToString(),
			*SourceBeat.ToString());
		return false;
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	UEchoSaveGame* Save = GameMode ? GameMode->CurrentSave : nullptr;
	if (!Save)
	{
		return false;
	}

	const ETimelineState FromState = GameMode->GetTimelineState();

	// Record the ripple: erased quests go on the save's Erased log
	// (game_state.py erased_log), exactly like WorldState.advance().
	LastErasedQuests = ErasedQuestsForShift(TargetState);
	for (const FName& QuestId : LastErasedQuests)
	{
		FEchoErasedEntry Entry;
		Entry.QuestId = QuestId;
		Entry.FromState = FromState;
		Entry.ToState = TargetState;
		Save->ErasedLog.Add(Entry);
	}

	// And the hub conversations the same ripple kills
	// (ECHO-CODE-40: game_state.advance_timeline calls
	// hub_life.hub_erased_on_ripple and writes its result into
	// the SAME Erased log, in the same (id, from, to) shape —
	// so the entry is the same FEchoErasedEntry, with the
	// conversation id in its QuestId field, not a second entry
	// shape). The list is already filtered (not-yet-talked,
	// not-already-logged) by ErasedConversationsForShift, so
	// this loop is the same shape as the quest loop above.
	// Only the 12 hub conversations can ever land here — the
	// other 70 conversations expire by the conversations_for
	// rule but are never written to the log by the Python
	// directors, so they are never written here either. An
	// anchor jump writes nothing: a jump is a side visit,
	// and the macro state moves only through this function.
	LastErasedConversations = ErasedConversationsForShift(FromState, TargetState);
	for (const FName& ConversationId : LastErasedConversations)
	{
		FEchoErasedEntry Entry;
		Entry.QuestId = ConversationId;
		Entry.FromState = FromState;
		Entry.ToState = TargetState;
		Save->ErasedLog.Add(Entry);
	}

	// The shift hurts: headache rises (shared meter, clamped 0..100).
	Save->AddHeadache(HeadachePerShift);

	GameMode->ApplyTimelineState(TargetState);

	UE_LOG(LogTemp, Log, TEXT("ECHO: timeline shifted %s -> %s (source beat %s, %d quest(s) and %d conversation(s) erased)."),
		*FEchoTimelineData::StateToString(FromState),
		*FEchoTimelineData::StateToString(TargetState),
		*SourceBeat.ToString(),
		LastErasedQuests.Num(),
		LastErasedConversations.Num());

	OnTimelineShifted.Broadcast(FromState, TargetState);

	// The beat that triggered the shift is complete on the
	// save too (ECHO-CODE-22): the game mode marks it and
	// fires the autosave check for it. The director that
	// called the shift already completed the beat through its
	// own path, so this is a re-mark (a TSet add) plus the
	// autosave trigger — the shift itself lands in the
	// autosave slot when the source beat is a checkpoint
	// (e.g. B12, J17.4). NAME_None when the caller gave no
	// source beat: nothing to mark, and the shift still
	// stands.
	ReportBeatCompleted(SourceBeat);
	return true;
}

void ATimeTravelManager::ReportBeatCompleted(FName BeatId)
{
	if (BeatId.IsNone())
	{
		return;
	}
	if (AEchoGameMode* GameMode = GetEchoGameMode())
	{
		GameMode->OnBeatCompleted(BeatId);
	}
}

// -- Field-rig anchor jump (ECHO-CODE-9) -------------------------------

bool ATimeTravelManager::IsTravelUnlocked() const
{
	// ECHO-CODE-25: when an anchor director is placed, the
	// director owns the rig state — consult it. The fallback
	// below is the identical computation, so a level without a
	// director behaves exactly the same.
	if (AEchoAnchorDirector* Director = GetAnchorDirector())
	{
		return Director->IsTravelUnlocked();
	}

	// time_travel.py travel_unlocked: the "field_rig" flag, or
	// chapter 13b..19/E. The list is copied verbatim — the T4/T5/
	// T6/T7 detour chapters are NOT in it, so a detour chapter
	// alone does not unlock travel.
	AEchoGameMode* GameMode = GetEchoGameMode();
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

TArray<FName> ATimeTravelManager::GetAvailableAnchors() const
{
	// ECHO-CODE-25: when an anchor director is placed, the
	// director owns the availability list — consult it. The
	// fallback below is the identical computation.
	if (AEchoAnchorDirector* Director = GetAnchorDirector())
	{
		return Director->GetAvailableAnchors();
	}

	TArray<FName> Available;
	if (!IsTravelUnlocked())
	{
		return Available;
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	const bool bDidJ17 = GameMode && GameMode->CurrentSave &&
		GameMode->CurrentSave->CompletedBeats.Contains(FName(TEXT("J17.4")));

	for (const TPair<FName, FEchoAnchorSpec>& Pair : FEchoAnchorData::GetAnchors())
	{
		// A5 (1989 Miami) is locked until ch. 17 is done
		// (time_travel.py anchors_available: the J17.4 beat).
		// Generalised on UnlockedBy == "17" so the rule lives in
		// the data, not in a hard-coded anchor id.
		if (Pair.Value.UnlockedBy == FName(TEXT("17")) && !bDidJ17)
		{
			continue;
		}
		Available.Add(Pair.Key);
	}
	return Available;
}

EAnchorJumpResult ATimeTravelManager::CanJumpToAnchor(FName AnchorId) const
{
	FName MissingBeat;
	return CheckAnchorJump(AnchorId, MissingBeat);
}

FText ATimeTravelManager::GetJumpBlockReason(FName AnchorId) const
{
	FName MissingBeat;
	const EAnchorJumpResult Result = CheckAnchorJump(AnchorId, MissingBeat);
	const FEchoAnchorSpec* Anchor = FEchoAnchorData::FindAnchor(AnchorId);

	switch (Result)
	{
	case EAnchorJumpResult::Success:
		return FText::GetEmpty();
	case EAnchorJumpResult::UnknownAnchor:
		return FText::FromString(TEXT("That anchor does not exist."));
	case EAnchorJumpResult::NoGameMode:
		return FText::FromString(TEXT("No save loaded."));
	case EAnchorJumpResult::RigNotUnlocked:
		// time_travel.py jump(), verbatim.
		return FText::FromString(TEXT("No field rig yet. The F.A.R. salvages it in ch. 13b — until then, you can only SEE other timelines."));
	case EAnchorJumpResult::Blackout:
		// time_travel.py jump(), verbatim.
		return FText::FromString(TEXT("Headache 100 — blackout. Rest before you travel again."));
	case EAnchorJumpResult::AnchorLocked:
		// time_travel.py jump(): "%s is locked until ch. 17 is done."
		return FText::Format(
			NSLOCTEXT("ECHO", "JumpBlockedLocked", "{0} is locked until ch. 17 is done."),
			FText::FromString(Anchor ? Anchor->Name : AnchorId.ToString()));
	case EAnchorJumpResult::BeatGate:
		// Same wording as the shift block reason — the HUD shows
		// one line either way, and the gate is the same gate.
		return FText::Format(
			NSLOCTEXT("ECHO", "JumpBlockedBeat", "The timeline is not ready yet — finish {0} first."),
			FText::FromName(MissingBeat));
	case EAnchorJumpResult::FarTrustGate:
	{
		AEchoGameMode* GameMode = GetEchoGameMode();
		const int32 Trust = (GameMode && GameMode->CurrentSave) ? GameMode->CurrentSave->GetFarTrust() : 0;
		return FText::Format(
			NSLOCTEXT("ECHO", "JumpBlockedTrust", "The F.A.R. does not trust you enough yet — trust {0} of {1}. Help them first."),
			FText::AsNumber(Trust),
			FText::AsNumber(FEchoTimelineData::GetFarTrustThreshold()));
	}
	case EAnchorJumpResult::ChapterGate:
	{
		// The chapter gate for a jump is the entry state's gate,
		// so the reason names that state's required chapter.
		const ETimelineState EntryState = Anchor ? GetEntryStateForAnchor(*Anchor) : ETimelineState::Invalid;
		const FName RequiredChapter = FEchoTimelineData::GetRequiredChapterForState(EntryState);
		return FText::Format(
			NSLOCTEXT("ECHO", "JumpBlockedChapter", "Not yet — the story reaches that timeline in chapter {0}."),
			FText::FromName(RequiredChapter));
	}
	default:
		return FText::FromString(TEXT("No save loaded."));
	}
}

EAnchorJumpResult ATimeTravelManager::CheckAnchorJump(FName AnchorId, FName& OutMissingBeat) const
{
	OutMissingBeat = NAME_None;

	const FEchoAnchorSpec* Anchor = FEchoAnchorData::FindAnchor(AnchorId);
	if (!Anchor)
	{
		return EAnchorJumpResult::UnknownAnchor;
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	if (!GameMode || !GameMode->CurrentSave)
	{
		return EAnchorJumpResult::NoGameMode;
	}

	// No field rig yet: only Timeline Sight, no travel.
	if (!IsTravelUnlocked())
	{
		return EAnchorJumpResult::RigNotUnlocked;
	}

	// Headache 100 = blackout: the director blocks travel until rest.
	if (GameMode->CurrentSave->Headache >= BlackoutHeadache)
	{
		return EAnchorJumpResult::Blackout;
	}

	// A5 (1989 Miami) is locked until ch. 17 is done — the J17.4
	// beat (time_travel.py anchors_available). When an anchor
	// director is placed (ECHO-CODE-25), the director owns
	// availability: the rig check above already ran, so the
	// only way a known anchor is missing from its available
	// list is the A5 lock. With no director placed, the lock
	// is generalised on UnlockedBy == "17", as in
	// GetAvailableAnchors.
	if (AEchoAnchorDirector* Director = GetAnchorDirector())
	{
		if (!Director->IsAnchorAvailable(AnchorId))
		{
			return EAnchorJumpResult::AnchorLocked;
		}
	}
	else if (Anchor->UnlockedBy == FName(TEXT("17")) &&
		!GameMode->CurrentSave->CompletedBeats.Contains(FName(TEXT("J17.4"))))
	{
		return EAnchorJumpResult::AnchorLocked;
	}

	// The beat-level gates of the anchor's entry state, with the
	// same block reason a refused shift gives. A jump to an anchor
	// in a state the player cannot enter is refused, not snapped:
	// the forward-only rule does NOT apply here — anchors are
	// revisits to earlier eras by design, so only the state gates
	// (beats, trust, chapter) are checked, never the direction.
	const ETimelineState EntryState = GetEntryStateForAnchor(*Anchor);
	if (EntryState != ETimelineState::Invalid)
	{
		const ETimelineShiftResult GateResult = CheckStateGates(EntryState, OutMissingBeat);
		switch (GateResult)
		{
		case ETimelineShiftResult::BeatGate:
			return EAnchorJumpResult::BeatGate;
		case ETimelineShiftResult::FarTrustGate:
			return EAnchorJumpResult::FarTrustGate;
		case ETimelineShiftResult::ChapterGate:
			return EAnchorJumpResult::ChapterGate;
		case ETimelineShiftResult::NoGameMode:
			return EAnchorJumpResult::NoGameMode;
		case ETimelineShiftResult::Success:
		default:
			break;
		}
	}

	return EAnchorJumpResult::Success;
}

ETimelineState ATimeTravelManager::GetEntryStateForAnchor(const FEchoAnchorSpec& Anchor) const
{
	// The anchor's chapter field carries a trailing "+" for
	// "this chapter and after" (e.g. "13b+", "T4+"); the chapter
	// map keys have no "+". Strip it before the lookup.
	FString ChapterString = Anchor.Chapter.ToString();
	if (ChapterString.EndsWith(TEXT("+")))
	{
		ChapterString.LeftChopInline(1);
	}
	const FEchoChapterEntry* Entry = FEchoTimelineData::GetChapterMap().Find(FName(*ChapterString));
	if (!Entry)
	{
		// Not in the chapter map (the R1–R3 rescue chapters):
		// the anchor has no macro state, so no state gate.
		return ETimelineState::Invalid;
	}
	return Entry->EntryState;
}

bool ATimeTravelManager::JumpToAnchor(FName AnchorId)
{
	EAnchorJumpResult Result = CanJumpToAnchor(AnchorId);
	if (Result != EAnchorJumpResult::Success)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: anchor jump to %s refused (%d: %s)."),
			*AnchorId.ToString(),
			static_cast<int32>(Result),
			*GetJumpBlockReason(AnchorId).ToString());
		if (Result == EAnchorJumpResult::Blackout)
		{
			// The HUD listens here for the blackout effect.
			OnAnchorJumpBlackout.Broadcast(AnchorId);
		}
		return false;
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	UEchoSaveGame* Save = GameMode ? GameMode->CurrentSave : nullptr;
	if (!Save)
	{
		return false;
	}

	const FEchoAnchorSpec* Anchor = FEchoAnchorData::FindAnchor(AnchorId);
	const FName FromAnchor = CurrentAnchorId;

	// The anchor left behind becomes the last stable anchor —
	// the snap-back target if the player touches a fixed point
	// in the new anchor.
	LastStableAnchorId = CurrentAnchorId;
	CurrentAnchorId = AnchorId;

	// The jump hurts three times as much as a macro shift:
	// +30 headache (time_travel.py JUMP_HEADACHE), on the same
	// meter the game mode's recovery and Timeline Sight drain.
	Save->AddHeadache(HeadachePerJump);

	// travelled_<anchor> flag (time_travel.py jump). No erased
	// quests, no macro state change: a jump is a side visit,
	// and the macro state moves only through RequestTimelineShift.
	Save->Flags.Add(FName(*FString::Printf(TEXT("travelled_%s"), *AnchorId.ToString())));

	UE_LOG(LogTemp, Log, TEXT("ECHO: anchor jump %s -> %s (%s, %s). Headache +%.0f (now %.0f)."),
		*FromAnchor.ToString(),
		*AnchorId.ToString(),
		Anchor ? *Anchor->Name : TEXT(""),
		Anchor ? *Anchor->Date : TEXT(""),
		HeadachePerJump,
		Save->Headache);

	OnAnchorJumped.Broadcast(FromAnchor, AnchorId);

	// Level loading (ECHO-CODE-12): the jump is recorded, so
	// the loader moves the player into the anchor's map — when
	// the flag is on. Off means the jump succeeds without a
	// load (a test harness). The loader does NOT re-run the
	// gates here: the jump already succeeded and already added
	// +30 headache, so a jump that landed at 100 would refuse
	// its own load as a blackout. A load failure does not undo
	// the jump (the player is in the anchor, just still standing
	// in the old level — the loader logs it).
	if (bLoadLevelOnJump && LevelLoader)
	{
		LevelLoader->LoadMapForAnchor(AnchorId);
	}
	return true;
}

EFixedPointResult ATimeTravelManager::TouchFixedPoint(FName FixedPoint)
{
	// ECHO-CODE-25: when an anchor director is placed, the
	// director owns the fixed-point check and the paradox cost
	// — consult both. The fallback is the identical table and
	// this manager's own ParadoxHeadache, so a level without a
	// director behaves exactly the same.
	AEchoAnchorDirector* Director = GetAnchorDirector();
	const bool bIsFixedPoint = Director
		? Director->IsFixedPoint(FixedPoint)
		: FEchoAnchorData::IsFixedPoint(FixedPoint);
	if (!bIsFixedPoint)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: %s is not a fixed point."), *FixedPoint.ToString());
		return EFixedPointResult::UnknownFixedPoint;
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	UEchoSaveGame* Save = GameMode ? GameMode->CurrentSave : nullptr;
	if (!Save)
	{
		return EFixedPointResult::NoGameMode;
	}

	// Always snaps back (time_travel.py touch_fixed_point): the
	// interference never succeeds. +25 headache, and the player
	// returns to the last stable anchor — NAME_None when there is
	// none, which means the present. The R2 rescue quest bends
	// the khan erasure with Hunter's approval, but that bend
	// lives in the quest, not here: this function still enforces
	// all six fixed points, exactly as the Python does.
	Save->AddHeadache(Director ? Director->ParadoxHeadache : ParadoxHeadache);
	const FName ReturnAnchor = LastStableAnchorId;
	CurrentAnchorId = LastStableAnchorId;

	UE_LOG(LogTemp, Warning, TEXT("ECHO: %s"), *GetFixedPointMessage(FixedPoint).ToString());

	OnParadoxSnapBack.Broadcast(FixedPoint, ReturnAnchor);
	return EFixedPointResult::SnapBack;
}

FText ATimeTravelManager::GetFixedPointMessage(FName FixedPoint) const
{
	// ECHO-CODE-25: when an anchor director is placed, the
	// director owns the snap-back message — consult it. The
	// fallback below is the identical message.
	if (AEchoAnchorDirector* Director = GetAnchorDirector())
	{
		return Director->GetFixedPointMessage(FixedPoint);
	}

	if (!FEchoAnchorData::IsFixedPoint(FixedPoint))
	{
		return FText::GetEmpty();
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	const float Headache = (GameMode && GameMode->CurrentSave) ? GameMode->CurrentSave->Headache : 0.0f;
	// time_travel.py touch_fixed_point, verbatim: the headache
	// shown is the meter AFTER the +25 spike (the caller adds
	// the spike before, or the HUD reads the live meter).
	return FText::Format(
		NSLOCTEXT("ECHO", "FixedPointSnapBack", "PARADOX SNAP-BACK: {0} is a fixed point. The timeline throws you out. Headache +25 (now {1})."),
		FText::FromName(FixedPoint),
		FText::AsNumber(FMath::RoundToInt(Headache)));
}
