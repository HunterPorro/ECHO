"""Generate the C++ audio data table from the Python directors.

    python3 Kit/tools/gen_audio_data.py

The Python directors are the source of truth for audio
(audio.py MUSIC_CUES — 41 music cues; SFX_EVENTS — 73 SFX
events; AMBIENCE — 14 timeline-state ambience beds; MIX_DUCKING
— 5 ducking contexts). This script mirrors them into
Source/ECHO/Public/EchoAudioData.h and
Source/ECHO/Private/EchoAudioData.cpp, so the C++ audio director
(code sprint 17) plays the same cues, events, beds, and ducking
the offline validators check — no hand transcription, no drift.

The generated files hold the DATA only (cue moods and tempos,
event buses and priorities, bed layers and music keys, ducking
dB maps). The SOUND itself is an asset: the audio director
holds per-id USoundBase slots the designer assigns on the
laptop (see Docs/cpp-sequences-audio.md). A cue or event with
no sound assigned logs and broadcasts its request delegate —
the sequence or piece still plays, because the sound is a
wiring step, not a playback gate.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any audio director change and re-run
cpp_validate.py; the validator counts the generated entries
(41 cues, 73 events, 14 beds, 5 contexts) and checks every
field against the Python tables.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import audio as AUD


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def main():
    cues = AUD.MUSIC_CUES
    events = AUD.SFX_EVENTS
    beds = AUD.AMBIENCE
    ducking = AUD.MIX_DUCKING

    assert len(cues) == 41, \
        "expected 41 music cues, found %d" % len(cues)
    assert len(events) == 73, \
        "expected 73 SFX events, found %d" % len(events)
    assert len(beds) == 14, \
        "expected 14 ambience beds, found %d" % len(beds)
    assert len(ducking) == 5, \
        "expected 5 ducking contexts, found %d" % len(ducking)

    for name, cue in sorted(cues.items()):
        assert cue["tempo_bpm"] >= 0, \
            "music cue %s has a negative tempo: %r" % (name, cue)
        # tempo_bpm 0 is real: the "spider" cue is silence-led
        # ("silence is the music. One note per sweep") — no pulse.
        assert cue["trigger_beat"], \
            "music cue %s has no trigger beat: %r" % (name, cue)
    for name, event in sorted(events.items()):
        assert event["bus"] in ("music", "sfx", "vo", "ambience", "ui"), \
            "SFX event %s has an unknown bus %r" % (name, event["bus"])
        assert 1 <= event["priority"] <= 5, \
            "SFX event %s has a priority outside 1..5: %r" % (name, event)
        assert event["source"] in ("diegetic", "ui"), \
            "SFX event %s has an unknown source %r" % (name, event)
    for name, bed in sorted(beds.items()):
        assert bed["music_key"] in cues, \
            "ambience bed %s names an unknown music cue %r" % (name, bed["music_key"])
        assert 0.0 <= bed["rain"] <= 1.0, \
            "ambience bed %s has rain outside 0..1: %r" % (name, bed)
    for name, duck in sorted(ducking.items()):
        assert set(duck) <= {"music_db", "ambience_db", "crowd_db"}, \
            "ducking context %s has an unknown bus key: %r" % (name, duck)

    header = """// Audio data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_audio_data.py
// The Python directors are the source of truth
// (audio.py MUSIC_CUES — 41 music cues; SFX_EVENTS — 73 SFX
// events; AMBIENCE — 14 timeline-state ambience beds;
// MIX_DUCKING — 5 ducking contexts). This file mirrors all of
// them, so the C++ audio director (code sprint 17) plays the
// same cues, events, beds, and ducking the offline validators
// check. Plain member assignment is used throughout, not
// aggregate initialisation, so nothing here depends on USTRUCT
// aggregate rules.
//
// This file holds DATA only — cue moods and tempos, event buses
// and priorities, bed layers and music keys, ducking dB maps.
// The sound itself is an asset: the audio director holds
// per-id USoundBase slots the designer assigns on the laptop
// (see Docs/cpp-sequences-audio.md). A cue or event with no
// sound assigned logs and broadcasts its request delegate —
// the sequence or piece still plays.

#pragma once

#include "CoreMinimal.h"
#include "EchoAudioData.generated.h"

// One music cue, mirrored from audio.py MUSIC_CUES. The cue is
// the composition instruction (mood, tempo, trigger and end
// beats); the sound asset is assigned per cue id on the audio
// director (MusicCueSounds), on the laptop.
USTRUCT(BlueprintType)
struct FEchoMusicCue
{
\tGENERATED_BODY()

\t// The cue id, e.g. "funeral", "ripple", "convoy".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName CueId = NAME_None;

\t// The mood, e.g. "sparse piano, rain on the roof".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFString Mood;

\t// Tempo in beats per minute.
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tint32 TempoBpm = 0;

\t// The beat that triggers the cue, e.g. "R02".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName TriggerBeat = NAME_None;

\t// The beat that ends the cue, or NAME_None when it plays on
\t// until something else stops it.
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName EndBeat = NAME_None;
};

// One SFX event, mirrored from audio.py SFX_EVENTS. The event
// is the mix instruction (bus, priority, diegetic vs UI); the
// sound asset is assigned per event id on the audio director
// (SfxSounds), on the laptop.
USTRUCT(BlueprintType)
struct FEchoSfxEvent
{
\tGENERATED_BODY()

\t// The event id, e.g. "glass_break", "ripple_tear".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName EventId = NAME_None;

\t// The mix bus: "music" / "sfx" / "vo" / "ambience" / "ui".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName Bus = NAME_None;

\t// Priority 1..5 (1 = loudest, never ducked away).
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tint32 Priority = 5;

\t// "diegetic" (in the world, played at a location) or "ui"
\t// (played 2D, no location).
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName Source = NAME_None;

\t// What it is, e.g. "Noise +40 (combat.NOISE_GLASS)".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFString Note;
};

// One timeline-state ambience bed, mirrored from audio.py
// AMBIENCE. The bed is the room tone (named bed + layers +
// rain amount) and the music cue it leans on; the bed and
// layer sounds are assigned per state id on the audio
// director, on the laptop.
USTRUCT(BlueprintType)
struct FEchoAmbienceBed
{
\tGENERATED_BODY()

\t// The timeline state, e.g. "S0", "S2", "A2008".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName StateId = NAME_None;

\t// The bed name, e.g. "city_evening", "war_ruin".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName Bed = NAME_None;

\t// The layer names, e.g. "traffic_distant", "rain_heavy".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tTArray<FName> Layers;

\t// Rain amount 0..1 for the state.
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tfloat Rain = 0.0f;

\t// The music cue the state leans on (a MUSIC_CUES id).
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName MusicKey = NAME_None;
};

// One ducking context, mirrored from audio.py MIX_DUCKING.
// A missing bus key means 0 dB for that bus (no duck).
USTRUCT(BlueprintType)
struct FEchoDuckingContext
{
\tGENERATED_BODY()

\t// The context id, e.g. "dialogue_choice_open".
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tFName ContextId = NAME_None;

\t// dB change for the music bus (0 when the context does
\t// not duck music).
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tfloat MusicDb = 0.0f;

\t// dB change for the ambience bus (0 when the context does
\t// not duck ambience).
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tfloat AmbienceDb = 0.0f;

\t// dB change for the crowd bus (0 when the context does
\t// not duck the crowd).
\tUPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
\tfloat CrowdDb = 0.0f;
};

// The generated audio tables: 41 music cues, 73 SFX events,
// 14 ambience beds, 5 ducking contexts.
USTRUCT(BlueprintType)
struct FEchoAudioData
{
\tGENERATED_BODY()

\t// All 41 music cues, in cue-id order.
\tstatic const TArray<FEchoMusicCue>& GetAllMusicCues();

\t// One music cue, or nullptr for an unknown cue id.
\tstatic const FEchoMusicCue* FindMusicCue(FName CueId);

\t// All 73 SFX events, in event-id order.
\tstatic const TArray<FEchoSfxEvent>& GetAllSfxEvents();

\t// One SFX event, or nullptr for an unknown event id.
\tstatic const FEchoSfxEvent* FindSfxEvent(FName EventId);

\t// All 14 ambience beds, in state-id order.
\tstatic const TArray<FEchoAmbienceBed>& GetAllAmbienceBeds();

\t// One ambience bed, or nullptr for an unknown state id.
\tstatic const FEchoAmbienceBed* FindAmbienceBed(FName StateId);

\t// All 5 ducking contexts, in context-id order.
\tstatic const TArray<FEchoDuckingContext>& GetAllDuckingContexts();

\t// One ducking context, or nullptr for an unknown context id.
\tstatic const FEchoDuckingContext* FindDuckingContext(FName ContextId);
};
"""

    lines = []
    lines.append("// Audio data — implementation (generated).")
    lines.append("")
    lines.append('#include "EchoAudioData.h"')
    lines.append("")

    # Music cues.
    lines.append("const TArray<FEchoMusicCue>& FEchoAudioData::GetAllMusicCues()")
    lines.append("{")
    lines.append("\tstatic const TArray<FEchoMusicCue> Cues = []")
    lines.append("\t{")
    lines.append("\t\tTArray<FEchoMusicCue> Out;")
    lines.append("\t\tOut.Reserve(%d);" % len(cues))
    for name in sorted(cues):
        cue = cues[name]
        lines.append("\t\t{")
        lines.append("\t\t\tFEchoMusicCue Cue;")
        lines.append('\t\t\tCue.CueId = FName(TEXT("%s"));' % name)
        lines.append('\t\t\tCue.Mood = TEXT("%s");' % cpp_escape(cue["mood"]))
        lines.append("\t\t\tCue.TempoBpm = %d;" % cue["tempo_bpm"])
        lines.append('\t\t\tCue.TriggerBeat = FName(TEXT("%s"));' % cue["trigger_beat"])
        end = cue["end_beat"]
        if end is None:
            lines.append("\t\t\tCue.EndBeat = NAME_None;")
        else:
            lines.append('\t\t\tCue.EndBeat = FName(TEXT("%s"));' % end)
        lines.append("\t\t\tOut.Add(Cue);")
        lines.append("\t\t}")
    lines.append("\t\treturn Out;")
    lines.append("\t}();")
    lines.append("\treturn Cues;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoMusicCue* FEchoAudioData::FindMusicCue(FName CueId)")
    lines.append("{")
    lines.append("\tfor (const FEchoMusicCue& Cue : GetAllMusicCues())")
    lines.append("\t{")
    lines.append("\t\tif (Cue.CueId == CueId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Cue;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")

    # SFX events.
    lines.append("const TArray<FEchoSfxEvent>& FEchoAudioData::GetAllSfxEvents()")
    lines.append("{")
    lines.append("\tstatic const TArray<FEchoSfxEvent> Events = []")
    lines.append("\t{")
    lines.append("\t\tTArray<FEchoSfxEvent> Out;")
    lines.append("\t\tOut.Reserve(%d);" % len(events))
    for name in sorted(events):
        event = events[name]
        lines.append("\t\t{")
        lines.append("\t\t\tFEchoSfxEvent Event;")
        lines.append('\t\t\tEvent.EventId = FName(TEXT("%s"));' % name)
        lines.append('\t\t\tEvent.Bus = FName(TEXT("%s"));' % event["bus"])
        lines.append("\t\t\tEvent.Priority = %d;" % event["priority"])
        lines.append('\t\t\tEvent.Source = FName(TEXT("%s"));' % event["source"])
        lines.append('\t\t\tEvent.Note = TEXT("%s");' % cpp_escape(event["note"]))
        lines.append("\t\t\tOut.Add(Event);")
        lines.append("\t\t}")
    lines.append("\t\treturn Out;")
    lines.append("\t}();")
    lines.append("\treturn Events;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoSfxEvent* FEchoAudioData::FindSfxEvent(FName EventId)")
    lines.append("{")
    lines.append("\tfor (const FEchoSfxEvent& Event : GetAllSfxEvents())")
    lines.append("\t{")
    lines.append("\t\tif (Event.EventId == EventId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Event;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")

    # Ambience beds.
    lines.append("const TArray<FEchoAmbienceBed>& FEchoAudioData::GetAllAmbienceBeds()")
    lines.append("{")
    lines.append("\tstatic const TArray<FEchoAmbienceBed> Beds = []")
    lines.append("\t{")
    lines.append("\t\tTArray<FEchoAmbienceBed> Out;")
    lines.append("\t\tOut.Reserve(%d);" % len(beds))
    for name in sorted(beds):
        bed = beds[name]
        lines.append("\t\t{")
        lines.append("\t\t\tFEchoAmbienceBed Bed;")
        lines.append('\t\t\tBed.StateId = FName(TEXT("%s"));' % name)
        lines.append('\t\t\tBed.Bed = FName(TEXT("%s"));' % bed["bed"])
        for layer in bed["layers"]:
            lines.append('\t\t\tBed.Layers.Add(FName(TEXT("%s")));' % layer)
        lines.append("\t\t\tBed.Rain = %.1ff;" % bed["rain"])
        lines.append('\t\t\tBed.MusicKey = FName(TEXT("%s"));' % bed["music_key"])
        lines.append("\t\t\tOut.Add(Bed);")
        lines.append("\t\t}")
    lines.append("\t\treturn Out;")
    lines.append("\t}();")
    lines.append("\treturn Beds;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoAmbienceBed* FEchoAudioData::FindAmbienceBed(FName StateId)")
    lines.append("{")
    lines.append("\tfor (const FEchoAmbienceBed& Bed : GetAllAmbienceBeds())")
    lines.append("\t{")
    lines.append("\t\tif (Bed.StateId == StateId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Bed;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")

    # Ducking contexts.
    lines.append("const TArray<FEchoDuckingContext>& FEchoAudioData::GetAllDuckingContexts()")
    lines.append("{")
    lines.append("\tstatic const TArray<FEchoDuckingContext> Contexts = []")
    lines.append("\t{")
    lines.append("\t\tTArray<FEchoDuckingContext> Out;")
    lines.append("\t\tOut.Reserve(%d);" % len(ducking))
    for name in sorted(ducking):
        duck = ducking[name]
        lines.append("\t\t{")
        lines.append("\t\t\tFEchoDuckingContext Context;")
        lines.append('\t\t\tContext.ContextId = FName(TEXT("%s"));' % name)
        lines.append("\t\t\tContext.MusicDb = %.1ff;" % duck.get("music_db", 0))
        lines.append("\t\t\tContext.AmbienceDb = %.1ff;" % duck.get("ambience_db", 0))
        lines.append("\t\t\tContext.CrowdDb = %.1ff;" % duck.get("crowd_db", 0))
        lines.append("\t\t\tOut.Add(Context);")
        lines.append("\t\t}")
    lines.append("\t\treturn Out;")
    lines.append("\t}();")
    lines.append("\treturn Contexts;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoDuckingContext* FEchoAudioData::FindDuckingContext(FName ContextId)")
    lines.append("{")
    lines.append("\tfor (const FEchoDuckingContext& Context : GetAllDuckingContexts())")
    lines.append("\t{")
    lines.append("\t\tif (Context.ContextId == ContextId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Context;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")

    pub = os.path.join(REPO, "Source", "ECHO", "Public", "EchoAudioData.h")
    priv = os.path.join(REPO, "Source", "ECHO", "Private", "EchoAudioData.cpp")
    with open(pub, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(priv, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print("gen_audio_data: wrote %s (%d cues, %d events, %d beds, %d contexts)"
          % (pub, len(cues), len(events), len(beds), len(ducking)))


if __name__ == "__main__":
    main()
