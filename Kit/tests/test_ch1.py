"""Offline tests for Chapter 1's pure logic (ch1_beats, ch1_runtime) against the kit's fake `unreal`.
They cover the stealth rules and the beat data; how it plays is for the editor."""
import math
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import mock_run  # noqa: E402  (also puts Content/Python on sys.path)

if "unreal" not in sys.modules:
    sys.modules["unreal"] = mock_run.make_unreal()
import echo_kit.settings as S  # noqa: E402
import echo_kit.ch1_beats as CB  # noqa: E402
import echo_kit.ch1_runtime as CR  # noqa: E402


class Sight(unittest.TestCase):
    def test_sees_in_front_in_same_room(self):
        self.assertGreater(CR.sees((800, 1200), -90.0, (800, 800), False, 0.0), 0.0)

    def test_blind_behind(self):
        self.assertEqual(CR.sees((800, 1200), 90.0, (800, 800), False, 0.0), 0.0)

    def test_point_blank_always_seen(self):
        self.assertEqual(CR.sees((800, 1200), 90.0, (800, 1100), False, 0.0), 1.0)

    def test_out_of_range(self):
        self.assertEqual(CR.sees((-300, 1500), -90.0, (-300, 1500 - S.CH1_SIGHT_RANGE - 50), False, 0.0), 0.0)

    def test_walls_block_other_rooms(self):
        # robber in the bedroom looking south can't see the study through the wall
        self.assertEqual(CR.sees((-800, 1000), -90.0, (-800, 500), False, 0.0), 0.0)

    def test_open_plan_kitchen_from_great_room(self):
        self.assertGreater(CR.sees((800, 1300), -90.0, (800, 600), False, 0.0), 0.0)

    def test_hidden_only_found_when_rushing_right_beside(self):
        self.assertEqual(CR.sees((800, 900), -90.0, (800, 860), True, 0.0), 0.0)
        self.assertEqual(CR.sees((800, 900), -90.0, (800, 860), True, S.CH1_HIDDEN_MOVE_SPEED + 100), 1.0)
        self.assertEqual(CR.sees((800, 900), -90.0, (800, 500), True, 500.0), 0.0)

    def test_lightning_extends_sight(self):
        r = S.CH1_SIGHT_RANGE
        spot = (800, 1550 - r - 150)      # just past torch range, in the open kitchen
        self.assertEqual(CR.sees((800, 1550), -90.0, spot, False, 0.0), 0.0)
        self.assertGreater(CR.sees((800, 1550), -90.0, spot, False, 0.0, flash=1.0), 0.0)
        self.assertEqual(CR.sees((800, 1550), -90.0, spot, True, 0.0, flash=1.0), 0.0)   # hiding still works

    def test_closer_is_stronger(self):
        far = CR.sees((800, 1500), -90.0, (800, 750), False, 0.0)
        near = CR.sees((800, 1500), -90.0, (800, 1150), False, 0.0)
        self.assertGreater(near, far)


class Storm(unittest.TestCase):
    def test_flash_shape(self):
        self.assertEqual(CR.flash_level(-0.1), 0.0)
        self.assertAlmostEqual(CR.flash_level(0.0), 1.0)
        self.assertEqual(CR.flash_level(CR.FLASH[-1][0]), 0.0)
        for t in (0.03, 0.1, 0.3, 0.6):
            self.assertTrue(0.0 <= CR.flash_level(t) <= 1.0)
        self.assertGreater(CR.flash_level(0.13), CR.flash_level(0.06))   # the second flicker


class Patrols(unittest.TestCase):
    def test_path_point_walks_then_pauses(self):
        pts = [(0, 0, 0.0), (300, 0, 2.0), (300, 300, 0.0)]
        x, y, yaw, moving, fin = CB.path_point(pts, 1.0, 150.0)
        self.assertEqual((round(x), round(y), moving, fin), (150, 0, True, False))
        x, y, _yaw, moving, fin = CB.path_point(pts, 3.0, 150.0)            # 2 s walk + 1 s of the pause
        self.assertEqual((round(x), round(y), moving), (300, 0, False))
        x, y, yaw, moving, fin = CB.path_point(pts, 100.0, 150.0)
        self.assertEqual((round(x), round(y), fin), (300, 300, True))
        self.assertAlmostEqual(yaw, 90.0)

    def test_duration_matches_path(self):
        pts = [(0, 0, 0.0), (300, 0, 2.0), (300, 300, 0.5)]
        self.assertAlmostEqual(CB.patrol_duration(pts, 150.0), 2.0 + 2.0 + 2.0 + 0.5)

    def test_looping_robber_wraps_and_one_way_stops(self):
        pts = CB.PATROLS["sweep_r1"]
        dur = CB.patrol_duration(pts, S.CH1_ROBBER_SPEED)
        a = CR.robber_pos({"points": pts, "t": 1.0, "loops": True})
        b = CR.robber_pos({"points": pts, "t": 1.0 + dur, "loops": True})
        self.assertAlmostEqual(a[0], b[0])
        self.assertFalse(b[3])
        end = CR.robber_pos({"points": CB.PATROLS["shoot_r1"], "t": 999.0, "loops": False})
        self.assertTrue(end[3])
        self.assertEqual((end[0], end[1]), CB.PATROLS["shoot_r1"][-1][:2])

    def test_one_way_patrols_chain(self):
        # each beat's patrols pick up where the last left off, so robbers never teleport mid-scene
        chain = {"enter_r1": "search_r1", "enter_r2": "search_r2", "close_r1": "shoot_r1"}
        for a, b in chain.items():
            self.assertEqual(CB.PATROLS[a][-1][:2], CB.PATROLS[b][0][:2], a)


class Ride(unittest.TestCase):
    def test_limo_path_starts_far_and_parks(self):
        x0, y0, yaw0 = CB.limo_at(0)
        self.assertLess(x0, -20000)
        self.assertEqual(CB.limo_at(S.CH1_RIDE_FRAMES), CB.LIMO_PARK)
        self.assertEqual(CB.limo_at(S.CH1_RIDE_FRAMES + 500), CB.LIMO_PARK)
        self.assertEqual(CB.RIDE[-1][0], S.CH1_RIDE_FRAMES)

    def test_limo_never_jumps_and_slows_to_a_stop(self):
        prev, top = CB.limo_at(0), 0.0
        for f in range(1, S.CH1_RIDE_FRAMES + 1):
            cur = CB.limo_at(f)
            step = math.hypot(cur[0] - prev[0], cur[1] - prev[1])
            self.assertLess(step, 60.0, f)                   # < 60 cm a frame (~52 km/h)
            top = max(top, step)
            prev = cur
        x, y, _ = CB.limo_at(S.CH1_RIDE_FRAMES - 6)
        self.assertLess(math.hypot(x - CB.LIMO_PARK[0], y - CB.LIMO_PARK[1]), 40.0)
        self.assertGreater(top, 25.0)

    def test_heading_follows_the_road(self):
        self.assertAlmostEqual(CB.limo_at(300)[2], 0.0, delta=3.0)       # east along the shore
        self.assertAlmostEqual(CB.limo_at(670)[2], -90.0, delta=15.0)    # south on the turn in

    def test_subtitles(self):
        times = [t for t, _ in CB.RIDE_LINES]
        self.assertEqual(times, sorted(times))
        self.assertLess(times[-1], CR.ride_seconds())
        self.assertIsNone(CR.ride_line(0.0))
        self.assertEqual(CR.ride_line(times[1] + 0.1), CB.RIDE_LINES[1][1])
        self.assertEqual(CR.ride_line(999.0), CB.RIDE_LINES[-1][1])

    def test_ride_can_be_switched_off(self):
        os.environ["ECHO_CH1_SKIP_RIDE"] = "1"
        try:
            self.assertFalse(CR.ride_enabled())
        finally:
            del os.environ["ECHO_CH1_SKIP_RIDE"]
        self.assertEqual(CR.ride_enabled(), bool(S.CH1_PLAY_RIDE))

    def test_ride_is_the_first_beat(self):
        self.assertEqual(CB.BEATS[0]["id"], "C00")
        self.assertEqual(CB.TRIGGERS[CB.BEATS[0]["trigger"]][0], "ride")


class BeatData(unittest.TestCase):
    def test_every_beat_is_wired(self):
        ids = [b["id"] for b in CB.BEATS]
        self.assertEqual(len(ids), len(set(ids)))
        for b in CB.BEATS:
            self.assertIn(b["trigger"], CB.TRIGGERS, b["id"])
            self.assertEqual(CB.TRIGGERS[b["trigger"]][3], b["id"])
            for robber, patrol in b.get("robbers", {}).items():
                self.assertIn(robber, CB.ROBBER_START)
                if patrol:
                    self.assertIn(patrol, CB.PATROLS, b["id"])
            self.assertIsNotNone(CB.room_at(*b["checkpoint"][:2]), b["id"])

    def test_hiding_places_are_rooms_and_detected(self):
        self.assertGreaterEqual(len(CB.HIDE_IDS), 3)
        for h in CB.HIDE_IDS:
            c = CB.TRIGGERS[h][1]
            self.assertIsNotNone(CB.room_at(c[0], c[1]), h)
            self.assertTrue(CR.in_hide((c[0], c[1], c[2])), h)
        self.assertFalse(CR.in_hide((0.0, 800.0, CB.FLOOR + 100)))

    def test_route_reaches_the_pantry_and_ends_at_the_door(self):
        pantry = CB.TRIGGERS["TRG_H_Pantry"]
        self.assertTrue(any(CR._inside((x, y, pantry[1][2]), pantry) for x, y in CB.ROUTE))
        end = CB.TRIGGERS["TRG_C07_End"]
        x, y = CB.ROUTE[-1]
        self.assertTrue(CR._inside((x, y, end[1][2]), end))

    def test_rooms_sight_table_covers_rooms(self):
        for room in CB.ROOMS:
            self.assertIn(room, CR.ROOM_SIGHT, room)
            self.assertIn(room, CR.ROOM_SIGHT[room])


class Layout(unittest.TestCase):
    def test_route_patrols_hides_cameras(self):
        import route_check_ch1 as R
        mock_run.Assets.EXIST = True
        R.CM.build_all()
        R.C.build()
        R.CS.build()
        self.assertEqual(R.check_route(), 0)
        self.assertEqual(R.check_patrols(), 0)
        self.assertEqual(R.check_hides(), 0)
        self.assertEqual(R.check_cameras(), 0)
        self.assertEqual(R.check_ride(), 0)


if __name__ == "__main__":
    unittest.main()
