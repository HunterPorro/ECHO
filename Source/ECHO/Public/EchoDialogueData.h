// Dialogue data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_dialogue_data.py
// The Python directors are the source of truth (dialogue.py
// DIALOGUE tables across the ten beat modules, the speaker map
// in accessibility.py, TIMED_SECONDS + CHOICE_EFFECTS in
// dialogue.py, and the VO line ids in audio.py vo_lines() —
// 258 beats, 520 choices). This file mirrors every dialogue
// beat, so the C++ dialogue director (code sprint 23) reads the
// same choices the offline validators check. Plain member
// assignment is used throughout, not aggregate initialisation,
// so nothing here depends on USTRUCT aggregate rules.
//
// The choice ids follow dialogue.py normalize_choices: the tag
// when the tags are unique, "<beat>.<n>" when they are not
// (both P05 options are "tender"). The VO line id for a choice
// is "<beat>.<index>" (audio.py vo_lines), 1-based — it is not
// stored here, the spec computes it, so the id can never drift
// from the choice index.

#pragma once

#include "CoreMinimal.h"
#include "EchoDialogueData.generated.h"

// One dialogue option (dialogue.py normalize_choices + the
// effect for it, dialogue.py CHOICE_EFFECTS). A USTRUCT, so
// the HUD and the WBP_DialogueChoice widget can read the
// offered list straight off the director.
USTRUCT(BlueprintType)
struct FEchoDialogueChoice
{
	GENERATED_BODY()

	// Choice id — the tag when the beat's tags are unique,
	// "<beat>.<n>" when they are not. This is what the save
	// records (dialogue.py record_choice records the id).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FName ChoiceId;

	// Option tag, e.g. "ambush" / "sabotage" (the convoy
	// branch) or "tender" (a tone-only intro pick). The
	// effect lookup is by tag, not by id.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FName Tag;

	// The line as printed on screen (the option text).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FString Text;

	// The line the game shows back after the pick.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FString Response;

	// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
	// or NAME_None for a tone-only pick with no effect.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FName Flag;

	// The followup line the director prints with the effect
	// ("FAR: the supplies are ours. ..."), or empty when
	// the pick has no effect entry.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FString Followup;

	// 1-based position in the beat's list, as printed
	// ("1. ...", "2. ..."). The VO line id for this choice
	// is "<beat>.<index>" (audio.py vo_lines).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	int32 ChoiceIndex = 0;
};

// One dialogue beat: the speaker, the timer, and the options
// (dialogue.py DIALOGUE entry + accessibility.py SPEAKERS).
USTRUCT(BlueprintType)
struct FEchoDialogueSpec
{
	GENERATED_BODY()

	// Beat id, e.g. "P02", "Q_FAR_CONVOY.B2", "J13.3".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FName BeatId;

	// Who is speaking (accessibility.py SPEAKERS, else the
	// per-module default: Rivers for intro / trials / rivers,
	// FAR for quests, Josh for josh / anchors / historic /
	// epilogue). The name is always printed with the line —
	// colour is never the only way to tell who is speaking.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FString Speaker;

	// Seconds to pick before the default fires
	// (dialogue.py TIMED_SECONDS), or 0 when the beat is
	// untimed — the player gets as long as they need. The
	// five timed beats are P02 (10 s), T03 (15 s), T3B.7,
	// J13.3, and JE.2 (10 s each). The director scales this
	// by difficulty (accessibility.py effective_timed_seconds:
	// Story 1.5x, Hard 0.75x, never below 5 s).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	float TimedSeconds = 0.0f;

	// The options, in the order the director prints them.
	// The full list — the director filters the trust-gated
	// ones out at open time (available_choices), so this
	// table never hides an option on its own.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	TArray<FEchoDialogueChoice> Choices;

	// The VO line id for a 1-based choice index
	// (audio.py vo_lines: "<beat>.<index>"). NAME_None
	// when the index is out of range. The line id is the
	// hook, not the audio: no VO has been recorded yet, so
	// the audio director broadcasts the id and plays the
	// sound only once one is assigned.
	FName GetVoLineId(int32 InChoiceIndex) const
	{
		if (InChoiceIndex < 1 || InChoiceIndex > Choices.Num())
		{
			return NAME_None;
		}
		return FName(*FString::Printf(TEXT("%s.%d"), *BeatId.ToString(), InChoiceIndex));
	}
};

// Static access to the generated dialogue table.
struct FEchoDialogueData
{
	// All 258 dialogue beats, keyed by beat id.
	static const TMap<FName, FEchoDialogueSpec>& GetDialogues();

	// One dialogue spec, or nullptr when the beat has no dialogue.
	static const FEchoDialogueSpec* FindDialogue(FName BeatId);

	// One choice of one beat, or nullptr when the beat or the
	// choice id is unknown. The id is the normalised choice
	// id (tag, or "<beat>.<n>").
	static const FEchoDialogueChoice* FindChoice(FName BeatId, FName ChoiceId);

private:
	// Builder for the table above (plain member assignment).
	static TMap<FName, FEchoDialogueSpec> BuildDialogues();
};
