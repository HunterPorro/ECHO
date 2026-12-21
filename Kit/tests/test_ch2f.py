"""Offline tests for the Chapter 2 funeral: the walk is clear of headstones, chairs, trees and mourners, and a
scripted playthrough of the director (eulogy defaults, a console pick for the friend) reaches the garage."""
import math
import os
import sys
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import mock_run  # noqa: E402

if "unreal" not in sys.modules:
    sys.modules["unreal"] = mock_run.make_unreal()
import echo_kit.ch2f_beats as FB  # noqa: E402
import echo_kit.ch2f_runtime as D  # noqa: E402
import echo_kit.prologue_runtime as PR  # noqa: E402
import echo_kit.trial1_runtime as TR  # noqa: E402

RADIUS = 34.0


def _xy_dist(p, mn, mx):
    dx = max(mn[0] - p[0], 0.0, p[0] - mx[0])
    dy = max(mn[1] - p[1], 0.0, p[1] - mx[1])
    return math.hypot(dx, dy)


class Layout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import echo_kit.ch1_materials as CM
        import echo_kit.ch2_funeral as FN
        mock_run.Assets.EXIST = True
        CM.build_all()
        FN.build()
        cls.FN = FN

    def test_route_is_clear(self):
        solids = [s for s in self.FN.SOLIDS if s[1][2] > 20 and s[0][2] < 190]
        people = [(a, b) for a, b, _u in self._mourner_spots()]
        hits = []
        for (a, b) in zip(FB.ROUTE, FB.ROUTE[1:]):
            n = max(1, int(math.dist(a, b) // 10))
            for i in range(n + 1):
                t = i / float(n)
                p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                for s in solids:
                    if _xy_dist(p, s[0], s[1]) < RADIUS:
                        hits.append((tuple(round(v) for v in p), s[2]))
                        break
                for (mx, my) in people:
                    if math.hypot(p[0] - mx, p[1] - my) < RADIUS + 30:
                        hits.append((tuple(round(v) for v in p), "mourner"))
        self.assertEqual(hits[:5], [])

    def _mourner_spots(self):
        # the level places mourners with people.place; read their spawn positions back from the fake actors
        out = []
        for a in self.FN.MOURNERS:
            try:
                v = a.get_actor_location()
                out.append((float(v.x), float(v.y), False))
            except Exception:
                continue
        return out

    def test_marks_and_triggers(self):
        for tid, (kind, c, size, beat, _t, _e) in FB.TRIGGERS.items():
            self.assertIsNotNone(FB.beat(beat), tid)
        self.assertTrue(D.inside((5260, -240, FB.CAPSULE_Z), FB.TRIGGERS["F_Lectern"]))
        self.assertGreaterEqual(self.FN.ACTORS["headstones"], 60)


class Script(unittest.TestCase):
    def test_eulogy_always_breaks_on_the_script_line(self):
        for picks in ([0, 0, 0], [1, 1, 1], [0, 1, 0]):
            lines = FB.eulogy_script(picks)
            self.assertIn("I let some stupid car unveiling kill my wife.", lines[-2])

    def test_friend(self):
        for k in range(2):
            self.assertIn("Call me", " ".join(FB.friend_script(k)))


class _Vec:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z


class _Pawn:
    def __init__(self):
        self.loc = (150.0, 0.0, FB.CAPSULE_Z)

    def get_actor_location(self):
        return _Vec(*self.loc)


class Playthrough(unittest.TestCase):
    def setUp(self):
        self.clock = [100.0]
        self.said, self.opened = [], []
        self.pawn = _Pawn()
        self.world = object()
        self.saved = {(D, n): getattr(D, n) for n in ("time", "_world", "_fade", "_freeze", "_open_garage")}
        self.saved.update({(TR, n): getattr(TR, n) for n in ("_pawn", "_say", "_tagged", "_teleport")})
        self.saved.update({(PR, n): getattr(PR, n) for n in ("_key_down", "_dress_pawn")})
        D.time = types.SimpleNamespace(time=lambda: self.clock[0])
        D._world = lambda: self.world
        D._fade = lambda *a, **k: None
        D._freeze = lambda *a, **k: None
        D._open_garage = lambda w: self.opened.append(True)
        TR._pawn = lambda w: self.pawn
        TR._say = lambda w, text, *a, **k: self.said.append(text)
        TR._tagged = lambda w, tag: []

        def teleport(w, pawn, xyzyaw):
            pawn.loc = (xyzyaw[0], xyzyaw[1], xyzyaw[2] + FB.CAPSULE_Z)
        TR._teleport = teleport
        PR._key_down = lambda w, names: False
        PR._dress_pawn = lambda p: None
        TR.STATE.setdefault("msgs", {})
        D.STATE.update({"world": None, "errors": 0})

    def tearDown(self):
        for (mod, name), val in self.saved.items():
            setattr(mod, name, val)
        D.STATE["world"] = None

    def run_for(self, seconds, step=0.1, at=None):
        t = 0.0
        while t < seconds:
            if at is not None:
                self.pawn.loc = (at[0], at[1], FB.CAPSULE_Z)
            self.clock[0] += step
            D._tick(step)
            t += step

    def test_funeral_to_garage(self):
        self.run_for(0.3)
        self.assertEqual(D._beat()["id"], "F01")
        self.run_for(0.3, at=(4380, 0))
        self.assertEqual(D._beat()["id"], "F02")
        self.run_for(0.3, at=(5260, -240))
        self.run_for(120.0)                                  # three eulogy choices time out, then the break
        self.assertEqual(D._beat()["id"], "F03")
        self.assertTrue(any("stupid car unveiling" in s for s in self.said))
        self.run_for(0.3, at=(3500, 470))
        self.run_for(2 * FB.LINE_SECONDS + 0.5)              # the friend's opening lines
        self.assertIsNotNone(D.STATE.get("choice"))
        D.STATE["forced_pick"] = 1
        self.run_for(40.0)
        self.assertIn("F03", D.STATE["done"])
        self.assertTrue(any("Let the police do their job" in s for s in self.said))
        self.run_for(FB.END_SECONDS + 0.5)
        self.assertEqual(self.opened, [True])
        self.assertTrue(any("Three weeks later" in s for s in self.said))


if __name__ == "__main__":
    unittest.main()
