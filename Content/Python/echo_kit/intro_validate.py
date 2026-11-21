"""Offline validation for the intro data + levels - runs WITHOUT Unreal.

    python3 intro_validate.py            # from Content/Python/echo_kit/
    python3 -m echo_kit.intro_validate   # from Content/Python/

Checks (all data, no editor):
    1. every beat's trigger exists, names the beat, and sits inside its map
    2. every checkpoint, mark and route waypoint sits inside its map bounds
    3. every free (lore / collectible) trigger sits inside some intro map
    4. dialogue / checklist keys referenced by triggers actually exist
    5. intro_levels.py rooms / props / lights / NPCs sit inside their map bounds
       (parsed from source with ast - intro_levels.py imports unreal, so it
       is NOT imported here)
    6. timeline states + quests are consistent (all quest states exist,
       FAR trust gate for S3a is reachable)

Exit code 0 = all checks pass. Run this before every push.
"""
import ast
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

import intro_beats as IB
import timeline as TL
import quests as Q

FAILURES = []


def check(cond, msg):
    if not cond:
        FAILURES.append(msg)
    return cond


def inside(pt, bounds, name):
    mnx, mxx, mny, mxy, _z = bounds
    ok = mnx <= pt[0] <= mxx and mny <= pt[1] <= mxy
    check(ok, "%s %s is outside bounds %s" % (name, pt, bounds))
    return ok


NAMES = {"MAP_HOME": IB.MAP_HOME, "MAP_FUNERAL": IB.MAP_FUNERAL,
         "MAP_KILLERS": IB.MAP_KILLERS, "MAP_LAB": IB.MAP_LAB,
         "CEIL": 340.0, "WALL": 20.0}


def _eval(node):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        return NAMES[node.id]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_eval(node.operand)
    if isinstance(node, (ast.List, ast.Tuple)):
        return tuple(_eval(e) for e in node.elts)
    if isinstance(node, ast.Dict):
        return {_eval(k): _eval(v) for k, v in zip(node.keys, node.values)}
    raise ValueError("cannot evaluate %r" % (node,))


def _levels_literals():
    with open(os.path.join(_HERE, "intro_levels.py"), encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id in ("ROOMS", "PROPS", "LIGHTS", "NPCS"):
                out[node.targets[0].id] = _eval(node.value)
    return out


def main():
    maps = set(IB.MAP_BOUNDS)
    # 1. beats -> triggers
    for b in IB.BEATS:
        check(b["map"] in maps, "beat %s: unknown map %s" % (b["id"], b["map"]))
        t = IB.TRIGGERS.get(b["trigger"])
        check(t is not None, "beat %s: trigger %s missing" % (b["id"], b["trigger"]))
        if t is None:
            continue
        check(t[3] == b["id"], "trigger %s names beat %s, used by %s" % (b["trigger"], t[3], b["id"]))
        inside(t[1], IB.MAP_BOUNDS[b["map"]], "trigger %s (beat %s)" % (b["trigger"], b["id"]))
        # 2. checkpoints
        inside(b["checkpoint"], IB.MAP_BOUNDS[b["map"]], "checkpoint %s" % b["id"])
        for name, pos in b.get("companions", {}).items():
            inside(pos, IB.MAP_BOUNDS[b["map"]], "companion %s in %s" % (name, b["id"]))
    # 2b. marks + routes
    for m, marks in IB.MARKS.items():
        for name, pos in marks.items():
            inside(pos, IB.MAP_BOUNDS[m], "mark %s.%s" % (m, name))
    for m, route in IB.ROUTES.items():
        for i, pt in enumerate(route):
            inside((pt[0], pt[1], 0), IB.MAP_BOUNDS[m], "route %s[%d]" % (m, i))
    # 3. free triggers
    for tid, t in IB.TRIGGERS.items():
        if t[3] is not None:
            continue
        kind = t[0]
        check(kind in ("lore", "collectible"), "free trigger %s: kind %s" % (tid, kind))
        hits = [m for m, b in IB.MAP_BOUNDS.items() if m != IB.MAP_GALA
                and b[0] <= t[1][0] <= b[1] and b[2] <= t[1][1] <= b[3]]
        check(len(hits) >= 1, "free trigger %s is inside no intro map" % tid)
    # 4. dialogue / checklist references
    for tid, t in IB.TRIGGERS.items():
        extra = t[5] or {}
        if t[0] == "dialogue" and t[3]:
            check(t[3] in IB.DIALOGUE, "dialogue trigger %s: no DIALOGUE for beat %s" % (tid, t[3]))
        if "checklist" in extra:
            check(extra["checklist"] in IB.CHECKLISTS,
                  "trigger %s: unknown checklist %s" % (tid, extra["checklist"]))
        if "hold" in extra:
            check(extra["hold"] in ("speech", "reveal", "put_down", "shoot", "tear", "heels"),
                  "trigger %s: unknown hold %s" % (tid, extra["hold"]))
    # 5. intro_levels geometry inside bounds
    lv = _levels_literals()
    for m, rooms in lv.get("ROOMS", {}).items():
        for label, mn, mx in rooms:
            inside(mn, IB.MAP_BOUNDS[m], "room %s.%s min" % (m, label))
            inside(mx, IB.MAP_BOUNDS[m], "room %s.%s max" % (m, label))
    for m, props in lv.get("PROPS", {}).items():
        for label, centre, _size, _room in props:
            inside(centre, IB.MAP_BOUNDS[m], "prop %s.%s" % (m, label))
    for m, lights in lv.get("LIGHTS", {}).items():
        for label, loc, _k, _i, _r in lights:
            inside(loc, IB.MAP_BOUNDS[m], "light %s.%s" % (m, label))
    for m, npcs in lv.get("NPCS", {}).items():
        for name, loc, _yaw in npcs:
            inside(loc, IB.MAP_BOUNDS[m], "npc %s.%s" % (m, name))
    # 6. timeline + quests
    for q in Q.QUESTS:
        for sid in q["available_in"]:
            check(sid in TL.STATES, "quest %s: unknown state %s" % (q["id"], sid))
    trust = Q.far_trust([q["id"] for q in Q.QUESTS if q["chain"] in ("FAR", "Side Labs")])
    check(trust >= Q.FAR_TRUST_FOR_S3A,
          "FAR trust gate unreachable: max trust %d < %d" % (trust, Q.FAR_TRUST_FOR_S3A))
    for a in TL.ORDER:
        for b in TL.ORDER:
            Q.quests_erased_when_moving(a, b)  # must not raise
    print("intro validation: %d beats, %d triggers, %d quests, %d timeline states"
          % (len(IB.BEATS), len(IB.TRIGGERS), len(Q.QUESTS), len(TL.STATES)))
    if FAILURES:
        print("FAILED (%d):" % len(FAILURES))
        for f in FAILURES:
            print("  - " + f)
        return 1
    print("OK - all intro checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
