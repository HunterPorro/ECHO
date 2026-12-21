"""Offline layout checks for chapter 1 (L_Ch1_LakeHouse), no Unreal needed:

1. route     a 34 cm / 96 cm-half-height capsule walks ch1_beats.ROUTE (the drive, up the front
             steps, the kitchen, the pantry, back to the foyer): something to stand on everywhere,
             no step over 45 cm, nothing in the way (glass counts as solid).
2. patrols   every robber patrol segment stays clear of walls and furniture (20 cm radius, chest
             height), except the patio glass they break through.
3. hides     each hiding place is reachable floor with headroom (a capsule fits inside the trigger).
4. cameras   the arrival cinematic's cameras never sit inside geometry.
5. ride      the ride home (LS_Ch1_Ride): the limo keeps all four wheels on asphalt the whole way, never
             drives through the house, the steps or the bollards, and stops where the level parks it; the
             back-seat camera stays inside the car and no other ride camera sits inside the dressing.

    python Kit/tools/route_check_ch1.py
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mock_run  # noqa: E402

if "unreal" not in sys.modules:
    sys.modules["unreal"] = mock_run.make_unreal()

import echo_kit.ch1_beats as CB  # noqa: E402
import echo_kit.ch1_materials as CM  # noqa: E402
import echo_kit.ch1_sequence as CS  # noqa: E402
import echo_kit.chapter1 as C  # noqa: E402
import echo_kit.settings as S  # noqa: E402

RADIUS, HALF, STEP = 34.0, 96.0, 45.0


def _xy_dist(p, mn, mx):
    dx = max(mn[0] - p[0], 0.0, p[0] - mx[0])
    dy = max(mn[1] - p[1], 0.0, p[1] - mx[1])
    return math.hypot(dx, dy)


def _blocking(solids, p, z, radius, lo_off=STEP + 0.5, hi_off=2 * HALF):
    lo, hi = z + lo_off, z + hi_off
    for s in solids:
        if s[1][2] <= lo or s[0][2] >= hi:
            continue
        if _xy_dist(p, s[0], s[1]) < radius:
            return s
    return None


def check_route():
    solids = [s for s in C.SOLIDS if s[3] != "bounds"]
    bad, n, max_up, z = 0, 0, 0.0, None
    pts = CB.ROUTE
    for (a, b) in zip(pts, pts[1:]):
        d = math.dist(a, b)
        steps = max(1, int(d // 10))
        for i in range(steps + 1):
            t = i / float(steps)
            p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            n += 1
            under = [s for s in solids if s[0][0] <= p[0] <= s[1][0] and s[0][1] <= p[1] <= s[1][1]]
            reach = (z + STEP) if z is not None else 60.0
            tops = [s[1][2] for s in under if s[1][2] <= reach + 0.01]
            if not tops:
                bad += 1
                print("  route: nothing to stand on at %s (feet %.0f)" % (tuple(round(v) for v in p), z or 0))
                continue
            nz = max(tops)
            if z is not None:
                max_up = max(max_up, nz - z)
            z = nz
            hit = _blocking(solids, p, z, RADIUS)
            if hit:
                bad += 1
                print("  route: capsule at %s (feet %.0f) touches %s %s-%s" % (
                    tuple(round(v) for v in p), z, hit[2], tuple(round(v) for v in hit[0]),
                    tuple(round(v) for v in hit[1])))
    if max_up > STEP:
        bad += 1
    print("ch1 route: %d waypoints, %d samples, %d problems, max step up %.1f cm, ends at feet z %.0f" % (
        len(pts), n, bad, max_up, z or 0))
    return bad


def check_patrols():
    solids = [s for s in C.SOLIDS if s[3] not in ("bounds",) and "PatioDoor" not in s[2]]
    bad = 0
    for name, pts in CB.PATROLS.items():
        legs = list(zip(pts, pts[1:]))
        if CB.loops(name):
            legs.append((pts[-1], pts[0]))          # the walk back to the start
        for (a, b) in legs:
            d = math.dist(a[:2], b[:2])
            steps = max(1, int(d // 10))
            for i in range(steps + 1):
                t = i / float(steps)
                p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                hit = _blocking(solids, p, CB.FLOOR, 20.0, lo_off=20.0, hi_off=160.0)
                if hit:
                    bad += 1
                    print("  patrol %s: %s -> %s walks into %s near %s" % (
                        name, a[:2], b[:2], hit[2], tuple(round(v) for v in p)))
                    break
    print("ch1 patrols: %d patrols, %d problems" % (len(CB.PATROLS), bad))
    return bad


def check_hides():
    solids = [s for s in C.SOLIDS if s[3] != "bounds"]
    bad = 0
    for hid in CB.HIDE_IDS:
        _k, c, size, _b, text, _e = CB.TRIGGERS[hid]
        if _blocking(solids, (c[0], c[1]), CB.FLOOR, min(RADIUS, size[0] / 2.0, size[1] / 2.0) * 0.9):
            bad += 1
            print("  hide %s: no room for Isabella at its centre %s" % (hid, c[:2]))
    print("ch1 hides: %d hiding places, %d problems" % (len(CB.HIDE_IDS), bad))
    return bad


def check_cameras():
    solids = [s for s in C.SOLIDS if s[3] not in ("bounds", "glass")]
    bad = 0
    for label, keys in CS.CAM_PATHS.items():
        for f, loc in keys:
            for s in solids:
                if all(s[0][i] - 5 <= loc[i] <= s[1][i] + 5 for i in range(3)):
                    bad += 1
                    print("  camera %s f%d at %s inside %s" % (label, f, tuple(round(v) for v in loc), s[2]))
                    break
    print("ch1 cameras: %d cameras, %d problems" % (len(CS.CAM_PATHS), bad))
    return bad


def _on_road(x, y, margin=0.0):
    return any(r[0] - margin <= x <= r[2] + margin and r[1] - margin <= y <= r[3] + margin for r in C.ROADS)


def check_ride():
    bad = 0
    end = int(S.CH1_RIDE_FRAMES)
    solids = [s for s in C.SOLIDS if s[3] != "bounds" and s[2] != "Limo" and s[1][2] > 5]
    off_road = None
    for f in range(0, end + 1, 2):
        x, y, yaw = CB.limo_at(f)
        c, s_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        for fw, lf in ((240, 96), (240, -96), (-240, 96), (-240, -96)):           # the wheels
            wx, wy = x + fw * c - lf * s_, y + fw * s_ + lf * c
            if not _on_road(wx, wy, 10.0) and off_road is None:
                off_road = (f, round(wx), round(wy))
        hit = next((sb for sb in solids if sb[0][2] < 160 and _xy_dist((x, y), sb[0], sb[1]) < 110), None)
        if hit:                                                                  # the body (r ~ 110 cm)
            bad += 1
            print("  ride: limo at f%d %s hits %s" % (f, (round(x), round(y)), hit[2]))
            break
    if off_road:
        bad += 1
        print("  ride: a wheel leaves the asphalt at f%d (%d, %d)" % off_road)
    if CB.limo_at(end) != CB.LIMO_PARK or C.ACTORS.get("limo")[:2] != CB.LIMO_PARK[:2]:
        bad += 1
        print("  ride: the limo doesn't end where the level parks it")
    cams = {k: v for k, v in CS.CAM_PATHS.items() if k.startswith("CAM_C1_R")}
    for label, keys in cams.items():
        for f, loc in keys:
            if "Window" in label:
                x, y, yaw = CB.limo_at(f)
                d = math.hypot(loc[0] - x, loc[1] - y)
                if d > 150 or not 100 < loc[2] < 150:
                    bad += 1
                    print("  ride: back-seat camera leaves the car at f%d" % f)
                    break
                continue
            hit = next((d for d in C.DRESS if all(d[0][i] - 15 <= loc[i] <= d[1][i] + 15 for i in range(3))), None)
            if hit:
                bad += 1
                print("  ride: camera %s f%d at %s inside %s" % (label, f, tuple(round(v) for v in loc), hit[2]))
                break
    print("ch1 ride: %d frames, %d cameras, %d road rects, %d dressing boxes, %d problems" % (
        end, len(cams), len(C.ROADS), len(C.DRESS), bad))
    return bad


def main():
    mock_run.Assets.EXIST = True
    CM.build_all()
    C.build()
    CS.build()
    total = check_route() + check_patrols() + check_hides() + check_cameras() + check_ride()
    print("ch1 layout: %s" % ("OK" if not total else "%d problems" % total))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
