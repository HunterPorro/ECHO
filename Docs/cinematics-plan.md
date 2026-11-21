# Cinematics deepening — 6 new sequences + 3 new set pieces (Nov 21, 2026)

Sprint 1 of Hunter's "10 more sprints". The five sequences from the
visual-design pass (funeral / elevator / Miami finale / convoy /
Severed Line) left ch. 2, 6b, 9, 12, 14 and 17 with no cinematic of
their own. This pass fills those gaps, and adds three set pieces on
the same pattern as the convoy / Severed Line.

## The six new sequences

All in `cinematics.SEQUENCES` (11 total now). Shot rules are the
same as before (validator-enforced): shots contiguous from frame 0,
every camera and target inside the map bounds, focal 14–200 mm,
f-stop 1.2–16, moves static / dolly / crane / arc / handheld.
Each sequence also has a `CINE_META` entry (music cue from
`audio.MUSIC_CUES`, narration subtitle beat from
`accessibility.NARRATION` — 10 new captions were added for this
pass, narration total 11 → 21, subtitled beats 113 → 120 (four of
the new narration beats are also dialogue beats: R02, T2B.6, J09.1,
JE.3 was already both) and an
MRQ preset spec in `cinematics.MRQ_PRESET_SPECS`.

| Sequence | Ch / beat | Map | Frames / shots | Music cue | Subtitle beat |
|---|---|---|---|---|---|
| `LS_Intro_Board` | 2 / R03 | `L_Intro_RiversHome` | 312 / 4 | investigation | R03 |
| `LS_Trial2_Fire` | 6b / T2B.6 | `L_Trial2_Riverside1978` | 456 / 5 | war | T2B.6 |
| `LS_Josh_Strangers` | 9 / J09.1 | `L_Josh_Riverside` | 336 / 4 | hope | J09.1 |
| `LS_FAR_Bridge` | 12 / J12.1 | `L_Josh_FAR` | 384 / 4 | martial | J12.1 |
| `LS_Sewer_Rise` | 14 / J14.2 | `L_Josh_Sewers` | 360 / 4 | noir | J14.2 |
| `LS_Portal_Jump` | 17 / J17.4 | `L_Josh_Campus` | 480 / 5 | ripple | J17.4 |

Shot lists:

- **Board** — wide crane, board dolly, stills (85 mm), address dolly on
  Rivers. The deduction puzzle is gameplay (R03), not staged.
- **Trial 2 Fire** — street dolly, tenement crane, hall (smoke), child
  (85 mm, the asleep child — shown, never in danger on camera), choice
  dolly. The save choice is gameplay (T2B.6), not staged.
- **Strangers** — street dolly, faces (50 mm), Ava (85 mm), believe
  dolly. Memory persuasion is gameplay (J09.1).
- **FAR Bridge** — snow dolly, bridge crane, van (50 mm, headlights),
  doors dolly on Dylan.
- **Sewer Rise** — manhole crane, water dolly, guide (50 mm, Charlie),
  rise handheld on Josh.
- **Portal Jump** — lab dolly, portal crane, push (50 mm, Dylan),
  jump handheld, white static. Ends on white portal light — it never
  shows Miami and never decides Q1 (who fires, design-doc Q1,
  unresolved, Hunter's call).

## MRQ preset specs

No MRQ preset exists yet for any of the 11 sequences — the spec is
the build instruction, not a claim. For each sequence, on the laptop:
copy `MRQ_Gala_1080p_Draft`, point it at
`/Game/ECHO/Cinematics/<name>`, 1920×1080, 24 fps, EXR, burn-in on.
Preset name: `MRQ_<sequence>_1080p_Draft`. `editor_tools.render_shot()`
already prints the exact command once the preset is created
(validator-enforced: the command names the sequence).

## The three new set pieces

All in `setpieces.PIECES` (7 total now) and `CAMERA_RAILS` (7 total).
Each new piece carries a `fail` field — the condition and the
checkpoint reset — which the validator requires. A fail never kills
the player: it resets to the piece's beat checkpoint.

| Piece | Beat / map | Fail state |
|---|---|---|
| `lab_portal` | S01 / `L_Intro_Lab` | surge overload → reset to the S01 checkpoint, the ring cools |
| `bridge_van` | J12.1 / `L_Josh_FAR` | spotted by the patrol → reset to the J12.1 checkpoint, back under the bridge |
| `campus_siege` | J17.1 / `L_Josh_Campus` | caught in the open → reset to the J17.1 checkpoint, back behind the bench |

Two new state machines, same shape as `ConvoyChase`:

- **`PortalSurge`** (lab portal): charge the ring to 100%, surge, then
  stabilise. A surge below full charge is refused; an overload resets
  charge to 0, phase to idle, resets +1.
- **`BreachRun`** (campus siege): approach → breach → hold → escape.
  Hold before the breach and escape before the hold are refused;
  `caught()` resets to approach, resets +1.

The validator now checks camera rails and set-piece beats against
the intro + Josh + trials bounds/beat tables (previously Josh only —
a Trial 2 cinematic or an intro-lab set piece would have failed as
"unknown map"), and plays all three new pieces plus both state
machines offline.

## What still needs the laptop

- Build all 11 sequences in the editor (`ET.build_cinematics()`),
  create the 11 MRQ presets from the specs, render each Draft, and
  judge framing / focus / lighting in the renders (QA cases CN-01–CN-06).
- Build the 3 new pieces in PIE with their camera rails, Chaos
  destruction geometry for the door / van doors / portal tear, and
  the CineCameraActors on the rails (QA cases SP2-01–SP2-03).
- No Unreal Editor run, PIE, MRQ render, or in-engine screenshot
  exists for any of this — data + validators only, as before.
