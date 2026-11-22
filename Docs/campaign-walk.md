# ECHO — Full-campaign walk: P → E, one save (Nov 21, 2026)

The walk Hunter's laptop playtest follows once the slices pass. It
chains the three vertical slices and the middle of the Josh arc that
no slice covers (ch. 12–16), in order, on one shared save, from a
fresh start to the ending screen. 214 beats, 25 chapters, 11 maps.

    python3 -m echo_kit.campaign_walk   # dry-run the walk, print the summary

## The path

| Leg | Beats | Chapters | Start → end |
|---|---|---|---|
| Slice 1 (gala → Trial 1) | 53 | P, 1–6 | P/S0 → ch. 7/S1, headache 25 |
| Slice 2 (Josh ch. 7–11b) | 67 | 7–11b | ch. 7/S1 → ch. 12/S2a, headache 100 (capped) |
| Middle leg (ch. 12–16) | 59 | 12, 13, 13b, 13c, 14, 15, 16 | ch. 12/S2a → ch. 17/S4, headache 100 |
| Slice 3 (Miami + epilogue) | 35 | 17, 18, 19, E | ch. 17/S4 → ch. E/S5, headache 100 |

Build order on the laptop: everything.

    ECHO_STAGES=all python echo_build_all.py

Then play in order, one save, no console chapter jumps. The
directors activate each next chapter themselves (GAP-3 fix).

## Chapter boundaries (from the walk)

| After | Chapter | Timeline | Headache | Beats so far |
|---|---|---|---|---|
| Fresh save | P | S0 | 0 | 0 |
| Slice 1 end | 7 | S1 | 25 | 53 |
| Slice 2 end | 12 | S2a | 100 | 120 |
| Middle: ch. 12 done | 13 | S3 | 100 | 128 |
| Middle: ch. 13 done | 13b | S3 | 100 | 137 |
| Middle: ch. 13b done | 13c | S3 | 100 | 146 |
| Middle: ch. 13c done | 14 | S3a | 100 | 156 |
| Middle: ch. 14 done | 15 | S3a | 100 | 164 |
| Middle: ch. 15 done | 16 | S4 | 100 | 171 |
| Middle: ch. 16 done | 17 | S4 | 100 | 179 |
| Slice 3 end | E | S5 | 100 | 214 |

Live ripples (5): S0→S1 (B11), S1→S2 (J07.5), S2→S2a (J11B.2),
S3→S3a (J13C.2), S4→S5 (J17.4). Dialogue picks: 73. Puzzles: 12.
Staged beats (fights / spider / traversal / elevator / convoy):
played in-editor, not simulated by the walk.

## What the walk found

**The ending a main-path-only run earns is The Witness, not The
Erased.** The Josh-deepening-2 dialogue choices give the main-path
player a witness, a name and an echo even without side quests
(`told_squad_flash` at J08.5a, `soldier_named` at J13.1b,
`ava_echo_kept` at J16.1b), and witness outranks erased in
`epilogue.ending_for`. The erased lens is still earned — the five
live ripples erase the side quests the player never did — so a
main-path run earns witness + named + erased + echo + quiet_return.
A cold chapter-select slice-3 run earns only The Quiet Return,
because it plays no ripples and erases nothing. That difference is
the system working as designed — but it means the "default" ending
changed in Sprint 8, from The Erased to The Witness, which is a
design fact Hunter should know before he judges the ending, and
whether the new lenses should need side-quest flags instead of
main-path dialogue picks is his call.

**GAP-6 (design note, not a code fix): the S2a→S3 and S3a→S4
transitions are silent on the direct path.** Chapter activation
(`josh_runtime._activate_chapter`) moves the world forward to
the chapter's entry state with no ripple wave and no headache,
so the player never experiences those two transitions. The Trials
detours T5/T7 DO play them as ripples. Whether the direct path
should stage them is Hunter's call — the walk records the fact,
it does not invent the beats.

**GAP-7 (fixed in this tranche): the Josh director's shift branch
charged +25 headache for a ripple that already happened.** A
player arriving via the T6 detour (already in S3a) would pay +25
again at J13C.2 (ripple S3→S3a). The branch now skips the ripple
when the live state is already the target (`_from != _to` guard
in `josh_runtime.py`). The beat still completes and the player
still teleports. QA case CW-09 is the in-editor proof.

**The Trials detours are checked, not walked.** T5B.6 (S2a→S3),
T6B.6 (S3→S3a) and T7B.6 (S3a→S4) exist and match the ladder.
Walking T6 would double J13C.2's ripple — the walk takes the
direct path and leaves the detours to their own playtest.

## What is NOT in the walk

- No side quests, anchors, historic quests, rescue anchors, or
  Rivers interludes — the walk is the main path only. Playing
  them changes the ending (saved figures, FAR trust, the caravan
  and convoy lenses) and is a separate playtest.
- No Trials 2–7 detours (see above).
- Voice acting: VO is placeholders only (nothing recorded).
- Real NPC faces: mannequin placeholders with tags, no MetaHumans.
- Real brands: fictional only (Lakemont Ledger, Lucky Star Deli).
- GTA / RDR-style HUD: the original torn-paper HUD only.
- Q1 (who fires in 1989) — unresolved by design, J19.4 ends on black.
- Headache 100 has no gameplay consequence today (see
  `Docs/vertical-slice-2.md`) — the meter only clamps, so the
  walk sits at 100 from ch. 11b to the end. If Hunter wants
  hitting 100 to mean something, that is his design call.
