# VO Script — ECHO

Full spoken lines for the dialogue beats, scripted not recorded.
Module: `Content/Python/echo_kit/vo_script.py` (`VO_SCRIPT`, 217 beats,
435 lines — every VO beat in the game, scripted). Validator:
`vo_script.validate_vo_script()`, wired into
`echo_validate.py` as `_vo_script`.

## What the script is

`audio.vo_lines()` gives the game one placeholder line per dialogue
choice: the choice text plus the response fragment the game already
stores (for example P02.1: Rivers, "...saving 1.35 million lives.").
A fragment is not a line an actor can record. This script expands
each fragment into a complete, speakable line in the character's
voice, with a one-line direction for the actor:

- **P02.1 (Rivers):** "Ladies and gentlemen, tonight the Echo is not
  a car. It is one point three five million lives, saved."
  Direction: warm, certain, addressing the hall.
- **Q_S0_WITMORE.B3.2 (Witmore):** "Time is like paper, Rivers. Do
  not tear it lightly." Direction: measured, grave.
- **J19.2.2 (Charlie):** "We are not them. We never were. Killing a
  kid makes us the Death Squad, and I did not come here to become
  them." Direction: recorded, outcome not decided.

Every entry has status `scripted — no recording yet`. Nothing here
claims a recording exists, and the validator enforces that.

## Coverage — 195 beats, 391 lines (complete)

| Group | Beats | Lines |
|---|---|---|
| Intro (gala, night, board, lab) | P02, P02a, P04, P05, I01a, R01a, R02, R02a, S01a, S02, T03 | 22 |
| Trial 1 | B03a | 2 |
| Josh arc + epilogue | J08.5, J08.5a, J09.1, J09.1a, J09.3, J10.3a, J10.8, J11.2b, J11.3, J11.3a, J11.3b, J12.1a, J12.3, J13.1, J13.1b, J13.2a, J13.3, J13.3a, J13.3b, J14.2a, J15.3, J15.3a, J16.1a, J16.1b, J16.2a, J17.1, J17.1a, J17.1b, J18.2a, J19.2, J19.3a, J9B.1a, JE.2, JE.3, JE.8 | 71 |
| Trials 2–7 | T2B.3a, T2B.6, T2B.10, T2B.10a, T2B.10b, T2B.12c, T2B.12e, T2B.12g, T3B.2a, T3B.3, T3B.7, T3B.7a, T3B.7b, T3B.9a, T3B.12, T3B.12c, T3B.12e, T3B.12g, T4B.2a, T4B.4, T4B.4a, T4B.7b, T4B.7d, T4B.7f, T5B.2a, T5B.4, T5B.5a, T5B.7b, T5B.7d, T5B.7f, T6B.2a, T6B.4, T6B.4b, T6B.7b, T6B.7d, T6B.7f, T7B.2a, T7B.3, T7B.5a, T7B.7b, T7B.7d, T7B.7f | 84 |
| Anchors | A2B.5, A2B.7c, A2B.7d, A2B.7f, A2B.7h, A3B.4, A3B.6d, A3B.6f, A3B.6h, A4B.6, A4B.7b, A4B.7d, A4B.7f, A4B.7h | 28 |
| Rescue anchors | R1B.2, R2B.2 | 4 |
| Rivers interludes | RV1B.3, RV2B.2, RV3B.4, RV4B.3, RV5B.3, RV6B.3, RV6B.5, RV7B.3 | 16 |
| Side quests | Q_FAR_CONVOY.B2, Q_FAR_POSTERS.B5, Q_FAR_WALL.B5, Q_HUB_RECRUIT.B2, Q_HUB_RECRUIT.B5, Q_HUB_RESCUE.B5, Q_HUB_SURVIVORS.B2, Q_LAB_CAMPUS.B5, Q_LAB_COURIER.B5, Q_LAB_GHOST.B5, Q_LAB_HARBOR.B5, Q_LAB_MEDIC.B5, Q_LAB_SEWER.B3, Q_S0_BANNERS.B5, Q_S0_FLOWERS.B5, Q_S0_GALA.B5, Q_S0_INVESTOR.B2, Q_S0_TIPLINE.B1, Q_S0_WITMORE.B3, Q_S1A_FAMILIES.B2, Q_S1_FERRY.B5, Q_S1_MARKET.B5, Q_S1_PHOTOS.B5, Q_S2_BRIDGE.B5, Q_S2_DOCTOR.B5, Q_S2_SHELTER.B5, Q_S3_BAKER.B5, Q_S3_CARAVAN.B2, Q_S3_CARAVAN.B5, Q_S3_CHECKPOINT.B5, Q_S3_PRINT.B5, Q_S3_WIRE.B5, Q_S4_GARDENER.B5, Q_S4_SHOP.B5, Q_S4_WINDOW.B5, Q_S5_ARCHIVE.B5, Q_S5_CLOCK.B5, Q_S5_LIBRARY.B5 | 70 |
| Historic quests | H1B.5, H1B.7b, H2B.4, H2B.5, H3B.5, H3B.7b, H4B.4, H4B.5, H5B.4, H5B.5, H5B.7b, H6B.5, H7B.5, H8B.5, H9B.5, H10B.5, H11B.5, H12B.5, H13B.5, H14B.5, H15B.5, H16B.5, H17B.5, H18B.5, H19B.5, H20B.5 | 52 |
| Rescue anchors | R1B.2, R2B.2 | 4 |
| Rivers interludes | RV1B.3, RV2B.2, RV3B.4, RV4B.3, RV5B.3, RV6B.3, RV6B.5, RV7B.3 | 16 |

Every dialogue beat in the game is scripted now — the 68 beats that
still had only registry placeholders are done (133 lines), in the
same shape as the first 40, plus the 6 hub-deepening-2 dialogue beats
(12 lines) scripted in the same shape, plus the 5 lab / FAR
deepening 2 dialogue beats (10 lines) scripted in the same shape,
plus the 6 hub-deepening-3 dialogue beats (12 lines) scripted in
the same shape, plus the 6 hub-deepening-4 dialogue beats (12 lines) scripted in
the same shape, plus the 2 Rivers deepening 2 dialogue beats
(4 lines) scripted in the same shape, plus the 1 Rivers deepening 3
dialogue beat (2 lines) scripted in the same shape.
The validator enforces coverage: any
beat `audio.vo_lines()` knows that `VO_SCRIPT` does not is an error,
so a dialogue beat added later fails validation until its lines are
scripted.

## Rules the script follows

1. **One scripted line per registry line.** The line_ids for a beat
   are exactly the line_ids `audio.vo_lines()` has for that beat, so
   the script can never drift from the dialogue tables. Add a choice
   to a dialogue beat and the validator fails until its line is
   scripted.
2. **The speaker is who speaks the line.** The name before the colon
   in the registry response when there is one (Tyler, Marlow, the
   foreman, the clerk); the beat's speaker from
   `accessibility.SPEAKERS` otherwise; Josh narrating for the lines
   that are narration ("You step in..."). The cast is
   `vo_script.VO_SPEAKERS` (63 names — the completion-pass parts plus
   the deepening casts: Mother, Daughter, Operator, Boy, Mayor, Regular,
   Landlady, Son, Sign Painter, Stallholder, Bridge Keeper, Wire-Runner,
   Shopkeeper, Archivist, Mom).
3. **Lines are speakable.** 5 to 70 words, plain sentences, no em
   dashes, no banned brands, ending with sentence punctuation.
   Directions are one staging line (max 140 characters) and never
   contradict the beat: J19.2's lines are recorded and the outcome is
   not decided, so no direction says what happens next.
4. **Scripted, not recorded.** Status is always
   `scripted — no recording yet`.

## Three things the completion pass fixed

- **Q_HUB_SURVIVORS.B2's subtitle speaker was Dylan.** The survivor
  answers the question about Dylan's parents; Dylan is the subject,
  not the speaker. `accessibility.SPEAKERS` now says "Survivor"
  (the subtitle colour already existed). The VO line speaks as the
  Survivor.
- **T4B.4.1 / T4B.4.2 are Unit 14 narrating,** not the foreman
  speaking. The registry responses are narration ("He takes it. He
  forgets your face."), so the scripted speaker is Unit 14.
- **The speaker parser misread two things.** A response ending in
  `(Flag: ...)` put a colon inside the flag metadata, so
  `J09.1a.1` ("Dylan exhales. ... (Flag: sided_dylan_ch9)") was
  read as Dylan speaking a Josh line; `_response_speaker` now
  strips the flag suffix before parsing. And `Q_LAB_GHOST.B5.1`
  ("Witmore, quiet: ...") and `Q_S3_CARAVAN.B2` ("FAR: ...") named
  speakers the parser could not resolve ("quiet", "FAR"); it now
  strips a trailing comma from the first word and maps a bare
  "FAR" to the FAR Commander. Two beats also gained their true
  speaker in `accessibility.SPEAKERS`: `J12.1a` is Dylan (he says
  "After."), `J13.3a` is the Squad Leader.

## Recording (laptop)

Record per beat in script order, one take per line plus a safety
take. The file name for a take is the line_id (`P02.1.wav`). Import
as SoundWave per the audio Blueprints (`audio.AUDIO_BLUEPRINTS`).
The VO bus is `vo` (default 90 in `PlayerSettings`); dialogue ducks
music −12 dB while a choice is open, −6 dB while a line plays.

## Audio — this sprint

Seven more public-domain files landed on disk, all from Wikimedia
Commons, SHA-1 verified against the Commons API (full record in
`Content/ECHO/Imported/Audio/MANIFEST.json`). Sourced audio is now
**10 files** (was 3):

| File | SFX | Duration | Used for |
|---|---|---|---|
| `rain_1.ogg` | rain_heavy | 44.96 s | Rain bed, second take (S2, A2008, funeral R02) |
| `rain_veranda.ogg` | rain_roof | 29.99 s | Rain on a roof (funeral R02, veranda A2010) |
| `squeaky_door.ogg` | door_squeak | 8.49 s | Killers' house (A02), sewer door (ch. 11) |
| `book_paper_pages.ogg` | paper_pages | 77.95 s | Journal, Ledger, ui_select / ui_back |
| `clapping_hurray.ogg` | crowd_cheer | 11.62 s | Gala reveal (P03), protest cheer (Q_HUB_RECRUIT.B2) |
| `civil_defense_siren.ogg` | siren_wail | 75.63 s | Lockdown S4, martial-law loudspeakers (J15.1) |
| `binging_glass.ogg` | glass_ring | 65.62 s | Gala toast (P01) |

Six new SFX events were added for them (`audio.SFX_EVENTS`, now 48):
rain_roof, paper_pages, siren_wail, glass_ring, door_squeak,
crowd_cheer. Each names the beat / map it belongs to.

**How they were fetched:** Wikimedia's upload host rate-limited
the shared egress IP (HTTP 429, one file per several hours), so six
of the seven came down through the Wayback Machine mirror of the
same Commons files instead. The SHA-1s match the Commons API
exactly, so the bytes are the same files, whatever host served them.
The laptop pull, if ever needed again, is one curl per file from
the `url` fields in `audio.SOURCED_AUDIO`.

## Menus — this sprint

Four new behaviours in `menus.py`, all pure and console-verifiable:

1. **New Game+ display** (`ngplus_display(gs)`): available only
   once a save has finished ch. E; shows the cycle count and the
   chapters carried over from earlier cycles, in campaign order,
   and the lock reason ("Finish ch. E (the epilogue) to unlock
   New Game+") when it is not available.
2. **Journal filter by timeline state** (`journal_filter(gs, state)`):
   the state-bound tabs (Ledger, one page per state; Erased, a lost
   quest's from → to move) filter to that state. Echoes, journals,
   field notes and conversations are not bound to one state, so they
   are returned whole. `state=None` returns the full journal.
3. **Audio mix sliders wired to settings**
   (`apply_settings_to_audio(settings)`): builds an
   `AudioSession` from the `PlayerSettings` volumes, so the Settings
   screen's sliders land in the mix. `preview_mix(settings, context)`
   shows the volumes plus the ducking dB map for a context
   (dialogue choice −12 dB music, and the rest of
   `audio.MIX_DUCKING`).
4. **Subtitle preview** (`subtitle_preview(settings, beat_id)`): the
   caption the player would see for a beat, with the settings
   applied — [] when subtitles are off, else speaker, text, size
   (75–150%), background on/off, and the speaker colour from
   `accessibility.SUBTITLE_STYLE`. Colour is decoration: the speaker
   NAME is always in the caption.

## QA cases

VO-01–VO-06 and AM-01–AM-04 in `Docs/qa-playtest.md`, all NOT RUN.
They cover: the script agreeing with the registry, the Survivor
speaker fix, the Unit 14 narration fix, the NG+ display, the journal
filter, the mix wiring, and the subtitle preview.
