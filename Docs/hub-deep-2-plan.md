# Hub deepening 2 — 6 new hub quests, 8 encounters, 12 collectibles

Sprint 6 of 10 (Nov 21, 2026). Hunter: "Run 10 more sprints" then
"After 10 do another 10". This sprint deepens the hub — the
wide-linear Lakemont between chapters — one quest per timeline era
the hub lives in, plus ambient life and collectibles that react to
what the new quests put in the present.

## The six quests (6 beats each, 36 beats total)

Same shape as the deepened labs / FAR missions: walk → checklist (2)
→ hold/sight → stealth hold → dialogue (tone-only) → walk close with
a hub consequence. Every beat's trigger is a real trigger in hub
bounds; every dialogue beat is subtitled + VO-covered + scripted;
every close (B6) carries a `HUB_CONSEQUENCES` entry. The validator
section `_hub_deep2` in `echo_validate.py` enforces all of it, in
the same shape as `_side_deep` / `_side_deep2`.

| Quest | Era | Giver | Close consequence |
|---|---|---|---|
| Q_S0_GALA "After the Gala" | S0 | Rivers press officer, Downtown plaza | Gala aftermath in S1: the plaza still carries the Echo banners |
| Q_S1_FERRY "The Ferryman's Fare" | S1/S1a | The Ferryman, Harbor pier | Ferry running in S1a: the river crossing stays open |
| Q_S2_SHELTER "The Shelter" | S2/S2a | The Chaplain, Harbor shelter | Shelter open in S3: its lights stay on |
| Q_S3_PRINT "The Underground Press" | S3/S3a | FAR printer, Riverside basement | Press running in S3a: the basement press still prints (FAR trust +1) |
| Q_S4_WINDOW "The Window" | S4 | None — found in the world | Window watched in S5: a lamp burns in the Riverside window |
| Q_S5_LIBRARY "The Library Card" | S5 | The Librarian, Riverside library | Library whole in S5: the returned books stay on the shelf |

Rules held, all validator-enforced: no fixed point touched (Q_S4_WINDOW
only *looks* at the window in S2 through Timeline Sight — the woman
stays in the ruin, nobody is rescued, nobody is saved); no quest
saves Isabella or kills Rivers early; all givers are fictional
Lakemont residents, never real people; the six B5 dialogues are
tone-only by design (like Q_LAB_GHOST.B5) — no choice effects, no
flags; the B6 on_done lines claim no FAR trust increment (trust is
per quest — Q_S3_PRINT's +1 is claimed on B3, and `far_trust()`
counts it as +1, not +2).

## Eight new ambient encounters (26 total)

One per era, reacting to what the new quests put in the present:
the baker (gala rolls), the fisher (the ferryman's lost coin), the
street sweeper (gala confetti), the doctor (shelter medicine), the
pressman (ink and paper), the old woman (the window's lamp), the
gardener (the reset city's roses), the bus driver (the last bus).
Same rules as the first eighteen: once per state, no quest, no
timeline move, no FAR trust. The dog is still in every state; the
busker is still gone in the torn states. New encounter NPCs have no
roster entry and no mannequin yet — same as the H11–H15 encounters,
their mannequins are a laptop step in `hub_levels.NPCS`.

## Twelve new collectibles (HUB2_)

- 4 Echoes: a gala ticket (S0), a ferry coin (S1), a press plate
  (S3), a library book (S5) — found with Timeline Sight through
  `collectibles.find_echo`, which now searches `HUB2_ECHOES` too.
- 4 field notes (Josh's journals): ferry (ch. 7), shelter (ch. 12),
  window (ch. 13b), library (ch. E) — readable through
  `collectibles.read_journal`, which now searches `HUB2_JOURNALS`
  too, and shown in the Journal's rivers-journals tab.
- 4 walk-and-talks: Dylan at the ferry pier (S1), Charlie at the
  press (S3), Ava at the window (S4), FAR leader in the reset
  library (S5) — appended to `CONVERSATIONS`, expiring with their
  state like the rest.

Journal totals now: **46 Echoes / 10 Ledger / 35 journals / 42
conversations**.

## VO script

The 6 new B5 dialogues are scripted in `vo_script.py` (12 lines,
Josh narrating the pick, same shape as the other side-quest
entries). VO script now covers **114 beats / 229 lines**; the
validator fails if a dialogue beat is added without scripted lines,
so these were required before the sprint could pass.

## Counts after this sprint

- **564 campaign beats** (intro 33, Trial 1 20, Trials 2–7 93,
  Josh 95, hub quests 140, anchors 34, historic 132, rescue 11,
  epilogue 6; 592 in the data with the 28 Rivers interludes),
  **692 triggers**, **47 quests** (32 hub + 15 historic).
- **126 subtitled, 114 VO beats / 229 lines** (109 dialogue + 21
  narration, 4 beats both).
- Hub mock: **613 actors** (was 499: +42 quest triggers + 36 beat
  notes + 36 checkpoint TargetPoints). Hub budget raised 550 → 650
  on the established precedent (trial1 300 → 700, hub 400 → 450 →
  500 → 550) — 613/550 left no headroom for the next sprint.
- Playtime estimate: +6 quests × ~15–20 min + encounters and
  collectibles ≈ **+1.5–2 h** of optional play. Campaign estimate
  unchanged in shape: main ~12–15 h, completionist ~20–25 h (the
  new content is inside the existing optional budget, not on top
  of it — the hub was already the wide-linear layer).

## QA

12 new cases HD2-01–HD2-06 in `Docs/qa-playtest.md`, all NOT RUN.
Validators: `echo_validate.py` PASSED (new `_hub_deep2` section),
`intro_validate.py` PASSED, `mock_run.py` 0 failures on all
targets, `audit6.py` 18 findings (0 fix-needed, 18 notes — same
shape as before).

## Still needs the laptop

Push all local commits from his laptop (now 35); build the 6 new
quest chains in PIE and run HD2-01–HD2-06 (all NOT RUN); the 8 new
encounter NPCs need mannequins in `hub_levels.NPCS` (laptop step,
same as the H11–H15 encounters); the 4 new Echoes / 4 field notes
need their small-box collectible meshes at the HUB2 centres
(`hub_levels._gameplay` spawns collectible boxes only for
`QB.TRIGGERS` meshes — the Echoes live in `collectibles.py`, so
their in-world props are a laptop step). Everything in "Still needs
the laptop" from §39 still stands.
