// Anchor-director data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_anchor_director_data.py
// Mirrors the Python directors: 57 micro-ripples, 48 beat effects,
// 54 arrival beats, 54 anchors in ANCHORS order
// (time_travel.py MICRO_RIPPLES after deepen4.register(),
// anchors_beats.py / historic_beats.py BEAT_EFFECTS).

#include "EchoAnchorDirectorData.h"

const TArray<FEchoMicroRippleSpec>& FEchoAnchorDirectorData::GetMicroRipples()
{
	static TArray<FEchoMicroRippleSpec> Ripples = BuildMicroRipples();
	return Ripples;
}

const FEchoMicroRippleSpec* FEchoAnchorDirectorData::FindMicroRipple(FName AnchorId, FName Act)
{
	for (const FEchoMicroRippleSpec& Ripple : GetMicroRipples())
	{
		if (Ripple.AnchorId == AnchorId && Ripple.Act == Act)
		{
			return &Ripple;
		}
	}
	return nullptr;
}

TArray<FEchoMicroRippleSpec> FEchoAnchorDirectorData::GetRipplesForAnchor(FName AnchorId)
{
	TArray<FEchoMicroRippleSpec> Out;
	for (const FEchoMicroRippleSpec& Ripple : GetMicroRipples())
	{
		if (Ripple.AnchorId == AnchorId)
		{
			Out.Add(Ripple);
		}
	}
	return Out;
}

const TArray<FEchoAnchorBeatEffect>& FEchoAnchorDirectorData::GetBeatEffects()
{
	static TArray<FEchoAnchorBeatEffect> Effects = BuildBeatEffects();
	return Effects;
}

const FEchoAnchorBeatEffect* FEchoAnchorDirectorData::FindBeatEffect(FName BeatId)
{
	for (const FEchoAnchorBeatEffect& Effect : GetBeatEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			return &Effect;
		}
	}
	return nullptr;
}

const TMap<FName, FName>& FEchoAnchorDirectorData::GetArrivalBeats()
{
	static TMap<FName, FName> ArrivalBeats = BuildArrivalBeats();
	return ArrivalBeats;
}

FName FEchoAnchorDirectorData::FindArrivalBeat(FName AnchorId)
{
	const FName* Found = GetArrivalBeats().Find(AnchorId);
	return Found ? *Found : NAME_None;
}

const TArray<FName>& FEchoAnchorDirectorData::GetAnchorOrder()
{
	static TArray<FName> Order = BuildAnchorOrder();
	return Order;
}

TArray<FEchoMicroRippleSpec> FEchoAnchorDirectorData::BuildMicroRipples()
{
	TArray<FEchoMicroRippleSpec> Ripples;
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("A2"));
		Ripple.Act = FName(TEXT("warn_shopkeeper"));
		Ripple.Flag = FName(TEXT("warned_shopkeeper"));
		Ripple.Effect = FString(TEXT("The shopkeeper's store is open in the present."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("A2"));
		Ripple.Act = FName(TEXT("leave_note"));
		Ripple.Flag = FName(TEXT("note_in_wall"));
		Ripple.Effect = FString(TEXT("A note you left in 2010 is still in the wall."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("A2"));
		Ripple.Act = FName(TEXT("take_keycard"));
		Ripple.Flag = FName(TEXT("keycard_2010"));
		Ripple.Effect = FString(TEXT("A 2010 keycard opens a door in S3."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("A4"));
		Ripple.Act = FName(TEXT("copy_ledger"));
		Ripple.Flag = FName(TEXT("ledger_1900s"));
		Ripple.Effect = FString(TEXT("A ledger page from 1900s Chicago is in your bag in the present."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("A1"));
		Ripple.Act = FName(TEXT("meet_dad"));
		Ripple.Flag = FName(TEXT("met_dad_young"));
		Ripple.Effect = FString(TEXT("Your dad half-remembers a stranger from 2008."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("A6"));
		Ripple.Act = FName(TEXT("save_child"));
		Ripple.Flag = FName(TEXT("saved_child_1978"));
		Ripple.Effect = FString(TEXT("A child from the 1978 fire is alive in the present."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("R1"));
		Ripple.Act = FName(TEXT("save_scholar"));
		Ripple.Flag = FName(TEXT("saved_scholar_changan"));
		Ripple.Effect = FString(TEXT("The court astronomer of Chang'an is alive in the present \u2014 and history remembers him."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("R2"));
		Ripple.Act = FName(TEXT("save_temujin"));
		Ripple.Flag = FName(TEXT("saved_temujin"));
		Ripple.Effect = FString(TEXT("Young Temujin survived the steppe. History remembers a boy who was not supposed to live."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("R3"));
		Ripple.Act = FName(TEXT("save_boy"));
		Ripple.Flag = FName(TEXT("saved_chicago_boy"));
		Ripple.Effect = FString(TEXT("The neighbour boy from the Chicago raid grew up. His family is still in the city."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H1"));
		Ripple.Act = FName(TEXT("save_cai_lun"));
		Ripple.Flag = FName(TEXT("saved_cai_lun"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library's oldest paper is dated 105 CE \u2014 and it should not exist."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H2"));
		Ripple.Act = FName(TEXT("save_lorenzo"));
		Ripple.Flag = FName(TEXT("saved_lorenzo"));
		Ripple.Effect = FString(TEXT("In the present, Lakemont's art museum has a Medici wing. It was never built in the old timeline."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H3"));
		Ripple.Act = FName(TEXT("save_ryoma"));
		Ripple.Flag = FName(TEXT("saved_ryoma"));
		Ripple.Effect = FString(TEXT("In the present, a letter from Ryoma is in the Lakemont archive. It arrived a hundred years late."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H4"));
		Ripple.Act = FName(TEXT("save_imhotep"));
		Ripple.Flag = FName(TEXT("saved_imhotep"));
		Ripple.Effect = FString(TEXT("In the present, the step-pyramid plan is in the Lakemont museum. The stone remembers."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H5"));
		Ripple.Act = FName(TEXT("save_archimedes"));
		Ripple.Flag = FName(TEXT("saved_archimedes"));
		Ripple.Effect = FString(TEXT("In the present, Archimedes' circle diagram is in the Lakemont library. Someone drew it twice."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H6"));
		Ripple.Act = FName(TEXT("save_hypatia"));
		Ripple.Flag = FName(TEXT("saved_hypatia"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Hypatia's commentary on Euclid \u2014 a book that was burned, twice."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H7"));
		Ripple.Act = FName(TEXT("save_leonardo"));
		Ripple.Flag = FName(TEXT("saved_leonardo"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont museum has a Leonardo sketchbook page \u2014 a flying machine, drawn in mirror writing."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H8"));
		Ripple.Act = FName(TEXT("save_ada"));
		Ripple.Flag = FName(TEXT("saved_ada"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Ada Lovelace's Notes \u2014 the first algorithm, printed and shelved."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H9"));
		Ripple.Act = FName(TEXT("save_curie"));
		Ripple.Flag = FName(TEXT("saved_curie"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont museum has a copy of a Curie notebook page \u2014 the originals are sealed away, and always were."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H10"));
		Ripple.Act = FName(TEXT("save_turing"));
		Ripple.Flag = FName(TEXT("saved_turing"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Turing's 1936 paper \u2014 the machine that can be any machine."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H11"));
		Ripple.Act = FName(TEXT("save_gutenberg"));
		Ripple.Flag = FName(TEXT("saved_gutenberg"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds a Gutenberg page \u2014 printed, not copied by hand."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H12"));
		Ripple.Act = FName(TEXT("save_galileo"));
		Ripple.Flag = FName(TEXT("saved_galileo"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Galileo's Dialogue \u2014 banned, and shelved anyway."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H13"));
		Ripple.Act = FName(TEXT("save_nightingale"));
		Ripple.Flag = FName(TEXT("saved_nightingale"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Nightingale's rose diagram \u2014 the deaths, counted, and counted honestly."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H14"));
		Ripple.Act = FName(TEXT("save_parks"));
		Ripple.Flag = FName(TEXT("saved_parks"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont museum keeps a bus seat, roped off \u2014 the seat she would not give up."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H15"));
		Ripple.Act = FName(TEXT("save_johnson"));
		Ripple.Flag = FName(TEXT("saved_johnson"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Katherine Johnson's trajectory sheet \u2014 checked by hand, flown by Glenn."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H16"));
		Ripple.Act = FName(TEXT("save_kepler"));
		Ripple.Flag = FName(TEXT("saved_kepler"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Kepler's Astronomia Nova \u2014 Mars moves in an ellipse, and the book says so."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H17"));
		Ripple.Act = FName(TEXT("save_anning"));
		Ripple.Flag = FName(TEXT("saved_anning"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont museum holds a plesiosaur skeleton \u2014 long neck, four flippers, dug out of a cliff."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H18"));
		Ripple.Act = FName(TEXT("save_darwin"));
		Ripple.Flag = FName(TEXT("saved_darwin"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Darwin's Origin \u2014 first printing, 1,250 copies, sold out on the day."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H19"));
		Ripple.Act = FName(TEXT("save_newton"));
		Ripple.Flag = FName(TEXT("saved_newton"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Newton's Principia \u2014 one law, for the apple and the Moon alike."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H20"));
		Ripple.Act = FName(TEXT("save_tubman"));
		Ripple.Flag = FName(TEXT("saved_tubman"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont museum keeps a lantern from the Combahee \u2014 the night the river carried more than seven hundred people to freedom."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H21"));
		Ripple.Act = FName(TEXT("save_copernicus"));
		Ripple.Flag = FName(TEXT("saved_copernicus"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Copernicus's De revolutionibus \u2014 the Earth moves, and the book says so."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H22"));
		Ripple.Act = FName(TEXT("save_mendel"));
		Ripple.Flag = FName(TEXT("saved_mendel"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Mendel's paper \u2014 three to one, and the hidden trait, counted by hand."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H23"));
		Ripple.Act = FName(TEXT("save_pasteur"));
		Ripple.Flag = FName(TEXT("saved_pasteur"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Pasteur's vaccine \u2014 the first rabies vaccine, and the boy lived."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H24"));
		Ripple.Act = FName(TEXT("save_goodall"));
		Ripple.Flag = FName(TEXT("saved_goodall"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Goodall's field notes \u2014 the chimps make tools, and the notes say so."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H25"));
		Ripple.Act = FName(TEXT("save_carson"));
		Ripple.Flag = FName(TEXT("saved_carson"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Carson's Silent Spring \u2014 the birds came back, and the book says so."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H26"));
		Ripple.Act = FName(TEXT("save_euclid"));
		Ripple.Flag = FName(TEXT("saved_euclid"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Euclid's Elements \u2014 thirteen books, and the world proved by hand."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H27"));
		Ripple.Act = FName(TEXT("save_pythagoras"));
		Ripple.Flag = FName(TEXT("saved_pythagoras"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Pythagoras's theorem \u2014 three, four, five, and the squares add up."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H28"));
		Ripple.Act = FName(TEXT("save_fleming"));
		Ripple.Flag = FName(TEXT("saved_fleming"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Fleming's penicillin plate \u2014 the mould, and the ring where nothing grows."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H29"));
		Ripple.Act = FName(TEXT("save_salk"));
		Ripple.Flag = FName(TEXT("saved_salk"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Salk's polio vaccine \u2014 grown, killed, tested, and the trial said so."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H30"));
		Ripple.Act = FName(TEXT("save_franklin"));
		Ripple.Flag = FName(TEXT("saved_franklin"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Franklin's Photo 51 \u2014 the X, and the helix it proves."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H31"));
		Ripple.Act = FName(TEXT("save_bell"));
		Ripple.Flag = FName(TEXT("saved_bell"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Bell's notebook \u2014 'Mr. Watson, come here, I want you' \u2014 the first call, written down."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H32"));
		Ripple.Act = FName(TEXT("save_edison"));
		Ripple.Flag = FName(TEXT("saved_edison"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont museum holds Edison's bulb \u2014 a cotton thread, carbonized, that burned thirteen and a half hours."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H33"));
		Ripple.Act = FName(TEXT("save_wrights"));
		Ripple.Flag = FName(TEXT("saved_wrights"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds the Wrights' photograph \u2014 twelve seconds in the air, and the world after it."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H34"));
		Ripple.Act = FName(TEXT("save_earhart"));
		Ripple.Flag = FName(TEXT("saved_earhart"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Earhart's logbook \u2014 2,026 miles, alone, and the field at Culmore."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H35"));
		Ripple.Act = FName(TEXT("save_armstrong"));
		Ripple.Flag = FName(TEXT("saved_armstrong"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Armstrong's flight plan \u2014 one small step, and the Moon, and the world watching."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H36"));
		Ripple.Act = FName(TEXT("save_tesla"));
		Ripple.Flag = FName(TEXT("saved_tesla"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Tesla's patent \u2014 381,968, the motor that turns with no commutator."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H37"));
		Ripple.Act = FName(TEXT("save_babbage"));
		Ripple.Flag = FName(TEXT("saved_babbage"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Babbage's plans \u2014 the Store, the Mill, and the cards that tell them what to do."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H38"));
		Ripple.Act = FName(TEXT("save_hopper"));
		Ripple.Flag = FName(TEXT("saved_hopper"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Hopper's tape \u2014 A-0, the first compiler, and the call numbers that run it."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H39"));
		Ripple.Act = FName(TEXT("save_braille"));
		Ripple.Flag = FName(TEXT("saved_braille"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Braille's book \u2014 six dots, and sixty-three characters, and a fingertip that reads."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H40"));
		Ripple.Act = FName(TEXT("save_ride"));
		Ripple.Flag = FName(TEXT("saved_ride"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont library holds Ride's checklist \u2014 June 18, 1983, and the first American woman in space."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("A2"));
		Ripple.Act = FName(TEXT("take_spare_key"));
		Ripple.Flag = FName(TEXT("spare_key_2010"));
		Ripple.Effect = FString(TEXT("A spare bodega key from 2010 is in your bag in the present."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("A4"));
		Ripple.Act = FName(TEXT("read_name"));
		Ripple.Flag = FName(TEXT("ledger_father_name"));
		Ripple.Effect = FString(TEXT("The copied ledger page now names the neighbour boy's father."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H1"));
		Ripple.Act = FName(TEXT("give_inkstone"));
		Ripple.Flag = FName(TEXT("inkstone_library"));
		Ripple.Effect = FString(TEXT("In the present, Cai Lun's inkstone is in the Lakemont library."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H1"));
		Ripple.Act = FName(TEXT("take_sample"));
		Ripple.Flag = FName(TEXT("paper_sample_library"));
		Ripple.Effect = FString(TEXT("In the present, a sample sheet from the presentation is in the Lakemont library."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H2"));
		Ripple.Act = FName(TEXT("ring_bells"));
		Ripple.Flag = FName(TEXT("duomo_bells"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont museum rings a Duomo bell every Easter."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H3"));
		Ripple.Act = FName(TEXT("copy_letter"));
		Ripple.Flag = FName(TEXT("ryoma_letter_copy"));
		Ripple.Effect = FString(TEXT("In the present, the Lakemont archive holds two letters from Ryoma, not one."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H4"));
		Ripple.Act = FName(TEXT("keep_chisel"));
		Ripple.Flag = FName(TEXT("imhotep_chisel"));
		Ripple.Effect = FString(TEXT("In the present, a copper chisel from Saqqara is in the Lakemont museum."));
		Ripples.Add(Ripple);
	}
	{
		FEchoMicroRippleSpec Ripple;
		Ripple.AnchorId = FName(TEXT("H5"));
		Ripple.Act = FName(TEXT("take_rubbing"));
		Ripple.Flag = FName(TEXT("circle_rubbing_library"));
		Ripple.Effect = FString(TEXT("In the present, Archimedes' circle diagram is in the Lakemont library \u2014 drawn twice."));
		Ripples.Add(Ripple);
	}
	return Ripples;
}

TArray<FEchoAnchorBeatEffect> FEchoAnchorDirectorData::BuildBeatEffects()
{
	TArray<FEchoAnchorBeatEffect> Effects;
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A2B.6"));
		Effect.MicroRippleAnchor = FName(TEXT("A2"));
		Effect.MicroRippleAct = FName(TEXT("leave_note"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A2B.7"));
		Effect.MicroRippleAnchor = FName(TEXT("A2"));
		Effect.MicroRippleAct = FName(TEXT("take_keycard"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A3B.7"));
		Effect.MicroRippleAnchor = NAME_None;
		Effect.MicroRippleAct = NAME_None;
		Effect.FixedPoint = FName(TEXT("isabella_death"));
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A4B.7"));
		Effect.MicroRippleAnchor = FName(TEXT("A4"));
		Effect.MicroRippleAct = FName(TEXT("copy_ledger"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A4B.7c"));
		Effect.MicroRippleAnchor = FName(TEXT("A4"));
		Effect.MicroRippleAct = FName(TEXT("read_name"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H10B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H10"));
		Effect.MicroRippleAct = FName(TEXT("save_turing"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H11B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H11"));
		Effect.MicroRippleAct = FName(TEXT("save_gutenberg"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H12B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H12"));
		Effect.MicroRippleAct = FName(TEXT("save_galileo"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H13B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H13"));
		Effect.MicroRippleAct = FName(TEXT("save_nightingale"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H14B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H14"));
		Effect.MicroRippleAct = FName(TEXT("save_parks"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H15B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H15"));
		Effect.MicroRippleAct = FName(TEXT("save_johnson"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H16B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H16"));
		Effect.MicroRippleAct = FName(TEXT("save_kepler"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H17B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H17"));
		Effect.MicroRippleAct = FName(TEXT("save_anning"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H18B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H18"));
		Effect.MicroRippleAct = FName(TEXT("save_darwin"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H19B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H19"));
		Effect.MicroRippleAct = FName(TEXT("save_newton"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H1B.7a"));
		Effect.MicroRippleAnchor = FName(TEXT("H1"));
		Effect.MicroRippleAct = FName(TEXT("take_sample"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H1B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H1"));
		Effect.MicroRippleAct = FName(TEXT("save_cai_lun"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H20B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H20"));
		Effect.MicroRippleAct = FName(TEXT("save_tubman"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H21B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H21"));
		Effect.MicroRippleAct = FName(TEXT("save_copernicus"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H22B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H22"));
		Effect.MicroRippleAct = FName(TEXT("save_mendel"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H23B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H23"));
		Effect.MicroRippleAct = FName(TEXT("save_pasteur"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H24B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H24"));
		Effect.MicroRippleAct = FName(TEXT("save_goodall"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H25B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H25"));
		Effect.MicroRippleAct = FName(TEXT("save_carson"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H26B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H26"));
		Effect.MicroRippleAct = FName(TEXT("save_euclid"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H27B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H27"));
		Effect.MicroRippleAct = FName(TEXT("save_pythagoras"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H28B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H28"));
		Effect.MicroRippleAct = FName(TEXT("save_fleming"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H29B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H29"));
		Effect.MicroRippleAct = FName(TEXT("save_salk"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H2B.7b"));
		Effect.MicroRippleAnchor = FName(TEXT("H2"));
		Effect.MicroRippleAct = FName(TEXT("ring_bells"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H2B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H2"));
		Effect.MicroRippleAct = FName(TEXT("save_lorenzo"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H30B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H30"));
		Effect.MicroRippleAct = FName(TEXT("save_franklin"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H31B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H31"));
		Effect.MicroRippleAct = FName(TEXT("save_bell"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H32B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H32"));
		Effect.MicroRippleAct = FName(TEXT("save_edison"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H33B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H33"));
		Effect.MicroRippleAct = FName(TEXT("save_wrights"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H34B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H34"));
		Effect.MicroRippleAct = FName(TEXT("save_earhart"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H35B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H35"));
		Effect.MicroRippleAct = FName(TEXT("save_armstrong"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H36B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H36"));
		Effect.MicroRippleAct = FName(TEXT("save_tesla"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H37B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H37"));
		Effect.MicroRippleAct = FName(TEXT("save_babbage"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H38B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H38"));
		Effect.MicroRippleAct = FName(TEXT("save_hopper"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H39B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H39"));
		Effect.MicroRippleAct = FName(TEXT("save_braille"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H3B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H3"));
		Effect.MicroRippleAct = FName(TEXT("save_ryoma"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H40B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H40"));
		Effect.MicroRippleAct = FName(TEXT("save_ride"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H4B.7b"));
		Effect.MicroRippleAnchor = FName(TEXT("H4"));
		Effect.MicroRippleAct = FName(TEXT("keep_chisel"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H4B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H4"));
		Effect.MicroRippleAct = FName(TEXT("save_imhotep"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H5B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H5"));
		Effect.MicroRippleAct = FName(TEXT("save_archimedes"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H6B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H6"));
		Effect.MicroRippleAct = FName(TEXT("save_hypatia"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H7B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H7"));
		Effect.MicroRippleAct = FName(TEXT("save_leonardo"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H8B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H8"));
		Effect.MicroRippleAct = FName(TEXT("save_ada"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H9B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H9"));
		Effect.MicroRippleAct = FName(TEXT("save_curie"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	return Effects;
}

TMap<FName, FName> FEchoAnchorDirectorData::BuildArrivalBeats()
{
	TMap<FName, FName> ArrivalBeats;
	ArrivalBeats.Add(FName(TEXT("A1")), FName(TEXT("B01")));
	ArrivalBeats.Add(FName(TEXT("A2")), FName(TEXT("A2B.1")));
	ArrivalBeats.Add(FName(TEXT("A3")), FName(TEXT("A3B.1")));
	ArrivalBeats.Add(FName(TEXT("A4")), FName(TEXT("A4B.1")));
	ArrivalBeats.Add(FName(TEXT("A5")), FName(TEXT("J18.1")));
	ArrivalBeats.Add(FName(TEXT("A6")), FName(TEXT("T2B.1")));
	ArrivalBeats.Add(FName(TEXT("A7")), FName(TEXT("T3B.1")));
	ArrivalBeats.Add(FName(TEXT("A8")), FName(TEXT("T4B.1")));
	ArrivalBeats.Add(FName(TEXT("A9")), FName(TEXT("T5B.1")));
	ArrivalBeats.Add(FName(TEXT("A10")), FName(TEXT("T6B.1")));
	ArrivalBeats.Add(FName(TEXT("A11")), FName(TEXT("T7B.1")));
	ArrivalBeats.Add(FName(TEXT("R1")), FName(TEXT("R1B.1")));
	ArrivalBeats.Add(FName(TEXT("R2")), FName(TEXT("R2B.1")));
	ArrivalBeats.Add(FName(TEXT("R3")), FName(TEXT("R3B.1")));
	ArrivalBeats.Add(FName(TEXT("H1")), FName(TEXT("H1B.1")));
	ArrivalBeats.Add(FName(TEXT("H2")), FName(TEXT("H2B.1")));
	ArrivalBeats.Add(FName(TEXT("H3")), FName(TEXT("H3B.1")));
	ArrivalBeats.Add(FName(TEXT("H4")), FName(TEXT("H4B.1")));
	ArrivalBeats.Add(FName(TEXT("H5")), FName(TEXT("H5B.1")));
	ArrivalBeats.Add(FName(TEXT("H6")), FName(TEXT("H6B.1")));
	ArrivalBeats.Add(FName(TEXT("H7")), FName(TEXT("H7B.1")));
	ArrivalBeats.Add(FName(TEXT("H8")), FName(TEXT("H8B.1")));
	ArrivalBeats.Add(FName(TEXT("H9")), FName(TEXT("H9B.1")));
	ArrivalBeats.Add(FName(TEXT("H10")), FName(TEXT("H10B.1")));
	ArrivalBeats.Add(FName(TEXT("H11")), FName(TEXT("H11B.1")));
	ArrivalBeats.Add(FName(TEXT("H12")), FName(TEXT("H12B.1")));
	ArrivalBeats.Add(FName(TEXT("H13")), FName(TEXT("H13B.1")));
	ArrivalBeats.Add(FName(TEXT("H14")), FName(TEXT("H14B.1")));
	ArrivalBeats.Add(FName(TEXT("H15")), FName(TEXT("H15B.1")));
	ArrivalBeats.Add(FName(TEXT("H16")), FName(TEXT("H16B.1")));
	ArrivalBeats.Add(FName(TEXT("H17")), FName(TEXT("H17B.1")));
	ArrivalBeats.Add(FName(TEXT("H18")), FName(TEXT("H18B.1")));
	ArrivalBeats.Add(FName(TEXT("H19")), FName(TEXT("H19B.1")));
	ArrivalBeats.Add(FName(TEXT("H20")), FName(TEXT("H20B.1")));
	ArrivalBeats.Add(FName(TEXT("H21")), FName(TEXT("H21B.1")));
	ArrivalBeats.Add(FName(TEXT("H22")), FName(TEXT("H22B.1")));
	ArrivalBeats.Add(FName(TEXT("H23")), FName(TEXT("H23B.1")));
	ArrivalBeats.Add(FName(TEXT("H24")), FName(TEXT("H24B.1")));
	ArrivalBeats.Add(FName(TEXT("H25")), FName(TEXT("H25B.1")));
	ArrivalBeats.Add(FName(TEXT("H26")), FName(TEXT("H26B.1")));
	ArrivalBeats.Add(FName(TEXT("H27")), FName(TEXT("H27B.1")));
	ArrivalBeats.Add(FName(TEXT("H28")), FName(TEXT("H28B.1")));
	ArrivalBeats.Add(FName(TEXT("H29")), FName(TEXT("H29B.1")));
	ArrivalBeats.Add(FName(TEXT("H30")), FName(TEXT("H30B.1")));
	ArrivalBeats.Add(FName(TEXT("H31")), FName(TEXT("H31B.1")));
	ArrivalBeats.Add(FName(TEXT("H32")), FName(TEXT("H32B.1")));
	ArrivalBeats.Add(FName(TEXT("H33")), FName(TEXT("H33B.1")));
	ArrivalBeats.Add(FName(TEXT("H34")), FName(TEXT("H34B.1")));
	ArrivalBeats.Add(FName(TEXT("H35")), FName(TEXT("H35B.1")));
	ArrivalBeats.Add(FName(TEXT("H36")), FName(TEXT("H36B.1")));
	ArrivalBeats.Add(FName(TEXT("H37")), FName(TEXT("H37B.1")));
	ArrivalBeats.Add(FName(TEXT("H38")), FName(TEXT("H38B.1")));
	ArrivalBeats.Add(FName(TEXT("H39")), FName(TEXT("H39B.1")));
	ArrivalBeats.Add(FName(TEXT("H40")), FName(TEXT("H40B.1")));
	return ArrivalBeats;
}

TArray<FName> FEchoAnchorDirectorData::BuildAnchorOrder()
{
	TArray<FName> Order;
	Order.Add(FName(TEXT("A1")));
	Order.Add(FName(TEXT("A2")));
	Order.Add(FName(TEXT("A3")));
	Order.Add(FName(TEXT("A4")));
	Order.Add(FName(TEXT("A5")));
	Order.Add(FName(TEXT("A6")));
	Order.Add(FName(TEXT("A7")));
	Order.Add(FName(TEXT("A8")));
	Order.Add(FName(TEXT("A9")));
	Order.Add(FName(TEXT("A10")));
	Order.Add(FName(TEXT("A11")));
	Order.Add(FName(TEXT("R1")));
	Order.Add(FName(TEXT("R2")));
	Order.Add(FName(TEXT("R3")));
	Order.Add(FName(TEXT("H1")));
	Order.Add(FName(TEXT("H2")));
	Order.Add(FName(TEXT("H3")));
	Order.Add(FName(TEXT("H4")));
	Order.Add(FName(TEXT("H5")));
	Order.Add(FName(TEXT("H6")));
	Order.Add(FName(TEXT("H7")));
	Order.Add(FName(TEXT("H8")));
	Order.Add(FName(TEXT("H9")));
	Order.Add(FName(TEXT("H10")));
	Order.Add(FName(TEXT("H11")));
	Order.Add(FName(TEXT("H12")));
	Order.Add(FName(TEXT("H13")));
	Order.Add(FName(TEXT("H14")));
	Order.Add(FName(TEXT("H15")));
	Order.Add(FName(TEXT("H16")));
	Order.Add(FName(TEXT("H17")));
	Order.Add(FName(TEXT("H18")));
	Order.Add(FName(TEXT("H19")));
	Order.Add(FName(TEXT("H20")));
	Order.Add(FName(TEXT("H21")));
	Order.Add(FName(TEXT("H22")));
	Order.Add(FName(TEXT("H23")));
	Order.Add(FName(TEXT("H24")));
	Order.Add(FName(TEXT("H25")));
	Order.Add(FName(TEXT("H26")));
	Order.Add(FName(TEXT("H27")));
	Order.Add(FName(TEXT("H28")));
	Order.Add(FName(TEXT("H29")));
	Order.Add(FName(TEXT("H30")));
	Order.Add(FName(TEXT("H31")));
	Order.Add(FName(TEXT("H32")));
	Order.Add(FName(TEXT("H33")));
	Order.Add(FName(TEXT("H34")));
	Order.Add(FName(TEXT("H35")));
	Order.Add(FName(TEXT("H36")));
	Order.Add(FName(TEXT("H37")));
	Order.Add(FName(TEXT("H38")));
	Order.Add(FName(TEXT("H39")));
	Order.Add(FName(TEXT("H40")));
	return Order;
}
