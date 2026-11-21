# ECHO — Historic time-travel side quests H1–H5 (Nov 21, 2026)

> H6–H10 added Nov 21, 2026 — see `Docs/historic-h6-h10-plan.md`. This doc keeps the H1–H5 history as written.

Hunter, on a voice call Nov 21, 2026, asked for the game to be longer
than the ~8–12 hour estimate, with more time travel into the past where
the main character can save historic figures the Death Squad is trying
to kill (e.g. ancient China), with ripples back in the present. He
approved it explicitly: "Yeah, no, I definitely want to do it. Go right
ahead with that. Build, build, build." He also told Cooper to go in
depth on all current sections, choose his own sprints, and keep building.

## The override, stated plainly

The design doc (v0.3, ch. 5) said Mongolia 1100s and Germany 1939 were
**visions only** — "Not visitable: too sensitive (child killing) and too
big in scope. Shown only through Timeline Sight flashes." Hunter's Nov 21
call supersedes the *scope* half of that rule: playable historic past
quests are now in. It does **not** supersede the *sensitivity* half:

- The Khan child killing stays a **non-playable flash** (J08.4). No
  historic quest touches it, and no quest targets a child.
- No school gunfight is playable, here or anywhere.
- No historic quest is set in Germany 1939. That era stays a vision.

## The five quests

Unlocked by the field rig in ch. 13b, played as Josh, each 8 beats
(~30–45 minutes), each returning to ch. 13b on `L_Josh_FAR`. A save is
a **micro-ripple** (a fact in the present), never a macro state move:
no quest sets `gs.chapter`, none advances the S-ladder, none touches a
fixed point. The figures are **not** in `time_travel.FIXED_POINTS` —
the validator checks that, and that no historic beat touches one.

| Quest | Figure (real, adult) | What the Squad wants | The save | Micro-ripple in Lakemont |
|---|---|---|---|---|
| **H1 Paper, 105 CE** (`L_Historic_China105`) | **Cai Lun**, Luoyang, Han China | Kill him before he presents paper to Emperor He | Learn the 3-step recipe (link puzzle), stop the Squad's man, see the presentation through | The library's oldest paper is dated 105 CE (`saved_cai_lun`) |
| **H2 The Duomo, 1478** (`L_Historic_Florence1478`) | **Lorenzo de' Medici**, Florence | Back the Pazzi assassins in the Duomo at Easter Mass | Read the conspiracy (3 flickers), warn **one** brother, get Lorenzo to the sacristy | The art museum has a Medici wing (`saved_lorenzo`) |
| **H3 The Inn, 1867** (`L_Historic_Kyoto1867`) | **Sakamoto Ryoma**, Kyoto | Be with the assassins at the Omiya inn | Work out the escape route (order puzzle), stop the men on the stairs, hold the back door | A letter from Ryoma is in the Lakemont archive (`saved_ryoma`) |
| **H4 The First Pyramid** (`L_Historic_Egypt2650`) | **Imhotep**, Saqqara, c. 2650 BCE | Kill the architect before Djoser's step pyramid rises | Speak to Imhotep or warn the overseer, stop the blade, pick the steps plan (pick puzzle) | The step-pyramid plan is in the Lakemont museum (`saved_imhotep`) |
| **H5 The Circles, 212 BCE** (`L_Historic_Syracuse212`) | **Archimedes**, Syracuse | A Roman soldier, egged on by a Squad agent, kills him over his circles | Read the morning (3 flickers), stop the soldier, take the bronze mirror (Echo) | Archimedes' circle diagram is in the Lakemont library (`saved_archimedes`) |

## The save choice (the one real branch per quest)

Every quest's `.5` beat is a dialogue choice with two tags:

- **intervene** — step in front of the figure, face the Squad. Sets
  flag `squad_knows_josh`: the Squad sees Josh's face and will
  remember it. (A flag later chapters can read; nothing reads it yet.)
- **distract** — knock over the ink / ring the bell / tip the stone /
  flash the mirror. Sets flag `squad_blind`: the Squad never sees him.

Both save the figure. The choice is *how*, and what the Squad learns
about Josh — not whether the figure lives. The micro-ripple is applied
by the final `.8` beat either way.

Two smaller choices, same pattern as the anchors:

- **H2B.4** — warn Lorenzo (flag `warned_lorenzo`) or warn Giuliano
  (no flag; followup: "Giuliano dies anyway — history, not the Squad,
  takes him"). Giuliano's death is **reported, never staged**: it
  happens off-screen, in a line of dialogue, because it is history,
  not a Squad kill the player can prevent.
- **H4B.4** — speak to Imhotep (flag `met_imhotep`) or warn the
  overseer (tone-only followup). **H5B.4** is tone-only on purpose
  (talk to Archimedes / leave him), recorded but with no flag.

## Invented vs script-seeded vs historical

- **Historical:** the figures, the dates, the events (Cai Lun's 105 CE
  presentation, the Pazzi conspiracy of April 26, 1478, Ryoma's 1867
  assassination at the Omiya inn, Imhotep and Djoser's step pyramid,
  Archimedes killed by a Roman soldier in 212 BCE). The puzzles use
  real material where it exists (papermaking steps, the steps plan).
- **Invented (flagged, not presented as history):** the Death Squad's
  involvement in all five, Josh's presence, the escape routes and inn
  layouts, and every micro-ripple in Lakemont. The Squad is the
  fiction; the figures are the history.
- **Script-seeded:** the pattern itself — the script's Death Squad
  already kills a young Capone and (as a flash) Genghis Khan as a
  child, and the design doc already named Capone's Chicago as an
  anchor. These five are the same pattern, turned toward saving
  instead of killing, at Hunter's direction.

## What changed in the shared systems

- `time_travel.py`: anchors `H1`–`H5` added (maps, unlocked by 13b);
  five micro-ripples `(H1, save_cai_lun)` … `(H5, save_archimedes)`.
  `FIXED_POINTS` untouched — no figure was added to it.
- `game_state.py`: `handoff_to_anchor` / `handoff_anchor_to_present`
  accept `H1`–`H5` (flags `historic_<chapter>_open/complete`);
  chapter stays 13b, timeline does not move.
- `dialogue.py`: `CHOICE_EFFECTS` for the five save choices, the
  H2B.4 warning and the H4B.4 architect choice; `validate_dialogue`
  takes a 7th `historic_dialogue` dict.
- `puzzles.py`: `H1B.4` (link the paper materials), `H3B.4` (order
  the escape steps), `H4B.7` (pick the steps plan) — all solve in
  the validator.
- `collectibles.py`: `HISTORIC_ECHOES` (5, one per map) and
  `HISTORIC_NOTES` (5 field notes Josh writes after each quest,
  locked until its quest completes) — separate lists, so the base
  counts (12 Echoes / 8 journals) do not move.
- `lighting.py`: `CourtyardSun`, `SiteSun`, `PiazzaSun`, `AlleyMoon`
  added to `DIRECTIONAL_LABELS` (they sit at z 3000, like StreetMoon).
- `main.py`: new stage `historic` (`ECHO_STAGES=historic`);
  `echo_build_all.py` imports the three new modules;
  `init_unreal.py` arms the historic director.
- `mock_run.py`: new `historic` target.
- `historic_beats.py`: `HISTORIC_PATROLS` (10 specs) live here, not
  in `patrols.py`, because the NPC-AI tranche owns that file right
  now; `historic_runtime.py` builds `PT.Patrol` objects from them
  directly. Same class, same `step()` API.

## Registration (pending — one step, deliberately deferred)

`HISTORIC_QUESTS` in `historic_beats.py` is the quest registry in the
exact shape of `quests.py` `QUESTS` (id, chain, name, giver,
available_in, summary, objectives, reward, expires_note). It was **not**
appended to `quests.py` in this pass because the NPC-AI tranche is
editing `quests.py` in the same working tree (Nov 21, in flight while
this was built — its diff also touches `intro_beats.py`,
`quest_beats.py`, `trial1_beats.py`, plus new `ambient.py` /
`npc_ai.py`). Appending there now would collide with its in-flight
work. The one step, once that tranche lands:

```python
# quests.py — append HISTORIC_QUESTS to QUESTS (from historic_beats.py)
from .historic_beats import HISTORIC_QUESTS
QUESTS.extend(HISTORIC_QUESTS)
```

The validator shape-checks the registry (unique `Q_HIST_*` ids, chain
`Historic`, valid states, non-empty text) so the append cannot fail
silently. `far_trust` counts only `FAR` / `Side Labs` chains, so the
Historic quests add no FAR trust — their reward is the micro-ripple.
The quests are playable through the historic director today without
the append; the append only puts them in the hub quest list.

## Playtime

Five quests at ~30–45 minutes each, plus the new Echoes / field notes
and the return trips to the hub: **+2.5–3.5 hours** of optional play
(~3–4 hours with exploration). The campaign estimate moves from
~15–20 hours story + 5–10 hours hub to **~15–20 hours story + 8–13
hours optional** (hub + anchors + historic), or roughly **23–33 hours**
for a completionist first playthrough. That is an estimate from beat
counts, not a playtest — nothing here has run in Unreal.

Sprint 4 (Nov 21, 2026) adds ~15–20 minutes per quest (2 new beats
each, 50 beats total) — roughly **+1–1.5 hours** across the five
quests, so the historic layer is now ~3.5–5 hours with exploration.

## Sprint 4 deepening (Nov 21, 2026) — historic quests 40 → 50 beats

Full record: `Docs/deepen-sprint4.md`. Two new beats per quest,
inserted before the return beat, in the same tables and directors.
Each pair is one "local life / aftermath" sight beat and one
save-tension beat (a hold or a choice):

- **H1 Paper — 10 beats.** H1B.7a The Sample Sheet (hold: take a
  sample from the drying frame while the Squad's man is led away;
  micro-ripple `paper_sample_library`); H1B.7b The Inkstone (the
  missing H1 choice — give Cai Lun your inkstone, flag
  `inkstone_library`, or keep it, flag `kept_inkstone`).
- **H2 The Duomo — 10 beats.** H2B.7a The Piazza, After (Sight: the
  crowd thinning, the Squad's men melting into it); H2B.7b The Bells
  (hold: ring the Duomo bells, the signal Lorenzo lives; micro-ripple
  `duomo_bells`). H2 already had its smaller choice (H2B.4).
- **H3 The Inn — 10 beats.** H3B.7a The Snow (Sight: the assassins
  searching the street in the snow, finding nothing); H3B.7b The
  Letter (the missing H3 choice — copy Ryoma's letter, flag
  `ryoma_letter_copy`, or leave it, flag `left_ryoma_letter`).
- **H4 The First Pyramid — 10 beats.** H4B.7a The Workers (Sight:
  the doubled guard marching the Squad's man off the site); H4B.7b
  The Chisel (hold: pick up the copper chisel he dropped; micro-ripple
  `imhotep_chisel`). H4 already had its smaller choice (H4B.4).
- **H5 The Circles — 10 beats.** H5B.7a The City, After (Sight: the
  soldier reporting a failure to the Squad agent); H5B.7b The Rubbing
  (the missing H5 choice — take a rubbing of the circles, flag
  `circle_rubbing_library`, or leave them untouched, flag
  `left_circles`).

Six new micro-ripples, all facts in the present (an inkstone, a sample
sheet, a bell, a second letter, a chisel, a rubbing — see
`deepen4.MICRO_RIPPLES`). No new beat touches a fixed point, no figure
was added to `FIXED_POINTS`, and no quest moves the S-ladder or sets
`gs.chapter` — the validator checks all three.

## What is verified offline vs what still needs the laptop

Verified: `echo_validate.py` PASSES including the two new sections
(historic / historic geometry); `intro_validate.py` passes;
`mock_run.py historic` 0 failures (40 beats, 45 triggers, 40 notes,
15 lights, 5 maps — see the run output). Note: the full validator
imports the NPC-AI tranche's in-flight `quests.py` / `quest_beats.py`
edits, so if it fails on *their* sections, that is their work, not
this pass's — the historic sections are self-contained and pass on
their own (see `historic_beats.py` / the `_historic` section).

Sprint 4 (Nov 21, 2026): `echo_validate.py` PASSES including the new
`_deepen4` section; `deepen4_validate.py` PASSES standalone;
`mock_run.py historic` 0 failures (336 actors: 50 beats, 60 triggers,
50 notes, 15 lights, 5 maps — was 297 / 40 beats).

Still laptop-only: build the five historic maps in the editor
(`ECHO_STAGES=historic`), Play-In-Editor on each, the historic
director (`D.start()` / `D.status()` / `D.start_chapter("H1")` /
`D.choose("intervene")` / `D.link("bark", "soak")` /
`D.place(1)` / `D.pick("steps")` / `D.skip()`), the five micro-ripples
in the present-day hub, the historic Echoes / field notes, and the
`quests.py` append above. The save choices, the stealth beats and the
return shifts are pure Python logic until then — their feel is a
laptop step.

## Open decisions (unchanged — still Hunter's)

Trial 1 look (night vs script 11 AM, `T1_LOOK` stays `"night"`);
design-doc Q1–Q10; Miami High name; save-Ava/Isabella branching;
whether `squad_knows_josh` should have consequences in a later
chapter (the flag exists; nothing reads it yet); whether to add more
historic quests (Hunter named ancient China as the example — H1 is
that; H2–H5 are the next four, chosen for the same pattern: a public
assassination the Squad could plausibly join).
