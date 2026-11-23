// Epilogue data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_epilogue_data.py
// Mirrors the Python directors: 6 beats, 6 triggers, 2 dialogue options, 2 face variants, 40 library lines, 6 anchor lines, 40 historic-save flags
// (epilogue.py EPILOGUE_BEATS / TRIGGERS / DIALOGUE /
// FACE_VARIANTS / LIBRARY_LINES / ANCHOR_LIBRARY_LINES /
// HISTORIC_SAVE_FLAGS, dialogue.py normalize_choices,
// time_travel.py MICRO_RIPPLES, game_state.py
// CHAPTER_MAP, josh_beats.py MAP_BOUNDS).

#include "EchoEpilogueData.h"

FName FEchoEpilogueData::GetWalkChapterId()
{
	return FName(TEXT("E"));
}

FName FEchoEpilogueData::GetWalkMap()
{
	return FName(TEXT("L_Josh_Riverside"));
}

ETimelineState FEchoEpilogueData::GetWalkEntryState()
{
	return ETimelineState::S5;
}

FName FEchoEpilogueData::GetGateBeatId()
{
	return FName(TEXT("JE.3"));
}

FName FEchoEpilogueData::GetFinalBeatId()
{
	return FName(TEXT("JE.9"));
}

FName FEchoEpilogueData::GetFinalRippleBeatId()
{
	return FName(TEXT("J19.4"));
}

FName FEchoEpilogueData::GetFinalRippleFlag()
{
	return FName(TEXT("final_ripple_unresolved"));
}

const TArray<FEchoEpilogueBeatSpec>& FEchoEpilogueData::GetBeats()
{
	static TArray<FEchoEpilogueBeatSpec> Beats = BuildBeats();
	return Beats;
}

const TArray<FName>& FEchoEpilogueData::GetBeatOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("JE.4")),
		FName(TEXT("JE.5")),
		FName(TEXT("JE.6")),
		FName(TEXT("JE.7")),
		FName(TEXT("JE.8")),
		FName(TEXT("JE.9")),
	};
	return Order;
}

const FEchoEpilogueBeatSpec* FEchoEpilogueData::FindBeat(FName BeatId)
{
	for (const FEchoEpilogueBeatSpec& Beat : GetBeats())
	{
		if (Beat.BeatId == BeatId)
		{
			return &Beat;
		}
	}
	return nullptr;
}

int32 FEchoEpilogueData::GetBeatIndex(FName BeatId)
{
	return GetBeatOrder().Find(BeatId);
}

bool FEchoEpilogueData::IsEpilogueBeat(FName BeatId)
{
	return FindBeat(BeatId) != nullptr;
}

const TArray<FEchoEpilogueDialogueOption>& FEchoEpilogueData::GetDialogueOptions()
{
	static TArray<FEchoEpilogueDialogueOption> Options = BuildDialogueOptions();
	return Options;
}

const FEchoEpilogueDialogueOption* FEchoEpilogueData::FindDialogueOption(FName BeatId, FName Tag)
{
	for (const FEchoEpilogueDialogueOption& Option : GetDialogueOptions())
	{
		if (Option.BeatId == BeatId && Option.Tag == Tag)
		{
			return &Option;
		}
	}
	return nullptr;
}

TArray<FName> FEchoEpilogueData::GetDialogueTags(FName BeatId)
{
	TArray<FName> Tags;
	for (const FEchoEpilogueDialogueOption& Option : GetDialogueOptions())
	{
		if (Option.BeatId == BeatId)
		{
			Tags.Add(Option.Tag);
		}
	}
	return Tags;
}

const TArray<FEchoEpilogueFaceVariant>& FEchoEpilogueData::GetFaceVariants()
{
	static TArray<FEchoEpilogueFaceVariant> Variants = BuildFaceVariants();
	return Variants;
}

const FEchoEpilogueFaceVariant* FEchoEpilogueData::FindFaceVariant(FName Flag)
{
	for (const FEchoEpilogueFaceVariant& Variant : GetFaceVariants())
	{
		if (Variant.Flag == Flag)
		{
			return &Variant;
		}
	}
	return nullptr;
}

const FEchoEpilogueFaceVariant* FEchoEpilogueData::GetDefaultFaceVariant()
{
	return FindFaceVariant(NAME_None);
}

const TArray<FEchoEpilogueLibraryLine>& FEchoEpilogueData::GetLibraryLines()
{
	static TArray<FEchoEpilogueLibraryLine> Lines = BuildLibraryLines();
	return Lines;
}

const TArray<FEchoEpilogueLibraryLine>& FEchoEpilogueData::GetAnchorLibraryLines()
{
	static TArray<FEchoEpilogueLibraryLine> Lines = BuildAnchorLibraryLines();
	return Lines;
}

const TArray<FName>& FEchoEpilogueData::GetHistoricSaveFlags()
{
	static const TArray<FName> Flags = {
		FName(TEXT("saved_cai_lun")),
		FName(TEXT("saved_lorenzo")),
		FName(TEXT("saved_ryoma")),
		FName(TEXT("saved_imhotep")),
		FName(TEXT("saved_archimedes")),
		FName(TEXT("saved_hypatia")),
		FName(TEXT("saved_leonardo")),
		FName(TEXT("saved_ada")),
		FName(TEXT("saved_curie")),
		FName(TEXT("saved_turing")),
		FName(TEXT("saved_gutenberg")),
		FName(TEXT("saved_galileo")),
		FName(TEXT("saved_nightingale")),
		FName(TEXT("saved_parks")),
		FName(TEXT("saved_johnson")),
		FName(TEXT("saved_kepler")),
		FName(TEXT("saved_anning")),
		FName(TEXT("saved_darwin")),
		FName(TEXT("saved_newton")),
		FName(TEXT("saved_tubman")),
		FName(TEXT("saved_copernicus")),
		FName(TEXT("saved_mendel")),
		FName(TEXT("saved_pasteur")),
		FName(TEXT("saved_goodall")),
		FName(TEXT("saved_carson")),
		FName(TEXT("saved_euclid")),
		FName(TEXT("saved_pythagoras")),
		FName(TEXT("saved_fleming")),
		FName(TEXT("saved_salk")),
		FName(TEXT("saved_franklin")),
		FName(TEXT("saved_bell")),
		FName(TEXT("saved_edison")),
		FName(TEXT("saved_wrights")),
		FName(TEXT("saved_earhart")),
		FName(TEXT("saved_armstrong")),
		FName(TEXT("saved_tesla")),
		FName(TEXT("saved_babbage")),
		FName(TEXT("saved_hopper")),
		FName(TEXT("saved_braille")),
		FName(TEXT("saved_ride")),
	};
	return Flags;
}

TArray<FEchoEpilogueBeatSpec> FEchoEpilogueData::BuildBeats()
{
	TArray<FEchoEpilogueBeatSpec> Beats;
	{
		FEchoEpilogueBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.4"));
		Beat.Name = FString(TEXT("The Bodega, Restored"));
		Beat.Objective = FString(TEXT("Walk to the bodega. The bell over the door still rings."));
		Beat.Trigger = FName(TEXT("TRG_EP_Bodega"));
		Beat.Mechanic = FString(TEXT("objective"));
		Beat.Map = FName(TEXT("L_Josh_Riverside"));
		Beat.OnStart = FString(TEXT("The bodega stands. The same bell. The same smell of coffee and bread."));
		Beat.OnDone = FString(TEXT("Dad is behind the counter. He looks up. 'You look like you have been gone for years.'"));
		Beat.CheckpointLocation = FVector(-2000.0, 0.0, 120.0);
		Beat.CheckpointYaw = 0.0f;
		Beats.Add(Beat);
	}
	{
		FEchoEpilogueBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.5"));
		Beat.Name = FString(TEXT("The Library Remembers"));
		Beat.Objective = FString(TEXT("Walk to the library. What you saved is on the shelves now."));
		Beat.Trigger = FName(TEXT("TRG_EP_Library"));
		Beat.Mechanic = FString(TEXT("objective"));
		Beat.Map = FName(TEXT("L_Josh_Riverside"));
		Beat.OnStart = FString(TEXT("The library's oldest paper is dated 105 CE. A circle diagram hangs by the door."));
		Beat.OnDone = FString(TEXT("What you saved is not a secret here. It is a shelf. It is a room. It is a wing."));
		Beat.CheckpointLocation = FVector(-1000.0, 800.0, 120.0);
		Beat.CheckpointYaw = 0.0f;
		Beat.ReadsFlags.Add(FName(TEXT("saved_cai_lun")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_lorenzo")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_ryoma")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_imhotep")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_archimedes")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_hypatia")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_leonardo")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_ada")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_curie")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_turing")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_gutenberg")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_galileo")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_nightingale")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_parks")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_johnson")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_kepler")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_anning")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_darwin")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_newton")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_tubman")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_copernicus")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_mendel")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_pasteur")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_goodall")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_carson")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_euclid")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_pythagoras")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_fleming")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_salk")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_franklin")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_bell")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_edison")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_wrights")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_earhart")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_armstrong")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_tesla")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_babbage")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_hopper")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_braille")));
		Beat.ReadsFlags.Add(FName(TEXT("saved_ride")));
		Beats.Add(Beat);
	}
	{
		FEchoEpilogueBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.6"));
		Beat.Name = FString(TEXT("The Wall Comes Down"));
		Beat.Objective = FString(TEXT("Walk to where the Rivers Industries wall stood."));
		Beat.Trigger = FName(TEXT("TRG_EP_Wall"));
		Beat.Mechanic = FString(TEXT("objective"));
		Beat.Map = FName(TEXT("L_Josh_Riverside"));
		Beat.OnStart = FString(TEXT("The wall is coming down, piece by piece. People are taking the pieces home."));
		Beat.OnDone = FString(TEXT("No floodlights. No checkpoints. Just a street, and people walking down it."));
		Beat.CheckpointLocation = FVector(0.0, -1500.0, 120.0);
		Beat.CheckpointYaw = 0.0f;
		Beats.Add(Beat);
	}
	{
		FEchoEpilogueBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.7"));
		Beat.Name = FString(TEXT("The Memorial"));
		Beat.Objective = FString(TEXT("Walk to the FAR memorial. Read the names."));
		Beat.Trigger = FName(TEXT("TRG_EP_Memorial"));
		Beat.Mechanic = FString(TEXT("objective"));
		Beat.Map = FName(TEXT("L_Josh_Riverside"));
		Beat.OnStart = FString(TEXT("The memorial lists the names of the people the war took \u2014 and the worlds it erased."));
		Beat.OnDone = FString(TEXT("Some names you know. Some you only know from the Erased page. All of them are here."));
		Beat.CheckpointLocation = FVector(1000.0, 1000.0, 120.0);
		Beat.CheckpointYaw = 0.0f;
		Beats.Add(Beat);
	}
	{
		FEchoEpilogueBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.8"));
		Beat.Name = FString(TEXT("The Known Face"));
		Beat.Objective = FString(TEXT("A stranger stops you on the street. Do they know your face?"));
		Beat.Trigger = FName(TEXT("TRG_EP_Face"));
		Beat.Mechanic = FString(TEXT("dialogue"));
		Beat.Map = FName(TEXT("L_Josh_Riverside"));
		Beat.OnStart = FString(TEXT("A stranger stops you. They look at you for a long time."));
		Beat.OnDone = FString(TEXT("It depends on what you did in the past \u2014 and whether the Squad saw you do it."));
		Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
		Beat.CheckpointYaw = 0.0f;
		Beat.ReadsFlags.Add(FName(TEXT("squad_knows_josh")));
		Beats.Add(Beat);
	}
	{
		FEchoEpilogueBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.9"));
		Beat.Name = FString(TEXT("The Unveiling, Again"));
		Beat.Objective = FString(TEXT("Ten years later: the Joshua Industries gala. The same speech."));
		Beat.Trigger = FName(TEXT("TRG_EP_Gala"));
		Beat.Mechanic = FString(TEXT("objective"));
		Beat.Map = FName(TEXT("L_Josh_Riverside"));
		Beat.OnStart = FString(TEXT("The gala hall, again. The same podium. The same words. Yours now."));
		Beat.OnDone = FString(TEXT("Three million orders. The Echo, unveiled \u2014 at Joshua Industries. THE END."));
		Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
		Beat.CheckpointYaw = 0.0f;
		Beats.Add(Beat);
	}
	return Beats;
}

TArray<FEchoEpilogueDialogueOption> FEchoEpilogueData::BuildDialogueOptions()
{
	TArray<FEchoEpilogueDialogueOption> Options;
	{
		FEchoEpilogueDialogueOption Option;
		Option.BeatId = FName(TEXT("JE.8"));
		Option.Tag = FName(TEXT("say_hello"));
		Option.Line = FString(TEXT("Say hello. You are not hiding anymore."));
		Option.Response = FString(TEXT("'I know you,' they say. 'You were there. In the past. I remember the face.'"));
		Options.Add(Option);
	}
	{
		FEchoEpilogueDialogueOption Option;
		Option.BeatId = FName(TEXT("JE.8"));
		Option.Tag = FName(TEXT("keep_walking"));
		Option.Line = FString(TEXT("Keep walking. Some faces are better left unknown."));
		Option.Response = FString(TEXT("You keep walking. The stranger watches you go, and says nothing."));
		Options.Add(Option);
	}
	return Options;
}

TArray<FEchoEpilogueFaceVariant> FEchoEpilogueData::BuildFaceVariants()
{
	TArray<FEchoEpilogueFaceVariant> Variants;
	{
		FEchoEpilogueFaceVariant Variant;
		Variant.Flag = FName(TEXT("squad_knows_josh"));
		Variant.Line = FString(TEXT("The stranger's eyes widen. 'I saw you. In Luoyang. In Florence. You were there.'"));
		Variants.Add(Variant);
	}
	{
		FEchoEpilogueFaceVariant Variant;
		Variant.Flag = NAME_None;
		Variant.Line = FString(TEXT("The stranger squints, then shakes their head. 'Sorry. You just look familiar.'"));
		Variants.Add(Variant);
	}
	return Variants;
}

TArray<FEchoEpilogueLibraryLine> FEchoEpilogueData::BuildLibraryLines()
{
	TArray<FEchoEpilogueLibraryLine> Lines;
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_cai_lun"));
		Line.Line = FString(TEXT("The oldest paper in the library is dated 105 CE. It is damp, and it is real."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_lorenzo"));
		Line.Line = FString(TEXT("The Medici wing is full of paintings that were never burned."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_ryoma"));
		Line.Line = FString(TEXT("A letter in the archive, half-written, in Ryoma's hand \u2014 finished, this time."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_imhotep"));
		Line.Line = FString(TEXT("The pyramid plan is in the museum. Four thousand years old, and it starts with a step."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_archimedes"));
		Line.Line = FString(TEXT("A circle diagram hangs by the door. The sand never got disturbed."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_hypatia"));
		Line.Line = FString(TEXT("A commentary on Euclid sits on the shelf \u2014 a book that was burned, twice, and is here anyway."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_leonardo"));
		Line.Line = FString(TEXT("A sketchbook page hangs in the museum \u2014 a flying machine, drawn in mirror writing."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_ada"));
		Line.Line = FString(TEXT("The Notes are on the shelf \u2014 the first algorithm, printed and shelved, a hundred years early."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_curie"));
		Line.Line = FString(TEXT("A copy of a notebook page is in the museum. The originals are sealed away, and always were."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_turing"));
		Line.Line = FString(TEXT("The 1936 paper is on the shelf \u2014 the machine that can be any machine."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_gutenberg"));
		Line.Line = FString(TEXT("A Gutenberg page is on the shelf \u2014 printed, not copied by hand."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_galileo"));
		Line.Line = FString(TEXT("The Dialogue is on the shelf \u2014 banned, and read anyway."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_nightingale"));
		Line.Line = FString(TEXT("A rose diagram hangs by the door \u2014 the deaths, counted honestly."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_parks"));
		Line.Line = FString(TEXT("A bus seat stands in the corner, roped off \u2014 the seat she would not give up."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_johnson"));
		Line.Line = FString(TEXT("A trajectory sheet is on the shelf \u2014 checked by hand, flown around the Earth."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_kepler"));
		Line.Line = FString(TEXT("The Astronomia Nova is on the shelf \u2014 Mars moves in an ellipse, and the book says so."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_anning"));
		Line.Line = FString(TEXT("A plesiosaur skeleton stands in the museum \u2014 long neck, four flippers, dug out of a cliff."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_darwin"));
		Line.Line = FString(TEXT("The Origin is on the shelf \u2014 first printing, 1,250 copies, sold out on the day."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_newton"));
		Line.Line = FString(TEXT("The Principia is on the shelf \u2014 one law, for the apple and the Moon alike."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_tubman"));
		Line.Line = FString(TEXT("A lantern from the Combahee hangs by the door \u2014 the night the river carried more than seven hundred people to freedom."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_copernicus"));
		Line.Line = FString(TEXT("The De revolutionibus is on the shelf \u2014 the Earth moves, and the book says so."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_mendel"));
		Line.Line = FString(TEXT("Mendel's paper is on the shelf \u2014 three to one, and the hidden trait, counted by hand."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_pasteur"));
		Line.Line = FString(TEXT("Pasteur's vaccine is on the shelf \u2014 the first rabies vaccine, and the boy lived."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_goodall"));
		Line.Line = FString(TEXT("Goodall's field notes are on the shelf \u2014 the chimps make tools, and the notes say so."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_carson"));
		Line.Line = FString(TEXT("Silent Spring is on the shelf \u2014 the birds came back, and the book says so."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_euclid"));
		Line.Line = FString(TEXT("The Elements is on the shelf \u2014 thirteen books, and the world proved by hand."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_pythagoras"));
		Line.Line = FString(TEXT("The theorem is on the shelf \u2014 three, four, five, and the squares add up."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_fleming"));
		Line.Line = FString(TEXT("The penicillin plate is in the museum \u2014 the mould, and the ring where nothing grows."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_salk"));
		Line.Line = FString(TEXT("The polio vaccine is on the shelf \u2014 grown, killed, tested, and the trial said so."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_franklin"));
		Line.Line = FString(TEXT("Photo 51 is on the shelf \u2014 the X, and the helix it proves."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_bell"));
		Line.Line = FString(TEXT("Bell's notebook is on the shelf \u2014 'Mr. Watson, come here, I want you' \u2014 the first call, written down."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_edison"));
		Line.Line = FString(TEXT("Edison's bulb is in the museum \u2014 a cotton thread, carbonized, that burned thirteen and a half hours."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_wrights"));
		Line.Line = FString(TEXT("The Wrights' photograph is on the shelf \u2014 twelve seconds in the air, and the world after it."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_earhart"));
		Line.Line = FString(TEXT("Earhart's logbook is on the shelf \u2014 2,026 miles, alone, and the field at Culmore."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_armstrong"));
		Line.Line = FString(TEXT("Armstrong's flight plan is on the shelf \u2014 one small step, and the Moon, and the world watching."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_tesla"));
		Line.Line = FString(TEXT("Tesla's patent is on the shelf \u2014 381,968, the motor that turns with no commutator."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_babbage"));
		Line.Line = FString(TEXT("Babbage's plans are on the shelf \u2014 the Store, the Mill, and the cards that tell them what to do."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_hopper"));
		Line.Line = FString(TEXT("Hopper's tape is on the shelf \u2014 A-0, the first compiler, and the call numbers that run it."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_braille"));
		Line.Line = FString(TEXT("Braille's book is on the shelf \u2014 six dots, and sixty-three characters, and a fingertip that reads."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("saved_ride"));
		Line.Line = FString(TEXT("Ride's checklist is on the shelf \u2014 June 18, 1983, and the first American woman in space."));
		Lines.Add(Line);
	}
	return Lines;
}

TArray<FEchoEpilogueLibraryLine> FEchoEpilogueData::BuildAnchorLibraryLines()
{
	TArray<FEchoEpilogueLibraryLine> Lines;
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("a2f_told_boy"));
		Line.Line = FString(TEXT("A boy at the counter, asking if the shop would still be here tomorrow. Someone told him yes."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("a2f_silent_boy"));
		Line.Line = FString(TEXT("A boy at the counter, asking if the shop would still be here tomorrow. No one answered."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("a3f_warned_fifth"));
		Line.Line = FString(TEXT("A door, locked a fifth time. The warning never stuck, but the lock did."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("a3f_silent_fifth"));
		Line.Line = FString(TEXT("A door, and a porch light left on. The night did not change, and neither did the lock."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("a4f_told_safe"));
		Line.Line = FString(TEXT("A name on a ledger page, and a landlady who believes it keeps her boy safe."));
		Lines.Add(Line);
	}
	{
		FEchoEpilogueLibraryLine Line;
		Line.Flag = FName(TEXT("a4f_silent_safe"));
		Line.Line = FString(TEXT("A name on a ledger page, and a hallway where the question was never answered."));
		Lines.Add(Line);
	}
	return Lines;
}
