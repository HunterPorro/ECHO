"""Top-down maps of ECHO's levels, drawn offline from the same Python that builds them (no Unreal needed).

Every box, cylinder and sphere the build would spawn is recorded through the fake `unreal` (mock_run.py),
coloured by what it's made of, and drawn from above with the gameplay on top: the critical path, the robbers'
patrols, hiding places, triggers, the assistant's walk, the limo's route, the board. Useful for reviewing a
layout before a 30-minute editor build, and as the stand-in for screenshots in the docs.

    python Kit/tools/level_maps.py                 # all maps -> Docs/maps/*.png
    python Kit/tools/level_maps.py ch1 ch2 --out somewhere

Needs Pillow (pip install pillow). Orientation follows the editor's Top view: +X up, +Y right.
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mock_run  # noqa: E402

if "unreal" not in sys.modules:
    sys.modules["unreal"] = mock_run.make_unreal()

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import echo_kit.util as U  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PRIMS = []      # (shape, centre, size_cm, yaw, label)

# ------------------------------------------------------------------------------------------ recording
_orig_spawn_mesh = U.spawn_mesh
_orig_instanced = U.instanced


def _rec(shape, c, scale, rot, label):
    yaw = rot[1] if rot and len(rot) > 1 else 0.0
    PRIMS.append((shape, tuple(c), (abs(scale[0]) * 100.0, abs(scale[1]) * 100.0, abs(scale[2]) * 100.0),
                  float(yaw or 0.0), label or ""))


def spawn_mesh(shape_name, loc, scale, mat=None, rot=(0, 0, 0), label=None, folder=None, **kw):
    _rec(shape_name, loc, scale, rot, "%s|%s" % (label or "", folder or ""))
    return _orig_spawn_mesh(shape_name, loc, scale, mat, rot=rot, label=label, folder=folder, **kw)


def instanced(shape_name, items, mat=None, label=None, folder=None, **kw):
    for it in items or []:
        _rec(shape_name, it[0], it[1], it[2] if len(it) > 2 else (0, 0, 0), "%s|%s" % (label or "", folder or ""))
    return _orig_instanced(shape_name, items, mat, label=label, folder=folder, **kw)


def _hook(*mods):
    U.spawn_mesh = spawn_mesh
    U.instanced = instanced
    for m in mods:
        if hasattr(m, "spawn_mesh"):
            m.spawn_mesh = spawn_mesh
        if hasattr(m, "instanced"):
            m.instanced = instanced


# ------------------------------------------------------------------------------------------ look
PALETTE = [  # (keywords in the label, fill colour)
    (("Invisible", "Bounds"), None),
    (("SkyDome", "Sky_", "Skyline", "Tower", "ShoreLights", "Fog"), None),
    (("Water", "Lake"), (28, 44, 66)),
    (("Glass", "Shard", "Facade"), (150, 196, 220)),
    (("Grass", "Lawn", "Leaf", "Tree", "Floral", "Bloom", "Plant"), (74, 112, 70)),
    (("Asphalt", "Road", "Puddle", "OilStain"), (70, 72, 76)),
    (("Carpet", "Rug", "Curtain", "Velvet", "Gown", "Shoe", "String", "Pin"), (150, 40, 48)),
    (("Walnut", "Oak", "Wood", "Deck", "Pegboard", "Plywood", "Crate", "Pallet", "Bench", "Shelf", "Counter"),
     (128, 92, 60)),
    (("Marble", "Stage", "Podium", "Ceramic", "Card", "Island"), (214, 210, 202)),
    (("Leather", "Fabric", "Sofa", "Couch", "Bedding", "Tablecloth", "Chair"), (96, 84, 92)),
    (("Steel", "Metal", "Chrome", "Iron", "Rail", "Truss", "Mullion", "Door", "TV", "Laptop", "Tire", "Limo",
      "Car_", "Echo"), (52, 56, 64)),
    (("_E_", "Emissive", "Lamp", "Light", "Sconce", "Strip", "Bollard", "Candle", "LED"), (240, 196, 92)),
    (("Brick",), (140, 74, 58)),
    (("Concrete", "Plinth", "Terrace", "Stone", "Cinder", "Sidewalk", "Kerb", "Seawall", "Floor"), (168, 164, 156)),
    (("Plaster", "Wall", "Ceiling", "Wallpaper"), (230, 226, 218)),
]
DEFAULT = (150, 146, 140)


def colour(label):
    for keys, col in PALETTE:
        if any(k in label for k in keys):
            return col
    return DEFAULT


class Map:
    def __init__(self, title, x_range, y_range, width=1400, z_max=None, z_min=-200.0):
        self.title = title
        self.x0, self.x1 = x_range
        self.y0, self.y1 = y_range
        self.z_max, self.z_min = z_max, z_min
        self.k = (width - 80) / float(self.y1 - self.y0)
        self.w = width
        self.h = int((self.x1 - self.x0) * self.k) + 130
        self.img = Image.new("RGB", (self.w, self.h), (20, 22, 26))
        self.d = ImageDraw.Draw(self.img, "RGBA")
        try:
            self.font = ImageFont.truetype("DejaVuSans.ttf", 15)
            self.small = ImageFont.truetype("DejaVuSans.ttf", 12)
            self.big = ImageFont.truetype("DejaVuSans-Bold.ttf", 22)
        except Exception:
            self.font = self.small = self.big = ImageFont.load_default()

    def px(self, x, y):
        """World (x, y) -> image pixel; +X up, +Y right (the editor's Top view)."""
        return 40 + (y - self.y0) * self.k, 90 + (self.x1 - x) * self.k

    def prims(self, prims):
        keep = []
        for shape, c, size, yaw, label in prims:
            top = c[2] + size[2] / 2.0
            if self.z_max is not None and c[2] - size[2] / 2.0 > self.z_max:
                continue                              # ceilings, roofs: we're looking in from above them
            if top < self.z_min:
                continue
            col = colour(label)
            if col is None:
                continue
            keep.append((top, shape, c, size, yaw, col))
        for top, shape, c, size, yaw, col in sorted(keep, key=lambda t: t[0]):
            shade = max(0.55, min(1.15, 0.75 + top / 900.0))
            fill = tuple(int(min(255, v * shade)) for v in col)
            if shape in ("cylinder", "sphere"):
                r = size[0] / 2.0
                a, b = self.px(c[0] + r, c[1] - r), self.px(c[0] - r, c[1] + r)
                self.d.ellipse([a, b], fill=fill)
                continue
            hx, hy = size[0] / 2.0, size[1] / 2.0
            cs, sn = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
            pts = [self.px(c[0] + dx * cs - dy * sn, c[1] + dx * sn + dy * cs)
                   for dx, dy in ((hx, hy), (hx, -hy), (-hx, -hy), (-hx, hy))]
            self.d.polygon(pts, fill=fill, outline=(0, 0, 0, 60))

    def path(self, pts, col, width=3, dashed=False, arrow=True):
        pp = [self.px(p[0], p[1]) for p in pts]
        if dashed:
            for a, b in zip(pp, pp[1:]):
                n = max(1, int(math.dist(a, b) / 10))
                for i in range(0, n, 2):
                    t0, t1 = i / n, min(1.0, (i + 1) / n)
                    self.d.line([(a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0),
                                 (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)], fill=col, width=width)
        else:
            self.d.line(pp, fill=col, width=width, joint="curve")
        if arrow and len(pp) > 1:
            (ax, ay), (bx, by) = pp[-2], pp[-1]
            ang = math.atan2(by - ay, bx - ax)
            tip = [(bx, by), (bx - 12 * math.cos(ang - 0.45), by - 12 * math.sin(ang - 0.45)),
                   (bx - 12 * math.cos(ang + 0.45), by - 12 * math.sin(ang + 0.45))]
            self.d.polygon(tip, fill=col)

    def rect(self, c, size, col, label=None, fill_alpha=50):
        a = self.px(c[0] + size[0] / 2.0, c[1] - size[1] / 2.0)
        b = self.px(c[0] - size[0] / 2.0, c[1] + size[1] / 2.0)
        self.d.rectangle([a, b], outline=col, width=2, fill=col[:3] + (fill_alpha,))
        if label:
            self.text((c[0] + size[0] / 2.0, c[1] - size[1] / 2.0), label, col, small=True, dy=-14)

    def dot(self, p, col, label=None, r=7):
        x, y = self.px(p[0], p[1])
        self.d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(0, 0, 0))
        if label:
            self.d.text((x + r + 3, y - 8), label, fill=col, font=self.font)

    def text(self, p, s, col=(235, 235, 235), small=False, dy=0):
        x, y = self.px(p[0], p[1])
        self.d.text((x + 2, y + dy), s, fill=col, font=self.small if small else self.font)

    def legend(self, items):
        x = 40
        self.d.text((40, 18), self.title, fill=(240, 240, 240), font=self.big)
        self.d.text((self.w - 230, 22), "+X up   +Y right   (Top view)", fill=(150, 150, 150), font=self.small)
        for col, name in items:
            self.d.rectangle([x, 56, x + 18, 70], fill=col)
            self.d.text((x + 24, 55), name, fill=(220, 220, 220), font=self.small)
            x += 34 + int(self.d.textlength(name, font=self.small))
        # scale bar: 5 m
        sx, sy = self.w - 40 - 500 * self.k, self.h - 24
        self.d.line([(sx, sy), (sx + 500 * self.k, sy)], fill=(220, 220, 220), width=3)
        self.d.text((sx, sy - 18), "5 m", fill=(220, 220, 220), font=self.small)

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.img.save(path, optimize=True)
        return path


BLUE, RED, GREEN, YELLOW, WHITE, ORANGE, CYAN = ((80, 160, 255), (240, 80, 70), (90, 220, 120), (250, 210, 80),
                                                 (240, 240, 240), (250, 150, 60), (90, 220, 230))


# ------------------------------------------------------------------------------------------ the levels
def _build(fn):
    del PRIMS[:]
    mock_run.Assets.EXIST = True
    fn()
    return list(PRIMS)


def map_gala(out):
    import echo_kit.gala as G
    import echo_kit.materials as M
    import echo_kit.prologue_beats as PB
    import echo_kit.settings as S
    _hook(G)
    prims = _build(lambda: (M.build_all(), G.build()))
    m = Map("Prologue - the gala (L_Prologue_Gala)", (-3000, 6200), (-2300, 2300), z_max=600)
    m.prims(prims)
    m.path([(-2200, 0)] + [(-1300, 0)], WHITE, 2)
    m.path(PB.ASSISTANT_PATH, CYAN, 3, dashed=True)
    for tid, (kind, c, size, beat, text, extra) in PB.TRIGGERS.items():
        if c[2] > -1000:
            m.rect(c, size, YELLOW, "%s %s" % (beat, tid.replace("P_", "")))
    m.dot((-2200, 0), GREEN, "start")
    m.dot(S.ISABELLA_POS, RED, "Isabella")
    m.dot(S.RIVERS_POS, ORANGE, "lectern")
    m.dot(S.CAR_POS, WHITE, "the Echo")
    m.legend([(YELLOW, "beats"), (CYAN, "assistant's walk"), (GREEN, "player start")])
    return m.save(os.path.join(out, "prologue_gala.png"))


def map_ch1(out):
    import echo_kit.ch1_beats as CB
    import echo_kit.ch1_materials as CM
    import echo_kit.chapter1 as C
    _hook(C)
    prims = _build(lambda: (CM.build_all(), C.build()))
    m = Map("Chapter 1 - the lake house (L_Ch1_LakeHouse)", (-1700, 1500), (-1600, 2700), z_max=CB.CEIL - 10)
    m.prims(prims)
    for name, pts in CB.PATROLS.items():
        m.path(pts, RED + (170,), 2, dashed=True, arrow=False)
    m.path(CB.ROUTE, BLUE, 4)
    for h in CB.HIDE_IDS:
        _k, c, size, _b, text, _e = CB.TRIGGERS[h]
        m.rect(c, size, GREEN, text.replace("Hidden (", "").rstrip(".)"))
    for tid, (kind, c, size, beat, text, extra) in CB.TRIGGERS.items():
        if c[2] > -1000 and kind not in ("hide",):
            m.rect(c, size, YELLOW, beat or "", fill_alpha=25)
    for name, (x0, x1, y0, y1) in CB.ROOMS.items():
        if name not in ("drive", "terrace"):
            m.text(((x0 + x1) / 2.0, (y0 + y1) / 2.0 - 60), name, (200, 200, 200), small=True)
    m.dot(CB.MARKS["LimoDoor"][:2], GREEN, "start (limo door)")
    m.dot(CB.ROBBER_START["Robber1"][:2], RED, "robbers")
    m.legend([(BLUE, "critical path"), (RED, "robber patrols"), (GREEN, "hiding places"), (YELLOW, "beat triggers")])
    return m.save(os.path.join(out, "ch1_lake_house.png"))


def map_ch1_ride(out):
    import echo_kit.ch1_beats as CB
    import echo_kit.ch1_materials as CM
    import echo_kit.chapter1 as C
    import echo_kit.settings as S
    _hook(C)
    prims = _build(lambda: (CM.build_all(), C.build()))
    m = Map("Chapter 1 - the ride home along Lakeshore Drive", (-31000, 3000), (-2000, 3200), width=700,
            z_max=CB.CEIL - 10)
    m.prims(prims)
    m.path([CB.limo_at(f)[:2] for f in range(0, S.CH1_RIDE_FRAMES + 1, 8)], ORANGE, 4)
    for k, (s0, s1) in S.CH1_RIDE_SHOTS.items():
        m.text(CB.limo_at(s0)[:2], k, YELLOW, small=True)
    m.dot(CB.LIMO_PARK[:2], GREEN, "the door")
    m.legend([(ORANGE, "the limo"), (YELLOW, "shots")])
    return m.save(os.path.join(out, "ch1_ride.png"))


def map_ch2(out):
    import echo_kit.ch1_materials as CM
    import echo_kit.ch2_beats as GB
    import echo_kit.ch2_garage as G2
    _hook(G2)
    prims = _build(lambda: (CM.build_all(), G2.build()))
    m = Map("Chapter 2 - the garage (L_Ch2_Garage)", (-60, 960), (-60, 760), width=900, z_max=GB.HEIGHT - 10)
    m.prims(prims)
    (x0, x1), (y0, y1) = GB.BOARD_ZONE
    m.rect(((x0 + x1) / 2, (y0 + y1) / 2, 0), (x1 - x0, y1 - y0, 0), YELLOW, "board zone", fill_alpha=20)
    for cid, (y, z, title, body) in GB.CARDS.items():
        m.text((GB.BOARD_X - 10, y - 50), title.split("  -  ")[0], WHITE, small=True, dy=-14 if z > 180 else 0)
    m.dot(GB.beat("G01")["checkpoint"][:2], GREEN, "start")
    m.legend([(YELLOW, "where the board can be read"), (GREEN, "player start")])
    return m.save(os.path.join(out, "ch2_garage.png"))


def map_ch2_funeral(out):
    try:
        import echo_kit.ch2_funeral as FN
        import echo_kit.ch2f_beats as FB
    except ImportError:
        return None
    import echo_kit.ch1_materials as CM
    _hook(FN)
    prims = _build(lambda: (CM.build_all(), FN.build()))
    m = Map("Chapter 2 - the funeral (L_Ch2_Funeral)", FB.MAP_X, FB.MAP_Y, width=1100, z_max=FB.TENT_H - 10)
    m.prims(prims)
    m.path(FB.ROUTE, BLUE, 4)
    for tid, (kind, c, size, beat, text, extra) in FB.TRIGGERS.items():
        if c[2] > -1000:
            m.rect(c, size, YELLOW, beat or "")
    for name, (x, y, _yaw) in FB.MARKS.items():
        m.dot((x, y), RED if name == "Friend" else GREEN, name)
    m.legend([(BLUE, "the walk"), (YELLOW, "beat triggers")])
    return m.save(os.path.join(out, "ch2_funeral.png"))


def map_trial1(out):
    import echo_kit.trial1 as T
    import echo_kit.trial1_beats as TB
    import echo_kit.trial1_materials as TM
    import echo_kit.ripple_materials as RM
    import echo_kit.materials as M
    _hook(T)
    prims = _build(lambda: (M.build_all(), RM.build_all(), TM.build_all(), T.build()))
    xs = [p[0] for p in TB.ROUTE]
    ys = [p[1] for p in TB.ROUTE]
    m = Map("Trial 1 - Riverside, 2008 (L_Trial1_Riverside2008)",
            (min(xs) - 900, max(xs) + 900), (min(ys) - 900, max(ys) + 900), z_max=320)
    m.prims(prims)
    m.path(TB.ROUTE, BLUE, 4)
    m.dot(TB.ROUTE[0], GREEN, "start")
    m.legend([(BLUE, "critical path"), (GREEN, "player start")])
    return m.save(os.path.join(out, "trial1_riverside.png"))


MAPS = {"gala": map_gala, "ch1": map_ch1, "ride": map_ch1_ride, "ch2": map_ch2, "funeral": map_ch2_funeral,
        "trial1": map_trial1}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", nargs="*", default=list(MAPS))
    ap.add_argument("--out", default=os.path.join(ROOT, "Docs", "maps"))
    a = ap.parse_args(argv)
    made = []
    for k in a.which:
        try:
            p = MAPS[k](a.out)
        except Exception as exc:          # one level's map failing shouldn't hide the others
            print("map %s failed: %s" % (k, exc))
            continue
        if p:
            made.append(p)
            print("wrote", os.path.relpath(p, ROOT))
    return 0 if made else 1


if __name__ == "__main__":
    sys.exit(main())
