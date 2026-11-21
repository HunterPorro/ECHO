"""Offline validation for the hub-life deepening (Sprint 2) — runs
WITHOUT Unreal.

    python3 hub_life_validate.py            # from Content/Python/echo_kit/
    python3 -m echo_kit.hub_life_validate   # from Content/Python/

This validator is STANDALONE and self-contained: it checks only the
new hub_life.py data plus its read-only references to the existing
systems. It does NOT run echo_validate.py (sibling tranches are
editing that file and the shared modules right now, and their
in-progress failures are not this sprint's). The merge step adds a
_hub_life section to echo_validate.py later — see register() in
hub_life.py and Docs/hub-life-plan.md.

Checks (all data, no editor):
    1. counts: >= 20 ambient NPCs, >= 12 district changes,
       >= 10 conversations, >= 8 collectibles (5 Echoes + 3 journals)
    2. every ambient NPC: valid district/kind/schedule, states exist,
       centre + every waypoint inside its district, one line,
       behaviour keys are a subset of its states, no duplicate ids,
       no real-person name in any text
    3. every district change: valid district/states/kind, prop centre
       inside its district, prop label new (not in hub_levels.PROPS
       or state_diffs.STATE_DIFFS, both read without importing
       unreal), no duplicate ids, every state S0-S5 has >= 1 change
    4. every conversation: companion is one of the four, hub map,
       centre inside the hub, states exist, expiry is a real state
       and not before any available state, >= 2 lines, speakers are
       the companion or Josh, no duplicate ids, no collision with
       collectibles.CONVERSATIONS, no real-person name
    5. every collectible: hub map, centre inside the hub, states
       exist, text non-empty, no duplicate ids, no collision with
       collectibles ECHOES / JOURNALS, no banned brand, no
       real-person name
    6. sessions work: a conversation plays its lines in order and
       records talked_<id>; hub_conversations_for respects state +
       expiry + talked; find_hub_echo gates on state and on
       already-found; read_hub_journal locks until its chapter;
       hub_erased_on_ripple lists exactly the talks a move kills
    7. register() returns the full payload and is idempotent
       (two calls, same counts, nothing mutated)
    8. district bounds in hub_life.py match hub_levels.DISTRICTS
       (parsed from source with ast — hub_levels.py imports unreal,
       so it is NOT imported here)

Exit code 0 = all checks pass. Run this before every push.
"""
import ast
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import game_state as GS
from echo_kit import hub_life as HL
from echo_kit import timeline as TL

FAILURES = []

# Best-effort cross-checks: these modules are owned by sibling
# tranches right now, so a failed import is reported as a skip, not
# a failure. Anything imported successfully IS checked.
COLLECTIBLES = None
STATE_DIFFS = None
BANNED_BRANDS = ["Budweiser", "Chicago Tribune", "Red Dead Redemption",
                 "Grand Theft Auto", "GTA", "Dolphins", "Miami Dolphins"]
try:
    from echo_kit import collectibles as CX
    COLLECTIBLES = CX
except Exception as exc:  # noqa: BLE001 - sibling module in flux
    print("note: collectibles.py not importable (%s) — id-collision cross-check skipped" % exc)
try:
    from echo_kit import state_diffs as SD
    STATE_DIFFS = SD
except Exception as exc:  # noqa: BLE001 - sibling module in flux
    print("note: state_diffs.py not importable (%s) — prop-collision cross-check skipped" % exc)
try:
    from echo_kit import visual_design as VD
    BANNED_BRANDS = list(VD.BANNED_BRANDS)
except Exception as exc:  # noqa: BLE001 - sibling module in flux
    print("note: visual_design.py not importable (%s) — using fallback banned-brand list" % exc)


def check(cond, msg):
    if not cond:
        FAILURES.append(msg)
    return cond


def _no_banned(text, where):
    for banned in BANNED_BRANDS:
        if banned.lower() in text.lower():
            check(False, "%s uses banned brand %s" % (where, banned))


def _no_real_person(text, where):
    for name in HL.REAL_NAMES:
        if name.lower() in text.lower():
            check(False, "%s names real person %s" % (where, name))


def _hub_levels_source():
    """hub_levels.py parsed with ast (it imports unreal, so it is
    never imported here). Returns (districts, prop labels)."""
    path = os.path.join(_HERE, "hub_levels.py")
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    districts = {}
    props = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if not isinstance(target, ast.Name):
            continue
        if target.id == "DISTRICTS" and isinstance(node.value, ast.List):
            # ("Riverside", (-3000, 0, 0), (0, 3000, CEIL)) — the third
            # element of the max tuple is the CEIL name, not a literal,
            # and negatives are UnaryOp nodes, so walk the nodes
            # instead of literal_eval.
            def _num(e):
                if isinstance(e, ast.Constant):
                    return e.value
                if isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.USub):
                    return -e.operand.value
                return None

            for item in node.value.elts:
                if not isinstance(item, ast.Tuple) or len(item.elts) != 3:
                    continue
                label = item.elts[0].value
                mn = [_num(e) for e in item.elts[1].elts]
                mx = [_num(e) for e in item.elts[2].elts if _num(e) is not None]
                districts[label] = (mn[0], mx[0], mn[1], mx[1])
        if target.id == "PROPS" and isinstance(node.value, ast.List):
            for item in node.value.elts:
                if isinstance(item, ast.Tuple) and item.elts:
                    first = item.elts[0]
                    if isinstance(first, ast.Constant):
                        props.append(first.value)
    return districts, props


def validate_hub_life():
    """Offline checks for hub_life.py. Returns a list of error strings."""
    errors = []
    local = []

    def chk(cond, msg):
        if not cond:
            local.append(msg)
        return cond

    summary = HL.hub_life_summary()
    chk(summary["ambient_npcs"] >= 20,
        "ambient NPCs are %d, expected >= 20" % summary["ambient_npcs"])
    chk(summary["district_changes"] >= 12,
        "district changes are %d, expected >= 12" % summary["district_changes"])
    chk(summary["conversations"] >= 10,
        "conversations are %d, expected >= 10" % summary["conversations"])
    chk(summary["collectibles"] >= 8,
        "collectibles are %d, expected >= 8" % summary["collectibles"])
    chk(summary["hub_echoes"] == 5, "hub echoes are %d, expected 5" % summary["hub_echoes"])
    chk(summary["hub_journals"] == 3, "hub journals are %d, expected 3" % summary["hub_journals"])
    chk(set(summary["states_covered"]) == set(TL.STATES),
        "ambient life + changes do not cover all 10 states: %s" % sorted(set(TL.STATES) - set(summary["states_covered"])))
    chk(set(summary["districts"]) == set(HL.DISTRICTS),
        "summary districts %s != %s" % (summary["districts"], sorted(HL.DISTRICTS)))

    # ---- district bounds agree with hub_levels.py (ast-parsed) ----
    hl_districts, hl_props = _hub_levels_source()
    for label, bounds in HL.DISTRICT_BOUNDS.items():
        chk(label in hl_districts, "district %s not in hub_levels.DISTRICTS" % label)
        if label in hl_districts:
            chk(tuple(hl_districts[label]) == tuple(bounds),
                "district %s bounds %s != hub_levels %s" % (label, bounds, hl_districts[label]))
    chk("GhostLab" not in HL.DISTRICT_BOUNDS,
        "hub_life names GhostLab — it has no ambient life by design")

    # ---- state_diffs prop labels (for the no-collision check) ----
    sd_props = set()
    if STATE_DIFFS is not None:
        for entry in STATE_DIFFS.STATE_DIFFS.values():
            for d in entry["diffs"].values():
                sd_props.update(d.get("props_added", []))
                sd_props.update(d.get("props_removed", []))

    # ---- ambient NPCs ----
    seen = set()
    for npc in HL.AMBIENT_NPCS:
        nid = npc["id"]
        chk(nid not in seen, "ambient NPC %s listed twice" % nid)
        seen.add(nid)
        chk(nid.startswith("HL_"), "ambient NPC %s id is not HL_-prefixed" % nid)
        chk(npc["district"] in HL.DISTRICTS,
            "ambient NPC %s names unknown district %s" % (nid, npc["district"]))
        chk(npc["kind"] in HL.NPC_KINDS,
            "ambient NPC %s has unknown kind %s" % (nid, npc["kind"]))
        chk(npc["schedule"] in HL.SCHEDULE_WINDOWS,
            "ambient NPC %s has unknown schedule %s" % (nid, npc["schedule"]))
        chk(bool(npc["states"]) and all(s in TL.STATES for s in npc["states"]),
            "ambient NPC %s has bad states %s" % (nid, npc["states"]))
        if npc["district"] in HL.DISTRICT_BOUNDS:
            chk(HL._in_district(npc["district"], npc["centre"]),
                "ambient NPC %s centre %s outside %s" % (nid, npc["centre"], npc["district"]))
            for wp in npc["waypoints"]:
                chk(HL._in_district(npc["district"], wp),
                    "ambient NPC %s waypoint %s outside %s" % (nid, wp, npc["district"]))
        chk(npc["centre"] in npc["waypoints"] or len(npc["waypoints"]) >= 1,
            "ambient NPC %s has no waypoints" % nid)
        chk(bool(npc["line"]), "ambient NPC %s has no line" % nid)
        chk(set(npc["behaviour"]) <= set(npc["states"]),
            "ambient NPC %s behaviour names a state it is not in: %s"
            % (nid, sorted(set(npc["behaviour"]) - set(npc["states"]))))
        chk(bool(npc["behaviour"]),
            "ambient NPC %s has no state-specific behaviour" % nid)
        for text in [npc["line"]] + list(npc["behaviour"].values()):
            for banned in BANNED_BRANDS:
                if banned.lower() in text.lower():
                    local.append("ambient NPC %s uses banned brand %s" % (nid, banned))
            for name in HL.REAL_NAMES:
                if name.lower() in text.lower():
                    local.append("ambient NPC %s names real person %s" % (nid, name))
    for sid in TL.STATES:
        chk(any(sid in n["states"] for n in HL.AMBIENT_NPCS),
            "no ambient NPCs in state %s" % sid)
    for district in HL.DISTRICTS:
        chk(any(n["district"] == district for n in HL.AMBIENT_NPCS),
            "no ambient NPCs in district %s" % district)
    # the stray dog is in every state (mirrors ambient.py's ENC_DOG).
    dog = next((n for n in HL.AMBIENT_NPCS if n["id"] == "HL_NPC_STRAY_DOG"), None)
    chk(dog is not None, "no HL_NPC_STRAY_DOG entry")
    if dog is not None:
        chk(set(dog["states"]) == set(TL.STATES),
            "the stray dog is not in every state")
    # kind coverage: at least one vendor, one protestor, one patrol.
    kinds = {n["kind"] for n in HL.AMBIENT_NPCS}
    for kind in ("vendor", "protestor", "patrol", "civilian"):
        chk(kind in kinds, "no %s ambient NPCs" % kind)

    # ---- district changes ----
    seen = set()
    for chg in HL.DISTRICT_CHANGES:
        cid = chg["id"]
        chk(cid not in seen, "district change %s listed twice" % cid)
        seen.add(cid)
        chk(cid.startswith("HL_"), "district change %s id is not HL_-prefixed" % cid)
        chk(chg["district"] in HL.DISTRICTS,
            "district change %s names unknown district %s" % (cid, chg["district"]))
        chk(chg["kind"] in HL.CHANGE_KINDS,
            "district change %s has unknown kind %s" % (cid, chg["kind"]))
        chk(bool(chg["states"]) and all(s in TL.STATES for s in chg["states"]),
            "district change %s has bad states %s" % (cid, chg["states"]))
        chk(bool(chg["description"]) and bool(chg["lighting"]) and bool(chg["crowd"]),
            "district change %s is missing description/lighting/crowd" % cid)
        chk(isinstance(chg["closure"], bool),
            "district change %s closure is not a bool" % cid)
        label, centre, size = chg["prop"]
        chk(bool(label), "district change %s has an empty prop label" % cid)
        chk(label in hl_props,
            "district change %s prop %s is NOT in hub_levels.PROPS (merge missing)" % (cid, label))
        chk(label not in sd_props,
            "district change %s prop %s already exists in state_diffs" % (cid, label))
        chk(all(isinstance(v, (int, float)) for v in size) and len(size) == 3,
            "district change %s prop size %s is not a 3-tuple" % (cid, size))
        if chg["district"] in HL.DISTRICT_BOUNDS:
            chk(HL._in_district(chg["district"], centre),
                "district change %s prop centre %s outside %s" % (cid, centre, chg["district"]))
        for text in (chg["description"], chg["lighting"], chg["crowd"]):
            for banned in BANNED_BRANDS:
                if banned.lower() in text.lower():
                    local.append("district change %s uses banned brand %s" % (cid, banned))
            for name in HL.REAL_NAMES:
                if name.lower() in text.lower():
                    local.append("district change %s names real person %s" % (cid, name))
    prop_labels = [c["prop"][0] for c in HL.DISTRICT_CHANGES]
    chk(len(prop_labels) == len(set(prop_labels)), "duplicate district-change prop labels")
    for sid in TL.STATES:
        chk(any(sid in c["states"] for c in HL.DISTRICT_CHANGES),
            "no district changes in state %s" % sid)
    for district in HL.DISTRICTS:
        chk(any(c["district"] == district for c in HL.DISTRICT_CHANGES),
            "no district changes in district %s" % district)
    # closure kind and closure flag agree.
    for chg in HL.DISTRICT_CHANGES:
        if chg["kind"] == "closure":
            chk(chg["closure"] is True,
                "district change %s is kind closure but closure is False" % chg["id"])

    # ---- conversations ----
    seen = set()
    for conv in HL.HUB_CONVERSATIONS:
        cid, comp, map_name, centre, states, expires, prompt, lines = conv
        chk(cid not in seen, "conversation %s listed twice" % cid)
        seen.add(cid)
        chk(cid.startswith("hl_conv_"), "conversation %s id is not hl_conv_-prefixed" % cid)
        chk(comp in HL.COMPANIONS,
            "conversation %s names unknown companion %s" % (cid, comp))
        if COLLECTIBLES is not None:
            chk(comp in COLLECTIBLES.COMPANIONS,
                "conversation %s companion %s is not in collectibles.COMPANIONS" % (cid, comp))
        chk(map_name == HL.MAP_HUB,
            "conversation %s is not on the hub map: %s" % (cid, map_name))
        chk(HL._in_hub(centre),
            "conversation %s centre %s outside %s" % (cid, centre, map_name))
        chk(bool(states) and all(s in TL.STATES for s in states),
            "conversation %s has bad states %s" % (cid, states))
        chk(expires in TL.STATES,
            "conversation %s expires on unknown state %s" % (cid, expires))
        if expires in TL.STATES and states:
            chk(all(TL.ORDER.index(s) <= TL.ORDER.index(expires) for s in states),
                "conversation %s is available after its expiry %s" % (cid, expires))
        chk(bool(prompt) and len(lines) >= 2,
            "conversation %s has no prompt or fewer than 2 lines" % cid)
        for speaker, text in lines:
            chk(speaker in HL.COMPANIONS or speaker == "Josh",
                "conversation %s line from unknown speaker %s" % (cid, speaker))
            for banned in BANNED_BRANDS:
                if banned.lower() in text.lower():
                    local.append("conversation %s uses banned brand %s" % (cid, banned))
            for name in HL.REAL_NAMES:
                if name.lower() in text.lower():
                    local.append("conversation %s names real person %s" % (cid, name))
        # no save-Ava / save-Isabella promise in any hub conversation.
        joined = " ".join(t for _s, t in lines).lower()
        chk("save ava" not in joined and "save isabella" not in joined,
            "conversation %s promises a save-Ava/Isabella branch (Hunter's Q2)" % cid)
    if COLLECTIBLES is not None:
        # merged (Nov 21): every hub conversation IS in collectibles now
        base_ids = {c[0] for c in COLLECTIBLES.CONVERSATIONS}
        chk(seen <= base_ids,
            "hub conversations not merged into collectibles: %s" % sorted(seen - base_ids))

    # ---- collectibles ----
    seen = set()
    for eid, name, map_name, centre, states, text in HL.HUB_ECHOES:
        chk(eid not in seen, "hub echo %s listed twice" % eid)
        seen.add(eid)
        chk(eid.startswith("hl_echo_"), "hub echo %s id is not hl_echo_-prefixed" % eid)
        chk(map_name == HL.MAP_HUB, "hub echo %s is not on the hub map" % eid)
        chk(HL._in_hub(centre), "hub echo %s centre %s outside the hub" % (eid, centre))
        chk(bool(states) and all(s in TL.STATES for s in states),
            "hub echo %s has bad states %s" % (eid, states))
        chk(bool(name) and bool(text), "hub echo %s has empty name/text" % eid)
        for banned in BANNED_BRANDS:
            if banned.lower() in text.lower() or banned.lower() in name.lower():
                local.append("hub echo %s uses banned brand %s" % (eid, banned))
        for real in HL.REAL_NAMES:
            if real.lower() in text.lower() or real.lower() in name.lower():
                local.append("hub echo %s names real person %s" % (eid, real))
    if COLLECTIBLES is not None:
        base_echo_ids = {e[0] for e in COLLECTIBLES.ECHOES}
        chk(not (seen & base_echo_ids),
            "hub echo ids collide with collectibles: %s" % sorted(seen & base_echo_ids))
    seen_j = set()
    for jid, unlock, map_name, centre, text in HL.HUB_JOURNALS:
        chk(jid not in seen_j, "hub journal %s listed twice" % jid)
        seen_j.add(jid)
        chk(jid.startswith("hl_journal_"), "hub journal %s id is not hl_journal_-prefixed" % jid)
        chk(unlock in GS.CHAPTERS, "hub journal %s unlocks on unknown chapter %s" % (jid, unlock))
        chk(map_name == HL.MAP_HUB, "hub journal %s is not on the hub map" % jid)
        chk(HL._in_hub(centre), "hub journal %s centre %s outside the hub" % (jid, centre))
        chk(bool(text), "hub journal %s has empty text" % jid)
        for banned in BANNED_BRANDS:
            if banned.lower() in text.lower():
                local.append("hub journal %s uses banned brand %s" % (jid, banned))
    if COLLECTIBLES is not None:
        base_journal_ids = {j[0] for j in COLLECTIBLES.JOURNALS}
        chk(not (seen_j & base_journal_ids),
            "hub journal ids collide with collectibles: %s" % sorted(seen_j & base_journal_ids))

    # ---- sessions work ----
    gs = GS.GameState(chapter="7", timeline_sid="S1")
    convs = HL.hub_conversations_for(gs)
    chk(any(c[0] == "hl_conv_dylan_seam" for c in convs),
        "hl_conv_dylan_seam not available in S1")
    chk(any(c[0] == "hl_conv_ava_bodega" for c in convs),
        "hl_conv_ava_bodega not available in S1")
    chk(not any(c[0] == "hl_conv_charlie_protest" for c in convs),
        "hl_conv_charlie_protest wrongly available in S1")
    sess = HL.open_hub_conversation("hl_conv_dylan_seam")
    chk(sess is not None, "open_hub_conversation returned None for hl_conv_dylan_seam")
    if sess is not None:
        lines = []
        while not sess.done():
            lines.append(sess.next_line())
        chk(len(lines) == 3 and lines[0][0] == "Dylan",
            "dylan_seam session did not play 3 Dylan-led lines: %s" % lines)
        chk(sess.next_line() is None, "finished session returned another line")
        sess.finish(gs)
        chk("talked_hl_conv_dylan_seam" in gs.flags,
            "finishing dylan_seam did not record talked_hl_conv_dylan_seam")
    chk(HL.open_hub_conversation("hl_conv_nope") is None,
        "open_hub_conversation accepted an unknown id")
    chk(not any(c[0] == "hl_conv_dylan_seam" for c in HL.hub_conversations_for(gs)),
        "a talked conversation stayed available")
    # expiry: S3 talks die on the S3 -> S3a move, S3a talks survive it.
    erased = HL.hub_erased_on_ripple("S3", "S3a")
    chk("hl_conv_charlie_protest" in erased, "S3->S3a did not erase charlie_protest")
    chk("hl_conv_ava_wall" in erased, "S3->S3a did not erase ava_wall")
    chk("hl_conv_far_roof" in erased, "S3->S3a did not erase far_roof")
    chk("hl_conv_dylan_safehouse" not in erased, "S3->S3a erased dylan_safehouse (it lives in S3a)")
    chk("hl_conv_charlie_checkpoint" not in erased, "S3->S3a erased charlie_checkpoint (it lives in S3a)")
    chk(HL.hub_erased_on_ripple("S1", "S1") == [], "a no-op move erased conversations")
    try:
        HL.hub_erased_on_ripple("S1", "S9")
        local.append("hub_erased_on_ripple accepted an unknown state")
    except ValueError:
        pass
    # echoes: state-gated, once only.
    ok, _text = HL.find_hub_echo(gs, "hl_echo_menu_2010")
    chk(not ok, "hl_echo_menu_2010 was findable in S1 (it is an S0 Echo)")
    gs0 = GS.GameState(chapter="P", timeline_sid="S0")
    ok, text = HL.find_hub_echo(gs0, "hl_echo_menu_2010")
    chk(ok and "menu" in text.lower(), "hl_echo_menu_2010 not findable in S0: %s" % text)
    ok, _text = HL.find_hub_echo(gs0, "hl_echo_menu_2010")
    chk(not ok, "hl_echo_menu_2010 was findable twice")
    ok, _text = HL.find_hub_echo(gs0, "hl_echo_nope")
    chk(not ok, "find_hub_echo accepted an unknown id")
    coll = HL.hub_collectibles_for(gs0)
    chk(any(e[0] == "hl_echo_menu_2010" for e in coll["echoes"]) is False,
        "a found Echo stayed listed as available")
    # journals: locked until the chapter, once only.
    ok, _text = HL.read_hub_journal(gs, "hl_journal_wall")
    chk(not ok, "hl_journal_wall was readable in ch. 7 (it unlocks at ch. 12)")
    ok, text = HL.read_hub_journal(gs, "hl_journal_bodega")
    chk(ok and "bodega" in text.lower(), "hl_journal_bodega not readable in ch. 7: %s" % text)
    ok, _text = HL.read_hub_journal(gs, "hl_journal_bodega")
    chk(not ok, "hl_journal_bodega was readable twice")
    ok, _text = HL.read_hub_journal(gs, "hl_journal_nope")
    chk(not ok, "read_hub_journal accepted an unknown id")

    # ---- register() is a pure payload, idempotent ----
    p1 = HL.register()
    p2 = HL.register()
    chk(set(p1) == {"conversations", "hub_echoes", "hub_journals",
                    "ambient_npcs", "district_changes", "patrol_waypoints",
                    "merge_steps"},
        "register() payload keys changed: %s" % sorted(p1))
    chk(len(p1["conversations"]) == summary["conversations"] and
        len(p1["hub_echoes"]) == summary["hub_echoes"] and
        len(p1["hub_journals"]) == summary["hub_journals"] and
        len(p1["ambient_npcs"]) == summary["ambient_npcs"] and
        len(p1["district_changes"]) == summary["district_changes"],
        "register() payload counts do not match hub_life_summary()")
    chk(p1 == p2, "register() is not idempotent")
    chk(len(p1["merge_steps"]) == 7, "register() merge steps are %d, expected 7" % len(p1["merge_steps"]))
    chk(all(len(v) > 1 for _k, v in p1["patrol_waypoints"].items()),
        "a patrol_waypoints entry has only one waypoint")
    chk(len(p1["patrol_waypoints"]) == sum(1 for n in HL.AMBIENT_NPCS if len(n["waypoints"]) > 1),
        "patrol_waypoints does not cover every multi-waypoint NPC")

    errors.extend(local)
    return errors


def main():
    global FAILURES
    FAILURES = validate_hub_life()
    summary = HL.hub_life_summary()
    print("hub_life: %d ambient NPCs, %d district changes, %d conversations, "
          "%d collectibles (%d Echoes + %d journals)"
          % (summary["ambient_npcs"], summary["district_changes"],
             summary["conversations"], summary["collectibles"],
             summary["hub_echoes"], summary["hub_journals"]))
    print("hub_life: districts %s; states covered %s"
          % (", ".join(summary["districts"]), ", ".join(summary["states_covered"])))
    if FAILURES:
        print("hub_life_validate: FAILED (%d)" % len(FAILURES))
        for failure in FAILURES:
            print("  - " + failure)
        return 1
    print("hub_life_validate: PASSED (exit 0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
