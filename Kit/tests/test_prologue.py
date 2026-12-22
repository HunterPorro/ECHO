"""Offline tests for the playable Prologue: the pure logic, and a full scripted playthrough of the director
(prologue_runtime) against a fake world - walk the carpet, follow the assistant, talk to Isabella, give the
speech, watch the reveal - with the engine calls stubbed. How it looks and feels is for the editor."""
import os
import sys
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import mock_run  # noqa: E402  (also puts Content/Python on sys.path)

if "unreal" not in sys.modules:
    sys.modules["unreal"] = mock_run.make_unreal()
import echo_kit.settings as S  # noqa: E402
import echo_kit.prologue_beats as PB  # noqa: E402
import echo_kit.prologue_runtime as PR  # noqa: E402
import echo_kit.trial1_runtime as TR  # noqa: E402


class Pure(unittest.TestCase):
    def test_walk_along(self):
        pts = [(0, 0), (300, 0), (300, 400)]
        self.assertEqual(PB.walk_along(pts, 0), (0, 0, 0, False))
        x, y, i, fin = PB.walk_along(pts, 450)
        self.assertEqual((round(x), round(y), i, fin), (300, 150, 1, False))
        self.assertEqual(PB.walk_along(pts, 10000), (300, 400, 2, True))
        self.assertAlmostEqual(PB.path_length(pts), 700.0)

    def test_assistant_waits_for_you(self):
        start = PB.ASSISTANT_PATH[0]
        self.assertGreater(PR.assistant_step(0.0, start, 0.1), 0.0)
        self.assertEqual(PR.assistant_step(0.0, (start[0] - 2000, start[1]), 0.1), 0.0)
        end = PB.path_length(PB.ASSISTANT_PATH)
        self.assertEqual(PR.assistant_step(end, PB.ASSISTANT_PATH[-1], 0.1), end)

    def test_speech_moves_the_crowd(self):
        lo = PR.speech_score([min(range(len(o)), key=lambda i: o[i][2]) for _p, o, _d in PB.SPEECH])
        hi = PR.speech_score([max(range(len(o)), key=lambda i: o[i][2]) for _p, o, _d in PB.SPEECH])
        self.assertLess(lo, hi)
        self.assertNotEqual(PB.crowd_reaction(lo), PB.crowd_reaction(hi))

    def test_isabella_insists_either_way(self):
        for i in range(2):
            lines = PR.conversation_script("isabella", i)
            self.assertTrue(any("Stay." in ln for ln in lines))

    def test_schedules_are_ordered(self):
        for sched in (PB.AFTER_REVEAL,):
            ts = [t for t, _ in sched]
            self.assertEqual(ts, sorted(ts))
        self.assertLess(PB.AFTER_REVEAL[-1][0], PB.END_SECONDS)
        idx = [i for i, _ in PB.ASSISTANT_LINES]
        self.assertEqual(idx, sorted(idx))
        self.assertLess(idx[-1], len(PB.ASSISTANT_PATH))

    def test_side_talks_are_beside_the_route_not_on_it(self):
        ids = [t["id"] for t in PB.SIDE_TALKS]
        self.assertEqual(len(ids), len(set(ids)))
        length = PB.path_length(PB.ASSISTANT_PATH)
        for t in PB.SIDE_TALKS:
            _p, options, default = t["choice"]
            self.assertTrue(0 <= default < len(options) <= 2)
            for i in range(int(length / 50) + 1):      # following the assistant never starts one by itself
                x, y, _i, _f = PB.walk_along(PB.ASSISTANT_PATH, i * 50.0)
                self.assertIsNone(PR.nearest_side_talk((x, y), ()), (t["id"], x, y))

    def test_beats_wired(self):
        for b in PB.BEATS:
            self.assertIn(b["trigger"], PB.TRIGGERS)
            self.assertEqual(PB.TRIGGERS[b["trigger"]][3], b["id"])
        for _p, options, default in PB.SPEECH:
            self.assertTrue(0 <= default < len(options) <= 2)

    def test_assistant_ends_beside_isabella(self):
        ex, ey = PB.ASSISTANT_PATH[-1]
        c = PB.TRIGGERS["P_Isabella"][1]
        self.assertLess(((ex - c[0]) ** 2 + (ey - c[1]) ** 2) ** 0.5, 600)


# ---------------------------------------------------------------------------- a scripted playthrough
class _Vec:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z


class _Pawn:
    def __init__(self):
        self.loc = (-2200.0, 0.0, PB.CAPSULE_Z)

    def get_actor_location(self):
        return _Vec(*self.loc)


class Playthrough(unittest.TestCase):
    def setUp(self):
        self.clock = [1000.0]
        self.said = []
        self.opened = []
        self.pawn = _Pawn()
        self.world = object()
        fake_time = types.SimpleNamespace(time=lambda: self.clock[0])
        self.saved = {
            (PR, "time"): PR.time, (PR, "_world"): PR._world, (PR, "_key_down"): PR._key_down,
            (PR, "_open_chapter1"): PR._open_chapter1, (PR, "_unveiling_player"): PR._unveiling_player,
            (PR, "_dress_pawn"): PR._dress_pawn, (PR, "_freeze"): PR._freeze,
            (TR, "_pawn"): TR._pawn, (TR, "_say"): TR._say, (TR, "_tagged"): TR._tagged,
            (TR, "_show"): TR._show, (TR, "_teleport"): TR._teleport, (TR, "_place"): TR._place,
        }
        PR.time = fake_time
        PR._world = lambda: self.world
        PR._key_down = lambda w, names: False
        PR._open_chapter1 = lambda w: self.opened.append(True)
        PR._unveiling_player = lambda w: None
        PR._dress_pawn = lambda p: None
        PR._freeze = lambda w, f: None
        TR._pawn = lambda w: self.pawn
        TR._say = lambda w, text, *a, **k: self.said.append(text)
        TR._tagged = lambda w, tag: []
        TR._show = lambda *a, **k: None
        TR._place = lambda *a, **k: None

        def teleport(w, pawn, xyzyaw):
            pawn.loc = (xyzyaw[0], xyzyaw[1], xyzyaw[2] + PB.CAPSULE_Z)
        TR._teleport = teleport
        TR.STATE.setdefault("msgs", {})
        PR.STATE.update({"world": None, "errors": 0})

    def tearDown(self):
        for (mod, name), val in self.saved.items():
            setattr(mod, name, val)
        PR.STATE["world"] = None

    def run_for(self, seconds, step=0.1, move_to=None, speed=500.0):
        t = 0.0
        while t < seconds:
            if move_to is not None:
                x, y, z = self.pawn.loc
                dx, dy = move_to[0] - x, move_to[1] - y
                d = (dx * dx + dy * dy) ** 0.5
                if d > 1:
                    k = min(1.0, speed * step / d)
                    self.pawn.loc = (x + dx * k, y + dy * k, z)
            self.clock[0] += step
            PR._tick(step)
            t += step

    def beat(self):
        b = PR._beat()
        return b["id"] if b else None

    def test_full_prologue(self):
        self.run_for(0.2)
        self.assertEqual(self.beat(), "P01")
        self.run_for(6.0, move_to=(-1300, 0))                  # walk to the photographers and hold
        self.assertEqual(self.beat(), "P02")
        # follow the assistant: walk behind her down her path
        for _ in range(400):
            x, y, _i, _fin = PB.walk_along(PB.ASSISTANT_PATH, PR.STATE.get("assist_d", 0.0))
            self.run_for(0.5, move_to=(x - 120, y))
            if self.beat() != "P02":
                break
        self.assertEqual(self.beat(), "P03")
        self.assertTrue(any("Isabella's here" in s for s in self.said))
        c = PB.TRIGGERS["P_Isabella"][1]
        self.run_for(1.0, move_to=(c[0], c[1]))
        self.run_for(60.0)                                     # the conversation; the choice times out
        self.assertEqual(self.beat(), "P04")
        self.assertTrue(any("Stay." in s for s in self.said))
        lx, ly = S.RIVERS_POS
        self.pawn.loc = (lx, ly, PB.STAGE_H + PB.CAPSULE_Z)    # on the stage at the lectern
        self.run_for(120.0)                                    # three speech prompts, all defaults
        self.assertEqual(self.beat(), "P05")
        self.assertEqual(len(PR.STATE["speech_picks"]), 3)
        self.assertTrue(any(PB.crowd_reaction(PR.speech_score(PR.STATE["speech_picks"])) == s for s in self.said))
        self.run_for(PR.reveal_seconds() + PB.END_SECONDS + 1.0)
        self.assertTrue(any("3,000,000" in s for s in self.said))
        self.assertEqual(self.opened, [True])
        self.assertIn("P05", PR.STATE["done"])

    def test_guest_conversation_is_optional_and_happens_once(self):
        self.run_for(6.2, move_to=(-1300, 0))
        self.assertEqual(self.beat(), "P02")
        t = PB.SIDE_TALKS[1]
        self.pawn.loc = (t["pos"][0] - 100, t["pos"][1], PB.CAPSULE_Z)
        self.run_for(40.0)
        self.assertTrue(any(t["opening"][0] == s for s in self.said))
        self.assertIsNone(PR.STATE["side"])
        self.assertEqual(self.beat(), "P02")
        self.said[:] = []
        self.run_for(10.0)
        self.assertNotIn(t["opening"][0], self.said)

    def test_console_pick(self):
        self.run_for(6.2, move_to=(-1300, 0))
        PR.STATE["beat"] = 2
        PR._start_beat(self.world)
        c = PB.TRIGGERS["P_Isabella"][1]
        self.pawn.loc = (c[0], c[1], PB.CAPSULE_Z)
        self.run_for(10.0)                                     # opening lines, then the choice is up
        self.assertIsNotNone(PR.STATE.get("choice"))
        PR.STATE["forced_pick"] = 1
        self.run_for(0.2)
        self.assertEqual(PR.STATE["picks"][-1], 1)


if __name__ == "__main__":
    unittest.main()
