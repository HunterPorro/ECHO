# Trials 2–7 deepening (Nov 21, 2026)

Each trial gets +3 beats (74 → 92 total) with a ripple consequence.
Same shape as the Sprint 4 deepenings: the new beats are woven into
the trial's existing arc, not appended after the snap-back.

## Shape per trial

- **Beat 1 (pre-shift, in the trial's era):** a small human moment
  on the trial's map, reusing existing lights/props. Sets up the
  choice.
- **Beat 2 (pre-shift, the choice):** one real dialogue choice on a
  new `.5`/`.a`/`.b` beat — `D.choose()` with two options, each
  setting a flag in `dialogue.CHOICE_EFFECTS`. The choice changes
  nothing about the trial's outcome (the snap-back still happens);
  it changes what the present remembers.
- **Beat 3 (post-ripple, in the new state):** a consequence beat
  that reads the flag (`reads_flags`) and plays a different line
  depending on the choice. The beat always runs; the flag only
  changes its text.

## The six choices

| Trial | Choice beat | Options → flags | Consequence beat |
|---|---|---|---|
| T2 (Fire of '78) | T2B.10b Landlord's Name | press him → `t2_pressed_name` / let him go → `t2_let_quiet` | T2B.12b |
| T3 (The Councilman) | T3B.7b The Money | fund research → `t3_fund_research` / keep city → `t3_keep_city` | T3B.12b |
| T4 (Unit 14, site) | T4B.4a The Crane | warn him → `t4_warned_operator` / say nothing → `t4_silent_operator` | T4B.7a |
| T5 (Unit 14, chambers) | T5B.5a The Note | take it → `t5_took_note` / leave it → `t5_left_note` | T5B.7a |
| T6 (Unit 14, street) | T6B.4b The Pie | tell her → `t6_told_neighbour` / say nothing → `t6_silent_neighbour` | T6B.7a |
| T7 (Unit 14, City Hall) | T7B.5a The Aide | comfort her → `t7_comforted_aide` / walk past → `t7_walked_past` | T7B.7a |

## What did not change

- Chapter order and the snap-back endings: ch. 6b still ends on
  T2B.12b (was T2B.12a), ch. 6c on T3B.12b (was T3B.12); the
  validator pins were updated, not relaxed.
- No new maps, lights, or actors: all 18 new beat-light entries
  reuse lights that already exist on the trial's map, so the mock
  actor counts moved only by beats + triggers (trials mock
  425 → 479: +18 notes, +18 trigger boxes, +18 target points).
- No trial touches a fixed point; no trial target is a real person
  (Trials 2–7 targets are still inventions, not Hunter-approved).
- Subtitles/VO move with the dialogue tables: 6 new dialogue beats
  → subtitled 102 → 108, VO beats 97 → 103, VO lines 195 → 207,
  dialogue beats 92 → 98.

## Pins updated with this pass

`echo_validate.py` (trials 74 → 92, subtitled 102 → 108,
checklist 21 → 22 steps, new `_unreal_ready` section),
`mock_run.py` (trials 74/81 → 92/99), `deepen3_validate.py`
(expected beat lists, chapter counts 17/17/10/10/10/10 →
20/20/13/13/13/13, end beats, mock text, Rivers beats/lights now
in the lighting check — that last one was a pre-existing gap: the
check never looked up Rivers beats, so 13 BEAT_LIGHTS entries
failed until the lookup was extended),
`performance.py` (STAGE_ACTORS trials 425 → 479, measured),
`audit6.py` (campaign total 464 → 482, MEASURED_MOCK trials
425 → 479, doc-count claims), `settings.py` (19 missing commented
override lines added — see below), docs counts in
`Docs/game-systems.md`, `Docs/qa-playtest.md`,
`Docs/audio-menus-accessibility.md`, `Docs/historic-h6-h10-plan.md`.

## Gap found by this pass

The Unreal-ready work found that only 51 of the 70 sourced keys
had a commented override line in `settings.py`
`SOURCED_MATERIAL_OVERRIDES` — the doc claim that the list covered
all 70 was wrong. The 19 missing lines (pass 3/4 keys) were added
in the same commit, and `unreal_ready.validate_unreal_ready()`
now enforces override-lines == sourced-keys (70/70), so the list
cannot silently go incomplete again.
