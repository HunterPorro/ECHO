"""Offline tests for Chapter 2 (the garage board): the clue data, the layout, and a scripted playthrough of the
director against a fake world - walk to the board, answer wrong once, link all three, watch the news."""
import os
import sys
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import mock_run  # noqa: E402  (also puts Content/Python on sys.path)

if "unreal" not in sys.modules:
    sys.modules["unreal"] = mock_run.make_unreal()
import echo_kit.ch2_beats as GB  # noqa: E402
import echo_kit.ch2_runtime as D  # noqa: E402
import echo_kit.prologue_runtime as PR  # noqa: E402
import echo_kit.trial1_runtime as TR  # noqa: E402


class Data(unittest.TestCase):
    def test_every_deduction_is_answerable(self):
        for q, opts, ok, (a, b), line in GB.DEDUCTIONS:
            self.assertEqual(len(opts), GB.CHOICE_KEYS, q)
            self.assertEqual(len(set(opts)), len(opts), q)
            for c in opts + [a, b]:
                self.assertIn(c, GB.CARDS)
            self.assertTrue(0 <= ok < len(opts))
            self.assertTrue(line)

    def test_cards_sit_on_the_board_without_overlapping(self):
        y0, y1, z0, z1 = GB.BOARD
        boxes = []
        for cid, (y, z, title, body) in GB.CARDS.items():
            self.assertTrue(y0 <= y - 62 and y + 62 <= y1, cid)
            self.assertTrue(z0 <= z - 38 and z + 38 <= z1, cid)
            boxes.append((y - 62, y + 62, z - 38, z + 38))
        for i, a in enumerate(boxes):
            for b in boxes[i + 1:]:
                self.assertFalse(a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3])

    def test_the_room_holds_everything(self):
        x0, x1, y0, y1 = GB.GARAGE
        cx0, cx1, cy0, cy1 = GB.CAR
        bx0, bx1, by0, by1 = GB.BENCH
        for (ax, bx_, ay, by) in ((cx0, cx1, cy0, cy1), (bx0, bx1, by0, by1)):
            self.assertTrue(x0 <= ax < bx_ <= x1 and y0 <= ay < by <= y1)
        sx, sy, _z, _yaw = GB.beat("G01")["checkpoint"]
        self.assertFalse(cx0 <= sx <= cx1 and cy0 <= sy <= cy1)          # not spawned inside the car
        self.assertFalse(GB.at_board(sx, sy))
        self.assertTrue(GB.at_board(*GB.beat("G02")["checkpoint"][:2]))

    def test_answers(self):
        self.assertEqual(D.answer(0, 0), (False, "Doesn't fit."))
        ok, line = D.answer(0, GB.DEDUCTIONS[0][2])
        self.assertTrue(ok)
        self.assertIn("Rivers", line)
        self.assertIn("[3]", D.question_text(0))

    def test_news_ends_on_the_card(self):
        ts = [t for t, _ in GB.NEWS_LINES]
        self.assertEqual(ts, sorted(ts))
        self.assertLess(ts[-1], GB.NEWS_SECONDS)
        self.assertIn("CHAPTER 2", GB.NEWS_LINES[-1][1])

    def test_layout_built(self):
        import echo_kit.ch2_garage as G2
        mock_run.Assets.EXIST = True
        G2.build()
        self.assertEqual(sorted(G2.CARDS), sorted(GB.CARDS))
        self.assertEqual(len(G2.STRINGS), len(GB.DEDUCTIONS))


class _Vec:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z


class _Pawn:
    def __init__(self):
        self.loc = (300.0, 420.0, GB.CAPSULE_Z)

    def get_actor_location(self):
        return _Vec(*self.loc)


class Playthrough(unittest.TestCase):
    def setUp(self):
        self.clock = [100.0]
        self.said, self.shown = [], []
        self.key = [None]
        self.pawn = _Pawn()
        self.world = object()
        self.saved = {(D, n): getattr(D, n) for n in ("time", "_world", "_set_light", "_fade")}
        self.saved.update({(TR, n): getattr(TR, n) for n in ("_pawn", "_say", "_tagged", "_show")})
        self.saved.update({(PR, n): getattr(PR, n) for n in ("_key_down", "_dress_pawn")})
        D.time = types.SimpleNamespace(time=lambda: self.clock[0])
        D._world = lambda: self.world
        D._set_light = lambda *a, **k: None
        D._fade = lambda *a, **k: None
        TR._pawn = lambda w: self.pawn
        TR._say = lambda w, text, *a, **k: self.said.append(text)
        TR._tagged = lambda w, tag: [tag]
        TR._show = lambda actors, visible, collide=None: self.shown.append((tuple(actors), visible))
        PR._key_down = lambda w, names: self.key[0] is not None and names == D.KEYS[self.key[0]]
        PR._dress_pawn = lambda p: None
        TR.STATE.setdefault("msgs", {})
        D.STATE.update({"world": None, "errors": 0})

    def tearDown(self):
        for (mod, name), val in self.saved.items():
            setattr(mod, name, val)
        D.STATE["world"] = None

    def run_for(self, seconds, step=0.1):
        t = 0.0
        while t < seconds:
            self.clock[0] += step
            D._tick(step)
            t += step

    def press(self, k):
        self.key[0] = k
        self.run_for(0.3)                       # held for several frames: still one answer
        self.key[0] = None
        self.run_for(0.3)

    def test_board_to_news(self):
        self.run_for(0.5)
        self.assertEqual(D._beat()["id"], "G01")
        self.pawn.loc = (760.0, 370.0, GB.CAPSULE_Z)
        self.run_for(0.2)
        self.assertEqual(D._beat()["id"], "G02")
        wrong = (GB.DEDUCTIONS[0][2] + 1) % 3
        self.press(wrong)
        self.assertEqual(D.STATE["q"], 0)
        self.assertEqual(len(D.STATE["answers"]), 1)            # held key = one answer
        self.assertIn("Doesn't fit.", self.said)
        for i, (_q, _o, ok, _s, _l) in enumerate(GB.DEDUCTIONS):
            self.press(ok)
            self.assertEqual(D.STATE["q"], i + 1)
            self.assertIn((("G2.String.%d" % i,), True), self.shown)
        self.run_for(3.5)
        self.assertEqual(D._beat()["id"], "G03")
        self.run_for(GB.NEWS_SECONDS + 0.5)
        self.assertTrue(D.STATE["complete"])
        self.assertTrue(any("One address" in s for s in self.said))
        self.assertTrue(any("CHAPTER 2" in s for s in self.said))

    def test_walking_away_pauses_the_board(self):
        self.pawn.loc = (760.0, 370.0, GB.CAPSULE_Z)
        self.run_for(0.3)
        self.pawn.loc = (300.0, 420.0, GB.CAPSULE_Z)
        self.key[0] = GB.DEDUCTIONS[0][2]
        self.run_for(0.5)
        self.assertEqual(D.STATE["q"], 0)
        self.assertIn("Back to the board.", self.said)


if __name__ == "__main__":
    unittest.main()
