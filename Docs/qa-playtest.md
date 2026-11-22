# ECHO — QA / playtest checklist (Nov 21, 2026)

Pure data: test cases, regression checks, known gaps, and a
bug-tracker template. **Nothing in this file is a playtest result.**
No chapter below has been played in Unreal — there is no Unreal
Editor on this VM, no Play-In-Editor run, no packaged build, and no
in-engine screenshot anywhere in the repo. Every case is marked
**NOT RUN** until Hunter (or a later pass with editor access) runs it
and records the outcome in the bug tracker at the bottom.

How to run a case: build the stage (`ECHO_STAGES=<stage> python
echo_build_all.py`), open the map in the editor, Play-In-Editor, and
drive the director from the Output Log Python console (`D.status()`,
`D.choose()`, `D.skip()`, `D.link()` / `D.place()` / `D.pick()`).
Run `python3 Content/Python/echo_kit/echo_validate.py` offline first
— it must pass before any playtest counts.

Counts (Nov 22, 2026, all validated offline): 1032 beats total —
intro 33, Trial 1 20, Trials 2–7 149, Josh arc 155, hub quests 302,
anchors 64, historic 292, rescue 11, epilogue 6. 92 quests (57 hub + 35 historic).
293 subtitled, 258 VO beats / 517 lines (scripted, no recording).
31 chapters (P, 1–5, 6, 6b, 6c, 7–19 + E, T4–T7, 9b, 11b, 13b, 13c).

## Per-chapter test cases

Status key: NOT RUN / PASS / FAIL (with bug id) / BLOCKED (with reason).

### Prologue + intro (ch. P, 1–5) — 33 beats, maps L_Prologue_Gala, L_Intro_*
| # | Case | How | Status |
|---|---|---|---|
| I-01 | Gala: walk the red carpet (P01), press pit (P01a) | PIE on L_Prologue_Gala; walk past the press pit, check the shouted questions print | NOT RUN |
| I-02 | Gala speech choice (P02, 10 s timed) | Let the timer expire: default pick fires, `timed_out=True` in the dialogue log | NOT RUN |
| I-03 | Board table choice (P02a) sets a flag the later walk-and-talk reads | Pick "announce" then reach the P04 walk-and-talk; check the follow-through line, not the decision line | NOT RUN |
| I-04 | Echo reveal (P03) + applause SFX | Check the applause file plays (sourced `applause.ogg`) | NOT RUN |
| I-05 | Limo ride + driver's warning (I01a) | Pick "warn" vs "dismiss"; check the flag the investigation board reads | NOT RUN |
| I-06 | Home robbery (I03) — Isabella's death is a fixed point, not a choice | No choice is offered; the beat completes | NOT RUN |
| I-07 | The call (R01a) — tell Okafor everything vs just the basics | Check the flag; check the patrol car passes the killers' house that night | NOT RUN |
| I-08 | Rainy funeral (11 AM per the mockups) — 360-frame cinematic LS_Intro_Funeral | Render MRQ Draft; check the 4 shots | NOT RUN |
| I-09 | Investigation board (R03) — link 3 clues, any order | `D.link("cctv_alley", "grey_coat")`; wrong links rejected with feedback, never fail | NOT RUN |
| I-10 | Formula (T02) — place 3 in order; hint after 2 wrong, answer after 5 | `D.place(1)` / `D.place(2)` / `D.place(3)` | NOT RUN |
| I-11 | Lab build + portal (S01–S04) — portal into Trial 1 | Check the S04 → Trial 1 handoff writes the shared save | NOT RUN |
| I-12 | Intro save: quit mid-chapter, reload, resume at the right beat | Save/load round-trip (SAVE_VERSION 2) | NOT RUN |

### Trial 1 (ch. 6) — 20 beats, map L_Trial1_Riverside2008
| # | Case | How | Status |
|---|---|---|---|
| T1-01 | Portal dies (B01a) — the portal shrinks behind you | Check the portal actor is gone after the beat | NOT RUN |
| T1-02 | Under the El (B02a) — a train passes overhead | Check the train sound + rumble | NOT RUN |
| T1-03 | Beat cop (B03a) — nod or look away; the Lucky Star reads the flag | Pick "nod", reach B04; the owner waves his boy inside at once. Pick "look away", the owner watches a beat longer | NOT RUN |
| T1-04 | The boy waves (B04a) | Check the boy's wave + the father's gentle pull-inside | NOT RUN |
| T1-05 | Shoe shop (B05a) — read the sign | Check the hand-painted sign is legible | NOT RUN |
| T1-06 | Lockpick (B06) — hold 3 s, Tyler + John screen you | Hold interrupted by moving: the hold resets, the beat does not fail | NOT RUN |
| T1-07 | Stairwell (B07a) — slow climb, no running, 2 s hold | Running up the stairs: the beat does not advance | NOT RUN |
| T1-08 | Photograph (B08a) — link 3 kept objects to what they prove | Wrong links rejected; the deduction lands: "This was planned." | NOT RUN |
| T1-09 | B09 staged: Tyler slips in, one suppressed shot, "CLEAR.", Cortaz hidden | Check the staging order + Cortaz hidden after | NOT RUN |
| T1-10 | B10 staged: John opens the gas, match, candle + light | Check the candle appears | NOT RUN |
| T1-11 | B11 snap-back: S0 → S1, ripple log prints, headache +25 | Check the timeline state moves and the save records it | NOT RUN |
| T1-12 | B12 Aftermath + B12a Ledger: walk to the Lucky Star, read the changed front page | Check the Ledger front page is the S1 version; check the handoff to ch. 7 | NOT RUN |
| T1-13 | Night vs 11 AM: T1_LOOK is "night" — the script says 11 AM | **Open decision for Hunter (Q, design doc). Do not "fix" in a playtest.** | BLOCKED — Hunter's call |

### Vertical slice (ch. P, 1–6) — 53 beats, 6 maps, the path Hunter plays first (Docs/vertical-slice.md)
| # | Case | How | Status |
|---|---|---|---|
| VS-01 | One build: `ECHO_STAGES=slice` builds gala (already exists) + 4 intro maps + Trial 1 | Run the build, then `python3 Kit/tools/mock_run.py slice`: 0 failures, >= 53 trigger volumes, 46 notes (53 beats minus the 7 gala beats, whose map the `all` stage builds), 5 PlayerStarts | NOT RUN |
| VS-02 | Play the whole slice in order, gala → home → funeral → killers → home → lab → Trial 1, no re-arming | PIE each map in order; the intro director waits between maps (`D.status()` reports "waiting for …") and resumes on load — it must never print INTRO COMPLETE before S04 | NOT RUN |
| VS-03 | Gala → home handoff (P05 → I01): the director waits, the save survives the map load | Finish P05, load L_Intro_RiversHome, PIE: I01 starts, choices from the gala are still in the save | NOT RUN |
| VS-04 | Cross-map waits at every segment boundary (home → funeral, funeral → killers, killers → home, home → lab) | Same as VS-03 at each boundary; no beat is skipped, no beat repeats | NOT RUN |
| VS-05 | Timed choices: P02 (10 s) and T03 (15 s) | Let each timer expire: the default pick fires, `timed_out=True` in the dialogue log, the beat still completes | NOT RUN |
| VS-06 | S04 → Trial 1 save round-trip: quit the editor after S04, relaunch, load Trial 1 | The shared save (`Saved/ECHO_game_state.json`, SAVE_VERSION 3) loads with chapter 6, `intro_complete`, all 33 intro beats | NOT RUN |
| VS-07 | A01 night drive with no vehicle asset | Walk the route; the director prints the walk fallback note and the beat completes on foot — no error, no stall | NOT RUN |
| VS-08 | B11 snap-back end to end: shift plays, S0 → S1, ripple log prints, headache +25 | Check the headache vignette pulses, the save records S1, and B12 starts (not a restart of B01) | NOT RUN |
| VS-09 | B12a closes the slice: chapter 7, `trial1_complete`, next is the hub | Check the save, then load L_Hub_Lakemont: chapter 7 starts, no Trial 1 beat replays | NOT RUN |
| VS-10 | Slice playtime: time a first playthrough, brisk pace, no skipping | Record the real minutes per segment vs the doc's 4/4/5/4/4/4/3/3/2 estimate (~33 min total); the doc estimate is a guess until this runs | NOT RUN |
| VS-11 | Slice judgement pass: the three "does it feel real" questions | Gala (segment 1), the street (segment 7), the snap-back (segment 9): note what reads as greybox vs what reads as a game, per Docs/vertical-slice.md | NOT RUN |
| VS-12 | Slice regression: after any later tranche, re-run `echo_validate.py` and `mock_run.py slice` | Both must still pass with 53 beats before the next playtest counts | NOT RUN |

### Trials 2–7 (ch. 6b, 6c, T4–T7) — 117 beats
| # | Case | How | Status |
|---|---|---|---|
| TR-01 | Trial 2 (ch. 6b, 1978 fire): save the child or the building (T2B.6) | Real branch: check `saved_child_1978` / `saved_building_1978` flag + the present-day effect | NOT RUN |
| TR-02 | Trial 2 arson-clue link puzzle (T2B.5) | 3 links, any order | NOT RUN |
| TR-03 | Trial 2 live snap-back (T2B.11) | Check the snap-back mid-trial, not just at the end | NOT RUN |
| TR-04 | Trial 3 (ch. 6c, councilman): timed 10 s doubt dialogue (T3B.7) | Let it expire: default fires, `timed_out=True` | NOT RUN |
| TR-05 | Trial 3 donation-ledger pick puzzle (T3B.4) | Pick the right ledger line | NOT RUN |
| TR-06 | Trial 3 getaway drive (T3B.6) — scaffolded, no vehicle asset | Walk fallback objective prints; the beat completes without `BP_GetawayCar` | NOT RUN |
| TR-07 | Trials 4–7 (as Unit 14): each hands back to the Josh chapter that experiences the ripple | T4 → 11b, T5 → 12, T6 → 13c, T7 → 15; check the ripple lands in the right chapter | NOT RUN |
| TR-08 | Trial targets are inventions, not Hunter-approved | **Confirm with Hunter before treating any Trial 2–7 target as final** | BLOCKED — Hunter's call |
| TD2-01 | Deepening 2: each trial's post-snap-back reflection dialogue (T2B.12c, T3B.12c, T4B.7b, T5B.7b, T6B.7b, T7B.7b) | Play the choice; check the flag lands and the followup line plays; the trial outcome is unchanged either way | NOT RUN |
| TD2-02 | Deepening 2: each trial's Sight close reads its choice flag (T2B.12d, T3B.12d, T4B.7c, T5B.7c, T6B.7c, T7B.7c) | Pick one option, then read the close — it must name what you picked; pick the other option on a second run and it must name that one | NOT RUN |
| TD2-03 | Deepening 2: T3B.12d The Plaque's Second Name (pick puzzle) | Pick the wrong name first (rejected, 1 wrong), then Rivers' name — the beat completes and the plaque shows both names | NOT RUN |
| TD2-04 | Deepening 2: T5B.7c The Docket's Second Case (pick puzzle) | Pick the wrong case first (rejected, 1 wrong), then the protest permit — the beat completes and the docket shows both cases | NOT RUN |
| TD2-05 | Deepening 2: new patrols `trials_saved_block` (T2 map) and `trials_plaza_guard` (T7 map) | Walk the block / the plaza; the patrol loops its waypoints and stays inside the map | NOT RUN |
| TD2-06 | Deepening 2: no new trial beat ripples or shifts the timeline | After each new beat, check the timeline state is unchanged and `gs.chapter` still hands back to the right Josh chapter | NOT RUN |
| TD3-01 | Deepening 3: each trial's morning-after choice (T2B.12e, T3B.12e, T4B.7d, T5B.7d, T6B.7d, T7B.7d) | Play the choice; check the flag lands and the followup line plays; the trial outcome is unchanged either way | NOT RUN |
| TD3-02 | Deepening 3: each trial's Sight close reads its choice flag (T2B.12f, T3B.12f, T4B.7e, T5B.7e, T6B.7e, T7B.7e) | Pick one option, then read the close — it must name what you picked; pick the other option on a second run and it must name that one | NOT RUN |
| TD3-03 | Deepening 3: T2B.12f The Block's New Name (pick puzzle) | Pick the wrong name first (rejected, 1 wrong), then the tenant's name — the beat completes and the cornerstone shows both names | NOT RUN |
| TD3-04 | Deepening 3: T5B.7e The Judge's Next Ruling (pick puzzle) | Pick the wrong ruling first (rejected, 1 wrong), then the injunction — the beat completes and the docket shows the ruling | NOT RUN |
| TD3-05 | Deepening 3: new patrols `trials_rooftop_watch` (T2 map) and `anchors_street_cop` (A4 map) | Walk the rooftops / the street; the patrol loops its waypoints and stays inside the map | NOT RUN |
| TD3-06 | Deepening 3: no new trial beat ripples or shifts the timeline | After each new beat, check the timeline state is unchanged and `gs.chapter` still hands back to the right Josh chapter | NOT RUN |
| TD4-01 | Deepening 4: each trial's morning-after choice (T2B.12g, T3B.12g, T4B.7f, T5B.7f, T6B.7f, T7B.7f) | Play the choice; check the flag lands and the followup line plays; the trial outcome is unchanged either way | NOT RUN |
| TD4-02 | Deepening 4: each trial's Sight close reads its choice flag (T2B.12h, T3B.12h, T4B.7g, T5B.7g, T6B.7g, T7B.7g) | Pick one option, then read the close — it must name what you picked; pick the other option on a second run and it must name that one | NOT RUN |
| TD4-03 | Deepening 4: T2B.12h The Block, Years Later (pick puzzle) | Pick the wrong line first (rejected, 1 wrong), then the tenant's line — the beat completes and the memorial shows the line | NOT RUN |
| TD4-04 | Deepening 4: T5B.7g The Docket's Third Case (pick puzzle) | Pick the wrong case first (rejected, 1 wrong), then the march's permit — the beat completes and the docket shows the case | NOT RUN |
| TD4-05 | Deepening 4: new patrols `trials_plaza_night` (T3 map) and `anchors_garden_watch` (A3 map) | Walk the plaza / the garden; the patrol loops its waypoints and stays inside the map | NOT RUN |
| TD4-06 | Deepening 4: no new trial beat ripples or shifts the timeline | After each new beat, check the timeline state is unchanged and `gs.chapter` still hands back to the right Josh chapter | NOT RUN |
| TD5-01 | Deepening 5: each trial's morning-after choice (T2B.12i, T3B.12i, T4B.7h, T5B.7h, T6B.7h, T7B.7h) | Play the choice; check the flag lands and the followup line plays; the trial outcome is unchanged either way | NOT RUN |
| TD5-02 | Deepening 5: each trial's Sight close reads its choice flag (T2B.12j, T3B.12j, T4B.7i, T5B.7i, T6B.7i, T7B.7i) | Pick one option, then read the close — it must name what you picked; pick the other option on a second run and it must name that one | NOT RUN |
| TD5-03 | Deepening 5: T3B.12j The Plaza, Years Later (pick puzzle) | Pick the wrong line first (rejected, 1 wrong), then the donor's line — the beat completes and the plaque shows the line | NOT RUN |
| TD5-04 | Deepening 5: T6B.7i The Porch, in the Present (pick puzzle) | Pick the wrong object first (rejected, 1 wrong), then the plant — the beat completes and the porch shows the plant | NOT RUN |
| TD5-05 | Deepening 5: new patrols `trials_tenement_roof` (T2 map) and `anchors_hallway_watch` (A4 map) | Walk the block / the hallway; the patrol loops its waypoints and stays inside the map | NOT RUN |
| TD5-06 | Deepening 5: no new trial beat ripples or shifts the timeline | After each new beat, check the timeline state is unchanged and `gs.chapter` still hands back to the right Josh chapter | NOT RUN |
| TD6-01 | Deepening 6: the 8 new trial beats (T2B.10c, T2B.10d, T3B.10a, T4B.5b, T4B.5c, T5B.5b, T6B.5b, T7B.5b) | Play each; every one has a fail state that replays the beat itself, never a death, and the trial outcome is unchanged | NOT RUN |
| TD6-02 | Deepening 6: the 6 new anchor beats (A2B.7l, A2B.7m, A3B.6l, A3B.6m, A4B.7l, A4B.7m) | Play each choice; the flag lands, the Sight close reads it, and the epilogue library line appears for that flag | NOT RUN |
| TD6-03 | Deepening 6: T2B.10c The Second Man (pick puzzle) + T5B.5b The Judge's Seal (pick puzzle) | Pick the wrong item first (rejected, 1 wrong), then the right one — the beat completes | NOT RUN |
| TD6-04 | Deepening 6: T4B.5b The Crane Schedule (link puzzle) | Link the wrong pair first (rejected, 1 wrong), then link all three right pairs — the beat completes | NOT RUN |
| TD6-05 | Deepening 6: T7B.5b The Guard's List (pick puzzle) + T3B.10a The Second Tail (chase) + T6B.5b The Car, Coming Back (chase) | Pick the wrong list first (rejected, 1 wrong), then the typed list; run each 3-turn chase checklist to its end | NOT RUN |
| TD6-06 | Deepening 6: the 8 new patrols (trials_roof_watch, trials_alley_watch, trials_plaza_tail, trials_garage_watch, trials_site_night, trials_court_steps, trials_street_watch, trials_garage_guard) | Walk each patrol's route; it loops its waypoints and stays inside its map | NOT RUN |
| TD6-07 | Deepening 6: the difficulty layer (trials_difficulty.py) | Read each trial's entry; the retry cost names only real beats and real autosave checkpoints, and no trial promises a checkpoint that does not exist | NOT RUN |

### Josh arc (ch. 7–19 + E) — 107 beats, 5 maps
| # | Case | How | Status |
|---|---|---|---|
| J-01 | Ch. 7: Josh remembers the original timeline | Check the opening beats land the premise (his dad alive) | NOT RUN |
| J-02 | Ch. 8 Death Squad interludes (11 beats) | Khan flash is Timeline Sight only — no input, no combat, no choice; J08.5a is the first real choice in the squad's skin, J08.9a is the other timeline held on screen | NOT RUN |
| J-03 | Ch. 10 Code Red Convoy (9 beats): ram / PIT / defib / helicopter | `D.ram()` / `D.pit()` / `D.defib()` / `D.heli()`; check the convoy state machine reaches the gates | NOT RUN |
| J-04 | Ch. 11b Severed Line (7 beats) | Check the set-piece camera rails + slow motion | NOT RUN |
| J-05 | Ch. 13b field rig unlock: no time travel before it | `D.travel("A2")` before 13b: refused, "No field rig yet" | NOT RUN |
| J-06 | Ch. 15 Ava's death: fixed point, not a choice | No save-Ava option exists; the beat plays | NOT RUN |
| J-07 | Ch. 16 spider: hold-breath 5 s, 8 s sweep | `D.breath()`; moving during the sweep: detected, reset to checkpoint (never death) | NOT RUN |
| J-08 | Ch. 16 glass elevator shootout: duck waves, pick a floor | `D.duck()`; only Lab 5 advances | NOT RUN |
| J-09 | Ch. 17 Rivers' suicide: fixed point | No intervention offered | NOT RUN |
| J-10 | Ch. 18–19 + Epilogue: 1989 Miami, the finale | Check the Miami palette (golden-hour pastels) + the finale ends on black (Q1 open — the final library shot is Hunter's call) | NOT RUN |
| J-11 | Traversal: 16 routes (fire escape, scaffold, train, girder, sewer pipe, rooftops, FAR yard wall, Miami roof run, campus roof escape, school fire escape, hub alley climb, campus lab ducts, FAR barn loft, Miami bleacher run, gala catwalk) | `D.climb()`; `D.open_route("<id>")` opens any route from the console; slip resets to checkpoint, never death; grip meter drains | NOT RUN |
| J-12 | Companion follow/wait/cover (Dylan, Charlie, Ava, FAR) | Check the companion keeps up, waits when told, and the context actions fire (Dylan's foot in the door 10 s, Charlie's distraction 15 s) | NOT RUN |

### Josh deepening 2 (Sprint 8 of 10) — 12 new Josh beats, 3 ending lenses, 6 walk-and-talks
| # | Case | How | Status |
|---|---|---|---|
| JD2-01 | J08.5a tell him vs stay cold (ch. 8, as Unit 14) | Pick each option: `told_squad_flash` / `stayed_cold_squad` lands in the shared save and the present remembers it; the ambush and the collapse still play unchanged | NOT RUN |
| JD2-02 | J11.2b / J11.3a / J11.3b sewer choices (ch. 11) | Ava marks the map vs Josh marks it; Ava carries the protesters' names vs Charlie carries them; sewer route vs roof route — each pick records its flag and the rehearsal still funnels to ch. 12 | NOT RUN |
| JD2-03 | J13.1b / J13.2a / J13.3b (ch. 13) | Ask the soldier's name (Marek) vs save your breath; confide in Dylan in the smoke vs stay quiet; give your name to the FAR leader vs hold it back — each pick records its flag | NOT RUN |
| JD2-04 | J16.1b / J16.2a (ch. 16) | Keep Ava's echo on comms vs let it go; hum along with Charlie in the elevator vs stay quiet — each pick records its flag | NOT RUN |
| JD2-05 | J17.1b / J17.2a (ch. 17) | Accept Rivers' apology vs refuse it; the lab after plays quiet either way and the portal-date puzzle still follows | NOT RUN |
| JD2-06 | J08.9a the other timeline (ch. 8) | Shown, never played: a 3 s Timeline Sight hold, no input, no choice, no ripple, no fixed-point touch | NOT RUN |
| EL2-01 | Ending lens the_witness | A save with `told_squad_flash` earns the witness lens; without it, it does not | NOT RUN |
| EL2-02 | Ending lens the_named | A save with `soldier_named` earns the named lens; the memorial reads the name | NOT RUN |
| EL2-03 | Ending lens the_echo | A save with `ava_echo_kept` earns the echo lens; without it, it does not | NOT RUN |
| EL2-04 | New Game+ keeps all three new flags | Start NG+ from a save with all three flags: all three lenses are earnable again, nothing else resets | NOT RUN |
| EL2-05 | Full-campaign walk ending is now The Witness (main path only) | The new Josh choices earn witness/named/echo on the main path, so the default ending changed from The Erased — witness outranks erased in LENS_ORDER; the erased lens is still earned | NOT RUN |
| EL2-06 | Six josh2 walk-and-talks react to timeline state | Ava's two (sewers, roof) are offered before ch. 15 only; Dylan's smoke talk reads `sided_dylan_ch9` / `backed_charlie_ch9`; Charlie's elevator song and the FAR leader hatch read the flags the new beats set | NOT RUN |
| JD3-01 | J07.3a / J9B.2a (ch. 7, 9b) | Lie to the neighbour vs tell her the truth; promise the guide passage vs medicine — each pick records its flag (`lied_neighbour` / `told_neighbour_truth`, `guide_promised_passage` / `guide_promised_medicine`) | NOT RUN |
| JD3-02 | J12.3a / J13B.1b (ch. 12, 13b) | Tell the FAR leader about the rig vs keep it quiet; trust Charlie's wires vs Ava's rewire — each pick records its flag | NOT RUN |
| JD3-03 | J14.1a / J15.2a (ch. 14, 15) | Tell the marcher to hold the line vs tell her the plan; Ava counts the guards — east hall vs west hall — each pick records its flag | NOT RUN |
| JD3-04 | J16.3a / J17.3a (ch. 16, 17) | Joke with Charlie on the stairs vs stay quiet; wait for Charlie at the portal vs push him in — each pick records its flag | NOT RUN |
| JD3-05 | J18.3a / J19.2a (ch. 18, 19) | Ask the cashier what she told the Commander vs leave her be; leave Dylan's doubt standing vs answer it — each pick records its flag | NOT RUN |
| JD3-06 | J13C.1a the porch light (ch. 13c) | Shown, never played: a 3 s Timeline Sight hold, no input, no choice, no ripple, no fixed-point touch; the rewrite still plays unchanged | NOT RUN |
| EL3-01 | Ending lens the_price | A save with `guide_promised_medicine` earns the price lens; a save with only `guide_promised_passage` does not | NOT RUN |
| EL3-02 | Ending lens the_plan | A save with `told_marcher_plan` earns the plan lens; a save with only `told_marcher_hold` does not | NOT RUN |
| EL3-03 | Ending lens the_doubt | A save with `dylan_doubt_answered` earns the doubt lens; a save with only `dylan_doubt_unanswered` does not | NOT RUN |
| EL3-04 | New Game+ keeps all three new flags | Start NG+ from a save with all three flags: all three lenses are earnable again, nothing else resets | NOT RUN |
| EL3-05 | Full-campaign walk ending is still The Witness (main path only) | The three new lens flags sit on the SECOND option of their beats, so the first-option walk earns none of them; the ending is unchanged by this sprint | NOT RUN |
| EL3-06 | Slice-3 cold walk ending is still The Quiet Return | The cold walk takes first options only, so it earns none of the three new lenses; it still earns only `quiet_return` | NOT RUN |

### Josh deepening 4 (Sprint 5 of the third 10) — 12 new Josh beats, 3 ending lenses, 6 walk-and-talks
| # | Case | How | Status |
|---|---|---|---|
| JD4-01 | J07.4a / J09.4a (ch. 7, 9) | Tell the survivor the truth vs lie to him; tell Ava the old history vs keep it — each pick records its flag (`told_survivor_truth` / `lied_survivor`, `told_ava_old_history` / `kept_old_history`) | NOT RUN |
| JD4-02 | J9B.3a / J10.8a (ch. 9b, 10) | Take the survivor's letter vs leave it; help the squad medic with the driver vs stay with Rivers — each pick records its flag | NOT RUN |
| JD4-03 | J12.3b / J13B.2a (ch. 12, 13b) | Swear on the plan vs swear on Ava; tell Dylan not to wait vs promise to return — each pick records its flag | NOT RUN |
| JD4-04 | J14.4a / J18.3b (ch. 14, 18) | Go through the door now vs wait for the patrol; keep the tip-jar cash vs put it back — each pick records its flag | NOT RUN |
| JD4-05 | J19.1a / JE.1b (ch. 19, E) | Ask the locker kid vs ask the teacher; tell Mom the truth vs say school — each pick records its flag | NOT RUN |
| JD4-06 | J11B.7a / J15.4a (ch. 11b, 15) | Objective beats only: cross the line after the station erases; walk the hall after Ava's death — no choice, no save branch, fixed point stands | NOT RUN |
| EL4-01 | Ending lens the_sworn | A save with `swore_on_ava` earns the sworn lens; a save with only `swore_on_plan` does not | NOT RUN |
| EL4-02 | Ending lens the_returned | A save with `returned_tip_cash` earns the returned lens; a save with only `kept_tip_cash` does not | NOT RUN |
| EL4-03 | Ending lens the_kept | A save with `told_mom_school` earns the kept lens; a save with only `told_mom_truth` does not | NOT RUN |
| EL4-04 | New Game+ keeps all three new flags | Start NG+ from a save with all three flags: all three lenses are earnable again, nothing else resets | NOT RUN |
| EL4-05 | Full-campaign walk ending is still The Witness (main path only) | The three new lens flags sit on the SECOND option of their beats, so the first-option walk earns none of them; the ending is unchanged by this sprint | NOT RUN |
| EL4-06 | Slice-3 cold walk ending is still The Quiet Return | The cold walk takes first options only, so it earns none of the three new lenses; it still earns only `quiet_return` | NOT RUN |
### Josh deepening 5 (Sprint 5 of the fourth 10) — 12 new Josh beats, 3 ending lenses, 6 walk-and-talks
| # | Case | How | Status |
|---|---|---|---|
| JD5-01 | J07.5a / J08.6a (ch. 7, 8) | Knock back at the neighbour's door vs let her pass; ask what Rivers' hands did vs stay silent — each pick records its flag (`knocked_neighbour_door` / `passed_neighbour_door`, `asked_rivers_hands` / `stayed_silent_rivers`) | NOT RUN |
| JD5-02 | J09.4b / J9B.3b (ch. 9, 9b) | Tell them what the old anthem means vs keep it to yourself; carry the shelter list across the district vs leave it — each pick records its flag | NOT RUN |
| JD5-03 | J10.8b / J11.2c (ch. 10, 11) | Ask the hit driver his name vs let him stay a stranger; name the plan's weak spot vs trust the plan blind — each pick records its flag | NOT RUN |
| JD5-04 | J12.3c / J13.3c (ch. 12, 13) | Leave the warehouse light on vs kill it; share the guard's coffee vs keep watch — each pick records its flag | NOT RUN |
| JD5-05 | J14.4b / J17.2b (ch. 14, 17) | Go down the manhole first vs send Charlie; tell Dylan the date is wrong vs keep it quiet — each pick records its flag | NOT RUN |
| JD5-06 | J13C.2a / J16.3b (ch. 13c, 16) | Objective beats only: walk the street after the rewrite; leave the keycard on the stair — no choice, no save branch, fixed point stands | NOT RUN |
| EL5-01 | Ending lens the_silence | A save with `stayed_silent_rivers` earns the silence lens; a save with only `asked_rivers_hands` does not | NOT RUN |
| EL5-02 | Ending lens the_list | A save with `left_shelter_list` earns the list lens; a save with only `carried_shelter_list` does not | NOT RUN |
| EL5-03 | Ending lens the_blind | A save with `trusted_plan_blind` earns the blind lens; a save with only `named_weak_spot` does not | NOT RUN |
| EL5-04 | New Game+ keeps all three new flags | Start NG+ from a save with all three flags: all three lenses are earnable again, nothing else resets | NOT RUN |
| EL5-05 | Full-campaign walk ending is still The Witness (main path only) | The three new lens flags sit on the SECOND option of their beats, so the first-option walk earns none of them; the ending is unchanged by this sprint | NOT RUN |
| EL5-06 | Slice-3 cold walk ending is still The Quiet Return | The cold walk takes first options only, so it earns none of the three new lenses; it still earns only `quiet_return` | NOT RUN |
| JD6-01 | J09.4c / J12.3d (ch. 9, 12) | Trust the captain's river vs call it a trap; wind the harbour clock forward vs let it stop — each pick records its flag | NOT RUN |
| JD6-02 | J13B.2b / J13B.2c (ch. 13b) | Save the telephone for Ava's mother vs for the war; tell Dylan the light was a promise vs keep it dark — each pick records its flag | NOT RUN |
| JD6-03 | J13B.2d / J13B.2e (ch. 13b) | Tell Charlie the sky is for everyone vs admit the Squad will fly too; promise to count the dead vs let the Squad keep the ledger — each pick records its flag | NOT RUN |
| JD6-04 | J13C.3a / J13C.3b (ch. 13c) | Fly with Earhart vs let her fly alone; tell Dylan the step was everything vs say it never needed them — each pick records its flag | NOT RUN |
| JD6-05 | J13C.3c / J13C.3d / J13C.3e (ch. 13c) | Take the FAR scrip vs refuse it; set the apprentice's type for FAR vs for the Squad; leave the ice with the keeper vs take it short — each pick records its flag | NOT RUN |
| JD6-06 | J18.3c (ch. 18) + continuity | Tell the keeper's daughter the lamp was lit vs say it never was; every new beat's continuity reference is an earlier Josh beat on the main path and every retell is named in-beat (`josh_continuity.validate_josh_continuity()` returns no errors) | NOT RUN |
| EL6-01 | Ending lens the_uncounted | A save with `let_squad_keep_ledger` earns the uncounted lens; a save with only `promised_count_dead` does not | NOT RUN |
| EL6-02 | Ending lens the_cold | A save with `took_ice_short_keeper` earns the cold lens; a save with only `left_ice_keeper` does not | NOT RUN |
| EL6-03 | Ending lens the_dark_lamp | A save with `told_daughter_lamp_dark` earns the dark_lamp lens; a save with only `told_daughter_lamp_lit` does not | NOT RUN |
| EL6-04 | New Game+ keeps all three new flags | Start NG+ from a save with all three flags: all three lenses are earnable again, nothing else resets | NOT RUN |
| EL6-05 | Full-campaign walk ending is still The Witness (main path only) | The three new lens flags sit on the SECOND option of their beats, so the first-option walk earns none of them; the ending is unchanged by this sprint | NOT RUN |
| EL6-06 | Slice-3 cold walk ending is still The Quiet Return | The cold walk takes first options only, so it earns none of the three new lenses; it still earns only `quiet_return` | NOT RUN |


### Hub + side quests — 75 quests (45 hub + 30 historic), 230 quest beats, map L_Hub_Lakemont
| # | Case | How | Status |
|---|---|---|---|
| H-01 | Quest list: `D.quests()` shows all 47 with availability by state | Check a quest in the wrong state shows as expired/erased, not available | NOT RUN |
| H-02 | FAR trust gate: S3a needs trust ≥ 3 | Complete 3 FAR quests, check the gate opens; complete 2, check it stays shut | NOT RUN |
| H-03 | Quest expiry: move the timeline past a quest's window | Check the quest lands in the Erased log with the plain-language note | NOT RUN |
| H-04 | Convoy choice (Q_FAR_CONVOY.B2): ambush vs sabotage | Check the flag + the later-chapter read | NOT RUN |
| H-05 | Caravan choice (Q_S3_CARAVAN.B2): take vs let pass | Check `caravan_took_supplies` / `caravan_let_pass` + the FAR read | NOT RUN |
| H-06 | The Cameras (Q_S1B_CAMERAS): Timeline Sight trace | Check the sight hold adds headache | NOT RUN |
| H-07 | The Last Train (Q_S2A_LASTTRAIN): timed rescue off the Elevated | Check the hold-5-s train beat | NOT RUN |
| H-08 | The Boxed-In (Q_HUB_RESCUE): hold the line 5 s | Check the hold completes and the rescue is recorded | NOT RUN |
| H-09 | Echo hunt (Q_WORLD_ECHO2): 6 echoes via Timeline Sight | Check all 6 register | NOT RUN |
| H-10 | Ambient encounters: 42 encounters, once per state, the dog in every state | Trigger the vendor in S1, ripple to S2, check the vendor encounter resets and the dog is still there | NOT RUN |
| H-11 | Ambient NPCs patrol their posts (Tip Caller, Guide, Vendor, Busker) | **BLOCKED until Hunter builds the 4 mannequins in `hub_levels.NPCS`** — the runtime skips missing actors, so this case cannot pass yet | BLOCKED — 4 mannequins |
| H-12 | Side-lab raids beyond the first 4 (Harbor Lab, Campus Lab) | Check both are flagged as inventions (not Hunter-approved targets) in the quest data | NOT RUN |
| HD2-01 | Hub deepening 2 quests: 6 new chains, 6 beats each (Q_S0_GALA, Q_S1_FERRY, Q_S2_SHELTER, Q_S3_PRINT, Q_S4_WINDOW, Q_S5_LIBRARY) | Play each chain in its state window: walk → checklist (2) → hold/sight → stealth hold → dialogue → close; check the B6 on_done names the hub consequence | NOT RUN |
| HD2-02 | Hub deepening 2 closes change the present | Complete Q_S0_GALA in S0, move to S1, check the plaza still carries the Echo banners; complete Q_S4_WINDOW in S4, move to S5, check the lamp burns in the Riverside window | NOT RUN |
| HD2-03 | Hub deepening 2 dialogues are tone-only | Pick either option on each new B5 dialogue; check no flag is set and no choice effect fires | NOT RUN |
| HD2-04 | Hub deepening 2 encounters: 8 new (baker, fisher, sweeper, doctor, pressman, elder, gardener, driver) | Trigger each in its state; check it fires once per state, gives no FAR trust, and never moves the timeline | NOT RUN |
| HD2-05 | Hub deepening 2 collectibles: 4 Echoes, 4 journals, 4 walk-and-talks | Find `echo_hb2_gala_ticket` in S0 (Timeline Sight), read `hb2_journal_library` at ch. E, open `hb2_conv_ava_window` in S4; check the Journal shows 46 Echoes / 35 journals / 48 conversations | NOT RUN |
| LF2-01 | Lab / FAR deepening 2 chains: 4 FAR chains 3 → 6 beats (Q_HUB_RECRUIT, Q_HUB_RESCUE, Q_S3_CARAVAN, Q_S3_CHECKPOINT) + new sewer lab Q_LAB_SEWER, 6 beats | Play each chain in its state window: walk → checklist / stealth hold / sight → dialogue → close; check the B6 on_done names the hub consequence | NOT RUN |
| LF2-02 | Lab / FAR deepening 2 dialogues have real choice effects | Pick each option on the 5 new B5/B3 dialogues; check the flag is set (`recruit_spoke_for_march`, `rescue_led_the_line`, `caravan_second_run`, `checkpoint_bribed`, `sewer_chemist_warned`) and the follow-up line prints | NOT RUN |
| LF2-03 | Trust-gated dialogue: RECRUIT B5 "speak" needs FAR trust ≥ 2, RESCUE B5 "lead" needs FAR trust ≥ 3 | At trust 0, open each beat: the gated option is hidden and the other option is offered; at trust 2 / 3, the gated option appears; pick it and check the flag sets | NOT RUN |
| LF2-04 | Sewer lab is flagged as an invention | Check `Q_LAB_SEWER` carries `invented: True` in the quest data, like Q_LAB_HARBOR and Q_LAB_CAMPUS; check the chemist is fictional and no fixed point is touched | NOT RUN |
| LF2-05 | Lab / FAR deepening 2 closes change the present | Complete Q_HUB_RECRUIT in S3, move to S3a, check the wall crowd is bigger; complete Q_LAB_SEWER in S2a, move to S3a, check the storm drain stays shut | NOT RUN |
| LF2-06 | Sewer lab valves + sample | Open the 3 valves in any order (checklist), take the sample (collectible `Q_SewerSample`); check the sample is in the bag and the B6 close seals the drain | NOT RUN |
| HD2-06 | Hub deepening 2 VO script | Offline: `vo_script.validate_vo_script()` returns no errors and `VO_SCRIPT` covers all 114 beats / 229 lines — the 6 new B5 dialogues are scripted, not placeholders | NOT RUN |
| HD3-01 | Hub deepening 3 quests: 6 new chains, 6 beats each (Q_S0_BANNERS, Q_S1_MARKET, Q_S2_BRIDGE, Q_S3_WIRE, Q_S4_SHOP, Q_S5_ARCHIVE) | Play each chain in its state window: walk → checklist (2) → hold/sight → stealth hold → dialogue → close; check the B6 on_done names the hub consequence | NOT RUN |
| HD3-02 | Hub deepening 3 closes change the present | Complete Q_S0_BANNERS in S0, move to S1, check the plaza still carries the gold banners; complete Q_S2_BRIDGE in S2, move to S3, check the bridge lamp still burns; complete Q_S4_SHOP in S4, move to S5, check the shop door stays unlocked | NOT RUN |
| HD3-03 | Hub deepening 3 dialogues have real choice effects | Pick each option on the 6 new B5 dialogues; check the flag is set (`banners_asked_colour`, `market_haggled`, `bridge_asked_lamp`, `wire_ran_it`, `shop_bought_candles`, `archive_asked_ledger`) and the follow-up line prints | NOT RUN |
| HD3-04 | Hub deepening 3 encounters: 8 new (painter, market crier, ferry singer, bridge lamp, radio listener, night watch, reader, returner) | Trigger each in its state; check it fires once per state, gives no FAR trust, and never moves the timeline | NOT RUN |
| HD3-05 | Hub deepening 3 collectibles: 4 Echoes, 4 journals, 4 walk-and-talks | Find `echo_gold_banner` in S1, read `hub3_note_archive` at ch. E, open `hub3_talk_archivist` in S5; check the Journal shows 55 Echoes / 44 journals / 58 conversations | NOT RUN |
| HD3-06 | Hub deepening 3 VO script | Offline: `vo_script.validate_vo_script()` returns no errors and `VO_SCRIPT` covers all 171 beats / 343 lines — the 6 new B5 dialogues are scripted, not placeholders | NOT RUN |

| HD4-01 | Hub deepening 4 quests: 6 new, 6 beats each | Play Q_S0_FLOWERS, Q_S1_PHOTOS, Q_S2_DOCTOR, Q_S3_BAKER, Q_S4_GARDENER, Q_S5_CLOCK end to end; check each has 6 beats and the hub consequence lands in the next state | NOT RUN |
| HD4-02 | Hub deepening 4 quests are one per era | Check Q_S0_FLOWERS is S0-only, Q_S1_PHOTOS S1-only, Q_S2_DOCTOR S2-only, Q_S3_BAKER S3-only, Q_S4_GARDENER S4-only, Q_S5_CLOCK S5-only; the baker is the only FAR chain quest | NOT RUN |
| HD4-03 | Hub deepening 4 dialogues have real choice effects | Pick each option on the 6 new B5 dialogues; check the flag is set (`flowers_asked_lilies`, `photos_asked_gala`, `doctor_asked_stay`, `baker_asked_bread`, `gardener_asked_plant`, `clock_asked_clock`) and the follow-up line prints | NOT RUN |
| HD4-04 | Hub deepening 4 encounters: 8 new (flower seller, darkroom boy, ferryman's wife, clinic nurse, baker's boy, wall watcher, rooftop lookout, clockmaker's apprentice) | Trigger each in its state; check it fires once per state, gives no FAR trust, and never moves the timeline | NOT RUN |
| HD4-05 | Hub deepening 4 collectibles: 4 Echoes, 4 journals, 4 walk-and-talks | Find `echo_hub4_lily` in S1, read `journal_hub4_key` at ch. E, open `conv_hub4_florist` in S0; check the Journal shows 64 Echoes / 53 journals / 68 conversations | NOT RUN |
| HD4-06 | Hub deepening 4 VO script | Offline: `vo_script.validate_vo_script()` returns no errors and `VO_SCRIPT` covers all 201 beats / 403 lines — the 6 new B5 dialogues are scripted, not placeholders | NOT RUN |
| HD5-01 | Hub deepening 5 quests: 6 new, 6 beats each | Play Q_S0_POSTMAN, Q_S1_SEAMSTRESS, Q_S2_LIGHTHOUSE, Q_S3_RUNNER, Q_S4_BOOKSELLER, Q_S5_BEEKEEPER end to end; check each has 6 beats and the hub consequence lands in the next state | NOT RUN |
| HD5-02 | Hub deepening 5 quests are one per era | Check Q_S0_POSTMAN is S0-only, Q_S1_SEAMSTRESS S1-only, Q_S2_LIGHTHOUSE S2-only, Q_S3_RUNNER S3-only, Q_S4_BOOKSELLER S4-only, Q_S5_BEEKEEPER S5-only; the runner is the only FAR chain quest | NOT RUN |
| HD5-03 | Hub deepening 5 dialogues have real choice effects | Pick each option on the 6 new B5 dialogues; check the flag is set (`postman_asked_letters`, `seamstress_asked_dress`, `lighthouse_asked_lamp`, `runner_asked_route`, `bookseller_asked_books`, `beekeeper_asked_bees`) and the follow-up line prints | NOT RUN |
| HD5-04 | Hub deepening 5 encounters: 8 new (post office clerk, tailor's apprentice, ferry passenger, lighthouse watcher, wall runner, safe house cook, bookshop reader, rooftop gardener) | Trigger each in its state; check it fires once per state, gives no FAR trust, and never moves the timeline | NOT RUN |
| HD5-05 | Hub deepening 5 collectibles: 4 Echoes, 4 journals, 4 walk-and-talks | Find `echo_hub5_letter` in S1, read `journal_hub5_honey` at ch. E, open `conv_hub5_postman` in S0; check the Journal shows 82 Echoes / 83 journals / 82 conversations | NOT RUN |
| HD6-01 | Hub deepening 6 quests: 6 new, 6 beats each | Play Q_S0_UNDERTAKER, Q_S1A_CLOCKMAKER, Q_S2_CAPTAIN, Q_S3_APPRENTICE, Q_S4_ICEHOUSE, Q_S5_DAUGHTER end to end; check each has 6 beats and the hub consequence lands in the next state | NOT RUN |
| HD6-02 | Hub deepening 6 quests are one per era | Check Q_S0_UNDERTAKER is S0-only, Q_S1A_CLOCKMAKER S1a-only, Q_S2_CAPTAIN S2-only, Q_S3_APPRENTICE S3-only, Q_S4_ICEHOUSE S4-only, Q_S5_DAUGHTER S5-only; the captain is the only FAR chain quest | NOT RUN |
| HD6-03 | Hub deepening 6 dialogues have real choice effects | Pick each option on the 6 new B5 dialogues; check the flag is set (`undertaker_asked_dead`, `clockmaker_asked_clock`, `captain_asked_river`, `apprentice_asked_type`, `icehouse_asked_ice`, `daughter_asked_lamp`) and the follow-up line prints | NOT RUN |
| HD6-04 | Hub deepening 6 encounters: 8 new (mourner, ice carter, ferry clerk, river pilot, print runner, safe house nurse, cold store clerk, harbour widow) | Trigger each in its state; check it fires once per state, gives no FAR trust, and never moves the timeline | NOT RUN |
| HD6-05 | Hub deepening 6 collectibles: 4 Echoes, 4 journals, 4 walk-and-talks | Find `echo_hub6_ledger` in S1, read `journal_hub6_logbook` at ch. E, open `conv_hub6_undertaker` in S0; check the Journal shows 82 Echoes / 83 journals / 82 conversations | NOT RUN |
| HD6-06 | Hub deepening 6 VO script | Offline: `vo_script.validate_vo_script()` returns no errors and `VO_SCRIPT` covers all 258 beats / 517 lines — the 6 new B5 dialogues are scripted, not placeholders | NOT RUN |
| HD6-07 | Hub deepening 6 economy ledger: payouts and prices | Offline: `hub_economy.validate_economy()` returns no errors; payouts total 200 scrip, the most expensive item (radio battery, 120) is within that, and no item promises trust, a timeline move, or trial help | NOT RUN |
| HD5-06 | Hub deepening 5 VO script | Offline: `vo_script.validate_vo_script()` returns no errors and `VO_SCRIPT` covers all 258 beats / 517 lines — the 6 new B5 dialogues are scripted, not placeholders | NOT RUN |


### Anchors (A2/A3/A4) + rescue (R1–R3) — 64 beats, 5 maps
| # | Case | How | Status |
|---|---|---|---|
| A-01 | A2: warn the shopkeeper (micro-ripple `warned_shopkeeper`) | Check the present-day store is open afterwards | NOT RUN |
| A-02 | A2: leave a note / take the keycard | Check both micro-ripples land | NOT RUN |
| A-03 | A3: warn Isabella — touches the fixed point, snaps back +25 headache | Check the snap-back fires and the beat does not complete | NOT RUN |
| A-04 | A4: copy the ledger page | Check `ledger_1900s` is in the bag in the present | NOT RUN |
| A-05 | Anchors never set the chapter or move the timeline | After any anchor, `gs.chapter` is still 13b | NOT RUN |
| AD2-01 | Deepening 2: each anchor's pre-return choice (A2B.7d, A3B.6d, A4B.7d) | Play the choice; check the flag lands and the followup line plays; the anchor still returns to 13b | NOT RUN |
| AD2-02 | Deepening 2: each anchor's Sight close reads its choice flag (A2B.7e, A3B.6e, A4B.7e) | Pick one option, then read the close — it must name what you picked; pick the other option on a second run and it must name that one | NOT RUN |
| AD2-03 | Deepening 2: A3B.6d the warning cannot stick — the fixed point holds | Warn the neighbour; check the night does not change and the return still snaps back with the +25 headache | NOT RUN |
| AD2-04 | Deepening 2: A2B.7d the lie is remembered, not the shop | Lie to the neighbour; check the present remembers the lie and the shop is still a ruin | NOT RUN |
| AD2-05 | Deepening 2: A4B.7d the boy learns his father's name | Tell the boy; check the present-day name on the page matches what you told him | NOT RUN |
| AD2-06 | Deepening 2: no new anchor beat touches a fixed point or adds a micro-ripple | Validator-enforced (`_trials_anchors_deep2`); re-check after any beat edit | NOT RUN |
| AD3-01 | Deepening 3: each anchor's pre-return choice (A2B.7f, A3B.6f, A4B.7f) | Play the choice; check the flag lands and the followup line plays; the anchor still returns to 13b | NOT RUN |
| AD3-02 | Deepening 3: each anchor's Sight close reads its choice flag (A2B.7g, A3B.6g, A4B.7g) | Pick one option, then read the close — it must name what you picked; pick the other option on a second run and it must name that one | NOT RUN |
| AD3-03 | Deepening 3: A3B.6f the warning cannot stick — the fixed point holds, twice over | Warn the neighbour again; check the night does not change and the return still snaps back with the +25 headache | NOT RUN |
| AD3-04 | Deepening 3: A2B.7f the lie is remembered, not the shop | Lie to the regular; check the present remembers the lie and the shop is still a ruin | NOT RUN |
| AD3-05 | Deepening 3: A4B.7f the landlady knows what the squad wanted | Tell the landlady; check the present-day name on the page matches what you told her | NOT RUN |
| AD3-06 | Deepening 3: no new anchor beat touches a fixed point or adds a micro-ripple | Validator-enforced (`_trials_anchors_deep3`); re-check after any beat edit | NOT RUN |
| AD4-01 | Deepening 4: each anchor's pre-return choice (A2B.7h, A3B.6h, A4B.7h) | Play the choice; check the flag lands and the followup line plays; the anchor still returns to 13b | NOT RUN |
| AD4-02 | Deepening 4: each anchor's Sight close reads its choice flag (A2B.7i, A3B.6i, A4B.7i) | Pick one option, then read the close — it must name what you picked; pick the other option on a second run and it must name that one | NOT RUN |
| AD4-03 | Deepening 4: A3B.6h the warning cannot stick — the fixed point holds, a third time | Warn the neighbour a third time; check the night does not change and the return still snaps back with the +25 headache | NOT RUN |
| AD4-04 | Deepening 4: A2B.7h the lie is remembered, not the shop | Lie to the regular; check the present remembers the lie and the shutter is still half-down | NOT RUN |
| AD4-05 | Deepening 4: A4B.7h the boy asks if his father is coming home | Tell the boy; check the present-day name on the page matches what you told him | NOT RUN |
| AD4-06 | Deepening 4: no new anchor beat touches a fixed point or adds a micro-ripple | Validator-enforced (`_trials_anchors_deep4`); re-check after any beat edit | NOT RUN |

### Historic quests (H1–H35) — 292 beats, 35 maps
| # | Case | How | Status |
|---|---|---|---|
| HS-01 | Each quest's `.5` save choice (intervene / distract) | Check the flag (`squad_knows_josh` / `squad_blind`) + the figure is saved either way | NOT RUN |
| HS-02 | H2: warn Lorenzo vs Giuliano — Giuliano dies anyway, reported never staged | Check no death is shown | NOT RUN |
| HS-03 | Each quest's final `.8` beat applies its micro-ripple | Check the present-day fact (library paper, Medici wing, Ryoma letter, pyramid plan, circle diagram, Hypatia commentary, Leonardo sketch, Ada Notes, Curie notebook copy, Turing paper, Gutenberg page, Galileo Dialogue, Nightingale rose diagram, bus seat, Johnson trajectory sheet, Kepler Astronomia Nova, Anning plesiosaur, Darwin Origin, Newton Principia, Tubman lantern, Copernicus book, Mendel paper, Pasteur vaccine, Goodall field notes, Carson book, Euclid Elements, Pythagoras theorem, Fleming penicillin, Salk vaccine, Franklin Photo 51, Bell notebook, Edison bulb, Wrights photograph, Earhart logbook, Armstrong flight plan) | NOT RUN |
| HS-06 | H6–H10: Hypatia (415), Leonardo (1503), Ada (1843), Curie (1898), Turing (1936) | Each saves the figure via the `.5` intervene/distract choice; 8 beats each; no fixed-point touch | NOT RUN |
| HS-07 | H11–H15: Gutenberg (1455), Galileo (1633), Nightingale (1854), Parks (1955), Johnson (1962) | Each saves the figure via the `.5` intervene/distract choice; 8 beats each; no fixed-point touch; H14's refusal is Parks', not Josh's | NOT RUN |
| HS-08 | H16–H20: Kepler (1609), Anning (1823), Darwin (1859), Newton (1687), Tubman (1863) | Each saves the figure via the `.5` intervene/distract choice; 8 beats each; no fixed-point touch; no child target (Anning is 24); H20's raid is Tubman's, never led by Josh | NOT RUN |
| HS-09 | H21–H25: Copernicus (1543), Mendel (1865), Pasteur (1885), Goodall (1960), Carson (1962) | Each saves the figure via the `.5` intervene/distract choice; 8 beats each; no fixed-point touch; no child target (Meister is 9 and is never a target, never in danger on screen); H25's book is Carson's, never written by Josh | NOT RUN |
| HS-10 | H26–H30: Euclid (c. 300 BCE), Pythagoras (c. 530 BCE), Fleming (1928), Salk (1955), Franklin (1953) | Each saves the figure via the `.5` intervene/distract choice; 8 beats each; no fixed-point touch; no child target (Salk's trial children are participants only, never targets, never in danger on screen); H30's photograph is Franklin's, never taken by Josh | NOT RUN |
| HS-11 | H31–H35: Bell (1876), Edison (1879), Wright Brothers (1903), Earhart (1932), Armstrong (1969) | Each saves the figure via the `.5` intervene/distract choice; 8 beats each; no fixed-point touch; no child target; H31's first call is Bell's, never made by Josh; H33's flight is the Wrights', never flown by Josh | NOT RUN |
| HS-04 | No historic figure is a fixed point; no historic beat touches one | Validator-enforced; re-check after any beat edit | NOT RUN |
| HS-05 | Historic Echoes + field notes unlock only after their quest completes | Check the lock before, the unlock after | NOT RUN |

### Rivers interludes (RV1–RV6) — 44 beats, 1 new map (office)
| # | Case | How | Status |
|---|---|---|---|
| RV-01 | RV1: give the order → `rivers_order_given`; hold it → `rivers_order_held` | Run twice, once per choice; check the flag + the followup line | NOT RUN |
| RV-02 | RV2: RV2B.2 reads `rivers_order_given`; sign vs refuse the ruling | Check the ruling flag matches the pick; check the office lamp is brightest on RV1B.2 | NOT RUN |
| RV-03 | RV3: the shot is heard, never shown; no fixed-point touch | Play RV3B.6; confirm no combat prompt, no `isabella_death` flag, no snap-back | NOT RUN |
| RV-04 | All five return to their Josh chapter; `gs.chapter` never moves | After each interlude, check the chapter + map (8/Riverside, 12/FAR, 15/Campus, 19/Miami, 16/Campus) | NOT RUN |
| RV2-01 | RV5: sign the crackdown → `rivers_signed_crackdown`; delay it → `rivers_delayed_crackdown` | Run twice, once per choice; check the flag + the followup line | NOT RUN |
| RV2-02 | RV5: the crackdown-order puzzle | Pick the sweep (rejected, a war not an order), then the curfew (completes) | NOT RUN |
| RV2-03 | RV5: Recording Four | Take it on the desk; check `rivers_recording_4` + the journal text | NOT RUN |
| RV2-04 | RV5: RV5B.6 reads `rivers_signed_ruling` | Play RV5B.6 after signing the ruling, then after refusing it; the sight text names the ruling either way | NOT RUN |
| RV2-05 | RV5: unlock gate — locked before Josh ch. 16 and before the field rig (13b) | Try `D.start_chapter("RV5")` on a ch. 15 save and on a ch. 16 save without the rig; check the lock message | NOT RUN |
| RV2-06 | RV5: the sweep is never staged, only the signature | Play the whole interlude; confirm no combat prompt, no squad-on-street beat, no fixed-point touch | NOT RUN |
| RV3-01 | RV6: disband the Squad → `rivers_disbanded_squad`; keep them → `rivers_kept_squad` | Run twice, once per choice; check the flag + the followup line | NOT RUN |
| RV3-02 | RV6: tell the truth → `rivers_told_truth`; keep the lie → `rivers_kept_lie` | Run twice, once per choice; check the flag + the followup line | NOT RUN |
| RV3-03 | RV6: the posts puzzle | Link a unit to the main-street post (rejected, the city would see them), then link all three units to their quiet posts (completes) | NOT RUN |
| RV3-04 | RV6: Recording Five | Take it on the desk; check `rivers_recording_5` + the journal text | NOT RUN |
| RV3-05 | RV6: RV6B.6 reads `rivers_signed_crackdown` | Play RV6B.6 after signing the crackdown, then after delaying it; the sight text names the order either way | NOT RUN |
| RV3-06 | RV6: unlock gate + return — locked before Josh ch. 17, returns to ch. 17 on L_Josh_Campus; the disbanding is a signature, never a scene | Try `D.start_chapter("RV6")` on a ch. 16 save (locked); play it, confirm no combat prompt, no squad-on-street beat, no fixed-point touch, and the return lands on ch. 17 | NOT RUN |
| RV3-07 | RV7: burn the files → `rivers_burned_files`; keep the ledger → `rivers_kept_ledger` | Run twice, once per choice; check the flag + the followup line | NOT RUN |
| RV3-08 | RV7: the names puzzle | Pick the gala guest list (rejected, innocent names), then the press release (rejected, already public), then the roster (completes) | NOT RUN |
| RV3-09 | RV7: Recording Six | Take it on the desk; check `rivers_recording_6` + the journal text | NOT RUN |
| RV3-10 | RV7: RV7B.6 reads `rivers_disbanded_squad` | Play RV7B.6 after disbanding the Squad, then after keeping them; the sight text names the order either way | NOT RUN |
| RV3-11 | RV7: unlock gate + return — locked before Josh ch. 18, returns to ch. 18 on L_Miami1989; the burning is a signature, never a scene | Try `D.start_chapter("RV7")` on a ch. 17 save (locked); play it, confirm no combat prompt, no squad-on-street beat, no fixed-point touch, and the return lands on ch. 18 | NOT RUN |
| RV3-12 | RV7: the ledger never shows a playable killing | Play the whole interlude; confirm the roster is a list of names only — no target, no combat, no fixed-point touch | NOT RUN |

### Save system deepening (chapter select, NG+ carry-over, autosave, checksum) — `game_state.py`, SAVE_VERSION 5 (deepening 2: named slots, backup rotation, playtime, Rivers autosaves)
| # | Case | How | Status |
|---|---|---|---|
| SV-01 | Checksum guard: tamper → .bak fallback | Save, edit a flag in the save file, reload: the tampered file is rejected and the .bak loads instead | NOT RUN |
| SV-02 | Chapter select: locked chapters refuse, detour states apply | On a ch. 12 save, load ch. 19 (refuses); load ch. 7 (S1); on a save with T3B.12 done, load ch. 7 (S1b) | NOT RUN |
| SV-03 | NG+ carry-over: Rivers + historic flags kept, progress flags dropped | Finish ch. E with `rivers_order_given` + `saved_cai_lun` + `trial2_complete` set; start NG+: the first two carry, the third does not | NOT RUN |
| SV-04 | Autosave checkpoints: one per handoff | Play through B12, T2B.12, J17.4: an autosave fires at each; quit mid-chapter and reload from the autosave slot | NOT RUN |
| SV2-01 | Named save slots: 3 manual + autosave, menu and save system agree | Save the same game into slot_1, slot_2, slot_3 and autosave; load each back and check chapter, state, flags and playtime match; try slot_9 (refuses) | NOT RUN |
| SV2-02 | Backup rotation: .bak, .bak1, .bak2 | Save four times in a row; check .bak/.bak1/.bak2 exist and hold the 3rd, 2nd and 1st saves; corrupt the main file, reload (falls to .bak); corrupt the .bak too, reload (falls to .bak1) | NOT RUN |
| SV2-03 | Playtime tracking: shown in the slot summary, survives save/load | Play ~10 minutes, save, check the slot summary shows ~10 minutes; reload and check the playtime is still there; load a v4 save and check playtime reads 0.0 (unknown, not corrupt) | NOT RUN |
| SV2-04 | Rivers autosave checkpoints: one per interlude, on its return beat | Play through RV1B.7, RV5B.8 and RV6B.8: an autosave fires at each return; quit mid-interlude and reload from the autosave slot | NOT RUN |
| SV3-01 | Slot labels: chapter + state + playtime, stored in the save and shown in the slot summary | Save at ch. 12 / S3 with 6h 15m playtime; check the slot summary reads "Chapter 12 — S3 — 6h 15m"; load a v5 save and check the summary still shows a label (derived, not stored) | NOT RUN |
| SV3-02 | Quick slot: its own file, its own backup chain, never slot_1 | Quick-save, then save to slot_1; check slot_1 is unchanged and ECHO_save_quick.json holds the quick save; quick-save again and check the quick .bak exists | NOT RUN |
| SV3-03 | Integrity report: names the problem | Corrupt a save's checksum, then load it: the menu names "checksum mismatch" (not just "load failed"); try a v99 save (names "newer"), an unknown chapter (names it), a negative playtime (names it) | NOT RUN |
| SV3-04 | Integrity report: legacy saves are not corruption | Load a pre-v4 save (no checksum): it loads, and the report says "legacy save, still loadable" | NOT RUN |
| SV3-05 | Load logs the report, including the backup fallback | Corrupt the main save file with a valid .bak present: it loads from the .bak and the logged report describes the backup that loaded; corrupt every backup too: it starts fresh and the report is invalid | NOT RUN |
| SV3-06 | RV7 autosave checkpoint: fires on RV7B.8 | Play through RV7B.8: an autosave fires at the return; quit mid-interlude and reload from the autosave slot | NOT RUN |
| RV-05 | Unlock gate: RV1 locked before Josh ch. 8; all locked before the field rig (13b) | Try `D.start_chapter("RV1")` on a ch. 7 save and on a ch. 8 save without the rig; check the lock message | NOT RUN |

### Rescue quests (R1/R2/R3) — 11 beats, 3 maps (2 new)
| # | Case | How | Status |
|---|---|---|---|
| R-01 | R1: warn the scholar → ripple sticks; stay silent → rescue works, no ripple | Run twice, once per choice; check `saved_scholar_changan` only on the warn run | NOT RUN |
| R-02 | R2: warn the camp → ripple sticks; stay silent → rescue works, no ripple | Same, for `saved_temujin` | NOT RUN |
| R-03 | R2: the squad never reaches the boy; no child is harmed, no killing is playable | Play the whole quest; confirm no combat prompt and no child-harm line appears | NOT RUN |
| R-04 | R3: find / hide / streetcar on the A4 map | Check the boy's walk to the streetcar + `saved_chicago_boy` | NOT RUN |
| R-05 | All three return to ch. 13b; `gs.chapter` never moves | Check after each quest | NOT RUN |
| R-06 | Rescue director wrapper | **BLOCKED — `RescueDirector` is pure Python; there is no Unreal director wrapper yet** (thin PIE wrapper like `anchors_runtime.py`, or drive it from the anchors director) | BLOCKED — no wrapper |

## Per-system regression checks

Run `python3 Content/Python/echo_kit/echo_validate.py` (must PASS) and
`python3 Kit/tools/mock_run.py <target>` (0 failures) after any change
to the system. The offline validator is the arbiter — a green run here
does not mean the system works in-editor, only that the data is
consistent.

| System | Offline check | In-editor check (NOT RUN) |
|---|---|---|
| Dialogue | `_dialogue`, `_josh_dialogue` (44 beats, timed auto-pick, effects) | `D.choose(1)` / `D.choose("ambush")` in the console; then the UMG widget `WBP_DialogueChoice` once built |
| Puzzles | `_puzzles` (board / formula / target + 3 historic + 3 deepen) | `D.link()` / `D.place()` / `D.pick()` / `D.hint()` |
| Patrols | `_patrols` (routes run, courier waits, medic follows) | Watch an NPC walk its loop in PIE; check it pauses at waypoints |
| NPC AI | `_npc_ai` (archetypes, guard states, brains, squad tactics) | **BLOCKED — needs `BP_NPC_Guard` / `BP_NPC_Squad` / `BP_NPC_Civilian` / `BP_NPC_Companion` built on the laptop** (AI Controller + State/Behaviour Tree + AISense_Sight/Hearing). Until then, only the pure-Python brains are testable offline. |
| Lighting | `_lighting` (plan, bounds, beat multipliers) | Check the board lamp is brightest in R03, the portal ramps in S01/S04, the wall flood drops when the jammer dies |
| Vehicles | `_vehicles` (A01 scaffold, walk fallback) | **BLOCKED — needs `BP_RiversCar` built**; the walk fallback is the only testable path |
| Combat | `_combat` (detection, cover, firefight, spider, elevator) | **BLOCKED — needs the weapon Blueprint + firing animation** |
| Time travel | `_time_travel` (rig, anchors, fixed points) | `D.travel("A2")` / `D.travel("A5")`; A5 locked until J17.4 |
| Traversal | `_traversal` (6 routes, grip, checkpoints) | `D.climb()` on each route |
| Set pieces | `_setpieces` (rails, slow-mo, convoy) | `D.ram()` / `D.pit()` / `D.defib()` / `D.heli()` |
| HUD | `_hud` (original HUD only, no GTA/RDR chrome, no real brands) | Check the torn-paper objectives + headache vignette (never a bar) in PIE |
| Save/load | `_trials_save` (atomic save, .bak fallback, tolerant load) | Corrupt the save file, reload, check the .bak fallback; load a SAVE_VERSION 1 file, check it loads tolerantly |
| Audio | `_audio` (beds, cues, SFX, VO 44 beats, 3 sourced files) | Import the 3 OGG files, build the 6 audio Blueprints, play the rain bed + applause |
| Menus | `_menus` (8 screens, slots, journal, 7 widget specs) | Build the 7 UMG widgets; test the dialogue widget on P02 first |
| Accessibility | `_accessibility` (53 subtitled beats, colour-blind modes, flashes, difficulty) | Turn on each colour-blind mode; check the suspicion number + word twin; check the 7 flash reduced versions |
| Performance | `_performance` (23 map rows, stage totals, FPS targets) | Measure the gala + Trial 1 actor counts in the editor (unmeasured offline); check the 880M 30 fps target at 1080p Medium |
| Visual design | `_visual_design` (palettes incl. A0800/A1100, 88 dressing items, 17 maps) | Check the Chang'an lantern dusk + steppe firelight palettes in-editor |
| Packaging | `_packaging` (24 runtime modules, 16 blueprints, 12 steps, blocked: vehicles/combat/traversal/npc_ai) | The port plan is a checklist, not a build — nothing here is "done" |

## Known gaps (not bugs — things that were never built)

1. **No Unreal run anywhere.** No editor build, no PIE, no packaged
   build, no in-engine screenshot. Everything "playable" in this repo
   means playable in data + directors + offline validators.
2. **No push.** All commits are local only; git push fails here (no
   git auth on this VM). Hunter pushes from his laptop.
3. **No real assets beyond the Poly Haven pass.** 78 texture keys,
   18 FBX models, and 10 HDRIs (373 files, ~273 MB) are on disk and
   wired as far as text/Python can go. No MetaHuman cast, no Echo
   car mesh, no City Sample Vehicles/Crowds, no
   weapon/spider/elevator/convoy meshes, no Fab downloads, no
   `.uasset` files at all.
4. **No VO recordings.** 44 dialogue beats have placeholder VO lines
   ("placeholder — no recording yet"). Nothing is recorded.
5. **No UMG widgets.** 7 widget specs + a pure-Python dialogue
   mirror exist; no `.uasset` widget was built.
6. **No NPC AI Blueprints.** `npc_ai.py` is pure logic; the 4
   Blueprints (`BP_NPC_Guard`, `BP_NPC_Squad`, `BP_NPC_Civilian`,
   `BP_NPC_Companion`) are laptop steps. Guards/companions/crowds do
   not move in-editor until they exist.
7. **No rescue director wrapper.** `RescueDirector` is pure Python;
   there is no PIE runtime for R1/R2/R3 yet.
8. **Historic-quest registration — DONE.** `HISTORIC_QUESTS` was
   appended to `quests.py` during the Sprint 3 landing (31 quests
   total) with the `_quests` validator adjustment the plan doc
   predicted. The quests are in the hub quest list and playable
   through both the historic director and the hub quest list.
9. **Historic dialogue has no subtitles or VO.** `HB.DIALOGUE` is
   validated by `validate_dialogue` but is not in
   `accessibility.py`'s subtitle sources or `audio.py`'s VO total.
   Adding it is mechanical (same pattern as the rescue beats) but
   was not done in this tranche. Note the Sprint 3 dialogue beats
   ARE covered (156 subtitled, 144 VO) — the 26 historic dialogue beats
   are covered too since the QA-fix pass.
10. **Historic maps have no performance budget rows.** RESOLVED Nov 21,
    2026 (H6–H10 sprint): all 10 `L_Historic_*` maps now have rows in
    `performance.py` `MAP_BUDGET` (33 rows; historic stage 631 actors
    against a 700 budget, mock-measured).
11. **No `deepen.py` consolidation.** The Sprint 1 deepening
    registrations live in `deepen.py` (merged into the shared
    globals at import) instead of in `dialogue.py` / `puzzles.py` /
    `lighting.py` proper. Moving them is mechanical
    (`deepen_validate.py` checks every entry has a matching beat)
    but was left alone while the sibling tranches were in flight.
12. **4 hub mannequins missing.** Tip Caller, Guide, Vendor, Busker
    have patrols and runtime wiring but no mannequin in
    `hub_levels.NPCS` (laptop step). The runtime skips them safely.
13. **Trial 2–7 targets are inventions.** Flagged in
    `Docs/trials-plan.md`, not Hunter-approved. Do not present them
    as final.
14. **Open decisions (Hunter only):** Trial 1 night vs script 11 AM
    (`T1_LOOK` stays "night"); design-doc Q1–Q10; Miami High name;
    save-Ava/Isabella branching; 1939 Germany rescue (not built);
    which chapter after Trial 1 / hub next (already built: Trials
    2–3 → Josh arc → Trials 4–7 → finale).
15. **Gala + Trial 1 actor counts unmeasured offline.** No mock
    target of their own; measure in the editor.
16. **Hub-life merge — DONE.** `hub_life.py` (Sprint 2 deepening)
    is merged: `HL.register()` runs from the hub build path (the hub
    mock spawns its 22 district-change props + 26 ambient-NPC
    mannequins, 444 actors total) and `echo_validate.py` has a
    `_hub_life` section. What is still NOT built is the greybox
    geometry for those 22 district changes (they are prop labels +
    centres for a later greybox pass) and the patrol specs for the
    26 NPCs (waypoints are inside their districts; the specs are a
    laptop/merge step per `hub_life.register()`).

## Bug tracker

Template — one row per bug, in date order. No bugs have been filed
from a playtest yet, because no playtest has run. Bugs found by the
offline validators are listed in `COOPER_BUILD_NOTES.md` (§1–§17),
not here.

| ID | Date | Chapter / system | Severity (blocker / major / minor) | What happened (steps) | Expected | Actual | Status (open / fixed / wontfix) | Fixed in |
|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — |

Severity guide: **blocker** — the chapter cannot be finished;
**major** — a system is wrong but the chapter is finishable;
**minor** — text, timing, or visual polish. A bug that only the
offline validator can see is a data bug: fix the data, re-run the
validator, record the fix in `COOPER_BUILD_NOTES.md` with the section
that caught it.

### Vertical slice 2 (ch. 7–11b) — 52 beats, 2 maps, the path Hunter plays second (Docs/vertical-slice-2.md)
| # | Case | How | Status |
|---|---|---|---|
| VS2-01 | One build: `ECHO_STAGES=slice2` builds all 5 Josh maps | Run the build, then `python3 Kit/tools/mock_run.py slice2`: 0 failures, >= 52 trigger volumes, >= 52 notes, 5 PlayerStarts | NOT RUN |
| VS2-02 | Play the whole slice in order, ch. 7 → 11b, no console chapter jumps | PIE Riverside → Sewers → Riverside in order; the director activates each next chapter itself (GAP-3 fix) — it must never stall with beat None after a chapter's last beat | NOT RUN |
| VS2-03 | Same-map chapter flow (7 → 8 → 9 → 9b → 10 on Riverside) | Finish each chapter's last beat; the next chapter's first beat starts immediately, no `D.start_chapter()` typed | NOT RUN |
| VS2-04 | Cross-map chapter flow (10 → 11 Sewers, 11 → 11b Riverside) | Finish J10.8 / J11.3b, load the other map, PIE: the next chapter starts from the save (GAP-3 fix) — no replay of the finished chapter, no stall | NOT RUN |
| VS2-05 | J07.5 live ripple end to end: S1 → S2, 12 s, headache +25 | Check the headache vignette pulses, the save records S2, the ripple log prints, and J07.5 does not replay on reload | NOT RUN |
| VS2-06 | J11B.2 live ripple end to end: S2 → S2a, paper-tear wave ahead of the train | Same as VS2-05 for the second ripple; check the S2a state diff lands (wall / posters / convoy per state_diffs) | NOT RUN |
| VS2-07 | J08.9 collapse costs +25 headache (GAP-4 fix) | Play J08.9: headache rises 25 on the collapse, not 0 — check the meter before and after | NOT RUN |
| VS2-08 | J08.4 Khan flash: shown, never played | The flash plays as a sight hold; no choice, no combat trigger, no kill input exists anywhere in the beat | NOT RUN |
| VS2-09 | Sewer puzzles: J11.1 (place 3 steps) and J11.1a (link 3 landmarks) | Solve both from the map alone, no hint; wrong links teach rather than punish (`D.hint()` after 2 wrong) | NOT RUN |
| VS2-10 | J11.3 choice: protest now vs FAR first | Pick each option: both funnel to chapter 12 (protest now gets Dylan's redirect, "We need the F.A.R.") — neither strands the player | NOT RUN |
| VS2-11 | Headache meter hits 100 by J11B.7 | Play the slice straight through: the meter caps at 100 before the close. Note whether that feels like a cost or like nothing — no gameplay consequence exists at 100 today (Hunter's design call, not a bug) | NOT RUN |
| VS2-12 | Slice 2 regression: after any later tranche, re-run `echo_validate.py` and `mock_run.py slice2` | Both must still pass with 52 beats before the next playtest counts | NOT RUN |

### Combat deepening (combat_deep.py) — 8 encounters, ch. 8 / 11 / 11b / 15 / 16
| # | Case | How | Status |
|---|---|---|---|
| CE-01 | CE_ch8_breach_clear (J08.1): staged breach as Unit 14 | Hold the door while the squad clears; waves [2] / [2,1] / [2,2] per difficulty; check the fight reads as a breach, not a free-fire room | NOT RUN |
| CE-02 | CE_ch8_ambush_rivers (J08.7): Rivers takes the burglars | Hold the perimeter; no shot is ever offered at Rivers or at Isabella (fixed point J08.8) | NOT RUN |
| CE-03 | CE_ch11_sewer_guard (J11.2): rehearsal stealth | Cross the junction lane unseen; second guard appears on Standard+; being seen resets to the manhole, never a death | NOT RUN |
| CE-04 | CE_ch11_girder_fire (J11B.6): girder under fire | Cross the girder while the squad fires from the platform; no cover exists on the route — check speed + grip is the defence, and a slip resets to the car roof | NOT RUN |
| CE-05 | CE_ch15_tail_guard (J15.1): tail the guard, do not be seen | Follow 2 waypoints on Ava's calls; second patrol joins on Hard; being seen resets to the stairwell door | NOT RUN |
| CE-06 | CE_ch15_hall_overwatch (J15.3): move only on Ava's call | Wait for "Clear", then move; moving early resets; on Hard a roaming squad member patrols the hall | NOT RUN |
| CE-07 | CE_ch16_stairwell_breach (J16.3): 6 rounds vs 5 enemies on Hard | Play on Hard: the third wave cannot be shot through — check the director offers duck / run and the fight is finishable that way | NOT RUN |
| CE-08 | CE_ch16_spider_nest (J16.1): hold breath through the sweep | `D.breath()` while the beam is on you; sweep 12 s Story / 8 s Standard / 6 s Hard; spotted resets to the desk; the scaffold route (J16.1a) is the way over it | NOT RUN |

### Vertical slice 3 (ch. 17–19 + E) — 27 beats, 4 maps, the path Hunter plays third (Docs/vertical-slice-3.md)
| # | Case | How | Status |
|---|---|---|---|
| VS3-01 | One build: `ECHO_STAGES=slice3` builds all 5 Josh maps | Run the build, then `python3 Kit/tools/mock_run.py slice3`: 0 failures, >= 27 trigger volumes, >= 27 notes, 5 PlayerStarts | NOT RUN |
| VS3-02 | Play the whole slice in order, ch. 17 → E, no console chapter jumps | PIE Campus → Miami → Gala in order; the director activates each next chapter itself (GAP-3 fix) — it must never stall with beat None after a chapter's last beat | NOT RUN |
| VS3-03 | Cross-map chapter flow (17 Campus → 18 Miami, 19 Miami → E Gala, E Gala → walk Riverside) | Finish J17.4 / J19.4 / JE.3, load the next map, PIE: the next chapter starts from the save — no replay of the finished chapter, no stall | NOT RUN |
| VS3-04 | J17.4 live ripple end to end: S4 → S5, 12 s, headache +25 | Check the headache vignette pulses, the save records S5, the ripple log prints, and J17.4 does not replay on reload | NOT RUN |
| VS3-05 | J17.3 portal-date pick: 1992 Jan 1 | Pick 1992; wrong dates (1989, 2008) are rejected with feedback, never a fail (`D.hint()` after 2 wrong) | NOT RUN |
| VS3-06 | J18.3 stealth: the Commander questions the cashier | Cross the shop unseen; being seen resets to the checkpoint, never a death | NOT RUN |
| VS3-07 | J19.2 choice: kill him, spare him, or talk to him | Pick each option: all three are recorded, none changes the outcome yet (Q1 unresolved) — the walk continues to J19.3 either way | NOT RUN |
| VS3-08 | J19.4 ends on black | Slow motion, one gunshot, black; no ripple plays, no timeline move, no who-fired reveal | NOT RUN |
| VS3-09 | JE.2 timed speech: 10 s | Give the speech; on timeout the first option is picked; both options reach JE.3 | NOT RUN |
| VS3-10 | Epilogue walk JE.4–JE.9 (GAP-5 fix) | After JE.3, load L_Josh_Riverside and arm the epilogue director: the walk starts itself; out-of-order triggers are refused; JE.8 opens its dialogue and the face variant matches the save (squad_knows_josh vs default) | NOT RUN |
| VS3-11 | Cold-save ending: play the slice cold (no historic saves) | JE.5's library is empty and the ending screen is only The Quiet Return | NOT RUN |
| VS3-12 | Slice 3 regression: after any later tranche, re-run `echo_validate.py` and `mock_run.py slice3` | Both must still pass with 27 beats before the next playtest counts | NOT RUN |

### Side deepening (quest_beats.py) — Q_LAB_HARBOR, Q_LAB_CAMPUS, Q_FAR_CONVOY, 3 → 6 beats each
| # | Case | How | Status |
|---|---|---|---|
| SC-01 | Q_LAB_HARBOR 6 beats: pier, lock, samples, pier watch, dockworker, out | Play the chain in S3/S3a: B4 holds 5 s while the patrol passes; B5 dialogue (pay / warn, tone-only); B6 walks out; hub consequence: the pier warehouse stays shut in S4 | NOT RUN |
| SC-02 | Q_LAB_CAMPUS 6 beats: gate, 2 record samples, burn, spider sweep, archivist, out | Play the chain in S4: B4 holds 5 s while the spider sweeps; B5 dialogue (ask / plead, tone-only); B6 walks out; hub consequence: the archive shelf is empty in S5 | NOT RUN |
| SC-03 | Q_FAR_CONVOY 6 beats: scout, choice, deliver, watch, manifest, report | Play the chain in S3/S3a after EITHER B2 branch (ambush or sabotage): B4 holds 10 s watching the road, B5 is the manifest collectible, B6 reports to the safe house; hub consequence: the north road stays empty in S3a | NOT RUN |

### Full-campaign walk (campaign_walk.py) — P → E, one save, 214 beats
| # | Case | How | Status |
|---|---|---|---|
| CW-01 | One build: `ECHO_STAGES=all` builds everything | Run the build, then `python3 Kit/tools/mock_run.py all`: 0 failures | NOT RUN |
| CW-02 | Play the whole campaign in order, P → E, one save, no console chapter jumps | PIE in map order; the directors activate each next chapter themselves (GAP-3 fix) — it must never stall with beat None after a chapter's last beat | NOT RUN |
| CW-03 | Chapter boundaries match the campaign-walk table | At each boundary (ch. 7, 12, 13, 13b, 13c, 14, 15, 16, 17, E) the save shows the chapter / timeline / headache in `Docs/campaign-walk.md` | NOT RUN |
| CW-04 | Silent entry moves (GAP-6): ch. 12 loads in S3, ch. 16 loads in S4 | No ripple wave plays, no headache is added — confirm the world just is the new state; note whether it feels like a missing beat (Hunter's call, not a bug) | NOT RUN |
| CW-05 | J13C.2 live ripple end to end: S3 → S3a, 12 s, headache +25 | Check the headache vignette pulses, the save records S3a, the ripple log prints, and the mom-becomes-a-stranger beat lands | NOT RUN |
| CW-06 | J13B.2 field rig unlock | After the calibration hold, the rig unlocks; anchors A1–A4 open (`D.jump` in time_travel) | NOT RUN |
| CW-07 | J13.3 timed knife dialogue: 10 s | A wrong answer retries, never a death; on timeout the first option is picked; both paths reach J13.3a | NOT RUN |
| CW-08 | J14.4 sight hold, J15.3a Ava's last call, J15.4 fixed point | J14.4 adds +3 headache; J15.3a's pick is recorded; J15.4 has no save branch — Ava's death stands | NOT RUN |
| CW-09 | GAP-7: detour via T6 to S3a, then J13C.2 | No second ripple wave, no second +25 headache; the beat completes and the player teleports | NOT RUN |
| CW-10 | Ending: main-path-only run ends on The Witness | Earned witness + named + erased + echo + quiet_return, library empty; compare with a cold slice-3 run, which earns only The Quiet Return | NOT RUN |
| CW-11 | Headache cap: headache hits 100 by ch. 11b and stays there to E | Confirm nothing breaks (no blackout, no forced rest — the cap has no consequence today) | NOT RUN |
| CW-12 | Campaign regression: after any later tranche, re-run `echo_validate.py` and the campaign walk | Both must still pass with 214 beats before the next playtest counts | NOT RUN |

### Side deepening 2 (quest_beats.py) — Q_LAB_COURIER, Q_LAB_MEDIC, Q_FAR_POSTERS, 3 → 6 beats each
| # | Case | How | Status |
|---|---|---|---|
| SC-04 | Q_LAB_COURIER 6 beats: follow, photograph, deliver, second courier, doorman, route burned | Play the chain in S1/S1a/S1b/S2: B4 holds 5 s while the replacement passes; B5 dialogue (pay / warn, tone-only); B6 walks out; hub consequence: the service door stays shut in S2a | NOT RUN |
| SC-05 | Q_LAB_MEDIC 6 beats: service door, escort, records, ward, nurse, records read | Play the chain in S1b/S2/S2a: B4 holds 5 s while the night nurse passes; B5 dialogue (thank / warn, tone-only); B6 walks out; hub consequence: the lab's own words are on the FAR wall in S3 | NOT RUN |
| SC-06 | Q_FAR_POSTERS 6 beats: stack, 5 posters, basement, sixth wall, printer's boy, standing | Play the chain in S0/S1/S1a: B4 holds 5 s at the plaza poster while the patrol passes; B5 dialogue (truth / keep printing, tone-only); B6 checks the bodega wall poster; hub consequence: the bodega wall still carries one in S1b | NOT RUN |

### Detail pass 4 (graphics_detail4.py, collectibles.py) — stand-in fixes, HDRI list closed, 30 dressing items, 8 walk-and-talks, 6 collectibles
| # | Case | How | Status |
|---|---|---|---|
| D4-01 | Blue tile reads blue: Miami bathroom floor (`MI_Tile_Blue_Ceramic`) vs gala pattern tile (`MI_Tile_Blue`) | In PIE, stand on the Miami bathroom floor, then in the gala: the bathroom floor is genuinely blue (#4977A0), the gala tile is a blue pattern on cream — the two must not read the same | NOT RUN |
| D4-02 | Lush grass vs dry grass: hub park lawn (`MI_Grass_Lush`) vs funeral lawn / S2 ruins (`MI_Grass`) | In PIE, hub park in S1 (lush, green) vs funeral lawn in S0 and the ruins in S2 (dry brown) — the regrowth in S5 (`LushParkRegrowth`) must read as a change, not a retexture | NOT RUN |
| D4-03 | Blue plaster / cream brick: hub wall row (`MI_Plaster_Blue`, #7296AA) and sewer junction (`MI_Brick_Painted_Cream`, #AA9D77) | In PIE, hub Riverside wall row and the sewer junction: blue plaster reads blue, cream brick reads cream; the old `MI_Brick_Painted` blue-grey wall must not appear where cream was intended | NOT RUN |
| D4-04 | HDRI skies: gala plaza (`st_peters_square_night`), campus/lab (`zwinger_night`), Chicago 1900s (`cobblestone_parish_road`) | In PIE on each map at night / daytime: the sky reads as a real place, not a flat dark backdrop; Chicago 1900s reads as overcast daylight, not a night map | NOT RUN |
| D4-05 | Dressing present: 30 items across 10 maps (gala 4, home 4, lab 3, hub 6, sewers 3, Miami 4, Riverside 2, office 2, FAR 1, campus 1) | Walk each map in PIE: every dressing item in `graphics_detail4.DRESSING_EXTRA_4` is placed and readable; no item floats, clips, or uses a real brand | NOT RUN |
| D4-06 | Model placements: 13 placements for the 4 new models (plant 4, bookshelf 3, radio 2, clock 4) | In PIE: plants in gala / home / office / Miami, bookshelves in home / office / Miami library, radios on the FAR and lab benches, clocks in home hallway / office / Miami / hub bodega — all sit on surfaces, none float | NOT RUN |
| D4-07 | Detail4 Echoes: deli receipt (S1), dance ticket (S5), radio dial (S3), blue tile (S5) | Collect each in PIE in its state: the journal shows 46 Echoes total; the blue tile text calls out that the gala pattern tile was never this blue | NOT RUN |
| D4-08 | Detail4 journals: `detail4_journal_1` unlocks ch. 7, `detail4_journal_2` unlocks ch. 18 | Before ch. 7 the deli journal is locked; at ch. 7 it reads; before ch. 18 the dance journal is locked; at ch. 18 it reads; journal shows 26 journals total | NOT RUN |
| D4-09 | Detail4 walk-and-talks: 8 conversations (deli sign, payphone, FAR poster, sewer arrow, radio, dance poster, library books, park regrowth) | Trigger each in its state window (S1→S1a, S2→S2a, S3→S3a, S5): all 3 lines play, the flag records, the conversation is not offered again; journal shows 48 conversations total | NOT RUN |
| D4-10 | Lighting polish: 6 map entries (gala, campus, lab, Chicago, Miami, hub) | In PIE: gala plaza has a real night sky with the hall key staying warm; Chicago reads as overcast daylight; Miami sun stays the key with a cool fill off the blue floor; hub lawn reads in daylight | NOT RUN |
| D5-01 | Walnut is pale, not dark: gala stage trim / home desk (`MI_Walnut_Black`, #AB947E) | In PIE, gala stage edge and Rivers home desk: the wood reads pale tan, not dark walnut — if it reads dark, the wrong material was applied; the dark-wood need is still open, do not fake it by darkening the instance | NOT RUN |
| D5-02 | Leather reads as leather: gala seats / home armchairs and sofa (`MI_Leather_Brown`, #502D0F) | In PIE, gala seat row and home armchairs: dark brown leather with a soft sheen, not cloth or flat brown — sit the camera at seat height and check the roughness response under the warm key | NOT RUN |
| D5-03 | Checker reads at 2k: Miami plaza / hub square / gala entry (`MI_Pavement_Checkered`) | In PIE, Miami plaza, hub square, gala entry inlay: the checker pattern is readable at player distance, not a grey mush — if it mushes, the 1k fallback was imported by mistake | NOT RUN |
| D5-04 | Lab floor is painted concrete, portal has a base (`MI_Concrete_Painted`, `MI_Metal_Plate_2`) | In PIE, lab hall: the floor reads painted concrete with wear (not smooth grey), the portal sits on a metal base, the benches are dark metal — not bright steel | NOT RUN |
| D5-05 | Weathered plaster is teal-green, not blue (`MI_Plaster_Blue_Weathered`, #87A49F) | In PIE, Miami High walls and the hub wall row in S2/S2a: the weathered plaster reads teal-grey-green; the blue wall is still `MI_Plaster_Blue` (#7296AA) — the two must not be confused | NOT RUN |
| D5-06 | Brick streets, not asphalt everywhere (`MI_Brick_Pavement`) | In PIE, hub Riverside street and plaza and the Miami street: brick underfoot with a readable bond pattern; the asphalt keys must not appear on those streets | NOT RUN |
| D5-07 | Hero models placed: 2 chandeliers (gala), 2 sofas (home), 3 tables (home / Miami library / hub kiosk) | In PIE: chandeliers hang over the gala hall (none floating, none clipping the ceiling), sofas sit on the home living-room floor, tables sit on surfaces in all three spots — check at 3 LOD distances for the chandelier and sofa | NOT RUN |
| D5-08 | Miami golden hour: `venice_sunset` HDRI + lighting polish | In PIE on `L_Miami1989` at S5: warm sunset key, long shadows, the sky reads as a real sunset, not a flat backdrop or the old `victoria_sunset` look — compare against the design-realism-5 description | NOT RUN |
| D6-01 | Mossy brick is near-black, not green (`MI_Brick_Mossy`, #261F0C) | In PIE, sewer walls and the Trial 2 tenement wall: the brick reads dark brown-black, not green — if it reads green, the wrong material was applied; the moss is in the normal/rough variation, not the average colour | NOT RUN |
| D6-02 | Old sandstone is warm, grey blocks are grey (`MI_Sandstone_Old` #88683E vs `MI_Sandstone_Blocks` #55534A) | In PIE, the Egypt pyramid face and ramp and the Trial 7 steps: warm brown sandstone; the pass-3 grey blocks must not appear there — the two must not be confused | NOT RUN |
| D6-03 | Sewer floor is moss concrete, pipes are green rust (`MI_Concrete_Moss`, `MI_Metal_Rust_Green`) | In PIE on `L_Josh_Sewers`: the floor reads olive-green damp concrete, the pipes read dark green rust — not smooth grey concrete or bright steel | NOT RUN |
| D6-04 | FAR camp has snow, corrugated roofs, a storm sky (`MI_Snow_Fresh`, `MI_Metal_Corrugated`, `approaching_storm`) | In PIE on `L_Josh_FAR` at S3: snow underfoot, corrugated shelter roofs, a low grey storm sky — not bare ground or a clear sky | NOT RUN |
| D6-05 | Dark planks are mid grey-brown, not near-black (`MI_Wood_Floor`, #53493E) | In PIE, Trial 2 tenement floor, Trial 3 ballroom floor, FAR camp floor: worn mid-brown planks — if they read near-black, the wrong material was applied | NOT RUN |
| D6-06 | Trial maps dressed: Trial 2 / 3 / 4 / 7 | In PIE on each Trial map: the pass-6 dressing is present (tenement wall and pipes, ballroom floor, elevated roof, city hall steps) and inside the playable bounds — no floating or out-of-bounds boxes | NOT RUN |
| D6-07 | Pass-6 models placed: 3 lanterns, 3 chairs, 2 barriers | In PIE: lanterns hang/sit in the sewers (2) and FAR camp (1) with no floating, chairs sit on Trial 3 ballroom and campus floors, barriers sit at the FAR checkpoint and Trial 7 city hall — check at 2 LOD distances for the lantern and chair | NOT RUN |
| D6-08 | No duplicate Material Instances from one source file | In the editor: exactly one Material Instance per catalogue key (84 total) — `MI_Metal_Corrugated` and `MI_Wood_Floor` each have exactly one, and there is no `MI_Metal_Corrugated_Iron` or `MI_Planks_Dark` instance | NOT RUN |
| D7-01 | Dark wood is finally dark (`MI_Wood_Paneled_Dark`, #291511) | In PIE, Silver Spring study panelling, Trial 5 courtroom bench, Paris lab bench: the wood reads very dark brown, not pale tan — if it reads pale, the wrong material was applied; this fills the dark-wood need pass 5 left open (`MI_Walnut_Black` #AB947E stays the pale trim) | NOT RUN |
| D7-02 | Forest floor is brown leaf litter, not green (`MI_Forest_Floor`, #A07F57) | In PIE on `L_Historic_Gombe1960`: the clearing and trail read as dry brown leaf litter underfoot — if they read green, the wrong material was applied; the green jungle floor need stays open | NOT RUN |
| D7-03 | White tile is warm cream, not clinical white (`MI_Tile_White_Long`, #CDC6B5) | In PIE, Paris lab floor and wall, Trial 5 courtroom floor, Trial 6 bathroom: the tile reads warm cream — if it reads bright white, the wrong material was applied | NOT RUN |
| D7-04 | Gombe has a rainforest sky (`rainforest_trail`) | In PIE on `L_Historic_Gombe1960`: green canopy light from above, hard noon sun breaking through — not a flat backdrop or the old storm sky | NOT RUN |
| D7-05 | H21-H25 maps dressed: Frombork / Brno / Paris / Gombe / Silver Spring | In PIE on each of the five new historic maps: the pass-7 dressing is present (castle brick tower, farm-soil pea beds, white tile lab, leaf-litter clearing, dark wood study) and inside the playable bounds — no floating or out-of-bounds boxes | NOT RUN |
| D7-06 | Trial 5 / 6 dressed: courthouse and family home | In PIE on `L_Trial5_Courthouse1980s` and `L_Trial6_Family1990s`: dark wood bench and cream tile floor in the courthouse, ochre linoleum kitchen and dark wood living room in the family home — no floating or out-of-bounds boxes | NOT RUN |
| D7-07 | Pass-7 models placed: 2 microscopes, 2 compasses, 2 televisions | In PIE: microscopes sit on the Paris lab benches (none floating), compasses sit on the Frombork tower desk, televisions sit in the Trial 6 family home — check at 2 LOD distances for the microscope and television | NOT RUN |
| D7-08 | No duplicate Material Instances from one source file (90 total) | In the editor: exactly one Material Instance per catalogue key (90 total) — every pass-7 key has exactly one, and no slug was re-keyed under a second name (the one-slug-one-key check in `echo_validate._sourced` passes offline) | NOT RUN |
| D8-01 | White sandstone is pale warm beige, not white (`MI_Sandstone_White`, #B2A38F) | In PIE, Alexandria library walls and garden walls, Croton school walls: the stone reads pale warm beige-grey — if it reads bright white, the wrong material was applied | NOT RUN |
| D8-02 | Old mosaic is dark olive-brown, not bright tesserae (`MI_Mosaic_Old`, #695C49) | In PIE, Alexandria library floor, Croton school floor, London 1953 courtyard: the mosaic reads dark olive-brown — if it reads bright or colourful, the wrong material was applied | NOT RUN |
| D8-03 | Villa brick is very dark brown, not red (`MI_Brick_Villa`, #413222) | In PIE on `L_Historic_Croton530`: the courtyard floor and wall read very dark brown — if they read red, the wrong material was applied | NOT RUN |
| D8-04 | Black painted wood is genuinely near-black (`MI_Wood_Painted_Black`, #191A1F) | In PIE on `L_Historic_London1953`: the darkroom floor and wall read near-black blue-grey, darker than the dark panelled wood bench beside them — this fills the black-wood need pass 5 left open | NOT RUN |
| D8-05 | Alexandria has a harbour sunset sky (`small_harbour_sunset`) | In PIE on `L_Historic_Alexandria300`: warm low sunset through the colonnade, cool sea light behind — not a flat backdrop or the old storm sky | NOT RUN |
| D8-06 | H26-H30 maps dressed: Alexandria / Croton / London 1928 / Pittsburgh / London 1953 | In PIE on each of the five new historic maps: the pass-8 dressing is present (sandstone library, villa-brick courtyard, dirty tile lab, brown tile clinic, black plank darkroom) and inside the playable bounds — no floating or out-of-bounds boxes | NOT RUN |
| D8-07 | Pass-8 models placed: 2 encyclopedia sets, 2 vases, 2 cameras | In PIE: encyclopedia sets sit on the Alexandria scroll table (none floating), vases sit in the Croton school and courtyard, cameras sit on the Franklin darkroom bench — check at 2 LOD distances for the camera | NOT RUN |
| D8-08 | No duplicate Material Instances from one source file (96 total) | In the editor: exactly one Material Instance per catalogue key (96 total) — every pass-8 key has exactly one, and no slug was re-keyed under a second name (the one-slug-one-key check in `echo_validate._sourced` passes offline) | NOT RUN |
| D9-01 | Terrazzo is warm brown, not grey (`MI_Terrazzo_Tiles`, #896C56) | In PIE, Miami hallway and library floors: the terrazzo reads warm mid-brown — if it reads grey or white, the wrong material was applied | NOT RUN |
| D9-02 | White plaster is grey-beige, not white (`MI_Plaster_White`, #8D877A) | In PIE, gala walls, home bedroom wall, lab walls: the plaster reads mid grey-beige — if it reads bright white, the wrong material was applied; the bright-white gap stays open | NOT RUN |
| D9-03 | Large red brick is genuinely red-brown (`MI_Brick_Red_Large`, #A97352) | In PIE on `L_Trial1_Riverside2008`: the bodega wall reads warm brick-red brown, redder than the dark villa brick — if it reads dark brown, the wrong material was applied | NOT RUN |
| D9-04 | Trial 1 has an evening street sky (`modern_evening_street`) | In PIE on `L_Trial1_Riverside2008`: low evening light over Delancey, wet asphalt catching it — not a flat backdrop or the old storm sky | NOT RUN |
| D9-05 | Hero maps dressed, second layer: gala / home / lab / Trial 1 / Miami | In PIE on each of the five hero maps: the pass-9 dressing is present (plaster walls, hardwood floors, terrazzo hallway, red brick bodega wall) and inside the playable bounds — no floating or out-of-bounds boxes | NOT RUN |
| D9-06 | Pass-9 models placed: 2 covered cars, 2 grandfather clocks, 2 display shelves | In PIE: the covered car sits on the gala turntable (none floating), the clock stands in the Rivers hallway, the shelves stand in the Miami library — check at 2 LOD distances for the car | NOT RUN |
| D9-07 | Blender scripts run: echo_car_body, convoy_truck, trophy_case, gala_podium | On Hunter's machine: each script runs headless in Blender and exports its FBX to `Content/ECHO/Imported/Blender/`; import each FBX and check scale (1 m = 100 cm) before running the next | NOT RUN |
| D9-08 | No duplicate Material Instances from one source file (102 total) | In the editor: exactly one Material Instance per catalogue key (102 total) — every pass-9 key has exactly one, and no slug was re-keyed under a second name (the one-slug-one-key check in `echo_validate._sourced` passes offline) | NOT RUN |
| D10-01 | Moon regolith is grey-brown, not grey (`MI_Moon_Regolith`, #7D766C) | In PIE on `L_Historic_Moon1969`: the surface reads mid grey-brown — if it reads cold grey or white, the wrong material was applied; the cold grey moon is still unsourced | NOT RUN |
| D10-02 | 1876 brick is dark brown, not red (`MI_Brick_Wall_1876`, #644A3B) | In PIE on `L_Historic_Boston1876`: the workshop wall reads dark warm brown — if it reads red, the wrong material was applied; MI_Brick_Red is the standard red brick | NOT RUN |
| D10-03 | Brown planks are grey-brown, not brown (`MI_Wood_Planks_Brown`, #6B6359) | In PIE on `L_Historic_Boston1876`: the workshop floor reads mid grey-brown — if it reads warm brown, the wrong material was applied; the warm brown planks are still unsourced | NOT RUN |
| D10-04 | Sparse grass is dry olive-brown, not green (`MI_Grass_Sparse`, #4F3D15) | In PIE on `L_Historic_HarbourGrace1932`: the field reads dry olive-brown — if it reads green, the wrong material was applied; the green field is still unsourced | NOT RUN |
| D10-05 | Harbour Grace has an airfield sky (`derelict_airfield_01`) | In PIE on `L_Historic_HarbourGrace1932`: low overcast light over a grass field, not a flat backdrop or the storm sky | NOT RUN |
| D10-06 | H31-H35 maps dressed: Boston / Menlo Park / Kitty Hawk / Harbour Grace / Moon | In PIE on each of the five new historic maps: the pass-10 dressing is present (brick workshop, dirt lab floor, sand dunes, grass field, regolith surface) and inside the playable bounds — no floating or out-of-bounds boxes | NOT RUN |
| D10-07 | Pass-10 models placed: 2 wall telephones, 2 bulbs, 2 binoculars | In PIE: the wall telephone hangs in the Boston workshop, the bulb stands on the Menlo Park bench, the binoculars sit on the Kitty Hawk dunes — check at 2 LOD distances for the telephone | NOT RUN |
| D10-08 | No duplicate Material Instances from one source file (108 total) | In the editor: exactly one Material Instance per catalogue key (108 total) — every pass-10 key has exactly one, and no slug was re-keyed under a second name (the one-slug-one-key check in `echo_validate._sourced` passes offline) | NOT RUN |

### Combat deepening 2 (combat_deep2.py) — 9 encounters, ch. 9 / 12 / 13 / 14 / 17 / 19, + 3 traversal routes
| # | Case | How | Status |
|---|---|---|---|
| CD2-01 | CE2_ch9_textbook_sight (J09.4, stealth overlay on a sight hold) | On Standard+, hold Timeline Sight on the textbook while the schoolyard patrol crosses; being seen breaks the hold and resets to the sight start; on Story the yard is empty and the hold is free | NOT RUN |
| CD2-02 | CE2_ch12_yard_stealth (J12.1, FAR yard) | Stay out of the patrol's sight cone to reach the abduction; on Hard a second patrol joins the fence line; being seen resets to the yard gate | NOT RUN |
| CD2-03 | CE2_ch13_last_stand (J13.1a, firefight, shooter josh) | Covering fire, 6 rounds: Story [1], Standard [1,1], Hard [2,1] — winnable on every difficulty, unlike the J16.3 stairwell breach; confirm the Hard waves fit the ammo | NOT RUN |
| CD2-04 | CE2_ch13_smoke_waypoints (J13.2, stealth) | Move between the 3 waypoints through the smoke; sight is 1800 cm in smoke; a patrol crosses each waypoint on Standard+, two on Hard; being seen resets to the first waypoint | NOT RUN |
| CD2-05 | CE2_ch14_manhole_route (J14.2, stealth) | Follow the guide down while the squad sweep crosses the manhole above; on Story the street above is empty; being seen resets to the street | NOT RUN |
| CD2-06 | CE2_ch14_sewer_water (J14.3, stealth) | Three waypoints in rising water while a guard walks the junction; on Hard a second guard walks the far pipe; being seen resets to the first waypoint | NOT RUN |
| CD2-07 | CE2_ch17_confrontation_patrol (J17.1, stealth overlay on a dialogue beat) | The guard patrol sweeps the hall behind Rivers while the confrontation plays; being seen resets the confrontation; on Story the hall is empty and the dialogue is free | NOT RUN |
| CD2-08 | CE2_ch19_social_stealth (J19.1, stealth) | Ask 2 students without standing out; asking in the open on Standard+ draws the prefect's eye; cover is the locker row and the bench (new Miami cover points) | NOT RUN |
| CD2-09 | CE2_ch19_hallway_run (J19.3, stealth) | Two waypoints with firing behind you — run, do not fight; the encounter never offers a shot back; on Hard a squad member cuts the first waypoint off; being seen resets to the hallway door | NOT RUN |
| TR2-01 | far_yard_wall route (ch. 12, FAR) | Climb the yard wall instead of through the gate: 5 nodes, 961 cm, checkpoints at nodes 0 and 2; grip never hits 0 on a clean run; a slip resets to the last checkpoint, never a death | NOT RUN |
| TR2-02 | miami_roof_run route (ch. 19, Miami) | Over the gym roof and down the awning to the court: 5 nodes, 1104 cm; the route must not cross the hall (the hallway run is the other way out) | NOT RUN |
| TR2-03 | campus_roof_escape route (ch. 17, Campus) | Over the hall roof and down to the quad while the guard patrol sweeps the hall below: 5 nodes, 1104 cm; a slip resets to the last checkpoint, never a death | NOT RUN |
| TR3-01 | school_fire_escape route (ch. 7, Riverside) | The ruined school's fire escape on arrival: 6 nodes, 800 cm, checkpoints at nodes 0 and 3; grip never hits 0 on a clean run; a slip resets to the last checkpoint, never a death | NOT RUN |
| TR3-02 | hub_alley_climb route (ch. 9b, Riverside) | The alley behind the bodega: 5 nodes, 683 cm, checkpoints at nodes 0 and 2; the patrol walks the front, never the alley; a slip resets to the last checkpoint | NOT RUN |
| TR3-03 | campus_lab_ducts route (ch. 15, Campus) | The lab vent ducts above the guard room: 5 nodes, 883 cm, checkpoints at nodes 0 and 2; the route must not cross the hall Ava is watching | NOT RUN |
| TR3-04 | far_barn_loft route (ch. 13, FAR) | The barn loft lookout over the yard: 6 nodes, 883 cm, checkpoints at nodes 0 and 3; a slip resets to the last checkpoint, never a death | NOT RUN |
| TR3-05 | miami_bleacher_run route (ch. 18, Miami) | The bleachers and the scoreboard: 6 nodes, 966 cm, checkpoints at nodes 0 and 2; the route must not cross the hall or the cashier | NOT RUN |
| TR3-06 | gala_catwalk route (ch. E, Gala) | The catwalk above the stage: 5 nodes, 1300 cm, checkpoints at nodes 0 and 2; a slip resets to the last checkpoint, never a death | NOT RUN |

### NPC AI deepening (npc_ai.py) — trust, state variants, formations, ripple crowds, coordination + GAP-8 historic patrol fix
| # | Case | How | Status |
|---|---|---|---|
| NPC2-01 | GAP-8: H1/H3/H5 maps tick without a KeyError | In PIE on `L_Historic_China105`, `L_Historic_Kyoto1867`, `L_Historic_Syracuse212`: the historic director ticks with the CourtOfficial / SquadSearch / RomanGuard actors present; no error, the NPCs walk their patrols (courtier loops the court, search ping-pongs the street, guard ping-pongs the street) | NOT RUN |
| NPC2-02 | Companion trust gates: Charlie refuses at 0, acts at 2 | With a fresh save (trust 0), order Charlie to distract in ch. 9: he refuses plainly. Side with Dylan, back Charlie (J09.1a), then order Charlie again at trust 2: the distraction plays | NOT RUN |
| NPC2-03 | Trust gains from story flags | Play J09.1a siding with Dylan, the convoy ambush, and one historic save: Dylan is at 1, the F.A.R. leader is at 1, Ava is at 1; the trust lines change with the levels | NOT RUN |
| NPC2-04 | Guard variants: S4 guards are faster than S0 guards | In PIE, stand in front of a guard in S0, then in S4 (same archetype): the S4 guard closes faster, sees further, and suspects quicker; in S5 the same guard is slower and less suspicious than in S0 | NOT RUN |
| NPC2-05 | New archetypes: veteran, wall guard, historic agent | In PIE: a squad veteran out-ranges a regular operative (2700 cm sight, 40 s search); a wall guard's cone is visibly narrower (40 degrees) at the checkpoint; a historic agent loses the player after 15 s of searching | NOT RUN |
| NPC2-06 | Companion formations: wedge / line / single file | Order the companions to follow in wedge, then line, then single file through the sewers: slot 1 trails behind and to the side in wedge, shoulder to shoulder in line, directly behind in single file; nobody stands on top of the player | NOT RUN |
| NPC2-07 | Ripple crowds: S1→S2 scares, S4→S5 cheers | Play the S1→S2 ripple in the hub: the crowd shrinks and scatters. Play the S4→S5 ripple: the crowd grows and cheers. An unlisted transition leaves the crowd exactly as it was | NOT RUN |
| NPC2-08 | Squad coordination: one operative alone holds | In PIE, reduce a fireteam to one operative, then sit in cover for 6 s: the lone operative holds and calls for backup instead of flanking. With two alive, the same wait draws the flank and the callout ("flanking. Keep him pinned.") | NOT RUN |
| NPC2-09 | Squad callouts are audible | During a hunt and a flank, the squad's callouts play ("contact — eyes on him", "flanking"); the player hears the flank coming before it arrives | NOT RUN |
| NPC2-10 | NPC Blueprints exist: 6 specs | In the editor, all six Blueprints exist (`BP_NPC_Guard`, `BP_NPC_Squad`, `BP_NPC_Civilian`, `BP_NPC_Companion`, `BP_NPC_WallGuard`, `BP_NPC_HistoricAgent`) with the State Trees / Behaviour Trees and senses from `npc_ai.NPC_AI_BLUEPRINTS` | NOT RUN |

### VO script + audio / menus sprint (vo_script.py, audio.py, menus.py) — 40 scripted beats (84 lines), 7 new sourced files, 6 new SFX, 4 new menu behaviours
| # | Case | How | Status |
|---|---|---|---|
| VO-01 | Script agrees with the registry | Offline: `vo_script.validate_vo_script()` returns no errors — 114 beats, 229 lines, line_ids exactly the registry's, speakers matching the response names, no em dashes, no banned brands, every line scripted not recorded; a dialogue beat added later fails until scripted | NOT RUN |
| VO-02 | Survivor speaker fix | In PIE on the hub, play Q_HUB_SURVIVORS.B2: the subtitle speaker is the Survivor, not Dylan; the VO line speaks as the Survivor | NOT RUN |
| VO-03 | Unit 14 narration fix | In PIE on the Trial 4 map, play T4B.4.1 / T4B.4.2: the lines read as Unit 14 narrating ("He takes it. He forgets your face."), not the foreman speaking | NOT RUN |
| VO-04 | J19.2 lines are recorded, outcome not decided | In PIE on `L_Miami1989`, play J19.2 and pick each option: the line plays, the choice is recorded, and nothing in the scene changes — no direction in the script says what happens next | NOT RUN |
| VO-05 | New SFX files play where they belong | In PIE: the gala toast rings glass (P01), the killers' house door squeaks (A02), the funeral roof rains (R02), the siren wails in lockdown (J15.1), the paper turns in the journal; each file is the Commons file, imported as SoundWave | NOT RUN |
| VO-06 | Recording session order | From `Docs/vo-script.md`, record P02 first, then the intro beats in script order: one take per line plus a safety take, file named by line_id (`P02.1.wav`), VO bus at 90, music ducked −12 dB on a choice | NOT RUN |
| AM-01 | NG+ display | With a fresh save, the main menu shows New Game+ locked with the reason "Finish ch. E (the epilogue) to unlock New Game+". With a finished save, it shows the cycle count and the chapters carried over, in campaign order | NOT RUN |
| AM-02 | Journal filter by timeline state | Open the journal, filter to S1: the Ledger tab shows only the S1 page; the Erased tab shows only moves touching S1; Echoes, journals, field notes and conversations are unchanged | NOT RUN |
| AM-03 | Audio mix sliders wired to settings | In Settings, move Master to 50 and Music to 40: the AudioSession volumes read 50 / 40, and the preview row shows music ducked −12 dB on a dialogue choice | NOT RUN |
| AM-04 | Subtitle preview | In Settings, turn subtitles off: no captions show. Turn them on at 150%: the P02 caption shows as Rivers, at 150%, with the gold speaker colour and the dark background; the speaker name is always printed | NOT RUN |

### Cinematics deepening (cinematics.py) + set pieces deepening (setpieces.py) — 6 new sequences, 3 new set pieces, PortalSurge + BreachRun
| # | Case | How | Status |
|---|---|---|---|
| CN-01 | Board cinematic renders | Build `LS_Intro_Board` in the editor, create `MRQ_LS_Intro_Board_1080p_Draft` from the spec, render Draft: 4 shots, 312 frames, the board is the brightest thing in the room, the address shot lands on Rivers | NOT RUN |
| CN-02 | Trial 2 fire cinematic renders | Build `LS_Trial2_Fire`, render Draft: 5 shots, 456 frames, the child is shown asleep and never in danger on camera, the choice shot holds on Rivers | NOT RUN |
| CN-03 | Strangers + FAR Bridge cinematics render | Build `LS_Josh_Strangers` and `LS_FAR_Bridge`, render Draft: strangers 4 shots / 336 frames with the Ava 85 mm shot, bridge 4 shots / 384 frames with the van headlights at 1.5 | NOT RUN |
| CN-04 | Sewer Rise + Portal Jump cinematics render | Build `LS_Sewer_Rise` and `LS_Portal_Jump`, render Draft: sewer 4 shots / 360 frames, portal 5 shots / 480 frames ending on white portal light — Miami is never shown, Q1 is not decided | NOT RUN |
| CN-05 | Music cues + narration captions play | In PIE, play each of the 6 new sequences: the music cue from `CINE_META` plays (investigation / war / hope / martial / noir / ripple) and the narration caption shows for the sequence's beat | NOT RUN |
| CN-06 | MRQ presets exist for all 17 sequences | In the editor, all 17 `MRQ_<sequence>_1080p_Draft` presets exist, each 1920x1080 / 24 fps / EXR / burn-in, each pointed at its own sequence | NOT RUN |
| SP2-01 | Lab portal set piece in PIE | Play S01: the ring charges, the paper tears, slow motion on the opening, portal core light to 2.0; force an overload: the piece resets to the S01 checkpoint, never a death | NOT RUN |
| SP2-02 | Bridge van set piece in PIE | Play J12.1: headlights in the snow, the van stops, slow motion on the doors, Dylan's line; get spotted: the piece resets to the J12.1 checkpoint, back under the bridge | NOT RUN |
| SP2-03 | Campus siege set piece in PIE | Play J17.1: the door comes down, slow motion on the breach, lab glow to 1.6, Rivers' line; get caught in the open: the run resets to the J17.1 checkpoint, back behind the bench | NOT RUN |
| CN2-01 | Five historic arrival cinematics render | Build `LS_Historic_Frombork`, `LS_Historic_Brno`, `LS_Historic_Paris`, `LS_Historic_Gombe`, `LS_Historic_SilverSpring`, render Draft: each 4 shots / 384 frames, the figure holds the frame, the Paris cinematic never shows the boy | NOT RUN |
| CN2-02 | Rivers ledger cinematic renders | Build `LS_Rivers_Ledger`, render Draft: 4 shots / 384 frames, the ledger 85 mm shot, the window shot; Miami is never shown, Q1 is not decided | NOT RUN |
| CN2-03 | Music cues + narration captions play (deepening 2) | In PIE, play each of the 6 new sequences: the music cue from `CINE_META` plays (copernicus / mendel / pasteur / goodall / carson / rivers) and the narration caption shows for the sequence's beat | NOT RUN |
| CN2-04 | New sequences build in the editor | `ET.build_cinematics()` returns all 17 sequences with the right frame counts (384 each for the 6 new ones) | NOT RUN |
| CN2-05 | Historic cinematic bounds hold | Offline: every camera and target of the 5 historic sequences sits inside its map bounds (-2500..2500, -2000..2000); validator passes | NOT RUN |
| CN2-06 | Ledger cinematic bounds hold | Offline: every camera and target of `LS_Rivers_Ledger` sits inside `L_Rivers_Office` bounds (-2000..2000, -1500..1500); validator passes | NOT RUN |
| SP3-01 | Gombe mound set piece in PIE | Play H24B.4: the clearing holds, slow motion on the tool, forest dusk to 1.4; get spotted: the watch resets to the H24B.4 checkpoint, back behind the trees, never a death | NOT RUN |
| SP3-02 | Courthouse swap set piece in PIE | Play T5B.3: the archive holds, slow motion on the swap, desk lamp to 1.5; the clerk turns: the piece resets to the T5B.3 checkpoint, back behind the archive shelf | NOT RUN |
| SP3-03 | Ledger hold set piece in PIE | Play RV7B.4: the desk holds, slow motion on the roster, desk lamp to 1.5; the phone rings: the piece resets to the RV7B.4 checkpoint, back at the desk — the burn itself is never staged | NOT RUN |
| CN3-01 | Trial 1 arrival cinematic renders | Build `LS_Trial1_Arrival`, render Draft: 4 shots / 384 frames, the portal crane, the alley dolly, the suits 50 mm shot, the caps dolly — all inside Trial 1 bounds | NOT RUN |
| CN3-02 | Hub ferry + Rivers crackdown cinematics render | Build `LS_Hub_Ferry` and `LS_Rivers_Crackdown`, render Draft: each 4 shots / 384 frames, the Ferryman 85 mm shot, the crackdown order 85 mm shot; the sweep is never staged | NOT RUN |
| CN3-03 | Alexandria + Unit 14 cinematics render | Build `LS_Historic_Alexandria` and `LS_Josh_Unit14`, render Draft: each 4 shots / 384 frames, the proof 85 mm shot on Euclid, the choice 85 mm shot on Josh | NOT RUN |
| CN3-04 | Epilogue morning cinematic renders | Build `LS_Epilogue_Morning`, render Draft: 4 shots / 384 frames, the restored morning, the podium 85 mm shot; Miami is never shown, Q1 is not decided | NOT RUN |
| CN3-05 | Music cues + narration captions play (deepening 3) | In PIE, play each of the 6 new sequences: the music cue from `CINE_META` plays (trial1 / hope / rivers / euclid / confrontation / epilogue) and the narration caption shows for the sequence's beat | NOT RUN |
| CN3-06 | MRQ presets exist for all 23 sequences | In the editor, all 23 `MRQ_<sequence>_1080p_Draft` presets exist, each 1920x1080 / 24 fps / EXR / burn-in, each pointed at its own sequence | NOT RUN |
| SP4-01 | Trial 1 lock set piece in PIE | Play B06: the door holds, slow motion on the click, bare bulb to 1.4; jam the lock: the hold resets to the B06 checkpoint, the door stays shut, never a death | NOT RUN |
| SP4-02 | Hub window set piece in PIE | Play Q_S4_WINDOW.B3: the window holds, slow motion on the sight, window lamp to 1.5; the light goes out: the piece resets to the Q_S4_WINDOW.B3 checkpoint — looking only, never a rescue | NOT RUN |
| SP4-03 | Alexandria proof set piece in PIE | Play H26B.4: the proof holds, slow motion on the axioms, library lamp to 1.4; get spotted: the piece resets to the H26B.4 checkpoint, back behind the scroll shelf, never a death | NOT RUN |
| CN4-01 | Five H31-H35 cinematics render | Build `LS_Historic_Boston1876`, `LS_Historic_MenloPark1879`, `LS_Historic_KittyHawk1903`, `LS_Historic_HarbourGrace1932`, `LS_Historic_Moon1969`, render Draft: each 4 shots / 384 frames, the receiver / bulb / propeller / logbook / ladder 85 mm shots, all inside historic bounds (-2500..2500, -2000..2000) | NOT RUN |
| CN4-02 | Press run cinematic renders | Build `LS_Hub_PressRun`, render Draft: 4 shots / 384 frames, the type 85 mm shot, the van dolly; the van's search is never staged | NOT RUN |
| CN4-03 | Music cues + narration captions play (deepening 4) | In PIE, play each of the 6 new sequences: the music cue from `CINE_META` plays (bell / edison / wrights / earhart / armstrong / surveillance) and the narration caption shows for the sequence's beat | NOT RUN |
| CN4-04 | New sequences build in the editor | `ET.build_cinematics()` returns all 29 sequences with the right frame counts (384 each for the 6 new ones) | NOT RUN |
| CN4-05 | Historic cinematic bounds hold (deepening 4) | Offline: every camera and target of the 5 new historic sequences sits inside its map bounds; validator passes | NOT RUN |
| CN4-06 | MRQ presets exist for all 29 sequences | In the editor, all 29 `MRQ_<sequence>_1080p_Draft` presets exist, each 1920x1080 / 24 fps / EXR / burn-in, each pointed at its own sequence | NOT RUN |
| SP5-01 | Wright liftoff set piece in PIE | Play H33B.7: the rail holds, slow motion on the liftoff, dune sun to 1.4; the wind drops: the piece resets to the H33B.7 checkpoint, back on the dunes, never a death | NOT RUN |
| SP5-02 | Moon step set piece in PIE | Play H35B.7: the ladder holds, slow motion on the step, moon sun to 1.4; get spotted: the piece resets to the H35B.7 checkpoint, back behind the Eagle leg, never a death | NOT RUN |
| SP5-03 | Press run set piece in PIE | Play Q_S3_APPRENTICE.B3: the press holds, slow motion on the first sheet, press lamp to 1.5; the Squad van passes: the piece resets to the Q_S3_APPRENTICE.B3 checkpoint, back at the type case, never a death | NOT RUN |
| CN4-01 | Five H31-H35 cinematics render | Build `LS_Historic_Boston1876`, `LS_Historic_MenloPark1879`, `LS_Historic_KittyHawk1903`, `LS_Historic_HarbourGrace1932`, `LS_Historic_Moon1969`, render Draft: each 4 shots / 384 frames, the receiver / bulb / propeller / logbook / ladder 85 mm shots, all inside historic bounds (-2500..2500, -2000..2000) | NOT RUN |
| CN4-02 | Press run cinematic renders | Build `LS_Hub_PressRun`, render Draft: 4 shots / 384 frames, the type 85 mm shot, the van dolly; the van's search is never staged | NOT RUN |
| CN4-03 | Music cues + narration captions play (deepening 4) | In PIE, play each of the 6 new sequences: the music cue from `CINE_META` plays (bell / edison / wrights / earhart / armstrong / surveillance) and the narration caption shows for the sequence's beat | NOT RUN |
| CN4-04 | New sequences build in the editor | `ET.build_cinematics()` returns all 29 sequences with the right frame counts (384 each for the 6 new ones) | NOT RUN |
| CN4-05 | Historic cinematic bounds hold (deepening 4) | Offline: every camera and target of the 5 new historic sequences sits inside its map bounds; validator passes | NOT RUN |
| CN4-06 | MRQ presets exist for all 29 sequences | In the editor, all 29 `MRQ_<sequence>_1080p_Draft` presets exist, each 1920x1080 / 24 fps / EXR / burn-in, each pointed at its own sequence | NOT RUN |
| SP5-01 | Wright liftoff set piece in PIE | Play H33B.7: the rail holds, slow motion on the liftoff, dune sun to 1.4; the wind drops: the piece resets to the H33B.7 checkpoint, back on the dunes, never a death | NOT RUN |
| SP5-02 | Moon step set piece in PIE | Play H35B.7: the ladder holds, slow motion on the step, moon sun to 1.4; get spotted: the piece resets to the H35B.7 checkpoint, back behind the Eagle leg, never a death | NOT RUN |
| SP5-03 | Press run set piece in PIE | Play Q_S3_APPRENTICE.B3: the press holds, slow motion on the first sheet, press lamp to 1.5; the Squad van passes: the piece resets to the Q_S3_APPRENTICE.B3 checkpoint, back at the type case, never a death | NOT RUN |

| VO2-01 | VO script complete | Offline: `vo_script.validate_vo_script()` returns no errors and `VO_SCRIPT` covers all 114 beats / 229 lines in `audio.vo_lines()` — no beat left on placeholders | NOT RUN |
| VO2-02 | Flag-suffix speaker fix | In PIE, play J09.1a and pick each option: the line plays as Josh (siding with Dylan / backing Charlie), not as Dylan or Charlie speaking; the `(Flag: ...)` suffix is never spoken or shown | NOT RUN |
| VO2-03 | One-line NPC parts speak | In PIE, play T2B.10b.1 (Arsonist), T2B.3a.1 (Tenant), T3B.2a.1 (Waiter), T5B.2a.1 (Judge), T6B.2a.1 (Postman), T7B.2a.1 (Protester): each line plays in that character's voice with the right subtitle speaker | NOT RUN |
| VO2-04 | FAR and Witmore attributions | In PIE, play Q_S3_CARAVAN.B2 (FAR Commander speaks for the F.A.R.) and Q_LAB_GHOST.B5.1 (Witmore speaks, not "quiet"): subtitle speaker and VO speaker agree | NOT RUN |
| VO2-05 | New beat speakers | In PIE, play J12.1a.2 (Dylan says "After.") and J13.3a.2 (Squad Leader: "They do. That is strange."): subtitle speaker is Dylan / Squad Leader, not Josh | NOT RUN |
| VO2-06 | Bark lines scripted | In PIE, play the J13.1 holdout, J15.3 hall clear, J16.1a spider sweep, J9B.1a market crossing and T2B.10 smoke hall: the bark lines play as Josh, in order, with no em dash in any spoken line | NOT RUN |
| AU2-01 | New SFX files play where they belong | In PIE: the board ticks (R03), the office clock ticks (RV1B.1), the memorial bells ring (JE.7), rain sounds against the window in Rivers' home; each file is the Commons file, imported as SoundWave | NOT RUN |
| AU2-02 | New music cues start on their beats | In PIE, play H1B.1 (historic cue), RV1B.1 (Rivers cue), T2B.1 (Trial 2 cue), J14.1 (march cue), J17.1 (confrontation cue), JE.7 (memorial cue): each cue starts on its trigger beat and no earlier cue is still playing | NOT RUN |
| AU2-03 | Fireworks + waves beds | In PIE, play JE.9: fireworks sound distant over the city, never a jump scare. Walk the hub riverfront: the lake-shore water bed plays; it is the 287 s file, looped, not a 17 MB one-shot | NOT RUN |
| AU2-04 | Storm bed variation | In PIE, play B01: the storm bed is the 19 s second take of rain + thunder, distinct from the 60 s first take on S2; the thunder is a roll, not a crack | NOT RUN |
| AU2-05 | Sourced files verify on disk | Offline: `audio.validate_audio()` returns no errors and `SOURCED_AUDIO` is 16 files, every SHA-1 matching the Commons API; `echo_validate.py` pins 23 cues / 54 SFX / 16 files | NOT RUN |
| AU2-06 | Rejected files stay out | The repo contains no file named `Train.ogg` (a harmonica performance) and no file named `Siren.ogg` (a bird call): neither rejected Commons file was ever downloaded | NOT RUN |
| AU3-01 | New SFX files play where they belong | In PIE: water trickles in the sewers (J11.3), the old school bell rings in the Miami hallway (J18.1), the keyboard types in Rivers' office (RV1B.1), birdsong plays on the Gombe walk (H24B.1), forest wind plays at Frombork (H21B.1), night village ambience plays in the hub after dark; each file is the Commons file, imported as SoundWave | NOT RUN |
| AU3-02 | New music cues start on their beats | In PIE, play H21B.1 (copernicus cue), H22B.1 (mendel cue), H23B.1 (pasteur cue), H24B.1 (goodall cue), H25B.1 (carson cue), T5B.1 (courthouse cue): each cue starts on its trigger beat and no earlier cue is still playing | NOT RUN |
| AU3-03 | Sewer + rainforest beds loop | In PIE, walk the sewers (L_Josh_Sewers): the 96 s trickling-water bed loops without a gap or a click. Walk Gombe (L_Historic_Gombe1960): the 31 s rainforest bed loops under the goodall cue | NOT RUN |
| AU3-04 | Historic footstep surfaces | In PIE, walk Frombork (stone — concrete event), Brno (paths — concrete), the Paris lab (metal), Gombe and Silver Spring (leaf litter — the new footstep_leaves event): each map plays its surface, and no map is silent | NOT RUN |
| AU3-05 | Sourced files verify on disk | Offline: `audio.validate_audio()` returns no errors and `SOURCED_AUDIO` is 22 files, every SHA-1 matching the Commons API; `echo_validate.py` pins 29 cues / 61 SFX / 22 files | NOT RUN |
| AU3-06 | Rejected file stays out | The repo contains no file named `Bones breaking wood fire ice crackling.ogg` (a composite of bone-breaking, wood, fire and ice sounds): it was rejected as a fire-crackle source and never downloaded | NOT RUN |
| AU4-01 | New SFX files play where they belong | In PIE: the ink pen scratches in the Alexandria library (H26B.2), harp harmonics play in the Croton school (H27B.2), water bubbles in Fleming's lab (H28B.2), children play in the Pittsburgh trial hall (H29B.2), liquid pours in the darkroom (H30B.2), the metal locker door jars in Miami High (J18.1/J18.2); each file is the Commons file, imported as SoundWave | NOT RUN |
| AU4-02 | New music cues start on their beats | In PIE, play H26B.1 (euclid cue), H27B.1 (pythagoras cue), H28B.1 (fleming cue), H29B.1 (salk cue), H30B.1 (franklin cue), RV7B.3 (wallmap cue): each cue starts on its trigger beat and no earlier cue is still playing | NOT RUN |
| AU4-03 | Historic footstep surfaces | In PIE, walk Alexandria300 (stone — concrete event), Croton530 (stone — concrete), the London 1928 lab (metal), the Pittsburgh trial hall (wood), the London 1953 darkroom (concrete): each map plays its surface, and no map is silent | NOT RUN |
| AU4-04 | Locker door + Blender prop | In PIE, walk the Miami High hallway (J18.1): the locker_door_metal event fires at the Blender locker_row prop; the metal sound is a jarring cabinet door, not a wooden slam | NOT RUN |
| AU4-05 | Sourced files verify on disk | Offline: `audio.validate_audio()` returns no errors and `SOURCED_AUDIO` is 28 files, every SHA-1 matching the Commons API; `echo_validate.py` pins 35 cues / 67 SFX / 28 files | NOT RUN |
| AU4-06 | Rejected files stay out | The repo contains no file named `WWS Typewriter.ogg` (CC BY 4.0, not public domain), no `1997AccordSE enginestart.ogg` (CC0, not public domain), no `Slam closet door (Gravity Sound).wav` (CC BY 4.0), no `Chalkboard-writing.ogg` (CC0), and no `Ambient sound children playing in a park 2026-05-19.oga` (CC BY-SA 4.0): the public-domain-only rule held, and none was downloaded | NOT RUN |
| AU5-01 | New SFX files play where they belong | In PIE: the telephone rings in Bell's workshop (H31B.7, ring only — the dial tones are a known anachronism, trim on the laptop), the steam engine drives the Menlo Park dynamo (H32B.2), the breeze and birdsong play on the Kitty Hawk dunes (H33B.1), the airplane cabin drones in the Vega (H34B.2), the morse beeps sound on the Moon (H35B.2), the fireplace burns in the safe house (L_Josh_FAR); each file is the Commons file, imported as SoundWave | NOT RUN |
| AU5-02 | New music cues start on their beats | In PIE, play H31B.1 (bell cue), H32B.1 (edison cue), H33B.1 (wrights cue), H34B.1 (earhart cue), H35B.1 (armstrong cue), Q_S3_APPRENTICE.B6 (safehouse cue): each cue starts on its trigger beat and no earlier cue is still playing | NOT RUN |
| AU5-03 | Historic footstep surfaces | In PIE, walk Boston1876 (workshop floorboards — wood), Menlo Park (lab floorboards — wood), Kitty Hawk (dune sand — the snow-crunch stand-in, flagged), Harbour Grace (quay stone — concrete), the Moon (regolith — the snow-crunch stand-in, flagged): each map plays its surface, and no map is silent | NOT RUN |
| AU5-04 | Mix table holds in play | In PIE, walk the five H31–H35 maps and the safe house: the ambient level follows the mix table (low on the dunes and the Moon, medium in Boston, Menlo Park and Harbour Grace, low in the safe house), dialogue ducks the music while a choice is open, and the Moon is near-silent except for the beeps | NOT RUN |
| AU5-05 | Sourced files verify on disk | Offline: `audio.validate_audio()` returns no errors and `SOURCED_AUDIO` is 34 files, every SHA-1 matching the Commons API; `echo_validate.py` pins 41 cues / 73 SFX / 34 files; `audio_mix.validate_audio_mix()` returns no errors | NOT RUN |
| AU5-06 | Rejected files stay out | The repo contains no file named `Quindar tones.ogg` (CC BY-SA 3.0, not public domain), no `Quindar Opening.ogg` (CC BY-SA 4.0), no `Fire burning.ogg` (CC BY-SA 4.0), no `Dynamo.ogg` (CC BY-SA 4.0), no `Motor.ogg` (CC BY-SA 4.0), no `Tatra RT6N1 Engine Sound.ogg` (CC BY-SA 4.0), no `Wind in Swedish pine forest at 25 mps.ogg` (CC BY-SA 4.0), no `FlightBeem.ogg` (CC BY 4.0), no `Kettle whistle.ogg` (CC BY-SA 3.0), and no `Tea kettle whistle.ogg` (CC BY-SA 4.0): the public-domain-only rule held, and none was downloaded | NOT RUN |
| AC2-01 | High-contrast mode | In Settings, turn high contrast on: subtitles show on a fully opaque black backing with a 2 px outline and filled icons with words; turn it off: the 60% backing returns, colours unchanged | NOT RUN |
| AC2-02 | Palette colour-blind report | Offline: `palette_colourblind_report()` covers all 16 palettes and every accent pair stays at least 0.10 apart under protan / deutan / tritan simulation; in the editor, the S4 and S2a accent sets are distinguishable in protanopia preview | NOT RUN |
| AC2-03 | TTS narration hook | With TTS on, play P02: the queue reads "Rivers: Lead with the lives saved" then the response, in order, with no em dash spoken and no "(Flag: ...)" read aloud; play J08.4: the narration caption reads first | NOT RUN |
| AC2-04 | Photosensitivity strict mode | In Settings, set photosensitivity to strict: play the portal surge and the S4 siren sequence — both play as fades, no flash, no camera shake; set it to off: the flashes play as staged | NOT RUN |
| AC2-05 | Photosensitivity reduce mode | In Settings, set photosensitivity to reduce: the ripple wave plays its reduced fade, at most one flash per 3 s, camera shake at half strength | NOT RUN |
| AC2-06 | New settings round-trip | In Settings, set photosensitivity mode to strict, TTS rate to 1.7, high contrast on; quit and reload: all three settings survive, and a rate of 9 in the settings file clamps to 2.0 on load | NOT RUN |

| CD3-01 | CE3_ch2_home_dark (R01, stealth) | Play R01: slip room to room in the dark house while the burglars sweep it; being seen resets to the front door, never a death; Isabella's death is never staged | NOT RUN |
| CD3-02 | CE3_ch2_the_call (R01a, stealth overlay on dialogue) | Play R01a: call Okafor while a burglar sweeps the hall below; being heard resets the call; on Story the hall is empty and the call is free | NOT RUN |
| CD3-03 | CE3_ch6b_rooftop_chase (T2B.3, stealth to firefight) | Play T2B.3: cross the first two roofs unseen, then the third roof is a firefight with Rivers' pistol (6 rounds, 3 enemies on Hard); being seen early resets to the first roof | NOT RUN |
| CD3-04 | CE3_ch6b_second_can (T2B.6b, stealth) | Play T2B.6b: take the second can from under the stairs while the arsonist crosses the hall in smoke; being seen resets to the hall door | NOT RUN |
| CD3-05 | CE3_ch10_pit_flip (J10.4, firefight) | Play J10.4: clear the escort's gunner with the squad rifle, then PIT in slow motion; winnable on every difficulty (3 enemies on Hard, 30 rounds) | NOT RUN |
| CD3-06 | CE3_ch10_heli_cover (J10.7, stealth) | Play J10.7: stay in the cover shadow as the helicopter spotlight sweeps the yard; being lit resets to the yard gate; on Hard the spotlight sweeps twice as fast | NOT RUN |
| CD3-07 | CE3_ch13_knife_talk (J13.3, stealth overlay on timed dialogue) | Play J13.3: answer the FAR leader's timed question (10 s, 7.5 s on Hard) while a patrol closes in; being seen breaks the talk and resets the beat, never a death | NOT RUN |
| CD3-08 | CE3_ch15_keycard_lift (J15.2, stealth) | Play J15.2: grab the keycard while the guard patrols the guard room, on Ava's "now"; being seen resets to the guard-room door | NOT RUN |
| CD3-09 | CE3_ch15_last_call (J15.3a, stealth overlay on dialogue) | Play J15.3a: stay hidden while Ava talks on comms; being seen breaks the call and resets the beat; J15.4 is never touched | NOT RUN |
| CD4-01 | CE4_ch7_photos (J07.2, stealth overlay on Sight) | Play J07.2: hold Timeline Sight on the photos for 3 s while a patrol sweeps the street; being seen resets to the photos; +3 headache is the beat's own | NOT RUN |
| CD4-02 | CE4_ch9_chalkboard (J09.2, stealth overlay on puzzle) | Play J09.2: link bodega / fire / Rivers on the chalkboard while a patrol passes the classroom door; being seen resets to the chalkboard; wrong links still rejected with feedback | NOT RUN |
| CD4-03 | CE4_ch11_sewer_plan (J11.3, stealth overlay on dialogue) | Play J11.3: choose protest now or the F.A.R. first while a guard patrols the sewer junction; being seen breaks the talk and resets the beat | NOT RUN |
| CD4-04 | CE4_ch11b_jump_cars (J11B.3, stealth to firefight) | Play J11B.3: cross the first two cars unseen, then the third car is a firefight with Josh's pistol (6 rounds, 2 enemies on Hard, 4 Hard rounds); being seen early resets to the first car | NOT RUN |
| CD4-05 | CE4_ch12_whisper (J12.1a, stealth overlay on dialogue) | Play J12.1a: ask Dylan now or save it for after while a squad patrol sweeps the riverbank; being heard breaks the talk and resets the beat; J12.2 is never an encounter | NOT RUN |
| CD4-06 | CE4_ch6c_ledger (T3B.4, stealth overlay on puzzle) | Play T3B.4: pick Councilman Hale from 3 files while fundraiser security passes the table; being seen resets to the table; a wrong pick is still rejected with feedback | NOT RUN |
| CD4-07 | CE4_chT4_plans (T4B.3, stealth overlay on checklist) | Play T4B.3: swap both plan tubes while a surveyor patrols the drafting room; being seen resets to the drafting table; swapping one tube is still not enough | NOT RUN |
| CD4-08 | CE4_chT7_deal (T7B.3, stealth to firefight) | Play T7B.3: the aide talks while the mayor's guard sweeps the hall; if he sees Rivers, the hall is a firefight with Rivers' pistol (6 rounds, 3 enemies on Hard, 4 Hard rounds) | NOT RUN |
| CD4-09 | CE4_ch17_lab_after (J17.2a, stealth overlay on objective) | Play J17.2a: take what matters from the lab while the guards sweep it; the encounter starts after the shot; J17.2 itself is never touched | NOT RUN |
| WP-01 | FAR rifle in PIE | After J13.1a, Josh carries the FAR rifle (40 dmg, 2400 cm, 12 rounds / 24 Story / 9 Hard); fire it in the next firefight — it sits between his pistol and a squad rifle | NOT RUN |
| WP-02 | Flare gun distraction | At J09.4, fire a flare: the schoolyard patrol walks toward the light and away from Josh for one crossing; 3 flares total; the flare never damages anyone | NOT RUN |
| WP-03 | Crowbar melee + grates | From J11.2, the crowbar is in Josh's hands (30 dmg, 150 cm, never runs out); three swings drop an operative, and it opens the sewer grates on the traversal routes | NOT RUN |
| WP-04 | Smoke canister cover | At J13.2, pop a smoke canister: every sight line in the room drops to 800 cm for the crossing; 2 canisters total; the smoke never damages anyone | NOT RUN |
| WP2-01 | Squad pistol in PIE | After J14.4, Josh carries the captured Death Squad pistol (45 dmg, 1500 cm, 8 rounds / 16 Story / 6 Hard); fire it in the next firefight — it sits between his pistol and a squad rifle, and its damage never scales with difficulty | NOT RUN |
| WP2-02 | Flashlight in PIE | From J07.2, the flashlight is in Josh's hands (0 dmg, 1000 cm, never runs out); its beam lights the dark corners for reading patrol routes; it never damages anyone and never becomes a weapon | NOT RUN |
| DF-01 | Difficulty select | In Settings, pick Story, Normal, Hard: the menu shows enemy HP 75 / 100 / 125 and enemy damage 30 / 50 / 70; the pick survives a quit and reload | NOT RUN |
| DF-02 | Hard is measurably harder | On Hard, play CE3_ch10_pit_flip: enemies take 125 HP to drop, hit for 70, suspicion runs at 63 %/s, and the squad rifle carries 22 rounds (30 x 0.75, floored) | NOT RUN |
| DF-03 | Story is measurably easier | On Story, play CE3_ch13_knife_talk: the 10 s timer gives 15 s, suspicion runs at 27 %/s, and the flare gun carries 6 flares (3 x 2.0) | NOT RUN |
| DF2-01 | Hard ammo floor | On Hard, play CE4_ch11b_jump_cars and CE4_chT7_deal: Hard rounds cover Hard enemies (4 rounds vs 2 enemies; 4 rounds vs 3 enemies); when ammo runs out the director offers duck / run / hide, never a death | NOT RUN |
| DF2-02 | Balance notes read back | Offline: `difficulty.balance_note("firefight", "hard")` states the 1-round-per-enemy floor and `balance_note("stealth_to_firefight", "story")` gives 1600 cm / 27 %/s; an unknown kind or mode raises instead of silently playing Normal | NOT RUN |
| CD5-01 | CE5_h21_frombork (H21B.4, stealth overlay on puzzle) | Play H21B.4: link sky observations to what each proves while the Squad's agent crosses the Frombork study; being seen resets to the study desk; wrong links still rejected with feedback | NOT RUN |
| CD5-02 | CE5_h22_brno (H22B.4, stealth overlay on puzzle) | Play H22B.4: work out cross / count / ratio while the agent walks the Brno garden; being seen resets to the garden wall; an out-of-order step is still rejected | NOT RUN |
| CD5-03 | CE5_h23_paris (H23B.4, stealth overlay on puzzle) | Play H23B.4: pick the rabies vaccine vial while the agent moves through the Paris lab; being seen resets to the lab bench; the boy is never the agent's target and is never in danger on screen | NOT RUN |
| CD5-04 | CE5_h24_gombe (H24B.4, stealth overlay on puzzle) | Play H24B.4: link what the chimps do to what each proves while the agent pushes through the Gombe clearing; being seen resets to the fallen log | NOT RUN |
| CD5-05 | CE5_h25_silver (H25B.4, stealth overlay on puzzle) | Play H25B.4: work out count / trace / write while the agent moves through the Silver Spring study; being seen resets to the study desk | NOT RUN |
| CD5-06 | CE5_t5_ruling (T5B.3, stealth to firefight) | Play T5B.3: swap the ruling for a blank while the clerk patrols the archive; if she sees Rivers, the archive is a firefight with Rivers' pistol (6 rounds, 3 enemies on Hard, 4 Hard rounds); being seen early resets to the archive shelf; T5B.3a (the second copy) is untouched | NOT RUN |
| CD5-07 | CE5_t6_letter (T6B.3, stealth overlay on hold) | Play T6B.3: hold the 3 s letter swap while the postman lingers on the street; being seen resets to the moving van; the family is never hurt and no one is ever in danger on screen | NOT RUN |
| CD5-08 | CE5_ch13b_rig (J13B.1, stealth overlay on objective) | Play J13B.1: steal the field portal rig back from the scavenger yard while scavengers sweep it; being seen resets to the yard gate | NOT RUN |
| CD5-09 | CE5_ch18_shoplift (J18.2, stealth overlay on objective) | Play J18.2: lift the pastel shirt while Charlie distracts the cashier; being seen by her resets to the rack; Miami 1989 has no war and no patrols — the patrol is one shopkeeper's attention | NOT RUN |
| WP3-01 | Squad knife in PIE | After J13B.1, Josh carries the squad knife (25 dmg, 150 cm, never runs out); four swings drop an operative, and it cuts the rig's straps on the J13B.1 beat | NOT RUN |
| WP3-02 | Binoculars in PIE | After J18.2, Josh carries the binoculars (0 dmg, 3000 cm, never runs out); use them to read a patrol route from 30 m out; they never damage anyone and never become a weapon | NOT RUN |
| DF3-01 | Hard ammo floor, deep 5 | On Hard, play CE5_t5_ruling: Hard rounds cover Hard enemies (4 rounds vs 3 enemies); when ammo runs out the director offers duck / run / hide, never a death | NOT RUN |
| DF3-02 | Stealth balance note reads back | Offline: `difficulty.balance_note("stealth", "hard")` states the ammo floor does not apply (no firefight) and `balance_note("stealth", "story")` gives 1600 cm / 27 %/s with an often-empty patrol; an unknown kind or mode raises instead of silently playing Normal | NOT RUN |
| CD6-01 | CE6_h26_alexandria (H26B.4, stealth overlay on puzzle) | Play H26B.4: link what each axiom proves while the Squad's agent crosses the Alexandria library; being seen resets to the scroll shelf; wrong links still rejected with feedback | NOT RUN |
| CD6-02 | CE6_h27_croton (H27B.4, stealth overlay on puzzle) | Play H27B.4: link what each number proves while the agent walks the Croton school; being seen resets to the sand table; an out-of-order step is still rejected | NOT RUN |
| CD6-03 | CE6_h28_london (H28B.4, stealth overlay on puzzle) | Play H28B.4: pick the mouldy plate that is the discovery while the agent moves through the London lab; being seen resets to the lab bench; the agent is after the plate, not Fleming | NOT RUN |
| CD6-04 | CE6_h29_pittsburgh (H29B.4, stealth overlay on puzzle) | Play H29B.4: work out grow / kill / test while the agent moves through the Pittsburgh trial hall; being seen resets to the trial bench; the agent is after the vials, never the children — the trial children are participants only, never a target, never in danger on screen | NOT RUN |
| CD6-05 | CE6_h30_darkroom (H30B.4, stealth overlay on puzzle) | Play H30B.4: pick the photograph that shows the helix while the agent moves through the London darkroom; being seen resets to the darkroom tray; the agent is after the photograph, not Franklin | NOT RUN |
| CD6-06 | CE6_t2_alley (T2B.5, stealth to firefight) | Play T2B.5: link the clues to the arsonist while the landlord's watcher patrols the tenement alley; if he sees Rivers, the alley is a firefight with Rivers' pistol (6 rounds, 3 enemies on Hard, 4 Hard rounds); being seen early resets to the chimney; the arsonist himself is never the firefight's target and the T2B.6 choice is untouched, no child in danger on screen | NOT RUN |
| CD6-07 | CE6_ch11_plan (J11.1, stealth overlay on puzzle) | Play J11.1: order the three sewer steps while a Squad patrol sweeps the junction; being seen resets to the junction; an out-of-order step is still rejected | NOT RUN |
| CD6-08 | CE6_ch14_manhole (J14.4, stealth overlay on hold) | Play J14.4: hold the 3 s manhole peek while a campus patrol passes above; being seen resets to the grate; the squad pistol unlocks on this beat but the encounter never fires it | NOT RUN |
| CD6-09 | CE6_ch18_outfit (J18.1a, stealth overlay on puzzle) | Play J18.1a: pick the outfit that does not stand out while the cashier watches the rack; being seen resets to the lockers; Miami 1989 has no war and no patrols — the patrol is one shopkeeper's attention | NOT RUN |
| WP4-01 | FAR shotgun in PIE | After J14.1, Josh carries the FAR shotgun (55 dmg, 600 cm, 4 shells); a Normal enemy drops in 2 hits, a Hard enemy in 3, so 3 Hard shells are one enemy's worth and the director offers duck / run / hide after that | NOT RUN |
| WP4-02 | Lockpick set in PIE | After J11.1, Josh carries the lockpick set (0 dmg, never runs out); a locked sewer grate or service door opens as a 3 s hold instead of a dead end; it never damages anyone and never becomes a weapon | NOT RUN |
| DF4-01 | Hard ammo floor, deep 6 | On Hard, play CE6_t2_alley: Hard rounds cover Hard enemies (4 rounds vs 3 enemies); when ammo runs out the director offers duck / run / hide, never a death | NOT RUN |
| DF4-02 | Weapon balance notes read back | Offline: `difficulty.weapon_balance_note("far_shotgun", "hard")` states 3 Hard shells are one enemy's worth and the floor binds, and `weapon_balance_note("lockpick_set", "hard")` states the ammo floor does not apply (a tool, not a weapon); an unknown weapon or mode raises instead of silently playing Normal | NOT RUN |
| CD7-01 | CE7_h31_boston (H31B.4, stealth overlay on puzzle) | Play H31B.4: link what each telephone part proves while the Squad's agent crosses the Boston workshop; being seen resets to the workbench; wrong links still rejected with feedback | NOT RUN |
| CD7-02 | CE7_h32_menlo (H32B.4, stealth overlay on puzzle) | Play H32B.4: pick the cotton filament that burns longest while the agent moves through the Menlo Park lab; being seen resets to the lab bench; the agent is after the filament, not Edison | NOT RUN |
| CD7-03 | CE7_h33_kittyhawk (H33B.4, stealth overlay on puzzle) | Play H33B.4: work out launch / control / land while the agent walks the Kitty Hawk dunes; being seen resets to the dune; an out-of-order step is still rejected | NOT RUN |
| CD7-04 | CE7_h34_harbour (H34B.4, stealth overlay on puzzle) | Play H34B.4: link what each Vega part proves while the agent moves through the Harbour Grace hangar; being seen resets to the crate; the agent is after the logbook, not Earhart | NOT RUN |
| CD7-05 | CE7_h35_moon (H35B.4, stealth overlay on puzzle) | Play H35B.4: work out descend / land / step while the agent crosses the Moon landing site; being seen resets to the lander leg; the agent is after the flight plan, not Armstrong | NOT RUN |
| CD7-06 | CE7_hub_undertaker (Q_S0_UNDERTAKER.B3, stealth overlay on hold) | Play the undertaker's B3 hold: hold the ledger steady while a Squad clerk crosses the Downtown square checking names off a list; being seen resets to the parlour counter; the clerk is after the ledger, not the undertaker | NOT RUN |
| CD7-07 | CE7_hub_captain (Q_S2_CAPTAIN.B3, stealth overlay on hold) | Play the captain's B3 hold: hold the tiller steady while a Squad patrol sweeps the Harbor landing with a lamp; being seen resets to the landing crate; the patrol is after the manifest, not the captain | NOT RUN |
| CD7-08 | CE7_hub_apprentice (Q_S3_APPRENTICE.B3, stealth overlay on hold) | Play the apprentice's B3 hold: hold the press steady while a Squad inspector walks the Downtown print shop; being seen resets to the press table; the inspector is after the type, not the apprentice | NOT RUN |
| CD7-09 | CE7_hub_icehouse (Q_S4_ICEHOUSE.B3, stealth to firefight) | Play the icehouse keeper's B3 hold: hold the block steady while a Squad pair comes to seize the cut ice; if they see Josh, the yard is a firefight with Josh's pistol (6 rounds, 3 enemies on Hard, 4 Hard rounds); being seen early resets to the ice block; the fight is avoidable by staying behind the block, and ducking ends it — the pair came for the ice, not for a body; the keeper is never the fight's target and is never in danger on screen | NOT RUN |
| WP5-01 | Fireman's axe in PIE | After J07.3, Josh carries the fireman's axe (35 dmg, 150 cm, never runs out); three swings drop an operative, and it pries the firehouse door on the J07.3 beat | NOT RUN |
| DF5-01 | Hard ammo floor, deep 7 | On Hard, play CE7_hub_icehouse: Hard rounds cover Hard enemies (4 rounds vs 3 enemies); when ammo runs out the director offers duck / run / hide, never a death | NOT RUN |
| CF7-01 | Combat fairness reads back | Offline: `combat_fairness.fairness_for("CE7_hub_icehouse")` gives a visible cue, 3.0 s of warning, and an escape route naming the ice block; every one of the 72 encounters has exactly one entry and no warning is under 2.0 s; an unknown encounter raises instead of silently playing a default | NOT RUN |

### Traversal + puzzles deepening 3 (Sprint 5 of 10) — 6 new routes (16 total), 6 new puzzles (39 total)
| # | Case | How | Status |
|---|---|---|---|
| PZ3-01 | H2B.4a The Conspirators' Parts (link) | In the Duomo, link the dagger, the letter and the bell to what each proves; a wrong link is rejected with feedback, never stored; after 2 wrong tries `D.hint()` is free | NOT RUN |
| PZ3-02 | H5B.4a The Machines (link) | In the Syracuse courtyard, link the claw, the mirror and the screw to what each does; all three links complete the beat | NOT RUN |
| PZ3-03 | A3B.4a The Night, In Order (order) | In the garden, place the door, the gate latch and the siren in the order they happened; an out-of-order sound is rejected | NOT RUN |
| PZ3-04 | T4B.2b The Desk Drawer (pick) | In the site office, pick the survey report over the permit and the invoice; the permit is the trap (it approves the build) | NOT RUN |
| PZ3-05 | J07.1a The Textbook (link) | On waking, link the photo, the textbook and the newspaper to what each proves; a warm-up for the chalkboard (J09.2) | NOT RUN |
| PZ3-06 | J18.1a The Outfits (pick) | On the Miami street, pick the pastel shirt over the leather jacket and the suit; the pick is the social-stealth read for ch. 18 | NOT RUN |
| TR3-07 | D.open_route opens any route from the console | In PIE on any Josh map, `D.open_route("hub_alley_climb")` opens the route and `D.climb()` advances it; `D.open_route("nope")` refuses plainly and leaves the open route alone | NOT RUN |
