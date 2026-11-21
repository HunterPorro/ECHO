# ECHO — Hub life: Lakemont deepening (Sprint 2)

Date: Nov 21, 2026. Status: built + validated offline, UNCOMMITTED.
Nothing pushed (same auth blocker as before). No existing file was
edited by this sprint — two new Python files + this doc only.

## What was built

| File | What it is |
|---|---|
| `Content/Python/echo_kit/hub_life.py` | Hub-life data + pure sessions: 26 ambient NPCs, 22 district changes, 12 companion conversations, 8 collectibles (5 Echoes + 3 Josh field-note journals), plus `register()` (the merge payload, no mutation). |
| `Content/Python/echo_kit/hub_life_validate.py` | Standalone offline validator for hub_life.py. **PASSES (exit 0).** |
| `Docs/hub-life-plan.md` | This doc. |

### Ambient life — 26 NPCs, 4 districts, all 10 states

Second roster on top of the sibling tranche's `ambient.py` (10
encounters + 7 NPCs); ids are `HL_`-prefixed so the rosters can never
collide. Every NPC has a kind (vendor / protestor / patrol /
civilian), a schedule window (day / night / always / curfew), one
approach line, a state-specific behaviour for every state it exists
in, and waypoints inside its district (the patrol specs are a merge
step — see below).

| District | NPCs | Notes |
|---|---|---|
| Riverside | 9 | Corner Vendor, Paper Boy, Bodega Owner + Son (alive only S1+ — the Trial 1 edit), Woman at the Window (S2/S2a), Mother at the Door (curfew, S3/S3a), Lab Truck Driver (nights), Seam Watcher (S3a, the ghost-lab seam) |
| Downtown | 8 | Stray Dog (every state — same corner as `ambient.py`'s ENC_DOG, (500, 1000)), Busker (gone in the torn states), 3 protestors (S3/S3a), Ration Clerk, Checkpoint Guard, Death Squad Patrol, Tired Guard (S4) |
| Harbor | 5 | FAR Contact (S1–S3a nights), Printer (S0–S1a), Chaplain (S2 shelter), Fisherman (pier, S0/S1/S5), Harbor Guard (closed barrier, S3/S3a) |
| South | 4 | Safe-House Keeper (S3a/S4), Convoy Driver (S3/S4 nights), Triage Medic (S2/S4), Kid on a Bike (S0/S1/S5) |

GhostLab has no ambient life by design — it is the lab that is not
there, outside the timeline.

### District changes — 22, beyond `state_diffs.py`

Each names one district, its states, a kind (prop / lighting / crowd
/ signage / closure), a lighting mood, crowd density text, and a prop
label + centre + size for the later greybox pass. The validator
rejects any prop label already in `hub_levels.PROPS` or
`state_diffs.STATE_DIFFS`, so these are genuinely new. Coverage: every
state S0–S5 has at least one change, every district has at least
three. Highlights: the bodega shuttered in S0 (memorial flowers) vs
its OPEN sign lit in S1–S1b; chalk drawings on the saved block (S1a);
the Rivers billboard (S1b); sandbags at the ruined school (S2); the
vacant-lot fence where Josh's house was (S2a); curfew posters (S3);
the chalk FAR mark on the basement door (S3a); the burned lot with a
spider track (S4); bunting and kids' bikes (S5); WE REMEMBER graffiti
on the wall (S3); the sealed campus (S4); the reopened pier (S5).

### Companion conversations — 12

Same tuple shape as `collectibles.CONVERSATIONS`, so the merge is a
plain append. Dylan (seam alley S1, fractured Riverside S2, safe
house S3a), Charlie (protest line S3, checkpoint S3a, South lockdown
S4), Ava (bodega S1, closed pier S2, the wall S3), FAR leader
(basement S2, wall roof S3, restored Riverside S5). Each is 3 lines,
expires at its last available state, and goes in the Erased log when
a ripple kills it (`hub_erased_on_ripple()` — same rule as quests:
available in the state you leave, not available in the state you
land in). No conversation promises to save Ava or Isabella, and none
touches a fixed point — that is still Hunter's Q2, undecided.

### Collectibles — 8 new

- **5 hub Echoes** (Timeline Sight only, hub map): the Lucky Star
  menu from 2010 (S0), a tram ticket for the Elevated that never was
  (S2a), a protest poster never printed (S4), a photograph of the
  plaza with no wall (S3), a child's rusted bike (S2). Flags
  `echo_<id>`. The 12 Echoes in `collectibles.py` are untouched.
- **3 Josh field-note journals** (his own words, not Rivers' — Rivers'
  eight journals stay in `collectibles.py`): the bodega (ch. 7), the
  wall (ch. 12), the dog (ch. 7). Locked until their chapter. Flags
  `hub_journal_<id>`. The Ledger's ten-pages rule is untouched (one
  front page per state, still in `collectibles.py`).

### Sessions (pure, editor-console usable)

```python
from echo_kit import hub_life as HL
HL.ambient_npcs_in("S3")                  # who is out in martial law
HL.district_changes_for("S4", "Downtown")
HL.hub_conversations_for(gs)              # available right now
s = HL.open_hub_conversation("hl_conv_dylan_seam")
s.next_line()                             # ("Dylan", "...")
s.finish(gs)                              # records talked_hl_conv_dylan_seam
HL.find_hub_echo(gs, "hl_echo_menu_2010") # (ok, text or reason)
HL.read_hub_journal(gs, "hl_journal_bodega")
HL.hub_erased_on_ripple("S3", "S3a")     # ['hl_conv_charlie_protest', ...]
HL.register()                             # merge payload (below)
```

## Validation

```
python3 hub_life_validate.py            # from Content/Python/echo_kit/
python3 -m echo_kit.hub_life_validate   # from Content/Python/
hub_life: 26 ambient NPCs, 22 district changes, 12 conversations,
  8 collectibles (5 Echoes + 3 journals)
hub_life: districts Downtown, Harbor, Riverside, South;
  states covered S0, S1, S1a, S1b, S2, S2a, S3, S3a, S4, S5
hub_life_validate: PASSED (exit 0)
```

What the validator checks: counts (≥20 / ≥12 / ≥10 / ≥8); every NPC
has a valid district/kind/schedule/state, centre + waypoints inside
its district, a line, and behaviour keys that are a subset of its
states; every district change has a valid district/state/kind, a prop
centre inside its district, and a prop label new against
`hub_levels.PROPS` (parsed with ast — hub_levels imports unreal) and
`state_diffs`; every conversation has a valid companion/place/state/
expiry (expiry never before an available state), ≥2 lines, speakers
limited to the companion + Josh, no save-Ava/Isabella promise; every
collectible has a valid location/state, no duplicate ids anywhere, no
collision with `collectibles.py` ids, no banned brand (Budweiser /
Chicago Tribune / GTA / RDR / Dolphins), no real-person name
(Cai Lun / Lorenzo / Ryoma / Imhotep / Archimedes / Capone / Hitler /
Khan); district bounds agree with `hub_levels.DISTRICTS`; and the
sessions actually work (lines in order, talked-flag recorded,
state-gating, chapter locks, exact Erased lists, `register()`
idempotent).

Bugs the validator caught while building (all fixed, all mine):
1. `hub_erased_on_ripple` used `expires < destination` as the kill
   rule — wrong: a talk expiring *at* the destination state (e.g.
   `hl_conv_charlie_protest`, states S3, expires S3a) is still killed
   by the S3→S3a move. The rule is now: available in the state you
   leave, not available in the state you land in.
2. The stray dog was placed at (500, 1000) but labelled Riverside —
   that x is Downtown. Its district is now Downtown, matching
   `ambient.py`'s ENC_DOG corner.
3. The validator's own ast parser for `hub_levels.DISTRICTS` failed
   on `CEIL` (a name, not a literal) and on negative numbers
   (UnaryOp nodes). It now walks the nodes.

`mock_run.py hub` (read-only, not touched): 0 failures, 361 actors.
That count moved from the 226 recorded in §15 — the sibling
tranches' hub quest additions, not this sprint's; nothing here adds
actors, because no level builder was edited.

`echo_validate.py` was NOT run as a gate here: sibling tranches own
it right now and their in-progress work fails it. This sprint's
validator is standalone by design; the merge adds a `_hub_life`
section to echo_validate.py (step 5 below).

## Merge / wiring instructions (for the clean-tree merge)

`HL.register()` returns the payload and does NOT mutate any shared
module. The merge, once the sibling tranches land:

1. **`collectibles.py`** — append `HUB_CONVERSATIONS` to
   `CONVERSATIONS` (ids are `hl_conv_`-prefixed, no collision).
   Add `HUB_ECHOES` / `HUB_JOURNALS` as new lists (preferred — the
   base counts 12 Echoes / 8 journals stay pinned), or append to
   `ECHOES` / `JOURNALS` and update the validator pins to 17 / 11.
   Extend `validate_collectibles()` to cover the new lists, or call
   `hub_life_validate.validate_hub_life()` from it.
2. **`patrols.py`** — one patrol per ambient NPC with more than one
   waypoint, named `hub_<npc-slug>` (e.g. `hub_vendor`,
   `hub_stray_dog`), waypoints exactly as listed in
   `register()["patrol_waypoints"]`. NPCs with a single waypoint
   stand still. Existing patrol names (`hub_vendor`, `hub_busker`,
   `hub_far_contact`, `hub_printer`, `hub_commander`) are already
   taken by `ambient.py` — the new patrols need distinct names
   (suggest `hub_vendor_corner` is wrong; use the NPC id slug, e.g.
   `hub_hl_npc_vendor`, or rename on merge and update this file's
   note — do NOT silently reuse a sibling patrol name).
3. **`hub_levels.py`** — add the 22 `DISTRICT_CHANGES` props to
   `PROPS`, state-tagged with each change's `states` (labels are new
   — validator-checked). Add 26 NPC mannequins to `NPCS` at the
   ambient NPC centres (laptop step — mannequin meshes are
   placeholders until the MetaHuman pass).
4. **`quest_runtime.py`** (or a hub director hook) — offer
   `hub_conversations_for(gs)` alongside the collectibles
   conversations, and call `hub_erased_on_ripple()` on every ripple
   so expired talks land in the Erased log the way expired quests do.
5. **`echo_validate.py`** — add a `_hub_life` section calling
   `hub_life_validate.validate_hub_life()`; update the collectible
   pins if step 1 appended instead of adding lists.
6. **`menus.py`** — journal viewer: count the 3 hub journals
   (`hub_journal_<id>` flags) alongside Rivers' 8.
7. **Delete nothing.** `hub_life.py` stays the data owner; after the
   merge, `register()` can be retired or kept as the payload
   accessor — the plan doc for that pass decides.

## What still needs Hunter in Unreal (laptop)

- **The merge above** (steps 1–6) — a clean-tree edit, then
  `python3 hub_life_validate.py` + `python3 echo_validate.py` must
  both pass.
- **Greybox:** the 22 district-change props are data only (label /
  centre / size in `hub_life.py`); nobody has placed them in
  `L_Hub_Lakemont` yet. Same for the 26 NPC mannequins.
- **Patrols:** the waypoint data exists; the `patrols.py` specs and
  the in-editor patrol behaviour are not built.
- **Playtest in PIE:** walk the hub in S0, S1, S3, S4 and S5 and
  check the NPCs are where the data says, the talks open and expire
  on the ripple, and the Echoes appear only under Timeline Sight.
  No Unreal Editor run has happened for any of this — nothing here
  is an in-editor screenshot or a PIE result.
- **Dialogue widget:** hub conversations use the same console-pick
  pattern as the other directors (`D.choose(...)`); the clickable
  UMG widget is still a laptop Blueprint step.

## What this sprint did NOT do

- Did not edit any existing file (verified: `git status` shows only
  the two new Python files + this doc as new).
- Did not commit or push (no git auth on this VM, by design).
- Did not touch `echo_validate.py`, `COOPER_BUILD_NOTES.md`, any
  shared module, any `.uasset`, or any level builder.
- Did not decide anything open: T1_LOOK stays "night"; design-doc
  Q1–Q10 open; Miami High name, save-Ava/Isabella branching
  untouched; no new chapters, no new targets, no real people.
- Did not run `echo_validate.py` as a gate (sibling-owned right now)
  and did not fix any sibling failure in `mock_run.py` (none seen on
  the hub target — 0 failures).
- Did not build the Trials 2/3 detour states as playable content
  beyond what the data already says: S1a/S1b NPCs and changes exist
  as data for the built Trials 2/3 path (FULL_LADDER), and the
  validator covers all 10 states equally.
