# ECHO — Audio, menus, accessibility & performance (Nov 21, 2026)

This pass adds the four layers that make the game a shippable product
rather than a playable slice: sound, menus, accessibility, and a
performance budget. Everything is pure Python + data. No `.uasset`
was edited, nothing ran in Unreal here, and nothing here decides
anything Hunter has not decided (T1_LOOK stays "night", Q1–Q10 open).

## 1. Audio (`audio.py`)

- **Ambience — 14 beds**, one per timeline state (S0–S5 + S1a/S1b/S2a/S3a)
  and one per anchor era (2008 / 1989 Miami / early-1900s Chicago /
  2010). Bright states are warm and clean; torn states are rain, fire,
  smoke and snow. The rain bed is the most-used sound in the game.
- **Music cues — 41**, one per story family (gala, funeral,
  investigation, Trial 1, ripple, hope, surveillance, war, martial,
  no-home, lockdown, convoy, spider, elevator, Miami, epilogue, noir,
  historic, Rivers, Trial 2, march, confrontation, memorial,
  copernicus, mendel, pasteur, goodall, carson, courthouse,
  euclid, pythagoras, fleming, salk, franklin, wallmap,
  bell, edison, wrights, earhart, armstrong, safehouse).
  The elevator cue is diegetic (it comes from the elevator speaker,
  and stops when the doors open); the spider cue is silence with one
  note per sweep; the epilogue reuses the gala theme, slower. The
  six newest cues (historic, Rivers, Trial 2, march, confrontation,
  memorial) were added in the audio deepening 2 sprint, each wired
  to its trigger beat (H1B.1, RV1B.1, T2B.1, J14.1, J17.1, JE.7).
  The six after that (copernicus, mendel, pasteur, goodall, carson,
  courthouse) were added in the audio deepening 3 sprint (Nov 22),
  one per H21–H25 historic quest plus Trial 5, each wired to its
  quest's arrival beat (H21B.1, H22B.1, H23B.1, H24B.1, H25B.1, T5B.1).
  The six after that (euclid, pythagoras, fleming, salk, franklin,
  wallmap) were added in the audio deepening 4 sprint (Nov 22), one
  per H26–H30 historic quest plus the wall map (RV7B.3). The six
  after that (bell, edison, wrights, earhart, armstrong, safehouse)
  were added in the audio deepening 5 sprint (Nov 22), one per
  H31–H35 historic quest plus the safe house (Q_S3_APPRENTICE.B6).
- **SFX — 73 events**, one per mechanic that already exists: 8 footstep
  surfaces (one per map — leaf litter is the eighth, Gombe + Silver
  Spring, no file sourced yet), combat noise (glass +40, trip +25,
  gunshot +100 — the same numbers as `combat.py`), ripple tear,
  portal hum, snap-back, headache ring (rises with the meter), defib
  beeps (5), helicopter, ram/PIT, spider scan, train collapse, crowd
  murmur, protest chant, rain, thunder, camera shutter, applause,
  door creak, gas hiss, match strike, keycard beep, checkpoint, quest
  complete / expired, Echo found, UI select/back, plus the six audio
  deepening 3 events (sewer trickle, school bell, keyboard typing,
  rainforest birds, forest wind, night village), plus the six audio
  deepening 4 events (ink pen scratch, harp harmonics, water
  bubbling, children at play, liquid pour, metal locker door), plus
  the six audio deepening 5 events (telephone ring, steam engine,
  dune breeze, airplane cabin, morse beeps, fireplace burning).
- **Mixing:** dialogue ducks music −12 dB while a choice is open,
  −6 dB while a line plays; the gala speech ducks the crowd −9 dB.
  Audio deepening 5 adds the mix table (`audio_mix.py`): a per-map
  ambient level (low / medium / high — a relative design value, not
  a dB number) and a ducking rule per map, plus a loudness label per
  music cue (quiet / moderate / loud — also design intent, not a
  measured peak, since the cues are library music to be sourced, not
  files on disk). The validator pins that every label is one of the
  three and that no map carries two loud cues at once; the only loud
  cues are the convoy chase and lockdown, on different maps.
- **VO placeholders — 258 beats / 517 lines**, built from the
  dialogue tables, so the VO list can never drift from the script.
  Status on every line: "placeholder — no recording yet". No
  recording exists. The VO *script* (`Docs/vo-script.md`,
  `vo_script.py`) writes full spoken lines for all 246 of those beats
  (493 lines, scripted, no recording) — complete since the sprint-3
  VO completion pass, which also fixed the speaker parser for
  `(Flag: ...)` suffixes and bare "FAR:" responses.
- **Audio Blueprints (laptop):** 6 — `MS_ECHO_Ambience`,
  `MS_ECHO_Music`, `SC_ECHO_Footsteps`, `SC_ECHO_Combat`,
  `MS_ECHO_Ripple`, `MS_ECHO_Headache` (MetaSounds / Sound Cues).

### Actually sourced audio — 34 files, on disk

`Content/ECHO/Imported/Audio/Wikimedia/`, public domain, SHA-1
verified against the Commons API, full record in
`Content/ECHO/Imported/Audio/MANIFEST.json`:

| File | What | Duration |
|---|---|---|
| `rain_and_thunder.ogg` | Rain + thunder bed (S2, A2008, funeral) | 60.08 s |
| `applause.ogg` | Applause — the gala reveal, P03 | 17.29 s |
| `slow_applause.ogg` | Applause, slow build — the gala speech, P02 | 37.41 s |
| `rain_1.ogg` | Rain bed, second take (S2, A2008, funeral R02) | 44.96 s |
| `rain_veranda.ogg` | Rain on a roof (funeral R02, veranda A2010) | 29.99 s |
| `squeaky_door.ogg` | Squeaky door (killers' house A02, sewer door ch. 11) | 8.49 s |
| `book_paper_pages.ogg` | Paper pages (journal, Ledger, UI paper) | 77.95 s |
| `clapping_hurray.ogg` | Crowd cheer (gala P03, protest Q_HUB_RECRUIT.B2) | 11.62 s |
| `civil_defense_siren.ogg` | Civil-defence siren (lockdown S4, J15.1) | 75.63 s |
| `binging_glass.ogg` | Glass rung (gala toast, P01) | 65.62 s |
| `clock_ticking.ogg` | Clock ticking (board R03, Trial 1 wait B01, office RV1B.1) | 18.05 s |
| `fireworks.ogg` | Fireworks (restored morning S5, unveiling again JE.9) | 102.87 s |
| `church_bells.oga` | Church bells (funeral R02, memorial JE.7) | 48.20 s |
| `rain_thunder_2.ogg` | Rain + thunder, second take (S2 storm variation, B01) | 18.90 s |
| `waves.ogg` | Lake-shore water (hub riverfront, memorial JE.7) | 287.00 s |
| `rain_against_window.ogg` | Rain against a window (Rivers' home, candlelit room S3a) | 81.66 s |
| `water_trickling.ogg` | Trickling water — the sewers (J11.3), the storm drain (Q_LAB_SEWER) | 96.29 s |
| `school_bell.ogg` | An old school bell — the Miami High hallway (J18.1) | 20.40 s |
| `keyboard_typing.ogg` | Fast copy-typing — Rivers' office (RV1B.1) | 83.72 s |
| `rainforest_walk.ogg` | A rainforest walk with birdsong — Gombe 1960 (H24B.1) | 30.51 s |
| `forest_ambience.ogg` | Forest ambience, birds + crow + wind — Frombork (H21B.1), Brno (H22B.1) | 123.43 s |
| `country_night.ogg` | Night village ambience — the hub after dark, the S3a candlelit room (J13C.1) | 33.83 s |
| `telephone_ring.ogg` | Telephone ring — Bell's workshop (H31B.7); the file is a modern touch-tone dial and the earpiece ring, the game uses the ring only | 40.12 s |
| `steam_engine.ogg` | Steam engine driving the dynamo — the Menlo Park yard (H32B.2) | 45.40 s |
| `dune_breeze.ogg` | Gentle breeze with blackcap and chaffinch — the Kitty Hawk dunes (H33B.1) | 32.55 s |
| `airplane_cabin.ogg` | Cabin drone of a propeller airplane — the Vega (H34B.2) | 20.01 s |
| `morse_beeps.ogg` | Radio beeps — the lunar module's radio (H35B.2); the beeps spell "morse code", used as beeps, not a message | 6.33 s |
| `fireplace_burning.ogg` | Dry grass burning in an open fireplace — the safe-house hearth (L_Josh_FAR) | 25.50 s |

Downloaded from Wikimedia Commons without a login. One file
(`applause.ogg`) first came down as an HTML error page — it was
deleted and re-fetched clean; the SHA-1 in the manifest is the
verified one. Audio sprint (Nov 21): Wikimedia's upload host
rate-limited the shared egress IP (HTTP 429, one file per several
hours), so six of the seven new files came down through the Wayback
Machine mirror of the same Commons files instead; the SHA-1s match
the Commons API exactly. Audio deepening 2 (Nov 21): the same
rate-limit hit again — three direct downloads came down as 3.4 KB
Wikimedia Error pages (deleted, re-fetched via Wayback); one file
(`clock_ticking.ogg`) came down direct, five via the Wayback
mirror, all SHA-1s matching the Commons API. Two files the search
turned up and **rejected**: `File:Train.ogg` is a harmonica blues
performance titled "Train", not a train sound, and `File:Siren.ogg`
is a bird call mimicking a siren — both public domain, neither what
its name says, neither in the repo. Audio deepening 3 (Nov 22): the
same rate-limit again — all six files came down through the Wayback
Machine mirror of the same Commons files, SHA-1s matching the
Commons API exactly. One file found and **rejected**:
`File:Bones breaking wood fire ice crackling.ogg` is a composite of
bone-breaking, wood, fire and ice sounds — using it as a fire
crackle would put bone-breaking sounds in the game; public domain,
not in the repo. Audio deepening 4 (Nov 22): the same rate-limit again — all six files came down through the Wayback Machine mirror of the same Commons files, SHA-1s matching the Commons API exactly. Five files found and **rejected**: `File:WWS Typewriter.ogg` (CC BY 4.0), `File:1997AccordSE enginestart.ogg` (CC0), `File:Slam closet door (Gravity Sound).wav` (CC BY 4.0), `File:Chalkboard-writing.ogg` (CC0), and `File:Ambient sound children playing in a park 2026-05-19.oga` (CC BY-SA 4.0) — none is public domain, so none was downloaded, per the repo's public-domain-only rule. Two more public-domain files were verified and left for a later sprint: `File:Starting a car and driving.ogg` (the Echo dashboard) and `File:Boat by a wharf 1.ogg` (the Alexandria harbour). Audio deepening 5 (Nov 22): the same rate-limit again — five of the six files came down through the Wayback Machine mirror of the same Commons files (steam_engine needed the dated Wayback snapshot 20260831171029; fireplace_burning came down direct), SHA-1s matching the Commons API exactly. Fifteen files found and **rejected**: `File:Quindar tones.ogg` (CC BY-SA 3.0), `File:Quindar Opening.ogg` (CC BY-SA 4.0), `File:Fire burning.ogg` (CC BY-SA 4.0), `File:Dynamo.ogg` (CC BY-SA 4.0), `File:Motor.ogg` (CC BY-SA 4.0), `File:Tatra RT6N1 Engine Sound.ogg` (CC BY-SA 4.0), `File:Wind in Swedish pine forest at 25 mps.ogg` (CC BY-SA 4.0), `File:20221229 - Abisko Turiststation at night - Wind and snow.wav` (CC BY-SA 4.0), `File:Rain and wind in London 2026 08 28.wav` (CC BY-SA 4.0), `File:Larus argentatus - European Herring Gull XC436943.mp3` (CC BY-SA 4.0), `File:FlightBeem.ogg` (CC BY 4.0), `File:Kettle whistle.ogg` (CC BY-SA 3.0), `File:Tea kettle whistle.ogg` (CC BY-SA 4.0), `File:Can opener.ogg` (CC BY-SA 3.0), `File:Match.ogg` (CC BY-SA 4.0) — none is public domain, so none was downloaded. `File:Radio.ogg` is public domain but is a spoken pronunciation of the word "radio", not a sound effect, so it is not in the repo either. Four more public-domain files were verified and left for a later sprint: `File:Gull 1.ogg` and `File:Gull 2.ogg` (herring gulls, the Kitty Hawk beach layer), `File:Sound in air plane 1.ogg` (the cabin drone with a computer hum in the recording — take 2 is the clean one), and `File:Sputnik.ogg` (a beep signal whose Commons description is blank and whose provenance is hedged as "possible ... labeled as Sputnik", so it is not used). Durations in the table are ffprobe on the files
as downloaded (the PDSounds mp3 metadata disagrees by a few seconds
on two of them — the ogg on Commons is the file here). The five new
H21–H25 historic maps now have footstep surfaces (Frombork and Brno:
concrete; Paris lab: metal; Gombe and Silver Spring: the new
`footstep_leaves` event, no file sourced yet). The five new H26–H30
historic maps now have footstep surfaces too (Alexandria and Croton:
concrete; London 1928 lab: metal; Pittsburgh trial hall: wood;
London 1953 darkroom: concrete). The five new H31–H35 historic maps
now have footstep surfaces too (Boston workshop and Menlo Park lab:
wood; Harbour Grace quay: concrete; Kitty Hawk dunes and the Moon:
the snow-crunch event stands in for dune sand and regolith until a
file is sourced — flagged as a stand-in, not a match). OGG Vorbis: the editor converts
on import. The 17 MB `waves.ogg` (287 s) is the largest audio file
in the repo; if the packaged build's audio budget bites, it is the
first file to trim or loop-cut, not a file to re-source. Largest new
file this pass is 2.1 MB (`telephone_ring.ogg`); total sourced audio
is now 54.1 MB across 34 files.

### Still to pull (not downloaded, not claimed)

`SOUND_CATALOGUE` (8 entries): BBC Sound Effects (rain, crowd —
free for personal/educational/research, commercial release needs a
licence), freesound.org (footsteps, paper — **login-gated, do not
attempt a login here**), Sonniss GDC bundles (gunshots, impacts,
helicopter), OpenGameArt / incompetech (music, CC-BY), Zapsplat free
tier (ambience beds, attribution required). Every entry names its
licence and its status: "to-pull".

## 2. Menus (`menus.py`)

- **8 screens:** main menu, pause, chapter select, settings, journal,
  save slots, how to play, credits. A `MenuState` state machine
  mirrors the UMG flow exactly (open / select / back), testable offline.
- **Chapter select:** every chapter in `game_state.CHAPTERS`, unlocked
  once reached (index <= current chapter). Locked chapters show their
  number only — "ch. 19 — ???" — no name, no spoiler.
- **Save slots:** 3 slots + autosave (fires at every handoff). Slot
  files are campaign saves (`ECHO_save_slot<N>.json`); loading a
  missing/corrupt slot starts fresh, never crashes.
- **Settings (`PlayerSettings`):** master/music/SFX/VO/ambience
  volumes, subtitles on/off + size 75–150% + background, difficulty,
  colour-blind mode, photosensitivity, camera shake 0–100%, head bob,
  headache vignette strength, reduce motion (kills shake + head bob).
  Saved to `ECHO_settings.json` — **separate from the campaign save**,
  so a settings change never touches a save file. Bad values clamp;
  unknown difficulty/mode falls back to the default.
- **Journal viewer:** the five tabs (Echoes 12 / Ledger 10 / Rivers
  journals 8 / conversations 12 / Erased), read from the shared save.
  Found = the collectibles flag (`echo_<id>`, `ledger_<state>`,
  `journal_<id>`, `talked_<id>`). Unfound items show "???".
- **Widgets — 7 concrete Blueprint build checklists** (`WIDGETS`):
  `WBP_MainMenu`, `WBP_PauseMenu`, `WBP_ChapterSelect`, `WBP_Settings`,
  `WBP_Journal`, `WBP_DialogueChoice`, `WBP_HUD`. Each names its
  canvas, every element (type, anchor, text, binding), and the laptop
  steps. The dialogue widget spec is now concrete: torn-paper panel,
  speaker name, one button per choice bound to `D.choose(n)`, keys
  1–4, a timer bar for timed beats (P02 10 s, T03 15 s, T3B.7 / J13.3
  / JE.2 10 s) that closes the widget and auto-picks 1 on 0.
  `DialogueWidgetState` is the pure-Python mirror of that widget: it
  opens on a `ChoiceSession`, presents the same lines the console path
  prints, and closes on pick/timeout. **The widget must not change what
  a pick does** — `dialogue.record_choice` still does the work, and the
  console path keeps working alongside it.
- **How to play:** 8 entries (move/look, Timeline Sight, headache,
  dialogue, deduction, ripples, no rollback, pause).

## 3. Accessibility (`accessibility.py`)

- **Subtitles — 293 beats:** all 253 dialogue beats (built from the
  dialogue tables, with a named speaker per beat) + 47 narration
  captions (the 10 below are the original set — I03 scripted loss, B11
  snap-back, J08.4 Khan flash, J08.8 Isabella lives, J10.5 defib,
  J11B.7 station collapse, J15.4 Ava's death, J17.2 Rivers remembers,
  JE.3 black, A3B.7 fixed-point snap — 11 more were added with the
  cinematics deepening, 10 more with cinematics deepening 2, 10 more
  with cinematics deepening 3, and 6 more with cinematics deepening 4).
  7 beats carry both a dialogue line and a
  narration caption, so 227 + 41 − 7 = 261.
  Subtitles are ON by default. The speaker NAME is always printed —
  colour is decoration, never information.
- **Colour-blind-safe HUD:** 4 modes (none / protan / deutan / tritan),
  each remapping the three HUD colours (objective gold, suspicion,
  state indicator). Every colour has a text twin: suspicion is a
  number AND a word (calm / suspicious / alerted / hunting), the state
  indicator is a name + era, the objective is a torn-paper note.
- **Photosensitivity — 9 flash events** (ripple wave, portal launch,
  snap-back, muzzle flash, defib shock, sight flicker, slow-mo entry,
  portal surge, siren wail), each with a reduced version (fade
  instead of flash, max 1–3 flashes per 3 s). Nothing in the game
  strobes by design. Three modes: off (as staged), reduce (every
  event reduced, max 1 flash per 3 s, half shake), strict (no flashes
  at all, no camera shake — portal and siren sequences play as fades).
  The old boolean setting maps to reduce; strict is chosen explicitly
  in Settings (`PlayerSettings.photosensitivity_mode`).
- **Difficulty — Story / Standard / Hard** as multipliers on the
  tunables the other systems own: suspicion rate 27 / 45 / 63 %/s,
  grip drain 0.6x / 1x / 1.4x, timed dialogue 1.5x / 1x / 0.75x
  (never below 5 s — Hard P02 is 7.5 s), spider sweep 12 / 8 / 6 s,
  ammo 2x / 1x / 0.75x (floored at 1). The base values stay in
  `combat.py` / `traversal.py` / `dialogue.py`; this module only
  returns the effective value, so a difficulty change never edits a
  tunable.

## 3a. Accessibility deepening — sprint 3 of 10 (VO completion)

- **VO script complete: 114 beats / 229 lines.** Every dialogue beat
  in the game is scripted now (was 40 beats / 84 lines). The
  validator enforces coverage — a dialogue beat added later fails
  validation until its lines are scripted. The completion pass fixed
  three real parser/attribution bugs (see `Docs/vo-script.md`):
  `(Flag: ...)` suffixes misread as speakers, "Witmore, quiet:" and
  bare "FAR:" unresolvable, and two beats with no speaker entry
  (`J12.1a` is Dylan, `J13.3a` is the Squad Leader). Cast is now
  41 names.
- **High-contrast mode** (`accessibility.high_contrast_style`):
  opaque black subtitle backing (60% → 100%), 2 px outline, filled
  icons with words. Speaker colours are unchanged — every one
  measures at least 7.8:1 against the dark backing (the darkest,
  #C9A227 Investor/Marlow, is 7.81:1 vs #111111), so they already
  pass the 7:1 high-contrast bar; the mode changes the backing and
  the outline, not the colours. `PlayerSettings.high_contrast`.
- **Colour-blind-safe palette checks** (`palette_colourblind_report`):
  all 16 visual-design palettes (the older "13 palettes" count was
  stale — rescue anchors added three), three accent swatches each,
  simulated under protan / deutan / tritan (Machado 2009 matrices).
  Measured minimum accent-pair distance is 0.151 (tritan); the
  validator pins 0.10, so a later palette edit that collapses two
  accents is caught. The HUD's three information colours stay at
  least 0.20 apart under every simulation (measured minimum 0.266,
  deutan objective/state) — and every colour still has its text twin,
  so colour is never information on its own.
- **Text-to-speech narration hook** (`tts_queue`, `tts_say`): reads
  what the captions show, in play order — narration caption first,
  then each subtitle line as "Speaker: line", then the response.
  Em dashes are spoken as pauses, `(Flag: ...)` metadata is stripped
  and never spoken. Rate 0.5–2.0 (`PlayerSettings.tts_rate`,
  clamped on load), voice is the system default. Objectives and
  journal entries call `tts_say` on their own text.
- **Settings wiring:** `PlayerSettings` gains `photosensitivity_mode`
  (off / reduce / strict), `high_contrast`, `tts_enabled`, `tts_rate`,
  all round-tripped through `to_dict` / `from_dict` with clamping.

## 4. Performance (`performance.py`)

- **Budget rows for all 21 maps.** Measured counts are the mock-run
  counts (fake Unreal) — the offline proxy for "how much stuff is in
  this map", not a frame rate. **Corrected this pass:** the hub mock
  now spawns 226 actors (was 184 before the anchor side quests added
  triggers) and the design stage spawns 91 (68 dressing + 23 cameras,
  was recorded as 70). Both are still within budget (hub 226/300,
  design 91/100). Stage totals now: intro 239/400, hub 226/300, josh
  481/700, trials 359/500, anchors 183/300, design 91/100, all 492/600.
  The gala and Trial 1 maps are honestly "Unmeasured offline" — no
  mock target of their own; measure in the editor.
- **FPS targets:** 1080p Medium, 75% resolution scale, 30 fps on the
  Radeon 880M (Hunter's laptop — the editor runs 15–30 fps at High /
  75% in the gala, so the packaged target is 30 at Medium); 1080p
  High, 60 fps on a discrete RTX; 1280x800 Low-Medium, 30 fps on
  Steam Deck (aspirational, untested).
- **Lighting budget:** 40 point / 12 spot / 2 directional lights per
  map max (Lumen is dynamic — baked lighting cannot survive geometry
  swaps). **Ripple budget:** the worst frame — both states' layers
  alive for 12 s, budget 1.5x the map's actors.
- **Memory:** 16 GB RAM target (32 GB on the laptop), 8 GB VRAM
  target, 1024 MB texture streaming pool (1k textures keep it small).
- **LOD guidance** for all 8 sourced Poly Haven models (no hand-made
  LODs — the editor generates them).

## 5. What changed, file by file

- **New:** `audio.py` (14 ambience beds, 17 music cues, 42 SFX, VO
  for 31 beats, 8-entry to-pull catalogue, 3 sourced files,
  6 audio Blueprints, `AudioSession`), `menus.py` (8 screens,
  `MenuState`, chapter select, 3 slots + autosave, `PlayerSettings`,
  journal viewer, 7 widget specs, `DialogueWidgetState`),
  `accessibility.py` (40 subtitled beats, 4 colour-blind modes,
  7 flash events, 3 difficulties), `performance.py` (21 map budgets,
  7 stage totals, 3 FPS targets, light/ripple/memory budgets, LOD
  table), `Docs/audio-menus-accessibility.md` (this file),
  `Content/ECHO/Imported/Audio/` (3 OGG files + `MANIFEST.json`).
- **Edited:** `echo_validate.py` (+4 sections: audio, menus,
  accessibility, performance; checklist 17 → 18 steps),
  `editor_tools.py` (checklist step 18: menus + audio; hub count
  corrected 184 → 226, josh 410 → 481), `Docs/game-systems.md` (§15),
  `COOPER_BUILD_NOTES.md` (§15).
- **Bugs found by the validator while wiring this in (all fixed):**
  the elevator music cue named J16.5, which does not exist (the glass
  elevator is J16.2); the journal viewer used the wrong flag names
  (Echoes are `echo_<id>`, journals `journal_<id>`, Ledger pages
  `ledger_<state>` — not the bare ids); two flash-event reduced
  versions were flagged by a too-strict check ("no white flash"
  contains the word "flash" — the check now looks for "no " first);
  the performance table carried the stale hub 184 / design 70 counts
  (corrected to the measured 226 / 91).

## 6. NOT decided here

T1_LOOK stays "night". Q1–Q10 still open for Hunter. No VO was
recorded (placeholders only — the recording is a laptop/human step,
and the voices are Hunter's casting call). No audio file was
downloaded for anything login-gated. The dialogue widget is a spec +
state machine, not a `.uasset` — the Blueprint is a laptop step.
