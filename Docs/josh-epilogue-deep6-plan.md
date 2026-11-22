# ECHO — Josh deepening 6 plan (sprint 3 of the seventh batch of 10)

Date: Nov 22, 2026. Commit: (see COOPER_BUILD_NOTES.md §82). Status:
built and validated offline. Nothing here has run in Unreal Editor,
no PIE, no in-engine screenshot — Hunter's laptop is still the
first real test.

## What this sprint adds

12 new Josh beats, all dialogue beats with a player choice (24
CHOICE_EFFECTS), each with a save flag and a field-note journal
entry. Two gaps the game still had:

1. **Josh's relationships after the H31–H35 quests.** Saving a
   historic figure is not abstract for a teenager who remembers
   the original timeline — Ava, Dylan and Charlie each ask Josh
   what the rescue was *for*. The telephone (Bell) is for Ava's
   mother or for the war. The light bulb (Edison) is a promise or
   a dark room. The first flight (Wright) is a sky for everyone
   or a sky the Squad will fly too. Earhart is a crew that flies
   together or a woman who flies alone. Armstrong is a step that
   was everything or a step that never needed them.
2. **Josh's first reactions to the hub economy and the new hub
   quests.** The FAR scrip (take it or refuse it), the harbour
   clockmaker's ferry clock, the captain's river that is not on
   the Squad's map, the print-shop apprentice setting type by
   night, the icehouse keeper's cold the Squad cannot ration,
   the undertaker's ledger of the dead, and the lighthouse
   keeper's daughter's log.

## The 12 beats

| Beat | Ch. | Who | Choice (first / second) |
|---|---|---|---|
| J09.4c The Captain's Crossing | 9 | Charlie | Trust the river / call it a trap |
| J12.3d The Harbour Clock | 12 | FAR Leader | Wind the clock forward / let it stop |
| J13B.2b The Voice in the Wire | 13b | Ava | Save the telephone for her / for the war |
| J13B.2c The Light That Stayed | 13b | Dylan | Tell him the light was a promise / keep it dark |
| J13B.2d The First Flight | 13b | Charlie | Tell him the sky is for everyone / admit the Squad will fly too |
| J13B.2e The Ledger of the Dead | 13b | Charlie | Promise to count the dead / let the Squad keep the ledger |
| J13C.3a The Solo Crossing | 13c | Ava | Fly with Earhart / let her fly alone |
| J13C.3b The Small Step | 13c | Dylan | Tell him the step was everything / say it never needed them |
| J13C.3c The Scrip | 13c | FAR Leader | Take the scrip / refuse it |
| J13C.3d The Type | 13c | Dylan | Set the type for FAR / for the Squad |
| J13C.3e The Cold That Holds | 13c | Charlie | Leave the ice with the keeper / take it and leave him short |
| J18.3c The Lamp Was Lit | 18 | Charlie | Tell the daughter the lamp was lit / say it never was |

Ava appears only before ch. 15 — she dies at J15.4, a fixed point.
Ch. 18 companions are Charlie and Dylan only.

## Three new ending lenses (all on SECOND options)

- **the_uncounted** (`let_squad_keep_ledger`, J13B.2e): you let the
  Squad keep the undertaker's ledger. The dead stayed uncounted.
- **the_cold** (`took_ice_short_keeper`, J13C.3e): you took the ice
  for the safe house and left the keeper short.
- **the_dark_lamp** (`told_daughter_lamp_dark`, J18.3c): you told
  the keeper's daughter the lamp was never lit. She stopped keeping
  the log.

The walk takes the first option at every dialogue beat, so it earns
none of them: the full-campaign walk still ends on **The Witness**,
the slice-3 cold walk still ends on **The Quiet Return**. The
ending-lens gating question (should lenses need side-quest flags
instead of main-path dialogue picks?) is still Hunter's call — this
sprint does not change it.

## Continuity polish layer

New module `Content/Python/echo_kit/josh_continuity.py`:

- `CONTINUITY`: for each new beat, the earlier Josh beats it
  references, what it assumes the player already knows (prose),
  and which historic / hub quest it retells.
- `validate_josh_continuity()`: every reference must be an earlier
  Josh beat **on the main path** (in the campaign walk) in an
  earlier chapter, or earlier in the same chapter's play order —
  so the player has necessarily played it. No forward references,
  no side-quest assumptions. Every retell must be a real quest
  (H31–H35 or a hub quest) **and** the retold figure / giver name
  must appear in the beat's own on_start or objective text — the
  proof the story is told in-beat, not assumed. The scrip beat
  (J13C.3c) has empty retells: it introduces scrip itself.
- Wired into `echo_validate.py` as `_josh_deep6()`.

## New totals (re-measured live, not added up in prose)

- Josh beats 143 → **155** (ch. 9: 9, ch. 12: 8, ch. 13b: 9,
  ch. 13c: 10, ch. 18: 8).
- Campaign beats 1020 → **1032** (1084 in data with 52 Rivers);
  triggers 1220 → **1232**.
- Dialogue beats 241 → **253**, options 486 → **510**.
- Subtitled 275 → **287**; VO 246 beats / 493 lines → **258 / 517**.
- Ending lenses 21 → **24**; journals 71 → **83** (12 new field notes).
- Full-campaign walk 202 → **214 beats** (middle leg 49 → 59,
  73 → 85 picks, boundaries [0, 53, 120, 128, 137, 146, 156, 164,
  171, 179, 214]); slice 2 66 → **67 beats / 24 picks**;
  slice 3 34 → **35 beats / 17 picks**.
- QA cases 498 → **510** (new JD6-01–JD6-06 / EL6-01–EL6-06 in
  `Docs/qa-playtest.md`), all NOT RUN.
- Josh stage mock actor count: **719** (was 683; +36 = 12 triggers
  + 12 checkpoint TargetPoints + 12 beat notes), budget raised
  700 → **750** on the hub/historic precedent — 719 left no headroom
  at 700. See COOPER_BUILD_NOTES.md §82.

## What this sprint deliberately did NOT do

- No ending-lens gating change (Hunter's call, still open).
- No change to the campaign walk's ending (The Witness).
- No 1939 Germany rescue content.
- No fixed-point touch: Ava's death (J15.4), the final shot
  (J19.2), the 1992 portal date (J17.3) are all re-guarded.
- No `.uasset` edits, no Unreal run, no screenshots.
