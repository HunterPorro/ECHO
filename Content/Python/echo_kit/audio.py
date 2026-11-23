"""Audio / sound design layer — pure data + session logic, no `unreal` import.

What this is: the sound of the game as data the directors (and, on the
laptop, MetaSounds / Sound Cues) read. Per-state ambience, music cues
per chapter, SFX hooks for every mechanic that already exists (combat
noise, traversal grip, the convoy, the spider, the ripple, the defib),
footstep surfaces, and VO placeholders for every dialogue line in the
game. Thirty-four audio files ARE on disk (see SOURCED_AUDIO below):
rain + thunder (two takes), two applause takes, rain, rain on a
veranda, a squeaky door, paper pages, crowd cheer, a civil-defence
siren, a rung glass, a ticking clock, fireworks, church bells,
lake-shore waves, rain against a window, trickling water, an old
school bell, fast keyboard typing, a rainforest walk with
birdsong, a forest ambience bed, a country night bed, an ink pen
scratching, harp harmonics, bubbling water, a dozen children at
play, liquid poured, a metal cabinet door jarring, a telephone ringing,
a steam engine, a gentle breeze with birdsong, a propeller-airplane
cabin drone, morse-code beeps, and dry grass burning in an open
fireplace — all
public domain from Wikimedia Commons, SHA-1 verified. Everything else in
SOUND_CATALOGUE is to-pull, and no download was attempted for
anything login-gated.

Rules, taken from the design doc and the systems already built:
    - The headache meter is also an audio cue: a high-pitched ring
      that rises with headache (Timeline Sight, ripples, time travel).
      Headache is a vignette visually (hud.py); it is a ring audibly.
    - Dialogue ducks music by 12 dB while a choice is open, and by
      6 dB while a response line plays. The gala speech ducks the
      crowd, not the other way round.
    - The ripple has a sound: paper tearing, then a low wave. The
      paper-tear look (visual_design.RIPPLE_LOOK) gets a paper-tear
      sound here — the two stay in step.
    - The elevator plays music. The script says so (ch. 16, glass
      elevator, "elevator music" while under fire). The music is
      diegetic: it comes from the elevator, and it stops when the
      doors open.
    - No real-world licensed music, no real brands in cue names.
      Fictional brands only (hud.FICTIONAL_BRANDS).

Laptop steps (see Docs/audio-menus-accessibility.md §1): pull the
catalogue entries, import as WAV, build MetaSounds / Sound Cues per
the AUDIO_BLUEPRINTS table, wire AudioSession to the directors'
events, record VO (or use the placeholder TTS read — see VO below).
"""
from . import combat as CB
from . import dialogue as DLG
from . import timeline as TL
from . import traversal as TRV

# ---------------------------------------------------------------------------
# Ambience — one bed per timeline state (+ the anchor eras).
# bed: the continuous loop. layers: what sits on top of it. music_key:
# which music cue family the state leans on (MUSIC_CUES). rain: 0..1.
# ---------------------------------------------------------------------------
AMBIENCE = {
    # Bright states: warm, clean, lived-in.
    "S0": {"bed": "city_evening", "layers": ["traffic_distant", "crowd_street", "gala_hum"],
           "rain": 0.0, "music_key": "gala", "note": "Blue hour, gala night: warm, busy, clean."},
    "S1": {"bed": "bodega_street", "layers": ["traffic_distant", "neon_hum", "crowd_street"],
           "rain": 0.0, "music_key": "ripple", "note": "Twilight, last light, warm bodega neon."},
    "S1a": {"bed": "block_rebuilt", "layers": ["traffic_distant", "children_playing", "radio_nearby"],
            "rain": 0.0, "music_key": "hope", "note": "Hopeful, uneasy, warm sodium lamps."},
    "S1b": {"bed": "tech_district", "layers": ["echo_cars_hum", "surveillance_hum", "crowd_street"],
            "rain": 0.0, "music_key": "surveillance", "note": "Sleek, branded, teal surveillance hum."},
    # Torn states: rain, fire, smoke, snow.
    "S2": {"bed": "war_ruin", "layers": ["rain_heavy", "distant_shelling", "jets_overhead", "fire_crackle"],
           "rain": 1.0, "music_key": "war", "note": "Cold rainy night, orange fire, desaturated ash."},
    "S2a": {"bed": "empty_platform", "layers": ["rain_heavy", "wind_empty", "train_gone"],
            "rain": 1.0, "music_key": "war", "note": "Empty, grey, rain — the line is gone."},
    "S3": {"bed": "martial_law", "layers": ["snow_wind", "loudspeaker_decree", "boots_patrol", "crowd_murmur"],
           "rain": 0.0, "music_key": "martial", "note": "Grey, floodlights, smoke + snow."},
    "S3a": {"bed": "candlelit_room", "layers": ["rain_night", "wind_empty", "floorboards"],
            "rain": 0.6, "music_key": "no_home", "note": "Candlelit, rain at night — Josh's house is not his."},
    "S4": {"bed": "lockdown", "layers": ["fire_crackle", "smoke_wind", "alarms_distant", "spider_servos"],
           "rain": 0.0, "music_key": "lockdown", "note": "Burning, smoke + ash, orange fire."},
    "S5": {"bed": "restored_morning", "layers": ["traffic_distant", "crowd_street", "gala_hum"],
           "rain": 0.0, "music_key": "epilogue", "note": "Golden hour, humid, warm — the gala again."},
    # Anchors.
    "A2008": {"bed": "rainy_alley", "layers": ["rain_heavy", "neon_hum", "manhole_steam"],
              "rain": 1.0, "music_key": "trial1", "note": "Cold rainy night, red/blue neon on wet asphalt."},
    "A1989": {"bed": "miami_street", "layers": ["palm_wind", "distant_radio_80s", "traffic_distant"],
              "rain": 0.0, "music_key": "miami", "note": "Sun-bleached golden hour, pastels, dirt."},
    "A1900": {"bed": "gaslight_street", "layers": ["coal_smoke", "horse_distant", "gaslight_hiss"],
              "rain": 0.0, "music_key": "noir", "note": "Sepia noir, gaslight, coal smoke."},
    "A2010": {"bed": "bodega_day", "layers": ["crowd_street", "radio_nearby", "traffic_distant"],
              "rain": 0.0, "music_key": "ripple", "note": "2010, the robbery day — an ordinary day, until it is not."},
}

# ---------------------------------------------------------------------------
# Music cues — one per story beat family. trigger_beat is the beat that
# starts it; end_beat (if any) is the beat that stops it. All cues are
# original / library music to be sourced, never licensed songs.
# ---------------------------------------------------------------------------
MUSIC_CUES = {
    "gala": {"mood": "warm, stately, strings + piano", "tempo_bpm": 72,
             "trigger_beat": "P01", "end_beat": "P05",
             "note": "The unveiling: stately, then the crowd swells on the reveal."},
    "funeral": {"mood": "sparse piano, rain on the roof", "tempo_bpm": 52,
                "trigger_beat": "R02", "end_beat": "R03",
                "note": "The rainy funeral — almost nothing, on purpose."},
    "investigation": {"mood": "low pulse, ticking, no melody", "tempo_bpm": 90,
                      "trigger_beat": "R03", "end_beat": "T01",
                      "note": "The board: a pulse, not a tune."},
    "trial1": {"mood": "tense, rain, held strings", "tempo_bpm": 84,
               "trigger_beat": "B01", "end_beat": "B12",
               "note": "2008: cold, held, waiting for the shot."},
    "ripple": {"mood": "paper-tear shimmer, detuned piano", "tempo_bpm": 60,
               "trigger_beat": "B11", "end_beat": None,
               "note": "Plays under every live ripple; the detune is the tell."},
    "hope": {"mood": "warm, small, a single guitar", "tempo_bpm": 66,
             "trigger_beat": "T2B.12", "end_beat": None,
             "note": "The saved block: hopeful, uneasy."},
    "surveillance": {"mood": "clean, glassy, too perfect", "tempo_bpm": 96,
                     "trigger_beat": "T3B.12", "end_beat": None,
                     "note": "Rivers' City: utopian on the surface, controlled underneath."},
    "war": {"mood": "low drones, distant drums, no melody", "tempo_bpm": 70,
            "trigger_beat": "J07.1", "end_beat": "J11B.7",
            "note": "S2: the war bed. Drums only when the bombs land."},
    "martial": {"mood": "cold brass, march, snow", "tempo_bpm": 88,
                "trigger_beat": "J12.1", "end_beat": "J13.3",
                "note": "Martial law: a march that never quite resolves."},
    "no_home": {"mood": "a lullaby, wrong key", "tempo_bpm": 58,
                "trigger_beat": "J13C.1", "end_beat": None,
                "note": "S3a: the lullaby from Josh's childhood, in the wrong house."},
    "lockdown": {"mood": "alarms, low pulse, spider servos", "tempo_bpm": 100,
                 "trigger_beat": "J15.1", "end_beat": "J17.4",
                 "note": "Lockdown: the pulse never stops."},
    "convoy": {"mood": "driving, engine pulse, helicopter rotor", "tempo_bpm": 118,
               "trigger_beat": "J10.1", "end_beat": "J10.8",
               "note": "The convoy chase: the engine is the drum."},
    "spider": {"mood": "silence, then a single high note on the sweep", "tempo_bpm": 0,
               "trigger_beat": "J16.1", "end_beat": "J16.4",
               "note": "The spider: silence is the music. One note per sweep."},
    "elevator": {"mood": "diegetic elevator music, tinny, cheerful", "tempo_bpm": 92,
                 "trigger_beat": "J16.2", "end_beat": "J16.3",
                 "note": "Diegetic — from the elevator speaker. Stops when the doors open."},
    "miami": {"mood": "80s synth, warm, sun-bleached", "tempo_bpm": 104,
              "trigger_beat": "J18.1", "end_beat": "J19.4",
              "note": "1989 Miami: synth, but tired — the city is dirty, not glossy."},
    "epilogue": {"mood": "the gala theme, slower, one voice", "tempo_bpm": 60,
                 "trigger_beat": "JE.1", "end_beat": "JE.3",
                 "note": "The same theme as P01, ten years later, slower."},
    "noir": {"mood": "muted trumpet, rain on a fire escape", "tempo_bpm": 64,
             "trigger_beat": "A4B.1", "end_beat": None,
             "note": "Early-1900s Chicago: sepia, muted."},
    # Audio deepening 2 (Nov 21): six more cues, one per story family
    # the first pass never scored. All original / library music to be
    # sourced, never licensed songs.
    "historic": {"mood": "old instruments, a single flute, no drums", "tempo_bpm": 66,
                 "trigger_beat": "H1B.1", "end_beat": None,
                 "note": "The historic quests (ch. 13b): the past sounds older than the present."},
    "rivers": {"mood": "cold piano, one note at a time, no warmth", "tempo_bpm": 58,
               "trigger_beat": "RV1B.1", "end_beat": None,
               "note": "The Rivers interludes: played as Rivers, the music is his — cold, controlled."},
    "trial2": {"mood": "low strings, smoke, a held breath", "tempo_bpm": 76,
               "trigger_beat": "T2B.1", "end_beat": None,
               "note": "Trial 2 (1978): the tenement before the fire — warm, then it is not."},
    "march": {"mood": "unarmed crowd, footsteps in time, no brass", "tempo_bpm": 100,
              "trigger_beat": "J14.1", "end_beat": None,
              "note": "The march (ch. 14): footsteps are the drum. No military brass — this crowd is unarmed."},
    "confrontation": {"mood": "two pianos, out of sync, resolving", "tempo_bpm": 70,
                      "trigger_beat": "J17.1", "end_beat": None,
                      "note": "The campus confrontation (ch. 17): Rivers and Josh, two themes that will not fit together."},
    "memorial": {"mood": "a single voice, then the bells", "tempo_bpm": 54,
                 "trigger_beat": "JE.7", "end_beat": None,
                 "note": "The memorial (JE.7): almost nothing, then the church bells from the new file."},
    # Audio deepening 3 (Nov 22): six more cues — one per H21-H25
    # historic quest, plus Trial 5. Each starts on its quest's
    # arrival beat, so the past sounds different quest by quest.
    "copernicus": {"mood": "a single lute, the stars, no drums", "tempo_bpm": 66,
                   "trigger_beat": "H21B.1", "end_beat": None,
                   "note": "Frombork 1543 (H21): the sky, as music — old, patient, unhurried."},
    "mendel": {"mood": "a garden, a single cello, counting", "tempo_bpm": 60,
               "trigger_beat": "H22B.1", "end_beat": None,
               "note": "Brno 1865 (H22): the monastery garden — quiet, ordered, a ratio underneath."},
    "pasteur": {"mood": "a laboratory, glass, a held note", "tempo_bpm": 64,
                "trigger_beat": "H23B.1", "end_beat": None,
                "note": "Paris 1885 (H23): the lab — glass and a held note, then the vial."},
    "goodall": {"mood": "forest, a single flute, birdsong", "tempo_bpm": 70,
                "trigger_beat": "H24B.1", "end_beat": None,
                "note": "Gombe 1960 (H24): the forest — a flute under the real birdsong bed."},
    "carson": {"mood": "a quiet field, a single piano, no drums", "tempo_bpm": 58,
               "trigger_beat": "H25B.1", "end_beat": None,
               "note": "Silver Spring 1962 (H25): a field gone quiet — the piano says what the birds do not."},
    "courthouse": {"mood": "a gavel, low strings, a held breath", "tempo_bpm": 72,
                   "trigger_beat": "T5B.1", "end_beat": None,
                   "note": "Trial 5 (1980s): the courthouse — the room holds its breath until the ruling."},
    # Audio deepening 4 (Nov 22): six more cues — one per H26-H30
    # historic quest, plus the wall map. Each starts on its quest's
    # arrival beat (or, for the wall map, on the ledger decision),
    # so the past sounds different quest by quest.
    "euclid": {"mood": "a library, a single flute, counting", "tempo_bpm": 60,
               "trigger_beat": "H26B.1", "end_beat": None,
               "note": "Alexandria c. 300 BCE (H26): the library — quiet, ordered, a proof underneath."},
    "pythagoras": {"mood": "a lyre, a single voice, numbers", "tempo_bpm": 66,
                   "trigger_beat": "H27B.1", "end_beat": None,
                   "note": "Croton c. 530 BCE (H27): the school — a lyre under the harp harmonics."},
    "fleming": {"mood": "glass, a low hum, a green ring", "tempo_bpm": 64,
                "trigger_beat": "H28B.1", "end_beat": None,
                "note": "London 1928 (H28): the lab — glass and a low hum, then the mould."},
    "salk": {"mood": "a school hall, a single piano, hopeful", "tempo_bpm": 72,
             "trigger_beat": "H29B.1", "end_beat": None,
             "note": "Pittsburgh 1955 (H29): the trial — hopeful, ordered, children in the hall."},
    "franklin": {"mood": "a darkroom, a single cello, held light", "tempo_bpm": 58,
                 "trigger_beat": "H30B.1", "end_beat": None,
                 "note": "London 1953 (H30): the darkroom — a cello under the pour, the helix in the photograph."},
    "wallmap": {"mood": "paper, a held breath, the office at night", "tempo_bpm": 60,
                "trigger_beat": "RV7B.3", "end_beat": None,
                "note": "The Ledger (RV7B.3): the wall map — the decision, not the room. Paper and a held breath."},
    # Audio deepening 5 (Nov 22): six more cues — one per H31-H35
    # historic quest, plus the safe house. Each starts on its quest's
    # arrival beat (or, for the safe house, on the print-shop quest's
    # last beat, when the FAR paper exists to be read aloud), so the
    # past sounds different quest by quest.
    "bell": {"mood": "a telephone, a held breath, a first call", "tempo_bpm": 60,
             "trigger_beat": "H31B.1", "end_beat": None,
             "note": "Boston 1876 (H31): the workshop — a receiver, a held breath, a first call."},
    "edison": {"mood": "a steam engine, glass, a held note", "tempo_bpm": 64,
               "trigger_beat": "H32B.1", "end_beat": None,
               "note": "Menlo Park 1879 (H32): the laboratory — steam under the floor, glass above it."},
    "wrights": {"mood": "wind, a dune, a wing", "tempo_bpm": 66,
                "trigger_beat": "H33B.1", "end_beat": None,
                "note": "Kitty Hawk 1903 (H33): the dunes — wind, and a wing that holds it."},
    "earhart": {"mood": "an engine drone, the Atlantic, alone", "tempo_bpm": 72,
                "trigger_beat": "H34B.1", "end_beat": None,
                "note": "Harbour Grace 1932 (H34): the field — an engine drone, and the Atlantic ahead."},
    "armstrong": {"mood": "silence, then beeps, then a step", "tempo_bpm": 58,
                  "trigger_beat": "H35B.1", "end_beat": None,
                  "note": "The Moon 1969 (H35): the surface — silence, then beeps, then a step."},
    "safehouse": {"mood": "a fire, a paper read aloud, a room that is safe", "tempo_bpm": 60,
                  "trigger_beat": "Q_S3_APPRENTICE.B6", "end_beat": None,
                  "note": "The safe house (Q_S3_APPRENTICE.B6): the press prints, the paper is read aloud by the fire — the room is safe, for tonight."},
}

# ---------------------------------------------------------------------------
# SFX events — one entry per mechanic that already exists in the game.
# bus: master / music / sfx / vo / ambience. priority: 1 (loudest) .. 5.
# source: where the sound comes from in the fiction (diegetic) or "ui".
# Every combat noise value in combat.py has a matching SFX here.
# ---------------------------------------------------------------------------
SFX_EVENTS = {
    # Footsteps — one per surface the level builders actually use.
    "footstep_marble": {"bus": "sfx", "priority": 4, "source": "diegetic",
                        "note": "Gala hall, Rivers home — hard, clean, a little echo."},
    "footstep_wood": {"bus": "sfx", "priority": 4, "source": "diegetic",
                      "note": "Rivers home, killers' house, the bodega — creaks."},
    "footstep_asphalt_wet": {"bus": "sfx", "priority": 4, "source": "diegetic",
                             "note": "Trial 1 / Riverside streets — wet, splashing."},
    "footstep_concrete": {"bus": "sfx", "priority": 4, "source": "diegetic",
                          "note": "Sewers, FAR warehouse, campus — flat, hard."},
    "footstep_snow": {"bus": "sfx", "priority": 4, "source": "diegetic",
                      "note": "S3 bridge and streets — crunch, muffled."},
    "footstep_metal": {"bus": "sfx", "priority": 4, "source": "diegetic",
                       "note": "Fire escapes, scaffolding, the L-train girder — rings."},
    "footstep_carpet": {"bus": "sfx", "priority": 5, "source": "diegetic",
                        "note": "Gala aisle — almost silent. Stealth likes carpet."},
    "footstep_leaves": {"bus": "sfx", "priority": 4, "source": "diegetic",
                       "note": "Gombe forest floor, Silver Spring field — leaf litter, crunch, muffled. No file sourced yet; to-pull (see SOUND_CATALOGUE)."},
    # Combat / stealth — values match combat.py (glass +40, trip +25, gunshot +100).
    "glass_break": {"bus": "sfx", "priority": 1, "source": "diegetic",
                    "note": "Noise +40 (combat.NOISE_GLASS). The sound that gives you away."},
    "trip_stumble": {"bus": "sfx", "priority": 2, "source": "diegetic",
                     "note": "Noise +25 (combat.NOISE_TRIP)."},
    "gunshot": {"bus": "sfx", "priority": 1, "source": "diegetic",
                "note": "Noise +100 (combat.NOISE_GUNSHOT). Unsilenced."},
    "gunshot_suppressed": {"bus": "sfx", "priority": 2, "source": "diegetic",
                           "note": "Tyler's shot, B09 — a cough, not a crack."},
    "suspicion_rise": {"bus": "sfx", "priority": 3, "source": "ui",
                       "note": "A rising tick as suspicion climbs (45%/s). Text twin: the % is shown."},
    "detection_reset": {"bus": "sfx", "priority": 3, "source": "ui",
                        "note": "100% detection: the beat resets to its checkpoint. Never a death."},
    # Time travel / ripple / sight.
    "ripple_tear": {"bus": "sfx", "priority": 1, "source": "diegetic",
                    "note": "Paper tearing, then a low wave. Matches visual_design.RIPPLE_LOOK."},
    "ripple_warning": {"bus": "sfx", "priority": 2, "source": "ui",
                       "note": "Headache ring + a torn-paper sound, before a live ripple."},
    "portal_hum": {"bus": "sfx", "priority": 2, "source": "diegetic",
                   "note": "Project Isabella portal: low hum, rising on launch."},
    "snap_back": {"bus": "sfx", "priority": 1, "source": "diegetic",
                  "note": "The violent pull back (B11, T2B.11, T3B.11): a rip + a thud + silence."},
    "sight_flicker": {"bus": "sfx", "priority": 3, "source": "ui",
                      "note": "Timeline Sight on/off: a flicker, like a bad TV."},
    "headache_ring": {"bus": "sfx", "priority": 2, "source": "ui",
                      "note": "High ring that rises with the headache meter (0..100). Muted by the headache setting."},
    "fixed_point_snap": {"bus": "sfx", "priority": 1, "source": "diegetic",
                         "note": "A3B.7: touching isabella_death. A snap, +25 headache."},
    # Set pieces.
    "defib_beep": {"bus": "sfx", "priority": 2, "source": "diegetic",
                   "note": "Convoy defib, 5 beats (J10.5): beep, charge, shock, flatline, return."},
    "helicopter_rotor": {"bus": "sfx", "priority": 2, "source": "diegetic",
                         "note": "Convoy cover (J10.7): rotor wash over the gates."},
    "ram_impact": {"bus": "sfx", "priority": 1, "source": "diegetic",
                   "note": "Convoy ram / PIT flip (J10.2, J10.4): metal + slow-mo hush."},
    "spider_scan": {"bus": "sfx", "priority": 2, "source": "diegetic",
                    "note": "Spider sweep, 8 s (combat.SPIDER_SWEEP_SECONDS): a rising servo whine."},
    "elevator_music": {"bus": "sfx", "priority": 3, "source": "diegetic",
                       "note": "Diegetic elevator music, ch. 16. Stops when the doors open."},
    "train_collapse": {"bus": "sfx", "priority": 1, "source": "diegetic",
                       "note": "Severed Line (J11B.7): track tears, roof goes, line dissolves."},
    "crowd_murmur": {"bus": "ambience", "priority": 3, "source": "diegetic",
                     "note": "Protest crowd, 2,000 + 1,500 + 500 (cap 5,000): a murmur that swells."},
    "protest_chant": {"bus": "ambience", "priority": 3, "source": "diegetic",
                      "note": "The march (ch. 14): unarmed, loud, rhythmic."},
    "rain_heavy": {"bus": "ambience", "priority": 3, "source": "diegetic",
                   "note": "S2 / A2008 rain bed. Rain on glass in the gala is a separate, quieter layer."},
    "thunder": {"bus": "ambience", "priority": 2, "source": "diegetic",
                "note": "Distant, low — never a jump scare."},
    # Story / interaction.
    "camera_shutter": {"bus": "sfx", "priority": 3, "source": "diegetic",
                       "note": "Red-carpet photos (P01), the Courier's photograph quest."},
    "applause": {"bus": "ambience", "priority": 3, "source": "diegetic",
                 "note": "The gala crowd on the reveal (P03). Ducks under the speech."},
    "door_creak": {"bus": "sfx", "priority": 3, "source": "diegetic",
                   "note": "Cortaz's door, the sewer door, the lab door."},
    "gas_hiss": {"bus": "sfx", "priority": 2, "source": "diegetic",
                 "note": "A04 cover-up: the stove gas, before the candle."},
    "match_strike": {"bus": "sfx", "priority": 2, "source": "diegetic",
                     "note": "John's candle (B10), Rivers' candle (A04)."},
    "keycard_beep": {"bus": "sfx", "priority": 3, "source": "diegetic",
                     "note": "The guard-room keycard (ch. 15), the 2010 keycard micro-ripple."},
    "checkpoint": {"bus": "sfx", "priority": 4, "source": "ui",
                   "note": "A soft paper-tear tick when a checkpoint is reached. Never a fanfare."},
    "quest_complete": {"bus": "sfx", "priority": 3, "source": "ui",
                       "note": "A torn-paper note sound. Expired quests get the tear, not the chime."},
    "quest_expired": {"bus": "sfx", "priority": 3, "source": "ui",
                      "note": "The Erased sound: a page tearing, then quiet."},
    "echo_found": {"bus": "sfx", "priority": 3, "source": "ui",
                   "note": "Finding an Echo (Timeline Sight only): a faint, familiar sound."},
    "ui_select": {"bus": "sfx", "priority": 5, "source": "ui",
                  "note": "Menu select: paper, not a beep."},
    "ui_back": {"bus": "sfx", "priority": 5, "source": "ui",
                "note": "Menu back: a page turning."},
    # Audio sprint (Nov 21): six more events, one per new sourced /
    # verified file below. Each names the beat / map it belongs to.
    "rain_roof": {"bus": "ambience", "priority": 3, "source": "diegetic",
                  "note": "Rain on a roof — the funeral (R02), the veranda (A2010). Quieter than rain_heavy, no thunder."},
    "paper_pages": {"bus": "sfx", "priority": 4, "source": "diegetic",
                    "note": "Paper pages turning — the journal, the Ledger, ui_select / ui_back. The paper motif, as sound."},
    "siren_wail": {"bus": "sfx", "priority": 2, "source": "diegetic",
                   "note": "Civil-defence siren — lockdown S4, martial-law loudspeakers (J15.1). The alarms_distant layer, as an event."},
    "glass_ring": {"bus": "sfx", "priority": 3, "source": "diegetic",
                   "note": "A wine glass rung at the gala (P01) — the toast before the speech. A ring, not a break."},
    "door_squeak": {"bus": "sfx", "priority": 3, "source": "diegetic",
                    "note": "Squeaky door — the killers' house (A02), the sewer door (ch. 11), the lab door (S01)."},
    "crowd_cheer": {"bus": "ambience", "priority": 3, "source": "diegetic",
                    "note": "Crowd cheer — the gala reveal (P03) second take, the protest cheer (Q_HUB_RECRUIT.B2)."},
    # Audio deepening 2 (Nov 21): six more events, one per new sourced
    # file below. Each names the beat / map it belongs to.
    "clock_tick": {"bus": "sfx", "priority": 3, "source": "diegetic",
                   "note": "Clock ticking — the investigation board (R03), the Trial 1 wait (B01), Rivers' office (RV1B.1). The investigation's metronome."},
    "fireworks_burst": {"bus": "ambience", "priority": 2, "source": "diegetic",
                        "note": "Fireworks — the restored-morning celebration (S5), the unveiling again (JE.9). Distant, over the city, never a jump scare."},
    "church_bells": {"bus": "ambience", "priority": 3, "source": "diegetic",
                     "note": "Church bells — the funeral (R02) second layer, the memorial (JE.7). The memorial cue's bell, as a real file."},
    "storm_bed": {"bus": "ambience", "priority": 3, "source": "diegetic",
                  "note": "Rain + thunder, second take — the S2 storm bed variation, Trial 1 (B01). Shorter (19 s) than the 60 s first take."},
    "waves_shore": {"bus": "ambience", "priority": 3, "source": "diegetic",
                    "note": "Lake-shore water — the hub riverfront (L_Hub_Lakemont), the memorial by the river (JE.7). A long bed (287 s)."},
    "rain_window": {"bus": "ambience", "priority": 3, "source": "diegetic",
                    "note": "Rain against a window — Rivers' home (L_Intro_RiversHome), the candlelit room (S3a). Quieter and closer than rain_roof."},
    # Audio deepening 3 (Nov 22): six more events, one per new sourced
    # file below. Each names the beat / map it belongs to.
    "sewer_trickle": {"bus": "ambience", "priority": 3, "source": "diegetic",
                      "note": "Trickling water — the sewers (L_Josh_Sewers, J11.3), the storm drain (Q_LAB_SEWER). A 96 s bed, looped."},
    "school_bell": {"bus": "sfx", "priority": 3, "source": "diegetic",
                    "note": "An old school bell — the Miami High hallway (L_Miami1989, J18.1). Twenty seconds, rung once, then the hall is quiet."},
    "keyboard_typing": {"bus": "sfx", "priority": 4, "source": "diegetic",
                        "note": "Fast copy-typing on a chunky keyboard — Rivers' office (L_Rivers_Office, RV1B.1). The sound of the man working, not thinking."},
    "rainforest_birds": {"bus": "ambience", "priority": 3, "source": "diegetic",
                         "note": "A rainforest walk with birdsong — Gombe 1960 (L_Historic_Gombe1960, H24B.1). Thirty seconds, looped under the goodall cue."},
    "forest_wind": {"bus": "ambience", "priority": 3, "source": "diegetic",
                    "note": "Forest ambience — birds, crow, wind (L_Historic_Frombork1543, H21B.1; L_Historic_Brno1865, H22B.1). A 123 s bed, the longest historic bed."},
    "night_village": {"bus": "ambience", "priority": 3, "source": "diegetic",
                      "note": "Night village ambience — the hub after dark (L_Hub_Lakemont), the S3a candlelit room (J13C.1). Thirty-four seconds, looped."},
    # Audio deepening 4 (Nov 22): six more events, one per new sourced
    # file below. Each names the beat / map it belongs to.
    "inkpen_scratch": {"bus": "sfx", "priority": 4, "source": "diegetic",
                       "note": "An ink pen scratching on paper — the Alexandria library (L_Historic_Alexandria300, H26B.2). Twenty seconds, looped under the euclid cue."},
    "harp_harmonics": {"bus": "ambience", "priority": 3, "source": "diegetic",
                       "note": "Harp harmonics — the Croton school (L_Historic_Croton530, H27B.2). Ten seconds, a single string, looped under the pythagoras cue."},
    "lab_bubbling": {"bus": "ambience", "priority": 3, "source": "diegetic",
                     "note": "Water bubbling — the cultures in Fleming's lab (L_Historic_London1928, H28B.2). Fifty-one seconds, looped."},
    "playground_kids": {"bus": "ambience", "priority": 3, "source": "diegetic",
                        "note": "A dozen children at play — the Pittsburgh trial hall (L_Historic_Pittsburgh1955, H29B.2). Forty-nine seconds. The children are participants, never a target, never in danger on screen."},
    "darkroom_pour": {"bus": "sfx", "priority": 3, "source": "diegetic",
                      "note": "Liquid poured — the darkroom trays (L_Historic_London1953, H30B.2). Twenty-two seconds. Chemicals into the tray, then the photograph."},
    "locker_door_metal": {"bus": "sfx", "priority": 3, "source": "diegetic",
                          "note": "A metal cabinet door jarring — the Miami High lockers (L_Miami1989, J18.1/J18.2), the Blender locker_row prop. Thirteen seconds."},
    # Audio deepening 5 (Nov 22): six more events, one per new sourced
    # file below. Each names the beat / map it belongs to.
    "telephone_ring": {"bus": "sfx", "priority": 3, "source": "diegetic",
                       "note": "The telephone ring — the earpiece ring in Bell's workshop (L_Historic_Boston1876, H31B.7 Hold the Receiver). Forty seconds: a modern touch-tone dial and the ring from the earpiece; the game uses the ring only — the dial tones are a known anachronism, trim on the laptop."},
    "steam_engine": {"bus": "ambience", "priority": 3, "source": "diegetic",
                     "note": "The steam engine driving the dynamo — the Menlo Park yard (L_Historic_MenloPark1879, H32B.2). Forty-five seconds, looped under the edison cue."},
    "dune_breeze": {"bus": "ambience", "priority": 3, "source": "diegetic",
                    "note": "A gentle breeze with a blackcap and a chaffinch singing — the Kitty Hawk dunes (L_Historic_KittyHawk1903, H33B.1). Thirty-three seconds, looped under the wrights cue."},
    "airplane_cabin": {"bus": "ambience", "priority": 3, "source": "diegetic",
                       "note": "The cabin drone of a propeller airplane, microphone away from the computer — the Vega (L_Historic_HarbourGrace1932, H34B.2). Twenty seconds, looped under the earhart cue."},
    "morse_beeps": {"bus": "sfx", "priority": 3, "source": "diegetic",
                    "note": "Radio beeps — the lunar module's radio (L_Historic_Moon1969, H35B.2). Six seconds: the beeps literally spell \"morse code\" — used as radio beeps, not as a message."},
    "fireplace_burning": {"bus": "ambience", "priority": 3, "source": "diegetic",
                          "note": "Dry grass burning in an open fireplace — the safe-house hearth (L_Josh_FAR). Twenty-five seconds, looped under the safehouse cue. The fuel is dry grass, not logs; the crackle is the point."},
    # Code sprint 18 (Nov 22): the four tool sounds — the C++
    # tool effects (EchoToolEffects, code sprints 15-16) already
    # play them through four USoundBase slots, and the audio
    # director (code sprint 17) plays them through its SfxSounds
    # map once assigned. No file sourced yet; to-pull (see
    # SOUND_CATALOGUE). Each names the tool / beat it belongs to.
    "S_FlareIgnition": {"bus": "sfx", "priority": 2, "source": "diegetic",
                        "note": "A road flare struck — the flare gun (weapons.py flare_gun), Trial 1 / the hub streets. A strike, then the burn loop takes over."},
    "S_FlareBurnLoop": {"bus": "sfx", "priority": 3, "source": "diegetic",
                        "note": "A road flare burning — looping, 30 s (EchoCombat.FlareDurationSeconds), attached to the flare light. Red-orange hiss and crackle; stops when the light goes out."},
    "S_SmokePop": {"bus": "sfx", "priority": 2, "source": "diegetic",
                   "note": "A smoke canister popping — the smoke canister (weapons.py smoke_canister), the 800 cm cloud. A hiss-burst, then the hiss loop takes over."},
    "S_SmokeHiss": {"bus": "sfx", "priority": 3, "source": "diegetic",
                    "note": "A smoke cloud hissing — looping, 20 s (EchoCombat.SmokeDurationSeconds), attached to the cloud emitter. Stops when the cloud clears."},
}

# Footstep surface per map (the level builders' floors, in one place).
FOOTSTEP_SURFACES = {
    "L_Prologue_Gala": "footstep_marble",
    "L_Intro_RiversHome": "footstep_wood",
    "L_Intro_Funeral": "footstep_concrete",
    "L_Intro_KillersHouse": "footstep_wood",
    "L_Intro_Lab": "footstep_metal",
    "L_Trial1_Riverside2008": "footstep_asphalt_wet",
    "L_Hub_Lakemont": "footstep_asphalt_wet",
    "L_Josh_Riverside": "footstep_concrete",
    "L_Josh_Sewers": "footstep_concrete",
    "L_Josh_FAR": "footstep_wood",
    "L_Josh_Campus": "footstep_concrete",
    "L_Miami1989": "footstep_asphalt_wet",
    "L_Anchor_Bodega2010": "footstep_wood",
    "L_Anchor_RobberyNight": "footstep_carpet",
    "L_Anchor_Chicago1900s": "footstep_wood",
    "L_Rivers_Office": "footstep_marble",
    "L_Trial2_Riverside1978": "footstep_asphalt_wet",
    "L_Trial3_Midtown1990s": "footstep_carpet",
    "L_Trial4_Elevated1960s": "footstep_metal",
    "L_Trial5_Courthouse1980s": "footstep_marble",
    "L_Trial6_Family1990s": "footstep_wood",
    "L_Trial7_CityHall": "footstep_marble",
    "L_Trial7_CityHall": "footstep_marble",
    # Historic maps H21-H25 (audio deepening 3): stone tower and
    # monastery paths are hard surfaces; the Paris lab is metal; the
    # forest and the field get the new leaf-litter event.
    "L_Historic_Frombork1543": "footstep_concrete",
    "L_Historic_Brno1865": "footstep_concrete",
    "L_Historic_Paris1885": "footstep_metal",
    "L_Historic_Gombe1960": "footstep_leaves",
    "L_Historic_SilverSpring1962": "footstep_leaves",
    # Historic maps H26-H30 (audio deepening 4): stone library and
    # stone courtyard are hard surfaces; the 1928 lab is metal like
    # the Paris lab; the trial hall is wood; the darkroom is tile.
    "L_Historic_Alexandria300": "footstep_concrete",
    "L_Historic_Croton530": "footstep_concrete",
    "L_Historic_London1928": "footstep_metal",
    "L_Historic_Pittsburgh1955": "footstep_wood",
    "L_Historic_London1953": "footstep_concrete",
    # Historic maps H31-H35 (audio deepening 5): workshop and lab
    # floors are boards; the harbour quay is stone; the dunes and the
    # regolith have no footstep file yet, so the snow crunch stands in
    # for both (muffled crunch — the closest event on file), flagged
    # here as a stand-in, not a match.
    "L_Historic_Boston1876": "footstep_wood",
    "L_Historic_MenloPark1879": "footstep_wood",
    "L_Historic_KittyHawk1903": "footstep_snow",
    "L_Historic_HarbourGrace1932": "footstep_concrete",
    "L_Historic_Moon1969": "footstep_snow",
}

# ---------------------------------------------------------------------------
# Audio actually sourced — on disk, verified. These are the only audio
# files in the repo. Each was downloaded from Wikimedia Commons without
# a login, and its SHA-1 matches the Commons API exactly (see
# Content/ECHO/Imported/Audio/MANIFEST.json for the full record).
# OGG Vorbis — the editor converts on import; the intended Unreal path
# is /Game/ECHO/Imported/Audio/Wikimedia/<file>.
# ---------------------------------------------------------------------------
SOURCED_AUDIO = [
    {"file": "rain_and_thunder.ogg", "sfx": "rain_heavy",
     "licence": "Public domain", "sha1": "ad98b084834bc479e118e40ce3643103f314ee84",
     "size_bytes": 771989, "duration_s": 60.08,
     "source": "Wikimedia Commons, File:Rain and thunder (1).ogg (ezwa, PDSounds 683)",
     "used_for": "The rain + thunder bed — S2, A2008, the funeral."},
    {"file": "applause.ogg", "sfx": "applause",
     "licence": "Public domain", "sha1": "877df2562ba3fdd8dd26c87394e4e0f3357457c9",
     "size_bytes": 545571, "duration_s": 17.29,
     "source": "Wikimedia Commons, File:Applause i.ogg",
     "used_for": "Applause — the gala reveal, P03."},
    {"file": "slow_applause.ogg", "sfx": "applause",
     "licence": "Public domain", "sha1": "7396f29d935ad3f046dcd023a6774921780c87d8",
     "size_bytes": 1413367, "duration_s": 37.41,
     "source": "Wikimedia Commons, File:Slow starting applause.ogg",
     "used_for": "Applause, slow build — the gala speech, P02."},
    # Audio sprint (Nov 21): seven more files landed on disk. Wikimedia's
    # upload host rate-limited the shared egress IP (HTTP 429, one file
    # per several hours), so six of the seven came down through the
    # Wayback Machine mirror of the same Commons files instead — the
    # SHA-1s below match the Commons API exactly, so the bytes are
    # the same files, whatever host served them.
    {"file": "rain_1.ogg", "sfx": "rain_heavy",
     "licence": "Public domain", "sha1": "893284b4d41ea06c68133e46f12af29b506ea640",
     "size_bytes": 585522, "duration_s": 44.96,
     "source": "Wikimedia Commons, File:Rain (1).ogg",
     "used_for": "Rain bed, second take — S2, A2008, the funeral (R02)."},
    {"file": "rain_veranda.ogg", "sfx": "rain_roof",
     "licence": "Public domain", "sha1": "e68b23b59b2a7c75400701f7b548fba4b962599f",
     "size_bytes": 395253, "duration_s": 29.99,
     "source": "Wikimedia Commons, File:Rain on a veranda and t.ogg",
     "url": "https://upload.wikimedia.org/wikipedia/commons/7/7c/Rain_on_a_veranda_and_t.ogg",
     "used_for": "Rain on a roof — the funeral (R02), the veranda (A2010)."},
    {"file": "squeaky_door.ogg", "sfx": "door_squeak",
     "licence": "Public domain", "sha1": "b41e4e0fec2bfa32e926ef16177727fa53132803",
     "size_bytes": 96166, "duration_s": 8.49,
     "source": "Wikimedia Commons, File:Squeaky door.ogg",
     "url": "https://upload.wikimedia.org/wikipedia/commons/1/15/Squeaky_door.ogg",
     "used_for": "Squeaky door — the killers' house (A02), the sewer door (ch. 11)."},
    {"file": "book_paper_pages.ogg", "sfx": "paper_pages",
     "licence": "Public domain", "sha1": "cdd0f8c62a767f43d9acbeba9ae214492921bf2f",
     "size_bytes": 2474211, "duration_s": 77.95,
     "source": "Wikimedia Commons, File:Book paper pages assorted.ogg",
     "url": "https://upload.wikimedia.org/wikipedia/commons/7/79/Book_paper_pages_assorted.ogg",
     "used_for": "Paper pages — the journal, the Ledger, ui_select / ui_back."},
    {"file": "clapping_hurray.ogg", "sfx": "crowd_cheer",
     "licence": "Public domain", "sha1": "f215f4bb86e104d19c1d04f26cb2b09cf876bb64",
     "size_bytes": 228677, "duration_s": 11.62,
     "source": "Wikimedia Commons, File:Clapping hurray.ogg",
     "url": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Clapping_hurray.ogg",
     "used_for": "Crowd cheer — the gala reveal (P03), the protest cheer (Q_HUB_RECRUIT.B2)."},
    {"file": "civil_defense_siren.ogg", "sfx": "siren_wail",
     "licence": "Public domain", "sha1": "631024f40a85bc2501e7afd12abfb76ede543fb9",
     "size_bytes": 713950, "duration_s": 75.63,
     "source": "Wikimedia Commons, File:Civil-defense-siren-constant.ogg",
     "url": "https://upload.wikimedia.org/wikipedia/commons/d/da/Civil-defense-siren-constant.ogg",
     "used_for": "Civil-defence siren — lockdown S4, martial-law loudspeakers (J15.1)."},
    {"file": "binging_glass.ogg", "sfx": "glass_ring",
     "licence": "Public domain", "sha1": "6dc71d3fa58bbe10001fd8d3199add30facaf101",
     "size_bytes": 922396, "duration_s": 65.62,
     "source": "Wikimedia Commons, File:Binging glass.ogg",
     "url": "https://upload.wikimedia.org/wikipedia/commons/2/2b/Binging_glass.ogg",
     "used_for": "Glass rung — the gala toast (P01)."},
    # Audio deepening 2 (Nov 21): six more files. Same fetch story as
    # the first audio sprint — upload.wikimedia.org rate-limited the
    # shared egress IP (Wikimedia Error pages, ~3.4 KB, deleted and
    # re-fetched), so five of the six came down through the Wayback
    # Machine mirror of the same Commons files; clock_ticking came
    # down direct. The SHA-1s below match the Commons API exactly,
    # so the bytes are the same files, whatever host served them.
    # Two files the search turned up and REJECTED, on the record:
    # File:Train.ogg is a harmonica blues performance titled
    # "Train", not a train sound; File:Siren.ogg is a bird call
    # mimicking a siren. Both are public domain, neither is what
    # its name says — they are not in the repo.
    {"file": "clock_ticking.ogg", "sfx": "clock_tick",
     "licence": "Public domain", "sha1": "d50a33931b3cb1217b41357b1601d3865c340ca5",
     "size_bytes": 504069, "duration_s": 18.05,
     "source": "Wikimedia Commons, File:Clock ticking.ogg (natalie, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/5/56/Clock_ticking.ogg",
     "used_for": "Clock ticking — the investigation board (R03), the Trial 1 wait (B01), Rivers' office (RV1B.1)."},
    {"file": "fireworks.ogg", "sfx": "fireworks_burst",
     "licence": "Public domain", "sha1": "7561ee4d079ea588141e36854e8c586920e8afa0",
     "size_bytes": 5565483, "duration_s": 102.87,
     "source": "Wikimedia Commons, File:Fireworks.ogg (Stephan, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/7/71/Fireworks.ogg",
     "used_for": "Fireworks — the restored-morning celebration (S5), the unveiling again (JE.9)."},
    {"file": "church_bells.oga", "sfx": "church_bells",
     "licence": "Public domain", "sha1": "f9a8bbc34d66d842f12205d76fbfe14a1d7de628",
     "size_bytes": 1187871, "duration_s": 48.20,
     "source": "Wikimedia Commons, File:Church bells.ogg (natalie, PDSounds) — the Commons file is .oga, kept as .oga on disk",
     "url": "https://upload.wikimedia.org/wikipedia/commons/3/36/Church_bells_-_Leverkusen%2C_2007.oga",
     "used_for": "Church bells — the funeral (R02), the memorial (JE.7)."},
    {"file": "rain_thunder_2.ogg", "sfx": "storm_bed",
     "licence": "Public domain", "sha1": "5cee3290a09118a6d2fcdcbaa17f451f9ec09499",
     "size_bytes": 226945, "duration_s": 18.90,
     "source": "Wikimedia Commons, File:Rain and thunder.ogg",
     "url": "https://upload.wikimedia.org/wikipedia/commons/4/42/Rain_and_thunder.ogg",
     "used_for": "Rain + thunder, second take — the S2 storm bed variation, Trial 1 (B01)."},
    {"file": "waves.ogg", "sfx": "waves_shore",
     "licence": "Public domain", "sha1": "45b52a155db0b8bb22ce0ca8a5617acfa5d7a30f",
     "size_bytes": 17407459, "duration_s": 287.00,
     "source": "Wikimedia Commons, File:Waves.ogg (Dsw4 — water sounds recorded on the shores of Lake Ontario)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/1/1f/Waves.ogg",
     "used_for": "Lake-shore water — the hub riverfront (L_Hub_Lakemont), the memorial by the river (JE.7). 17 MB, the largest audio file in the repo."},
    {"file": "rain_against_window.ogg", "sfx": "rain_window",
     "licence": "Public domain", "sha1": "9d37ead83781913c95c026559a9ea3490c765d72",
     "size_bytes": 1208332, "duration_s": 81.66,
     "source": "Wikimedia Commons, File:Rain against the window.ogg (cori, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/4/41/Rain_against_the_window.ogg",
     "used_for": "Rain against a window — Rivers' home (L_Intro_RiversHome), the candlelit room (S3a)."},
    # Audio deepening 3 (Nov 22): six more files. Same fetch story as
    # the first two audio sprints — upload.wikimedia.org rate-limited
    # the shared egress IP, so all six came down through the Wayback
    # Machine mirror of the same Commons files; the SHA-1s below match
    # the Commons API exactly, so the bytes are the same files,
    # whatever host served them. Durations are ffprobe on the files
    # as downloaded (the PDSounds mp3 metadata disagrees by a few
    # seconds on two of them — the ogg on Commons is the file here).
    # One file the search turned up and REJECTED, on the record:
    # File:Bones breaking wood fire ice crackling.ogg is a composite
    # of bone-breaking, wood, fire and ice sounds — using it as a
    # "fire crackle" would put bone-breaking sounds in the game.
    # It is public domain, and it is not in the repo.
    {"file": "water_trickling.ogg", "sfx": "sewer_trickle",
     "licence": "Public domain", "sha1": "4a302adbb0f1382c2d0d2ce7f13f204f264bc3ea",
     "size_bytes": 4765503, "duration_s": 96.29,
     "source": "Wikimedia Commons, File:Water flowing pouring trickling.ogg (stephan, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/4/4f/Water_flowing_pouring_trickling.ogg",
     "used_for": "Trickling water — the sewers (L_Josh_Sewers, J11.3), the storm drain (Q_LAB_SEWER)."},
    {"file": "school_bell.ogg", "sfx": "school_bell",
     "licence": "Public domain", "sha1": "a85b2c0cfc2f60418450b3861dd552fb40d16c9a",
     "size_bytes": 337619, "duration_s": 20.40,
     "source": "Wikimedia Commons, File:Old school bell 1.ogg (ezwa, PDSounds 688)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/9/9a/Old_school_bell_1.ogg",
     "used_for": "An old school bell — the Miami High hallway (L_Miami1989, J18.1)."},
    {"file": "keyboard_typing.ogg", "sfx": "keyboard_typing",
     "licence": "Public domain", "sha1": "74eabd77565132444bb40b408f55d95e4f602fe7",
     "size_bytes": 1615356, "duration_s": 83.72,
     "source": "Wikimedia Commons, File:Computer keyboard.ogg (russiandoll, PDSounds 555)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/a/a4/Computer_keyboard.ogg",
     "used_for": "Fast copy-typing — Rivers' office (L_Rivers_Office, RV1B.1)."},
    {"file": "rainforest_walk.ogg", "sfx": "rainforest_birds",
     "licence": "Public domain", "sha1": "b41f85c9757c04061b9b4fa264d5fd58d0a29041",
     "size_bytes": 460110, "duration_s": 30.51,
     "source": "Wikimedia Commons, File:Walk in the rainforest.ogg (ezwa, PDSounds 703)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/b/b4/Walk_in_the_rainforest.ogg",
     "used_for": "A rainforest walk with birdsong — Gombe 1960 (L_Historic_Gombe1960, H24B.1)."},
    {"file": "forest_ambience.ogg", "sfx": "forest_wind",
     "licence": "Public domain", "sha1": "981f161f9e1a5749bf5da8e37c7f37b892afe7cc",
     "size_bytes": 3467115, "duration_s": 123.43,
     "source": "Wikimedia Commons, File:20090610 0 ambience.ogg (nille, PDSounds 707) — forest ambience, birds / crow / wind",
     "url": "https://upload.wikimedia.org/wikipedia/commons/0/0a/20090610_0_ambience.ogg",
     "used_for": "Forest ambience — Frombork 1543 (H21B.1), Brno 1865 (H22B.1). The longest historic bed at 123 s."},
    {"file": "country_night.ogg", "sfx": "night_village",
     "licence": "Public domain", "sha1": "998b4decaa029d8e81edcb8a3b39ee69bfa7da79",
     "size_bytes": 415104, "duration_s": 33.83,
     "source": "Wikimedia Commons, File:Country night noise.ogg (hc, PDSounds 561) — ambient night noise of a Taiwanese village",
     "url": "https://upload.wikimedia.org/wikipedia/commons/f/fb/Country_night_noise.ogg",
     "used_for": "Night village ambience — the hub after dark (L_Hub_Lakemont), the S3a candlelit room (J13C.1)."},
    # Audio deepening 4 (Nov 22): six more files. Same fetch story as
    # the first three audio sprints — upload.wikimedia.org rate-limited
    # the shared egress IP (HTTP 429), so all six came down through
    # the Wayback Machine mirror of the same Commons files; the SHA-1s
    # below match the Commons API exactly, so the bytes are the same
    # files, whatever host served them. Durations are ffprobe on the
    # files as downloaded (the PDSounds mp3 metadata disagrees by a
    # few seconds on two of them — the ogg on Commons is the file
    # here). Five files the search turned up and REJECTED, on the
    # record: File:WWS Typewriter.ogg (CC BY 4.0), File:1997AccordSE
    # enginestart.ogg (CC0), File:Slam closet door (Gravity Sound).wav
    # (CC BY 4.0), File:Chalkboard-writing.ogg (CC0), and File:Ambient
    # sound children playing in a park 2026-05-19.oga (CC BY-SA 4.0).
    # None is public domain, so none was downloaded — the repo's
    # sourced-audio rule is public-domain-only. Two more public-domain
    # files were verified and left for a later sprint: File:Starting a
    # car and driving.ogg (the Echo dashboard) and File:Boat by a
    # wharf 1.ogg (the Alexandria harbour).
    {"file": "inkpen_scratch.ogg", "sfx": "inkpen_scratch",
     "licence": "Public domain", "sha1": "47abdaffef15b90d1d7679fc4c2f76ccaf4ee487",
     "size_bytes": 556034, "duration_s": 19.96,
     "source": "Wikimedia Commons, File:Writing with inkpen.ogg (stephan, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/7/7c/Writing_with_inkpen.ogg",
     "used_for": "An ink pen scratching — the Alexandria library (L_Historic_Alexandria300, H26B.2)."},
    {"file": "harp_harmonics.oga", "sfx": "harp_harmonics",
     "licence": "Public domain", "sha1": "2c6a117122d8f86953f510c8fb67cf83b453693c",
     "size_bytes": 165544, "duration_s": 9.92,
     "source": "Wikimedia Commons, File:String harmonic overtones on a harp.oga — the Commons file is .oga, kept as .oga on disk",
     "url": "https://upload.wikimedia.org/wikipedia/commons/5/5f/String_harmonic_overtones_on_a_harp.oga",
     "used_for": "Harp harmonics — the Croton school (L_Historic_Croton530, H27B.2)."},
    {"file": "lab_bubbling.ogg", "sfx": "lab_bubbling",
     "licence": "Public domain", "sha1": "4813fa2478e298908ed44dd74735d547321dea8d",
     "size_bytes": 1663558, "duration_s": 51.36,
     "source": "Wikimedia Commons, File:Water bubbles chortling.ogg (stephan, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/4/4b/Water_bubbles_chortling.ogg",
     "used_for": "Water bubbling — the cultures in Fleming's lab (L_Historic_London1928, H28B.2)."},
    {"file": "playground_kids.ogg", "sfx": "playground_kids",
     "licence": "Public domain", "sha1": "1ab72be839108968722f29f7999a58593fde21de",
     "size_bytes": 1246265, "duration_s": 48.85,
     "source": "Wikimedia Commons, File:Douzen kids on playground.ogg (stephan, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/d/de/Douzen_kids_on_playground.ogg",
     "used_for": "A dozen children at play — the Pittsburgh trial hall (L_Historic_Pittsburgh1955, H29B.2)."},
    {"file": "darkroom_pour.ogg", "sfx": "darkroom_pour",
     "licence": "Public domain", "sha1": "92c643d725523ce440015b42d30b5702fc0da2bd",
     "size_bytes": 620191, "duration_s": 22.23,
     "source": "Wikimedia Commons, File:Pouring water in mug in sink.ogg (earthcalling, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/1/15/Pouring_water_in_mug_in_sink.ogg",
     "used_for": "Liquid poured — the darkroom trays (L_Historic_London1953, H30B.2)."},
    {"file": "locker_door_metal.ogg", "sfx": "locker_door_metal",
     "licence": "Public domain", "sha1": "6c87e257e7b2dab94605ab69d0dcc8df2449f144",
     "size_bytes": 334059, "duration_s": 12.8,
     "source": "Wikimedia Commons, File:Metal cabinet door jarring.ogg (stephan, PDSounds)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/2/23/Metal_cabinet_door_jarring.ogg",
     "used_for": "A metal cabinet door jarring — the Miami High lockers (L_Miami1989, J18.1/J18.2), the Blender locker_row prop."},
    # Audio deepening 5 (Nov 22): six more files. Same fetch story as
    # the first four audio sprints — upload.wikimedia.org rate-limited
    # the shared egress IP (HTTP 429, Wikimedia Error pages), so five
    # of the six came down through the Wayback Machine mirror of the
    # same Commons files (steam_engine needed the dated Wayback
    # snapshot 20260831171029; fireplace_burning came down direct);
    # the SHA-1s below match the Commons API exactly, so the bytes
    # are the same files, whatever host served them. Durations are
    # ffprobe on the files as downloaded. Files the search turned up
    # and REJECTED, on the record: File:Quindar tones.ogg (CC BY-SA
    # 3.0), File:Quindar Opening.ogg (CC BY-SA 4.0), File:Fire
    # burning.ogg (CC BY-SA 4.0), File:Dynamo.ogg (CC BY-SA 4.0),
    # File:Motor.ogg (CC BY-SA 4.0), File:Tatra RT6N1 Engine
    # Sound.ogg (CC BY-SA 4.0), File:Wind in Swedish pine forest at
    # 25 mps.ogg (CC BY-SA 4.0), File:20221229 - Abisko Turiststation
    # at night - Wind and snow.wav (CC BY-SA 4.0), File:Rain and wind
    # in London 2026 08 28.wav (CC BY-SA 4.0), File:Larus argentatus
    # - European Herring Gull XC436943.mp3 (CC BY-SA 4.0),
    # File:FlightBeem.ogg (CC BY 4.0), File:Kettle whistle.ogg
    # (CC BY-SA 3.0), File:Tea kettle whistle.ogg (CC BY-SA 4.0),
    # File:Can opener.ogg (CC BY-SA 3.0), File:Match.ogg (CC BY-SA
    # 4.0) — none is public domain, so none was downloaded, per the
    # repo's public-domain-only rule for sourced audio. Verified
    # public-domain and left for a later sprint: File:Gull 1.ogg and
    # File:Gull 2.ogg (herring gulls, the Kitty Hawk beach layer),
    # File:Sound in air plane 1.ogg (the cabin drone with a computer
    # hum in the recording — take 2 is the clean one), File:Sputnik.ogg
    # (a beep signal whose Commons description is blank and whose
    # provenance is hedged as "possible ... labeled as Sputnik", so it
    # is not used), and the two from deepening 4 still waiting:
    # File:Starting a car and driving.ogg (the Echo dashboard) and
    # File:Boat by a wharf 1.ogg (the Alexandria harbour).
    {"file": "telephone_ring.ogg", "sfx": "telephone_ring",
     "licence": "Public domain", "sha1": "136cf831c043da0cc621d743b1688a744c27ed98",
     "size_bytes": 2112257, "duration_s": 40.12,
     "source": "Wikimedia Commons, File:Telephone.ogg (Dsw4)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/1/1c/Telephone.ogg",
     "used_for": "The telephone ring — Bell's workshop (L_Historic_Boston1876, H31B.7). The file is a modern touch-tone dial and the earpiece ring; the game uses the ring only."},
    {"file": "steam_engine.ogg", "sfx": "steam_engine",
     "licence": "Public domain", "sha1": "f333a0a1c0375c64b184b4d38fe53437b157fa40",
     "size_bytes": 900329, "duration_s": 45.4,
     "source": "Wikimedia Commons, File:Steam engine.ogg (aradlaw, PDSounds 632)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/6/6c/Steam_engine.ogg",
     "used_for": "The steam engine driving the dynamo — the Menlo Park yard (L_Historic_MenloPark1879, H32B.2)."},
    {"file": "dune_breeze.ogg", "sfx": "dune_breeze",
     "licence": "Public domain", "sha1": "8a88bdb353adb8361e04e65f4db5fec671352ccf",
     "size_bytes": 422735, "duration_s": 32.55,
     "source": "Wikimedia Commons, File:Gentle breeze and birds singing.ogg (ezwa)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/0/0e/Gentle_breeze_and_birds_singing.ogg",
     "used_for": "A gentle breeze with blackcap and chaffinch — the Kitty Hawk dunes (L_Historic_KittyHawk1903, H33B.1)."},
    {"file": "airplane_cabin.ogg", "sfx": "airplane_cabin",
     "licence": "Public domain", "sha1": "fdc251883198a18ef88d2c91ecff139aaa13ad8c",
     "size_bytes": 281199, "duration_s": 20.01,
     "source": "Wikimedia Commons, File:Sound in air plane 2.ogg (ezwa, PDSounds 460)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/3/31/Sound_in_air_plane_2.ogg",
     "used_for": "The cabin drone of a propeller airplane — the Vega (L_Historic_HarbourGrace1932, H34B.2)."},
    {"file": "morse_beeps.ogg", "sfx": "morse_beeps",
     "licence": "Public domain", "sha1": "0803aa3876742d73491b5e7c2bb2a7101913379e",
     "size_bytes": 17588, "duration_s": 6.33,
     "source": "Wikimedia Commons, File:Morse code.ogg (Koen Timmermans)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/e/e2/Morse_code.ogg",
     "used_for": "Radio beeps — the lunar module's radio (L_Historic_Moon1969, H35B.2). The beeps spell \"morse code\"; used as beeps, not a message."},
    {"file": "fireplace_burning.ogg", "sfx": "fireplace_burning",
     "licence": "Public domain", "sha1": "641163a91e9bd87d0f3f4d4b10e75b99f74afcec",
     "size_bytes": 511116, "duration_s": 25.5,
     "source": "Wikimedia Commons, File:Dry grass burning in open fireplace.ogg (ezwa)",
     "url": "https://upload.wikimedia.org/wikipedia/commons/d/d8/Dry_grass_burning_in_open_fireplace.ogg",
     "used_for": "Dry grass burning in an open fireplace — the safe-house hearth (L_Josh_FAR)."},
]

# ---------------------------------------------------------------------------
# Verified to-pull audio — public domain on Wikimedia Commons, licence /
# SHA-1 / size checked against the Commons API (Nov 21), not yet on
# disk. The laptop pull is one curl per file (see Docs/vo-script.md
# §audio for the commands); when a file lands, move its entry to
# SOURCED_AUDIO above and delete it here — validate_audio enforces
# that a file on disk is never still listed here.
# ---------------------------------------------------------------------------
VERIFIED_TO_PULL = []  # empty: every file verified this sprint has landed on disk (see SOURCED_AUDIO).

# ---------------------------------------------------------------------------
# Sound sources to pull from — TO-PULL until a file lands on disk.
# Nothing here was downloaded. Freesound is login-gated: do NOT attempt
# a login here; the pull is Hunter's (or a logged-in) step, one file at
# a time, licence checked per file. BBC Sound Effects is free for
# personal / educational / research use, not for commercial release —
# commercial use needs a licence, so it is marked that way.
# ---------------------------------------------------------------------------
SOUND_CATALOGUE = [
    {"need": "rain_heavy, thunder, rain on glass", "source": "BBC Sound Effects",
     "licence": "Free for personal / educational / research; commercial release needs a licence",
     "status": "to-pull", "note": "Rain is the game's most-used bed (S2, A2008, funeral)."},
    {"need": "crowd murmur, protest chant, applause", "source": "BBC Sound Effects",
     "licence": "Free for personal / educational / research; commercial release needs a licence",
     "status": "to-pull", "note": "Crowd scale is the protest's whole point (2,000-5,000)."},
    {"need": "footsteps: marble, wood, wet asphalt, snow, metal", "source": "freesound.org",
     "licence": "CC0 / CC-BY per file — check the file page, attribute CC-BY files",
     "status": "to-pull", "note": "Login-gated download. Do not attempt a login on this VM."},
    {"need": "footsteps: leaf litter, forest floor", "source": "freesound.org",
     "licence": "CC0 / CC-BY per file — check the file page, attribute CC-BY files",
     "status": "to-pull", "note": "Gombe + Silver Spring footstep event (audio.footstep_leaves, audio deepening 3). Login-gated download. Do not attempt a login on this VM."},
    {"need": "paper tear, page turn, ui_select, ui_back", "source": "freesound.org",
     "licence": "CC0 / CC-BY per file — check the file page",
     "status": "to-pull", "note": "The paper motif is the UI sound. Record the file, not the search."},
    {"need": "gunshot, suppressed shot, glass break, metal impact", "source": "Sonniss GDC bundles",
     "licence": "Royalty-free (Sonniss free bundles, GDC)",
     "status": "to-pull", "note": "Sonniss bundles are the standard free source for impacts."},
    {"need": "helicopter rotor, train, spider servos, alarms", "source": "Sonniss GDC bundles",
     "licence": "Royalty-free (Sonniss free bundles, GDC)",
     "status": "to-pull", "note": "Convoy + Severed Line + spider, one bundle family."},
    {"need": "elevator music, 80s synth (Miami), gala strings", "source": "OpenGameArt / incompetech (CC-BY)",
     "licence": "CC0 / CC-BY per track — attribute CC-BY tracks in the credits",
     "status": "to-pull", "note": "Music is library / original only. No licensed songs, ever."},
    {"need": "ambience beds: city evening, war ruin, empty platform", "source": "Zapsplat (free tier)",
     "licence": "Free tier: attribution required; standard licence for commercial release",
     "status": "to-pull", "note": "Check the licence tier before shipping any Zapsplat file."},
]

# Audio Blueprints the laptop builds (MetaSounds / Sound Cues). None exist yet.
AUDIO_BLUEPRINTS = [
    {"name": "MS_ECHO_Ambience", "kind": "MetaSound",
     "does": "Per-state ambience bed + layers, crossfades on a ripple (12 s wave).",
     "reads": "audio.AMBIENCE, timeline_runtime.ripple_plan"},
    {"name": "MS_ECHO_Music", "kind": "MetaSound",
     "does": "Music cues by chapter, ducking under dialogue (-12 dB choice, -6 dB line).",
     "reads": "audio.MUSIC_CUES, dialogue.ChoiceSession"},
    {"name": "SC_ECHO_Footsteps", "kind": "Sound Cue",
     "does": "Surface footstep switch per map (audio.FOOTSTEP_SURFACES).",
     "reads": "audio.FOOTSTEP_SURFACES"},
    {"name": "SC_ECHO_Combat", "kind": "Sound Cue",
     "does": "Gunshot / suppressed / glass / trip, with the combat noise values.",
     "reads": "audio.SFX_EVENTS, combat.NOISE_*"},
    {"name": "MS_ECHO_Ripple", "kind": "MetaSound",
     "does": "Paper tear + low wave, timed to the ripple wave (12 s).",
     "reads": "audio.SFX_EVENTS['ripple_tear'], visual_design.RIPPLE_LOOK"},
    {"name": "MS_ECHO_Headache", "kind": "MetaSound",
     "does": "High ring that rises with the headache meter; muted by the headache setting.",
     "reads": "audio.SFX_EVENTS['headache_ring'], game_state.headache"},
]

# Mix buses. Dialogue ducks music -12 dB while a choice is open, -6 dB
# while a response line plays; the gala speech ducks the crowd instead.
MIX_DUCKING = {"dialogue_choice_open": {"music_db": -12, "ambience_db": -3},
               "dialogue_line_playing": {"music_db": -6, "ambience_db": 0},
               "gala_speech": {"crowd_db": -9, "music_db": 0},
               "ripple_playing": {"music_db": -6, "ambience_db": -6},
               "convoy_chase": {"music_db": 0, "ambience_db": -3}}


class AudioSession:
    """One session's mix state. Pure; the directors call play() and the
    laptop's MetaSounds read the same tables. Volumes are 0..100."""

    def __init__(self, master=80, music=70, sfx=80, vo=90, ambience=70):
        self.volumes = {"master": master, "music": music, "sfx": sfx,
                        "vo": vo, "ambience": ambience}
        self.muted = False
        self.current_ambience = None
        self.current_cue = None
        self.ducked = None

    def set_volume(self, bus, value):
        if bus not in self.volumes:
            raise ValueError("unknown audio bus %s" % bus)
        self.volumes[bus] = max(0, min(100, int(value)))
        return self.volumes[bus]

    def play_ambience(self, state_sid):
        """Start the ambience bed for a timeline state. Returns the bed."""
        if state_sid not in AMBIENCE:
            raise ValueError("no ambience for state %s" % state_sid)
        self.current_ambience = state_sid
        return AMBIENCE[state_sid]

    def play_cue(self, cue_key):
        if cue_key not in MUSIC_CUES:
            raise ValueError("no music cue %s" % cue_key)
        self.current_cue = cue_key
        return MUSIC_CUES[cue_key]

    def play_sfx(self, event):
        """Play one SFX event. Returns (bus, priority) — the editor
        plays the file; offline this is the record that it fired."""
        if event not in SFX_EVENTS:
            raise ValueError("no SFX event %s" % event)
        e = SFX_EVENTS[event]
        return (e["bus"], e["priority"])

    def duck(self, context):
        """Apply a ducking context (MIX_DUCKING). Returns the dB map."""
        if context not in MIX_DUCKING:
            raise ValueError("no ducking context %s" % context)
        self.ducked = context
        return dict(MIX_DUCKING[context])

    def unduck(self):
        self.ducked = None
        return {}

    def headache_ring_level(self, headache):
        """Headache 0..100 -> ring level 0..1. 0 headache = silent."""
        return round(max(0.0, min(100.0, float(headache))) / 100.0, 3)

    def footstep_for_map(self, map_name):
        return FOOTSTEP_SURFACES.get(map_name)


def vo_lines():
    """VO placeholders for every dialogue beat in the game, built from
    the dialogue tables — so the VO list can never drift from the
    script. Each line is a placeholder: no recording exists yet.
    Returns {beat_id: [{line_id, speaker, text, status}]}."""
    from . import anchors_beats as AB
    from . import epilogue as EP
    from . import historic_beats as HB
    from . import intro_beats as IB
    from . import josh_beats as JB
    from . import quest_beats as QB
    from . import rescue_anchors as RB
    from . import rivers_beats as RVB
    from . import trial1_beats as T1B
    from . import trials_beats as TRB
    out = {}
    for source, order in ((IB.DIALOGUE, "text_response_tag"),
                          (QB.DIALOGUE, "tag_text_response"),
                          (JB.DIALOGUE, "tag_text_response"),
                          (TRB.DIALOGUE, "tag_text_response"),
                          (AB.DIALOGUE, "tag_text_response"),
                          (RB.DIALOGUE, "tag_text_response"),
                          (HB.DIALOGUE, "tag_text_response"),
                          (EP.DIALOGUE, "tag_text_response"),
                          (RVB.DIALOGUE, "tag_text_response"),
                          (T1B.DIALOGUE, "tag_text_response")):
        for bid, raw in source.items():
            try:
                choices = DLG.normalize_choices(bid, raw, order)
            except ValueError:
                continue
            out[bid] = [{"line_id": "%s.%d" % (bid, c["index"]),
                         "speaker": "narrator", "text": c["text"],
                         "response": c["response"],
                         "status": "placeholder — no recording yet"}
                        for c in choices]
    # Sprint 5 bark lines (systems_deep.VO_DEEP): encounter barks, not
    # dialogue-table options — they extend the beat's lines instead of
    # replacing them. Lazy import: systems_deep imports the shared
    # systems, so a top-level import would be circular.
    from .systems_deep import VO_DEEP
    for bid, lines in VO_DEEP.items():
        out.setdefault(bid, []).extend(
            [{"line_id": line["line_id"], "speaker": line["speaker"],
              "text": line["text"], "response": "",
              "status": "placeholder — no recording yet"}
             for line in lines])
    return out


def validate_audio():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # Every timeline state has an ambience bed; every ambience key is a
    # real state or anchor era.
    for sid in TL.STATES:
        if sid not in AMBIENCE:
            errors.append("no ambience for timeline state %s" % sid)
    for sid in AMBIENCE:
        if sid not in TL.STATES and sid not in ("A2008", "A1989", "A1900", "A2010"):
            errors.append("ambience names unknown state %s" % sid)
        bed = AMBIENCE[sid]
        if not bed["bed"] or not bed["layers"]:
            errors.append("ambience %s has no bed / layers" % sid)
        if not (0.0 <= bed["rain"] <= 1.0):
            errors.append("ambience %s rain %s out of range" % (sid, bed["rain"]))
        if bed["music_key"] not in MUSIC_CUES:
            errors.append("ambience %s names unknown music cue %s" % (sid, bed["music_key"]))
    # Every music cue names a real chapter as its trigger beat's chapter
    # (the beat id's chapter prefix must exist in game_state.CHAPTERS).
    from . import game_state as GS
    for key, cue in MUSIC_CUES.items():
        if not cue["mood"] or cue["tempo_bpm"] < 0:
            errors.append("music cue %s has no mood / bad tempo" % key)
        if cue["trigger_beat"] not in ("P01", "R02", "R03", "B01", "B11", "T2B.12",
                                       "T3B.12", "J07.1", "J12.1", "J13C.1", "J15.1",
                                       "J10.1", "J16.1", "J16.2", "J18.1", "JE.1",
                                       "A4B.1", "H1B.1", "RV1B.1", "T2B.1",
                                       "J14.1", "J17.1", "JE.7", "H21B.1",
                                       "H22B.1", "H23B.1", "H24B.1", "H25B.1",
                                       "T5B.1", "H26B.1", "H27B.1", "H28B.1",
                                       "H29B.1", "H30B.1", "RV7B.3", "H31B.1",
                                       "H32B.1", "H33B.1", "H34B.1", "H35B.1",
                                       "Q_S3_APPRENTICE.B6"):
            errors.append("music cue %s trigger beat %s is not a known beat" % (key, cue["trigger_beat"]))
    # The safehouse cue's trigger beat is a hub quest beat, not a
    # chapter beat — it must exist in the quest-beat table.
    from . import quest_beats as QB
    if "Q_S3_APPRENTICE.B6" not in {b["id"] for b in QB.BEATS}:
        errors.append("safehouse cue trigger Q_S3_APPRENTICE.B6 is not a quest beat")
    # Every SFX event has a bus, a priority 1..5, and a note.
    for name, e in SFX_EVENTS.items():
        if e["bus"] not in ("master", "music", "sfx", "vo", "ambience"):
            errors.append("SFX %s has unknown bus %s" % (name, e["bus"]))
        if not (1 <= e["priority"] <= 5):
            errors.append("SFX %s priority %s out of range" % (name, e["priority"]))
        if not e.get("note"):
            errors.append("SFX %s has no note" % name)
    # Combat noise values have matching SFX.
    for event in ("glass_break", "trip_stumble", "gunshot"):
        if event not in SFX_EVENTS:
            errors.append("no SFX for combat noise %s" % event)
    # Footstep surfaces: every map the level builders build has one.
    from . import intro_beats as IB
    from . import quest_beats as QB
    from . import rivers_beats as RVB
    from . import trials_beats as TRB
    maps = set(IB.MAP_BOUNDS) | set(QB.MAP_BOUNDS) | set(TRB.MAP_BOUNDS) | set(RVB.MAP_BOUNDS)
    maps |= {"L_Josh_Riverside", "L_Josh_Sewers", "L_Josh_FAR", "L_Josh_Campus",
             "L_Miami1989", "L_Anchor_Bodega2010", "L_Anchor_RobberyNight",
             "L_Anchor_Chicago1900s", "L_Trial1_Riverside2008", "L_Prologue_Gala"}
    for m in sorted(maps):
        if m not in FOOTSTEP_SURFACES:
            errors.append("no footstep surface for map %s" % m)
        elif FOOTSTEP_SURFACES[m] not in SFX_EVENTS:
            errors.append("footstep surface %s for %s is not an SFX event" % (FOOTSTEP_SURFACES[m], m))
    # No banned brand in any cue / event name or note.
    from . import hud as HUD
    haystack = " ".join(list(MUSIC_CUES) + list(SFX_EVENTS)
                        + [c["mood"] for c in MUSIC_CUES.values()]
                        + [e["note"] for e in SFX_EVENTS.values()])
    for banned in HUD.BANNED_BRANDS:
        if banned.lower() in haystack.lower():
            errors.append("audio mentions banned brand %s" % banned)
    # VO covers every dialogue beat in the game. The VO list may also
    # carry the Sprint 5 bark beats (VO_DEEP), which are encounter
    # beats, not dialogue beats — those are the only extra keys allowed.
    lines = vo_lines()
    from . import anchors_beats as AB
    from . import epilogue as EP
    from . import historic_beats as HB
    from . import josh_beats as JB
    from . import rescue_anchors as RB
    from . import rivers_beats as RVB
    from . import trial1_beats as T1B
    total_dialogue = (len(IB.DIALOGUE) + len(QB.DIALOGUE) + len(JB.DIALOGUE)
                      + len(TRB.DIALOGUE) + len(AB.DIALOGUE) + len(RB.DIALOGUE) + len(T1B.DIALOGUE)
                      + len(HB.DIALOGUE) + len(EP.DIALOGUE) + len(RVB.DIALOGUE))
    dialogue_beats = (set(IB.DIALOGUE) | set(QB.DIALOGUE) | set(JB.DIALOGUE)
                      | set(TRB.DIALOGUE) | set(AB.DIALOGUE) | set(RB.DIALOGUE)
                      | set(T1B.DIALOGUE) | set(HB.DIALOGUE) | set(EP.DIALOGUE) | set(RVB.DIALOGUE))
    missing_vo = dialogue_beats - set(lines)
    if missing_vo:
        errors.append("VO missing dialogue beats %s" % sorted(missing_vo))
    from .systems_deep import VO_DEEP
    extra_vo = set(lines) - dialogue_beats
    if extra_vo - set(VO_DEEP):
        errors.append("VO has beats that are neither dialogue nor VO_DEEP: %s"
                      % sorted(extra_vo - set(VO_DEEP)))
    if len(lines) != total_dialogue + len(extra_vo):
        errors.append("VO covers %d beats, expected %d dialogue + %d bark"
                      % (len(lines), total_dialogue, len(extra_vo)))
    for bid, entries in lines.items():
        if not entries:
            errors.append("VO has no lines for %s" % bid)
        for e in entries:
            if e["status"] != "placeholder — no recording yet":
                errors.append("VO line %s claims a recording exists" % e["line_id"])
    # Sourced audio: every file exists on disk, is non-empty, and
    # names the SFX event it covers.
    import hashlib
    import os as _os
    _here = _os.path.dirname(_os.path.abspath(__file__))
    _audio_dir = _os.path.normpath(_os.path.join(
        _here, "..", "..", "ECHO", "Imported", "Audio", "Wikimedia"))
    for entry in SOURCED_AUDIO:
        path = _os.path.join(_audio_dir, entry["file"])
        if not _os.path.exists(path):
            errors.append("sourced audio %s is missing from disk" % entry["file"])
            continue
        if _os.path.getsize(path) != entry["size_bytes"]:
            errors.append("sourced audio %s size changed" % entry["file"])
        with open(path, "rb") as fh:
            if hashlib.sha1(fh.read()).hexdigest() != entry["sha1"]:
                errors.append("sourced audio %s SHA-1 does not match the manifest" % entry["file"])
        if entry["sfx"] not in SFX_EVENTS:
            errors.append("sourced audio %s names unknown SFX %s" % (entry["file"], entry["sfx"]))
        if entry["licence"] != "Public domain":
            errors.append("sourced audio %s licence is not public domain" % entry["file"])
    # The catalogue: every entry is to-pull (nothing claims downloaded),
    # and every entry names a licence.
    for entry in SOUND_CATALOGUE:
        if entry["status"] != "to-pull":
            errors.append("sound catalogue entry %s claims %s" % (entry["need"], entry["status"]))
        if not entry.get("licence"):
            errors.append("sound catalogue entry %s has no licence" % entry["need"])
    # The session: ducking, volumes, headache ring.
    s = AudioSession()
    if s.duck("dialogue_choice_open")["music_db"] != -12:
        errors.append("dialogue ducking is not -12 dB")
    if s.headache_ring_level(0) != 0.0 or s.headache_ring_level(100) != 1.0:
        errors.append("headache ring level wrong at 0 / 100")
    try:
        s.play_ambience("S9")
        errors.append("AudioSession accepted an unknown state")
    except ValueError:
        pass
    try:
        s.play_sfx("no_such_sound")
        errors.append("AudioSession accepted an unknown SFX event")
    except ValueError:
        pass
    if s.footstep_for_map("L_Prologue_Gala") != "footstep_marble":
        errors.append("gala footstep is not marble")
    # Verified to-pull: every entry is public domain, names a real SFX
    # event, has a Wikimedia upload URL and a SHA-1, and is genuinely
    # not on disk yet (a downloaded file belongs in SOURCED_AUDIO).
    _sourced_files = {e["file"] for e in SOURCED_AUDIO}
    for entry in VERIFIED_TO_PULL:
        if entry["licence"] != "Public domain":
            errors.append("verified to-pull %s licence is not public domain" % entry["file"])
        if entry["sfx"] not in SFX_EVENTS:
            errors.append("verified to-pull %s names unknown SFX %s" % (entry["file"], entry["sfx"]))
        if not entry.get("url", "").startswith("https://upload.wikimedia.org/"):
            errors.append("verified to-pull %s has no Wikimedia upload URL" % entry["file"])
        if not entry.get("sha1") or len(entry["sha1"]) != 40:
            errors.append("verified to-pull %s has no SHA-1" % entry["file"])
        if entry["file"] in _sourced_files:
            errors.append("verified to-pull %s is also in SOURCED_AUDIO" % entry["file"])
        if _os.path.exists(_os.path.join(_audio_dir, entry["file"])):
            errors.append("verified to-pull %s is already on disk — move it to SOURCED_AUDIO" % entry["file"])
    return errors
