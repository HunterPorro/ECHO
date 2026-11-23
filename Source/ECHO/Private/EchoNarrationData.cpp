// Narration-caption data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_narration_data.py
// Mirrors the Python directors: 47 captions
// (accessibility.py NARRATION).

#include "EchoNarrationData.h"

const TArray<FEchoNarrationCaption>& FEchoNarrationData::GetCaptions()
{
	static TArray<FEchoNarrationCaption> Captions = BuildCaptions();
	return Captions;
}

const FString* FEchoNarrationData::FindCaption(FName BeatId)
{
	for (const FEchoNarrationCaption& Caption : GetCaptions())
	{
		if (Caption.BeatId == BeatId)
		{
			return &Caption.Caption;
		}
	}
	return nullptr;
}

bool FEchoNarrationData::HasCaption(FName BeatId)
{
	return FindCaption(BeatId) != nullptr;
}

TArray<FEchoNarrationCaption> FEchoNarrationData::BuildCaptions()
{
	TArray<FEchoNarrationCaption> Out;
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("I03"));
		Spec.Caption = TEXT("[Isabella hides. The robbers find her. She cannot be saved \u2014 not yet.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("B11"));
		Spec.Caption = TEXT("[The snap-back: headache, nosebleed, the building explodes behind you.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J08.4"));
		Spec.Caption = TEXT("[A Timeline Sight flash. Shown, never played.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J08.8"));
		Spec.Caption = TEXT("[Isabella comes home, takes her medicine, and lives.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J10.5"));
		Spec.Caption = TEXT("[Rivers' vision clears, beat by beat: 0.2, 0.4, 0.6, 0.8, 1.0.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J11B.7"));
		Spec.Caption = TEXT("[The station erases behind you.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J15.4"));
		Spec.Caption = TEXT("[Ava's voice goes quiet over comms. 'I love you.']");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J17.2"));
		Spec.Caption = TEXT("[Rivers remembers. 'I caused all of this.']");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("JE.3"));
		Spec.Caption = TEXT("[Black. Then, ten years later, the same speech.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("A3B.7"));
		Spec.Caption = TEXT("[You try to warn her. The fixed point snaps you back.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("RV3B.6"));
		Spec.Caption = TEXT("[The shot, heard through the window. That is all this memory shows of it.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("R02"));
		Spec.Caption = TEXT("[Rain on the roof. Black umbrellas. The chapel, in fog.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("R03"));
		Spec.Caption = TEXT("[Red string, CCTV stills. The board is the brightest thing in the room.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("T2B.6"));
		Spec.Caption = TEXT("[A child, asleep in the back room. The can, in the hall.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J09.1"));
		Spec.Caption = TEXT("[Strangers who should be his friends. He has to prove he knows them.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J10.1"));
		Spec.Caption = TEXT("[The armored ambulance, down the convoy road. The ram is coming.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J12.1"));
		Spec.Caption = TEXT("[Snow. A bridge. The van stops, the doors open.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J14.2"));
		Spec.Caption = TEXT("[Down the manhole. The crowd is above. The water is rising.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J16.2"));
		Spec.Caption = TEXT("[The glass elevator, under fire. Duck the waves, pick a floor.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J17.4"));
		Spec.Caption = TEXT("[The portal spins up. Dylan in, Charlie hesitating, Josh jumping.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J19.4"));
		Spec.Caption = TEXT("[The library, in slow motion. Then black. The outcome is not decided.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H21B.1"));
		Spec.Caption = TEXT("[Frombork, 1543. A tower, a book, and a canon who has moved the Earth.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H22B.1"));
		Spec.Caption = TEXT("[Brno, 1865. A garden, a notebook, and a monk who has counted the world.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H23B.1"));
		Spec.Caption = TEXT("[Paris, 1885. A laboratory, a vial, and a chemist who has tamed a disease.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H24B.1"));
		Spec.Caption = TEXT("[Gombe, 1960. A forest, a mound, and a woman who watches chimpanzees.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H25B.1"));
		Spec.Caption = TEXT("[Silver Spring, 1962. A study, a manuscript, and a woman who has counted the silence.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("RV7B.3"));
		Spec.Caption = TEXT("[The files. Burn them, and the names are ash. Keep the ledger, and the names stay on paper.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H24B.4"));
		Spec.Caption = TEXT("[What the chimps do, and what it proves. The tool is the reason the Squad is here.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("T5B.3"));
		Spec.Caption = TEXT("[Two files. The ruling, and her notes. Swap both.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("RV7B.4"));
		Spec.Caption = TEXT("[Pick the file that must not survive. The roster is set aside. The names are the file that matters.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("RV7B.6"));
		Spec.Caption = TEXT("[Timeline Sight. The Squad, on the wall \u2014 the ones you disbanded, or kept.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("B01"));
		Spec.Caption = TEXT("[January 22, 2008. The portal folds shut behind you. Hide the suits.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("B06"));
		Spec.Caption = TEXT("[Three seconds at the lock. Tyler and John screen you. Click.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("Q_S1_FERRY.B1"));
		Spec.Caption = TEXT("[The pier, after the first ripple. The river is still there. The fare has changed.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("Q_S4_WINDOW.B3"));
		Spec.Caption = TEXT("[The window, before. Look \u2014 but do not touch. Nothing here can be saved.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("RV1B.1"));
		Spec.Caption = TEXT("[The office, after the gala. The board is already waiting.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("RV5B.3"));
		Spec.Caption = TEXT("[The crackdown order, on the desk. Sign it, or delay it. Either way, it is his signature.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H26B.1"));
		Spec.Caption = TEXT("[Alexandria, c. 300 BCE. A library, a geometer, and a proof the Squad wants erased.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H26B.4"));
		Spec.Caption = TEXT("[The axioms, in order. A proof is a target too.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("J08.5"));
		Spec.Caption = TEXT("[Unit 14. Tell him what you saw \u2014 or stay cold.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("JE.9"));
		Spec.Caption = TEXT("[Ten years later. The same speech, the same podium. Yours now.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H31B.7"));
		Spec.Caption = TEXT("[Boston, 1876. The receiver, in the light. 'Mr. Watson, come here, I want you.']");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H32B.7"));
		Spec.Caption = TEXT("[Menlo Park, 1879. A cotton thread, glowing. Thirteen and a half hours.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H33B.7"));
		Spec.Caption = TEXT("[Kitty Hawk, 1903. Twelve seconds in the air, and the world after it.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H34B.7"));
		Spec.Caption = TEXT("[Harbour Grace, 1932. A red aeroplane, on the grass. Two thousand and twenty-six miles, alone.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("H35B.7"));
		Spec.Caption = TEXT("[The Moon, 1969. One small step, at 10:56 at night.]");
		Out.Add(Spec);
	}
	{
		FEchoNarrationCaption Spec;
		Spec.BeatId = FName(TEXT("Q_S3_APPRENTICE.B3"));
		Spec.Caption = TEXT("[The press, at night. The Squad's posters by day \u2014 FAR's by night.]");
		Out.Add(Spec);
	}
	return Out;
}
