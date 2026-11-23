// Audio data — implementation (generated).

#include "EchoAudioData.h"

const TArray<FEchoMusicCue>& FEchoAudioData::GetAllMusicCues()
{
	static const TArray<FEchoMusicCue> Cues = []
	{
		TArray<FEchoMusicCue> Out;
		Out.Reserve(41);
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("armstrong"));
			Cue.Mood = TEXT("silence, then beeps, then a step");
			Cue.TempoBpm = 58;
			Cue.TriggerBeat = FName(TEXT("H35B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("bell"));
			Cue.Mood = TEXT("a telephone, a held breath, a first call");
			Cue.TempoBpm = 60;
			Cue.TriggerBeat = FName(TEXT("H31B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("carson"));
			Cue.Mood = TEXT("a quiet field, a single piano, no drums");
			Cue.TempoBpm = 58;
			Cue.TriggerBeat = FName(TEXT("H25B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("confrontation"));
			Cue.Mood = TEXT("two pianos, out of sync, resolving");
			Cue.TempoBpm = 70;
			Cue.TriggerBeat = FName(TEXT("J17.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("convoy"));
			Cue.Mood = TEXT("driving, engine pulse, helicopter rotor");
			Cue.TempoBpm = 118;
			Cue.TriggerBeat = FName(TEXT("J10.1"));
			Cue.EndBeat = FName(TEXT("J10.8"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("copernicus"));
			Cue.Mood = TEXT("a single lute, the stars, no drums");
			Cue.TempoBpm = 66;
			Cue.TriggerBeat = FName(TEXT("H21B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("courthouse"));
			Cue.Mood = TEXT("a gavel, low strings, a held breath");
			Cue.TempoBpm = 72;
			Cue.TriggerBeat = FName(TEXT("T5B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("earhart"));
			Cue.Mood = TEXT("an engine drone, the Atlantic, alone");
			Cue.TempoBpm = 72;
			Cue.TriggerBeat = FName(TEXT("H34B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("edison"));
			Cue.Mood = TEXT("a steam engine, glass, a held note");
			Cue.TempoBpm = 64;
			Cue.TriggerBeat = FName(TEXT("H32B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("elevator"));
			Cue.Mood = TEXT("diegetic elevator music, tinny, cheerful");
			Cue.TempoBpm = 92;
			Cue.TriggerBeat = FName(TEXT("J16.2"));
			Cue.EndBeat = FName(TEXT("J16.3"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("epilogue"));
			Cue.Mood = TEXT("the gala theme, slower, one voice");
			Cue.TempoBpm = 60;
			Cue.TriggerBeat = FName(TEXT("JE.1"));
			Cue.EndBeat = FName(TEXT("JE.3"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("euclid"));
			Cue.Mood = TEXT("a library, a single flute, counting");
			Cue.TempoBpm = 60;
			Cue.TriggerBeat = FName(TEXT("H26B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("fleming"));
			Cue.Mood = TEXT("glass, a low hum, a green ring");
			Cue.TempoBpm = 64;
			Cue.TriggerBeat = FName(TEXT("H28B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("franklin"));
			Cue.Mood = TEXT("a darkroom, a single cello, held light");
			Cue.TempoBpm = 58;
			Cue.TriggerBeat = FName(TEXT("H30B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("funeral"));
			Cue.Mood = TEXT("sparse piano, rain on the roof");
			Cue.TempoBpm = 52;
			Cue.TriggerBeat = FName(TEXT("R02"));
			Cue.EndBeat = FName(TEXT("R03"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("gala"));
			Cue.Mood = TEXT("warm, stately, strings + piano");
			Cue.TempoBpm = 72;
			Cue.TriggerBeat = FName(TEXT("P01"));
			Cue.EndBeat = FName(TEXT("P05"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("goodall"));
			Cue.Mood = TEXT("forest, a single flute, birdsong");
			Cue.TempoBpm = 70;
			Cue.TriggerBeat = FName(TEXT("H24B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("historic"));
			Cue.Mood = TEXT("old instruments, a single flute, no drums");
			Cue.TempoBpm = 66;
			Cue.TriggerBeat = FName(TEXT("H1B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("hope"));
			Cue.Mood = TEXT("warm, small, a single guitar");
			Cue.TempoBpm = 66;
			Cue.TriggerBeat = FName(TEXT("T2B.12"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("investigation"));
			Cue.Mood = TEXT("low pulse, ticking, no melody");
			Cue.TempoBpm = 90;
			Cue.TriggerBeat = FName(TEXT("R03"));
			Cue.EndBeat = FName(TEXT("T01"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("lockdown"));
			Cue.Mood = TEXT("alarms, low pulse, spider servos");
			Cue.TempoBpm = 100;
			Cue.TriggerBeat = FName(TEXT("J15.1"));
			Cue.EndBeat = FName(TEXT("J17.4"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("march"));
			Cue.Mood = TEXT("unarmed crowd, footsteps in time, no brass");
			Cue.TempoBpm = 100;
			Cue.TriggerBeat = FName(TEXT("J14.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("martial"));
			Cue.Mood = TEXT("cold brass, march, snow");
			Cue.TempoBpm = 88;
			Cue.TriggerBeat = FName(TEXT("J12.1"));
			Cue.EndBeat = FName(TEXT("J13.3"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("memorial"));
			Cue.Mood = TEXT("a single voice, then the bells");
			Cue.TempoBpm = 54;
			Cue.TriggerBeat = FName(TEXT("JE.7"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("mendel"));
			Cue.Mood = TEXT("a garden, a single cello, counting");
			Cue.TempoBpm = 60;
			Cue.TriggerBeat = FName(TEXT("H22B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("miami"));
			Cue.Mood = TEXT("80s synth, warm, sun-bleached");
			Cue.TempoBpm = 104;
			Cue.TriggerBeat = FName(TEXT("J18.1"));
			Cue.EndBeat = FName(TEXT("J19.4"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("no_home"));
			Cue.Mood = TEXT("a lullaby, wrong key");
			Cue.TempoBpm = 58;
			Cue.TriggerBeat = FName(TEXT("J13C.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("noir"));
			Cue.Mood = TEXT("muted trumpet, rain on a fire escape");
			Cue.TempoBpm = 64;
			Cue.TriggerBeat = FName(TEXT("A4B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("pasteur"));
			Cue.Mood = TEXT("a laboratory, glass, a held note");
			Cue.TempoBpm = 64;
			Cue.TriggerBeat = FName(TEXT("H23B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("pythagoras"));
			Cue.Mood = TEXT("a lyre, a single voice, numbers");
			Cue.TempoBpm = 66;
			Cue.TriggerBeat = FName(TEXT("H27B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("ripple"));
			Cue.Mood = TEXT("paper-tear shimmer, detuned piano");
			Cue.TempoBpm = 60;
			Cue.TriggerBeat = FName(TEXT("B11"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("rivers"));
			Cue.Mood = TEXT("cold piano, one note at a time, no warmth");
			Cue.TempoBpm = 58;
			Cue.TriggerBeat = FName(TEXT("RV1B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("safehouse"));
			Cue.Mood = TEXT("a fire, a paper read aloud, a room that is safe");
			Cue.TempoBpm = 60;
			Cue.TriggerBeat = FName(TEXT("Q_S3_APPRENTICE.B6"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("salk"));
			Cue.Mood = TEXT("a school hall, a single piano, hopeful");
			Cue.TempoBpm = 72;
			Cue.TriggerBeat = FName(TEXT("H29B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("spider"));
			Cue.Mood = TEXT("silence, then a single high note on the sweep");
			Cue.TempoBpm = 0;
			Cue.TriggerBeat = FName(TEXT("J16.1"));
			Cue.EndBeat = FName(TEXT("J16.4"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("surveillance"));
			Cue.Mood = TEXT("clean, glassy, too perfect");
			Cue.TempoBpm = 96;
			Cue.TriggerBeat = FName(TEXT("T3B.12"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("trial1"));
			Cue.Mood = TEXT("tense, rain, held strings");
			Cue.TempoBpm = 84;
			Cue.TriggerBeat = FName(TEXT("B01"));
			Cue.EndBeat = FName(TEXT("B12"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("trial2"));
			Cue.Mood = TEXT("low strings, smoke, a held breath");
			Cue.TempoBpm = 76;
			Cue.TriggerBeat = FName(TEXT("T2B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("wallmap"));
			Cue.Mood = TEXT("paper, a held breath, the office at night");
			Cue.TempoBpm = 60;
			Cue.TriggerBeat = FName(TEXT("RV7B.3"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("war"));
			Cue.Mood = TEXT("low drones, distant drums, no melody");
			Cue.TempoBpm = 70;
			Cue.TriggerBeat = FName(TEXT("J07.1"));
			Cue.EndBeat = FName(TEXT("J11B.7"));
			Out.Add(Cue);
		}
		{
			FEchoMusicCue Cue;
			Cue.CueId = FName(TEXT("wrights"));
			Cue.Mood = TEXT("wind, a dune, a wing");
			Cue.TempoBpm = 66;
			Cue.TriggerBeat = FName(TEXT("H33B.1"));
			Cue.EndBeat = NAME_None;
			Out.Add(Cue);
		}
		return Out;
	}();
	return Cues;
}

const FEchoMusicCue* FEchoAudioData::FindMusicCue(FName CueId)
{
	for (const FEchoMusicCue& Cue : GetAllMusicCues())
	{
		if (Cue.CueId == CueId)
		{
			return &Cue;
		}
	}
	return nullptr;
}

const TArray<FEchoSfxEvent>& FEchoAudioData::GetAllSfxEvents()
{
	static const TArray<FEchoSfxEvent> Events = []
	{
		TArray<FEchoSfxEvent> Out;
		Out.Reserve(77);
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("S_FlareBurnLoop"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A road flare burning — looping, 30 s (EchoCombat.FlareDurationSeconds), attached to the flare light. Red-orange hiss and crackle; stops when the light goes out.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("S_FlareIgnition"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A road flare struck — the flare gun (weapons.py flare_gun), Trial 1 / the hub streets. A strike, then the burn loop takes over.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("S_SmokeHiss"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A smoke cloud hissing — looping, 20 s (EchoCombat.SmokeDurationSeconds), attached to the cloud emitter. Stops when the cloud clears.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("S_SmokePop"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A smoke canister popping — the smoke canister (weapons.py smoke_canister), the 800 cm cloud. A hiss-burst, then the hiss loop takes over.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("airplane_cabin"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("The cabin drone of a propeller airplane, microphone away from the computer — the Vega (L_Historic_HarbourGrace1932, H34B.2). Twenty seconds, looped under the earhart cue.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("applause"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("The gala crowd on the reveal (P03). Ducks under the speech.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("camera_shutter"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Red-carpet photos (P01), the Courier's photograph quest.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("checkpoint"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("A soft paper-tear tick when a checkpoint is reached. Never a fanfare.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("church_bells"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Church bells — the funeral (R02) second layer, the memorial (JE.7). The memorial cue's bell, as a real file.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("clock_tick"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Clock ticking — the investigation board (R03), the Trial 1 wait (B01), Rivers' office (RV1B.1). The investigation's metronome.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("crowd_cheer"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Crowd cheer — the gala reveal (P03) second take, the protest cheer (Q_HUB_RECRUIT.B2).");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("crowd_murmur"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Protest crowd, 2,000 + 1,500 + 500 (cap 5,000): a murmur that swells.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("darkroom_pour"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Liquid poured — the darkroom trays (L_Historic_London1953, H30B.2). Twenty-two seconds. Chemicals into the tray, then the photograph.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("defib_beep"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Convoy defib, 5 beats (J10.5): beep, charge, shock, flatline, return.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("detection_reset"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("100% detection: the beat resets to its checkpoint. Never a death.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("door_creak"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Cortaz's door, the sewer door, the lab door.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("door_squeak"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Squeaky door — the killers' house (A02), the sewer door (ch. 11), the lab door (S01).");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("dune_breeze"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A gentle breeze with a blackcap and a chaffinch singing — the Kitty Hawk dunes (L_Historic_KittyHawk1903, H33B.1). Thirty-three seconds, looped under the wrights cue.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("echo_found"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("Finding an Echo (Timeline Sight only): a faint, familiar sound.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("elevator_music"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Diegetic elevator music, ch. 16. Stops when the doors open.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("fireplace_burning"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Dry grass burning in an open fireplace — the safe-house hearth (L_Josh_FAR). Twenty-five seconds, looped under the safehouse cue. The fuel is dry grass, not logs; the crackle is the point.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("fireworks_burst"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Fireworks — the restored-morning celebration (S5), the unveiling again (JE.9). Distant, over the city, never a jump scare.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("fixed_point_snap"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 1;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A3B.7: touching isabella_death. A snap, +25 headache.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("footstep_asphalt_wet"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Trial 1 / Riverside streets — wet, splashing.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("footstep_carpet"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 5;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Gala aisle — almost silent. Stealth likes carpet.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("footstep_concrete"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Sewers, FAR warehouse, campus — flat, hard.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("footstep_leaves"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Gombe forest floor, Silver Spring field — leaf litter, crunch, muffled. No file sourced yet; to-pull (see SOUND_CATALOGUE).");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("footstep_marble"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Gala hall, Rivers home — hard, clean, a little echo.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("footstep_metal"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Fire escapes, scaffolding, the L-train girder — rings.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("footstep_snow"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("S3 bridge and streets — crunch, muffled.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("footstep_wood"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Rivers home, killers' house, the bodega — creaks.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("forest_wind"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Forest ambience — birds, crow, wind (L_Historic_Frombork1543, H21B.1; L_Historic_Brno1865, H22B.1). A 123 s bed, the longest historic bed.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("gas_hiss"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A04 cover-up: the stove gas, before the candle.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("glass_break"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 1;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Noise +40 (combat.NOISE_GLASS). The sound that gives you away.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("glass_ring"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A wine glass rung at the gala (P01) — the toast before the speech. A ring, not a break.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("gunshot"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 1;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Noise +100 (combat.NOISE_GUNSHOT). Unsilenced.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("gunshot_suppressed"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Tyler's shot, B09 — a cough, not a crack.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("harp_harmonics"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Harp harmonics — the Croton school (L_Historic_Croton530, H27B.2). Ten seconds, a single string, looped under the pythagoras cue.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("headache_ring"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("High ring that rises with the headache meter (0..100). Muted by the headache setting.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("helicopter_rotor"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Convoy cover (J10.7): rotor wash over the gates.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("inkpen_scratch"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("An ink pen scratching on paper — the Alexandria library (L_Historic_Alexandria300, H26B.2). Twenty seconds, looped under the euclid cue.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("keyboard_typing"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Fast copy-typing on a chunky keyboard — Rivers' office (L_Rivers_Office, RV1B.1). The sound of the man working, not thinking.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("keycard_beep"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("The guard-room keycard (ch. 15), the 2010 keycard micro-ripple.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("lab_bubbling"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Water bubbling — the cultures in Fleming's lab (L_Historic_London1928, H28B.2). Fifty-one seconds, looped.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("locker_door_metal"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A metal cabinet door jarring — the Miami High lockers (L_Miami1989, J18.1/J18.2), the Blender locker_row prop. Thirteen seconds.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("match_strike"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("John's candle (B10), Rivers' candle (A04).");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("morse_beeps"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Radio beeps — the lunar module's radio (L_Historic_Moon1969, H35B.2). Six seconds: the beeps literally spell \"morse code\" — used as radio beeps, not as a message.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("night_village"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Night village ambience — the hub after dark (L_Hub_Lakemont), the S3a candlelit room (J13C.1). Thirty-four seconds, looped.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("paper_pages"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 4;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Paper pages turning — the journal, the Ledger, ui_select / ui_back. The paper motif, as sound.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("playground_kids"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A dozen children at play — the Pittsburgh trial hall (L_Historic_Pittsburgh1955, H29B.2). Forty-nine seconds. The children are participants, never a target, never in danger on screen.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("portal_hum"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Project Isabella portal: low hum, rising on launch.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("protest_chant"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("The march (ch. 14): unarmed, loud, rhythmic.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("quest_complete"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("A torn-paper note sound. Expired quests get the tear, not the chime.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("quest_expired"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("The Erased sound: a page tearing, then quiet.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("rain_heavy"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("S2 / A2008 rain bed. Rain on glass in the gala is a separate, quieter layer.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("rain_roof"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Rain on a roof — the funeral (R02), the veranda (A2010). Quieter than rain_heavy, no thunder.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("rain_window"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Rain against a window — Rivers' home (L_Intro_RiversHome), the candlelit room (S3a). Quieter and closer than rain_roof.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("rainforest_birds"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("A rainforest walk with birdsong — Gombe 1960 (L_Historic_Gombe1960, H24B.1). Thirty seconds, looped under the goodall cue.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("ram_impact"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 1;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Convoy ram / PIT flip (J10.2, J10.4): metal + slow-mo hush.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("ripple_tear"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 1;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Paper tearing, then a low wave. Matches visual_design.RIPPLE_LOOK.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("ripple_warning"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("Headache ring + a torn-paper sound, before a live ripple.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("school_bell"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("An old school bell — the Miami High hallway (L_Miami1989, J18.1). Twenty seconds, rung once, then the hall is quiet.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("sewer_trickle"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Trickling water — the sewers (L_Josh_Sewers, J11.3), the storm drain (Q_LAB_SEWER). A 96 s bed, looped.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("sight_flicker"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("Timeline Sight on/off: a flicker, like a bad TV.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("siren_wail"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Civil-defence siren — lockdown S4, martial-law loudspeakers (J15.1). The alarms_distant layer, as an event.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("snap_back"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 1;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("The violent pull back (B11, T2B.11, T3B.11): a rip + a thud + silence.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("spider_scan"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Spider sweep, 8 s (combat.SPIDER_SWEEP_SECONDS): a rising servo whine.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("steam_engine"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("The steam engine driving the dynamo — the Menlo Park yard (L_Historic_MenloPark1879, H32B.2). Forty-five seconds, looped under the edison cue.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("storm_bed"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Rain + thunder, second take — the S2 storm bed variation, Trial 1 (B01). Shorter (19 s) than the 60 s first take.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("suspicion_rise"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("A rising tick as suspicion climbs (45%/s). Text twin: the % is shown.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("telephone_ring"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("The telephone ring — the earpiece ring in Bell's workshop (L_Historic_Boston1876, H31B.7 Hold the Receiver). Forty seconds: a modern touch-tone dial and the ring from the earpiece; the game uses the ring only — the dial tones are a known anachronism, trim on the laptop.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("thunder"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Distant, low — never a jump scare.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("train_collapse"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 1;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Severed Line (J11B.7): track tears, roof goes, line dissolves.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("trip_stumble"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 2;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Noise +25 (combat.NOISE_TRIP).");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("ui_back"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 5;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("Menu back: a page turning.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("ui_select"));
			Event.Bus = FName(TEXT("sfx"));
			Event.Priority = 5;
			Event.Source = FName(TEXT("ui"));
			Event.Note = TEXT("Menu select: paper, not a beep.");
			Out.Add(Event);
		}
		{
			FEchoSfxEvent Event;
			Event.EventId = FName(TEXT("waves_shore"));
			Event.Bus = FName(TEXT("ambience"));
			Event.Priority = 3;
			Event.Source = FName(TEXT("diegetic"));
			Event.Note = TEXT("Lake-shore water — the hub riverfront (L_Hub_Lakemont), the memorial by the river (JE.7). A long bed (287 s).");
			Out.Add(Event);
		}
		return Out;
	}();
	return Events;
}

const FEchoSfxEvent* FEchoAudioData::FindSfxEvent(FName EventId)
{
	for (const FEchoSfxEvent& Event : GetAllSfxEvents())
	{
		if (Event.EventId == EventId)
		{
			return &Event;
		}
	}
	return nullptr;
}

const TArray<FEchoAmbienceBed>& FEchoAudioData::GetAllAmbienceBeds()
{
	static const TArray<FEchoAmbienceBed> Beds = []
	{
		TArray<FEchoAmbienceBed> Out;
		Out.Reserve(14);
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("A1900"));
			Bed.Bed = FName(TEXT("gaslight_street"));
			Bed.Layers.Add(FName(TEXT("coal_smoke")));
			Bed.Layers.Add(FName(TEXT("horse_distant")));
			Bed.Layers.Add(FName(TEXT("gaslight_hiss")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("noir"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("A1989"));
			Bed.Bed = FName(TEXT("miami_street"));
			Bed.Layers.Add(FName(TEXT("palm_wind")));
			Bed.Layers.Add(FName(TEXT("distant_radio_80s")));
			Bed.Layers.Add(FName(TEXT("traffic_distant")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("miami"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("A2008"));
			Bed.Bed = FName(TEXT("rainy_alley"));
			Bed.Layers.Add(FName(TEXT("rain_heavy")));
			Bed.Layers.Add(FName(TEXT("neon_hum")));
			Bed.Layers.Add(FName(TEXT("manhole_steam")));
			Bed.Rain = 1.0f;
			Bed.MusicKey = FName(TEXT("trial1"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("A2010"));
			Bed.Bed = FName(TEXT("bodega_day"));
			Bed.Layers.Add(FName(TEXT("crowd_street")));
			Bed.Layers.Add(FName(TEXT("radio_nearby")));
			Bed.Layers.Add(FName(TEXT("traffic_distant")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("ripple"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S0"));
			Bed.Bed = FName(TEXT("city_evening"));
			Bed.Layers.Add(FName(TEXT("traffic_distant")));
			Bed.Layers.Add(FName(TEXT("crowd_street")));
			Bed.Layers.Add(FName(TEXT("gala_hum")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("gala"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S1"));
			Bed.Bed = FName(TEXT("bodega_street"));
			Bed.Layers.Add(FName(TEXT("traffic_distant")));
			Bed.Layers.Add(FName(TEXT("neon_hum")));
			Bed.Layers.Add(FName(TEXT("crowd_street")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("ripple"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S1a"));
			Bed.Bed = FName(TEXT("block_rebuilt"));
			Bed.Layers.Add(FName(TEXT("traffic_distant")));
			Bed.Layers.Add(FName(TEXT("children_playing")));
			Bed.Layers.Add(FName(TEXT("radio_nearby")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("hope"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S1b"));
			Bed.Bed = FName(TEXT("tech_district"));
			Bed.Layers.Add(FName(TEXT("echo_cars_hum")));
			Bed.Layers.Add(FName(TEXT("surveillance_hum")));
			Bed.Layers.Add(FName(TEXT("crowd_street")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("surveillance"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S2"));
			Bed.Bed = FName(TEXT("war_ruin"));
			Bed.Layers.Add(FName(TEXT("rain_heavy")));
			Bed.Layers.Add(FName(TEXT("distant_shelling")));
			Bed.Layers.Add(FName(TEXT("jets_overhead")));
			Bed.Layers.Add(FName(TEXT("fire_crackle")));
			Bed.Rain = 1.0f;
			Bed.MusicKey = FName(TEXT("war"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S2a"));
			Bed.Bed = FName(TEXT("empty_platform"));
			Bed.Layers.Add(FName(TEXT("rain_heavy")));
			Bed.Layers.Add(FName(TEXT("wind_empty")));
			Bed.Layers.Add(FName(TEXT("train_gone")));
			Bed.Rain = 1.0f;
			Bed.MusicKey = FName(TEXT("war"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S3"));
			Bed.Bed = FName(TEXT("martial_law"));
			Bed.Layers.Add(FName(TEXT("snow_wind")));
			Bed.Layers.Add(FName(TEXT("loudspeaker_decree")));
			Bed.Layers.Add(FName(TEXT("boots_patrol")));
			Bed.Layers.Add(FName(TEXT("crowd_murmur")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("martial"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S3a"));
			Bed.Bed = FName(TEXT("candlelit_room"));
			Bed.Layers.Add(FName(TEXT("rain_night")));
			Bed.Layers.Add(FName(TEXT("wind_empty")));
			Bed.Layers.Add(FName(TEXT("floorboards")));
			Bed.Rain = 0.6f;
			Bed.MusicKey = FName(TEXT("no_home"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S4"));
			Bed.Bed = FName(TEXT("lockdown"));
			Bed.Layers.Add(FName(TEXT("fire_crackle")));
			Bed.Layers.Add(FName(TEXT("smoke_wind")));
			Bed.Layers.Add(FName(TEXT("alarms_distant")));
			Bed.Layers.Add(FName(TEXT("spider_servos")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("lockdown"));
			Out.Add(Bed);
		}
		{
			FEchoAmbienceBed Bed;
			Bed.StateId = FName(TEXT("S5"));
			Bed.Bed = FName(TEXT("restored_morning"));
			Bed.Layers.Add(FName(TEXT("traffic_distant")));
			Bed.Layers.Add(FName(TEXT("crowd_street")));
			Bed.Layers.Add(FName(TEXT("gala_hum")));
			Bed.Rain = 0.0f;
			Bed.MusicKey = FName(TEXT("epilogue"));
			Out.Add(Bed);
		}
		return Out;
	}();
	return Beds;
}

const FEchoAmbienceBed* FEchoAudioData::FindAmbienceBed(FName StateId)
{
	for (const FEchoAmbienceBed& Bed : GetAllAmbienceBeds())
	{
		if (Bed.StateId == StateId)
		{
			return &Bed;
		}
	}
	return nullptr;
}

const TArray<FEchoDuckingContext>& FEchoAudioData::GetAllDuckingContexts()
{
	static const TArray<FEchoDuckingContext> Contexts = []
	{
		TArray<FEchoDuckingContext> Out;
		Out.Reserve(5);
		{
			FEchoDuckingContext Context;
			Context.ContextId = FName(TEXT("convoy_chase"));
			Context.MusicDb = 0.0f;
			Context.AmbienceDb = -3.0f;
			Context.CrowdDb = 0.0f;
			Out.Add(Context);
		}
		{
			FEchoDuckingContext Context;
			Context.ContextId = FName(TEXT("dialogue_choice_open"));
			Context.MusicDb = -12.0f;
			Context.AmbienceDb = -3.0f;
			Context.CrowdDb = 0.0f;
			Out.Add(Context);
		}
		{
			FEchoDuckingContext Context;
			Context.ContextId = FName(TEXT("dialogue_line_playing"));
			Context.MusicDb = -6.0f;
			Context.AmbienceDb = 0.0f;
			Context.CrowdDb = 0.0f;
			Out.Add(Context);
		}
		{
			FEchoDuckingContext Context;
			Context.ContextId = FName(TEXT("gala_speech"));
			Context.MusicDb = 0.0f;
			Context.AmbienceDb = 0.0f;
			Context.CrowdDb = -9.0f;
			Out.Add(Context);
		}
		{
			FEchoDuckingContext Context;
			Context.ContextId = FName(TEXT("ripple_playing"));
			Context.MusicDb = -6.0f;
			Context.AmbienceDb = -6.0f;
			Context.CrowdDb = 0.0f;
			Out.Add(Context);
		}
		return Out;
	}();
	return Contexts;
}

const FEchoDuckingContext* FEchoAudioData::FindDuckingContext(FName ContextId)
{
	for (const FEchoDuckingContext& Context : GetAllDuckingContexts())
	{
		if (Context.ContextId == ContextId)
		{
			return &Context;
		}
	}
	return nullptr;
}
