"""The limo as an actual car body instead of boxes: lofted shell with wheel arches and tumblehome glazing,
pillars, wheels and lamps. Our own geometry, generated here (no third-party model).

    build_parts()  - pure Python: {material: [polygons of (position, normal)]}, cm, +X forward, Z up
    import_all()   - with the chapter 1 level: a downloaded car if there is one, else our stand-in

A downloaded model wins: put a .glb (or a Sketchfab glTF .zip) in <Project>/RawAssets/drops/limo.
It is imported with its own materials and sized to LENGTH. If it drives backwards, add an empty file
called flip.txt beside it.
"""
import math
import os

LENGTH, HALF_W = 660.0, 100.0
WHEELS_X, WHEEL_R, ARCH_R, WHEEL_Z = (232.0, -240.0), 38.0, 46.0, 38.0
STEP = 4.0

# side profile as (x, value) knots, rear to front
BELT = ((-330, 92), (-315, 101), (-240, 103), (-200, 101), (150, 98), (215, 94), (290, 84), (322, 74), (330, 66))
WIDTH = ((-330, 70), (-318, 88), (-290, 96), (-200, 100), (200, 99), (270, 95), (312, 86), (330, 66))
SILL = ((-330, 46), (-310, 30), (-290, 25), (280, 25), (310, 31), (330, 46))
ROOF = ((-236, 102), (-212, 128), (-180, 150), (-130, 157), (60, 156), (100, 150), (130, 130), (172, 97))
CABIN = (-236.0, 172.0)
PILLARS = ((-190.0, -166.0), (-70.0, -54.0), (52.0, 66.0), (96.0, 104.0))   # the rest of the side is glass
SCREENS = ((-236.0, -188.0), (104.0, 172.0))                                # rear window, windscreen


def curve(knots, x):
    """Smooth interpolation through (x, v) knots, clamped at the ends."""
    if x <= knots[0][0]:
        return float(knots[0][1])
    for (x0, v0), (x1, v1) in zip(knots, knots[1:]):
        if x <= x1:
            t = (x - x0) / float(x1 - x0)
            return v0 + (v1 - v0) * (t * t * (3 - 2 * t) * 0.5 + t * 0.5)
    return float(knots[-1][1])


def _stations(a, b, extra=()):
    n = int(math.ceil((b - a) / STEP))
    xs = set(a + (b - a) * i / n for i in range(n + 1))
    xs.update(x for x in extra if a <= x <= b)
    out = []
    for x in sorted(xs):
        if not out or x - out[-1] > 0.6:
            out.append(x)
    out[-1] = b
    return out


def bottom(x):
    z = curve(SILL, x)
    for wx in WHEELS_X:
        if abs(x - wx) < ARCH_R:
            z = max(z, WHEEL_Z + math.sqrt(ARCH_R ** 2 - (x - wx) ** 2))
    return z


def _body_section(x):
    """Right half, sill centre to deck centre, then mirrored: a closed ring of (y, z)."""
    w, lo, belt = curve(WIDTH, x), bottom(x), curve(BELT, x)
    lo = min(lo, belt - 6.0)
    h = belt - lo
    half = [(0.0, lo), (w * 0.82, lo), (w * 0.95, lo + h * 0.08), (w * 0.99, lo + h * 0.3),
            (w, lo + h * 0.55), (w * 0.985, lo + h * 0.78), (w * 0.94, lo + h * 0.93), (w * 0.82, belt),
            (w * 0.45, belt + 3.0), (0.0, belt + 4.0)]
    return half + [(-y, z) for (y, z) in half[-2:0:-1]]


def _cabin_section(x):
    """Open ring from the left belt over the roof to the right belt."""
    belt = curve(BELT, x)
    roof = max(curve(ROOF, x), belt + 0.5)
    w = curve(WIDTH, x) * 0.86
    h = roof - belt
    wr = w * (1.0 - 0.22 * min(h / 55.0, 1.0))
    half = [(w, belt), (w - (w - wr) * 0.45, belt + h * 0.5), (wr, belt + h * 0.88), (wr * 0.82, roof - 0.5),
            (wr * 0.42, roof + 1.5), (0.0, roof + 2.0)]
    return half + [(-y, z) for (y, z) in half[-2::-1]]


def _norm(v):
    n = math.sqrt(sum(c * c for c in v)) or 1.0
    return tuple(c / n for c in v)


def _newell(pts):
    n = [0.0, 0.0, 0.0]
    for p, q in zip(pts, pts[1:] + pts[:1]):
        n[0] += (p[1] - q[1]) * (p[2] + q[2])
        n[1] += (p[2] - q[2]) * (p[0] + q[0])
        n[2] += (p[0] - q[0]) * (p[1] + q[1])
    return tuple(n)


def _smooth(quads, parts):
    """quads: [(material, [positions])] sharing vertices; normals averaged where faces meet at < 60 degrees."""
    faces = [(m, q, _norm(_newell(q))) for m, q in quads if sum(c * c for c in _newell(q)) > 1e-6]
    at = {}
    for _, q, n in faces:
        for p in q:
            at.setdefault(tuple(round(c, 2) for c in p), []).append(n)
    for m, q, n in faces:
        poly = []
        for p in q:
            near = [o for o in at[tuple(round(c, 2) for c in p)] if sum(a * b for a, b in zip(o, n)) > 0.5]
            poly.append((p, _norm(tuple(sum(o[i] for o in near) for i in range(3)))))
        parts.setdefault(m, []).append(poly)


def _loft(xs, section, material, closed):
    rings = [[(x, y, z) for (y, z) in section(x)] for x in xs]
    n = len(rings[0])
    quads = []
    for i in range(len(xs) - 1):
        a, b = rings[i], rings[i + 1]
        for j in range(n if closed else n - 1):
            k = (j + 1) % n
            quads.append((material((xs[i] + xs[i + 1]) / 2.0, j), [a[j], b[j], b[k], a[k]]))
    return quads, rings


def _oriented(quads, centre):
    """Make every face point away from centre(position)."""
    out = []
    for m, q in quads:
        mid = tuple(sum(p[i] for p in q) / len(q) for i in range(3))
        c = centre(mid)
        if sum(a * (mid[i] - c[i]) for i, a in enumerate(_newell(q))) < 0:
            q = q[::-1]
        out.append((m, q))
    return out


def _box(parts, material, x0, x1, y0, y1, z0, z1):
    v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    faces = ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))
    c = ((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0)
    for material_, q in _oriented([(material, [v[i] for i in f]) for f in faces], lambda _: c):
        n = _norm(_newell(q))
        parts.setdefault(material_, []).append([(p, n) for p in q])


def _wheel(parts, wx, side, segments=40):
    """A tyre with rounded shoulders, a recessed dark dish, five spokes and a hub."""
    cy = side * 84.0

    def ring(radius, depth):
        return [(wx + radius * math.cos(2 * math.pi * i / segments), cy + side * depth,
                 WHEEL_Z + radius * math.sin(2 * math.pi * i / segments)) for i in range(segments)]

    profile = (("MIC1_Tire", 30.0, -14.0), ("MIC1_Tire", 36.0, -13.0), ("MIC1_Tire", 38.0, -8.0),
               ("MIC1_Tire", 38.0, 9.0), ("MIC1_Tire", 36.0, 13.0), ("MIC1_Tire", 30.0, 15.0),
               ("MIC1_Chrome", 26.0, 14.0), ("MIC1_Chrome", 24.0, 12.0), ("MIC1_Steel_Black", 22.0, 6.0),
               ("MIC1_Steel_Black", 2.0, 6.0))
    quads = []
    for (m, r0, d0), (_, r1, d1) in zip(profile, profile[1:]):
        a, b = ring(r0, d0), ring(r1, d1)
        for i in range(segments):
            k = (i + 1) % segments
            quads.append((m, [a[i], a[k], b[k], b[i]]))
    # the profile runs from the inner face outward then back toward the axis: one consistent winding
    probe = quads[3 * segments]
    mid = tuple(sum(p[i] for p in probe[1]) / 4.0 for i in range(3))
    radial = (mid[0] - wx, 0.0, mid[2] - WHEEL_Z)
    if sum(a * b for a, b in zip(_newell(probe[1]), radial)) < 0:
        quads = [(m, q[::-1]) for m, q in quads]
    _smooth(quads, parts)
    for s in range(5):
        t = 2 * math.pi * s / 5.0
        u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))

        def at(r, o, depth):
            return (wx + u[0] * r + v[0] * o, cy + side * depth, WHEEL_Z + u[1] * r + v[1] * o)

        spoke = [at(5, -3.5, 12), at(23, -2.2, 12), at(23, 2.2, 12), at(5, 3.5, 12)]
        if _newell(spoke)[1] * side < 0:
            spoke = spoke[::-1]
        parts.setdefault("MIC1_Chrome", []).append([(p, (0.0, float(side), 0.0)) for p in spoke])
    hub = [(wx + 7 * math.cos(2 * math.pi * i / 16), cy + side * 13.0, WHEEL_Z + 7 * math.sin(2 * math.pi * i / 16))
           for i in range(16)]
    if _newell(hub)[1] * side < 0:
        hub = hub[::-1]
    parts.setdefault("MIC1_Chrome", []).append([(p, (0.0, float(side), 0.0)) for p in hub])


def build_parts():
    parts = {}
    half = LENGTH / 2.0
    edges = [wx + s * ARCH_R for wx in WHEELS_X for s in (-1, 1)]
    xs = _stations(-half, half, edges)
    body, rings = _loft(xs, _body_section, lambda x, j: "MIC1_Limo_Paint", True)
    axis = lambda p: (p[0], 0.0, (bottom(p[0]) + curve(BELT, p[0])) / 2.0)
    body = _oriented(body, axis)
    for ring, sign in ((rings[0], -1.0), (rings[-1], 1.0)):
        cap = list(ring)
        if _newell(cap)[0] * sign < 0:
            cap = cap[::-1]
        body.append(("MIC1_Limo_Paint", cap))
    _smooth(body, parts)

    def glazing(x, j):
        side = j <= 1 or j >= 8
        top = 3 <= j <= 6
        if side and not any(a <= x <= b for a, b in PILLARS) and CABIN[0] + 30 < x < CABIN[1] - 28:
            return "MIC1_Glass_Car"
        if top and any(a <= x <= b for a, b in SCREENS):
            return "MIC1_Glass_Car"
        return "MIC1_Limo_Paint"

    cuts = [v for pair in PILLARS + SCREENS for v in pair]
    cabin, _ = _loft(_stations(CABIN[0], CABIN[1], cuts), _cabin_section, glazing, False)
    _smooth(_oriented(cabin, lambda p: (p[0], 0.0, curve(BELT, p[0]) - 30.0)), parts)
    # arch liners, so nothing shows through the wheel wells
    for wx in WHEELS_X:
        _box(parts, "MIC1_Steel_Black", wx - ARCH_R, wx + ARCH_R, -66.0, 66.0, 30.0, 80.0)
        for side in (-1, 1):
            _wheel(parts, wx, side)
    for side in (-1, 1):
        # chrome belt line and sill strip between the arches
        for x0 in range(-180, 160, 20):
            y = side * curve(WIDTH, x0 + 10) * 0.955
            _box(parts, "MIC1_Chrome", x0, x0 + 20, y - 1.2, y + 1.2, 93.0, 95.5)
        _box(parts, "MIC1_Chrome", -190.0, 182.0, side * 98.0 - 1.5, side * 98.0 + 1.5, 36.0, 39.0)
        _box(parts, "MIC1_Limo_Paint", 138.0, 156.0, side * 95.0 - 9.0, side * 95.0 + 9.0, 99.0, 110.0)   # mirror
        _box(parts, "MIC1_E_Headlight", 327.0, 331.5, side * 46.0 - 16.0, side * 46.0 + 16.0, 62.0, 68.0)
        _box(parts, "MIC1_E_Taillight", -331.5, -327.0, side * 48.0 - 20.0, side * 48.0 + 20.0, 84.0, 89.0)
    for k in range(4):                                                                       # grille bars
        _box(parts, "MIC1_Chrome", 329.0, 331.0, -26.0, 26.0, 50.0 + k * 3.6, 51.4 + k * 3.6)
    return parts


def to_obj(parts, path):
    """Wavefront OBJ, one group per material (Y up, as the importer expects)."""
    lines, n = [], 1
    for material in sorted(parts):
        lines.append("usemtl %s" % material)
        for poly in parts[material]:
            for (x, y, z), (nx, ny, nz) in poly:
                lines.append("v %.3f %.3f %.3f" % (x, z, -y))        # a rotation, so winding survives
                lines.append("vt %.4f %.4f" % (x / 100.0, z / 100.0))
                lines.append("vn %.4f %.4f %.4f" % (nx, nz, -ny))
            lines.append("f " + " ".join("%d/%d/%d" % (n + i, n + i, n + i) for i in range(len(poly))))
            n += len(poly)
    with open(path, "w") as fh:
        fh.write("mtllib limo.mtl\n" + "\n".join(lines) + "\n")
    with open(os.path.join(os.path.dirname(path), "limo.mtl"), "w") as fh:
        fh.write("".join("newmtl %s\nKd 0.5 0.5 0.5\n" % m for m in sorted(parts)))


DIR = "/Game/ECHO/Vehicles"


def drop_file(folder):
    """The model the player dropped in: a .glb / .gltf, unpacking a .zip first. None if there is none."""
    import zipfile
    if not os.path.isdir(folder):
        return None
    for name in sorted(os.listdir(folder)):
        if name.lower().endswith(".zip"):
            with zipfile.ZipFile(os.path.join(folder, name)) as z:            # extractall strips ".." paths
                z.extractall(os.path.join(folder, os.path.splitext(name)[0]))
    found = []
    for base, _, names in os.walk(folder):
        found += [os.path.join(base, n) for n in names if n.lower().endswith((".glb", ".gltf"))]
    return sorted(found)[0] if found else None


def fit(lo, hi, length=LENGTH, flip=False):
    """(scale, yaw, location) that lays a model with bounds lo..hi along +X, `length` long, wheels at z=0,
    centred on the origin."""
    size = [hi[i] - lo[i] for i in range(3)]
    yaw = (90.0 if size[1] > size[0] else 0.0) + (180.0 if flip else 0.0)
    k = length / max(size[0], size[1], 1e-3)
    mx, my = (lo[0] + hi[0]) / 2.0, (lo[1] + hi[1]) / 2.0
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return k, yaw, (-(mx * c - my * s) * k, -(mx * s + my * c) * k, -lo[2] * k)


def _meshes_in(folder):
    import unreal
    out = []
    if unreal.EditorAssetLibrary.does_directory_exist(folder):
        for p in unreal.EditorAssetLibrary.list_assets(folder, recursive=True):
            a = unreal.EditorAssetLibrary.load_asset(str(p).split(".")[0])
            if a is not None and str(a.get_class().get_name()) == "StaticMesh":
                out.append(a)
    return out


DROP_DIR = "/Game/ECHO/Imported/Limo"


def downloaded():
    """(mesh, scale, yaw, location) for the imported download, or None."""
    from . import real_assets as RA
    meshes = _meshes_in(DROP_DIR)
    if not meshes:
        return None
    mesh = max(meshes, key=lambda m: m.get_bounds().get_editor_property("sphere_radius"))
    b = mesh.get_bounds()
    o, e = b.get_editor_property("origin"), b.get_editor_property("box_extent")
    k, yaw, loc = fit((o.x - e.x, o.y - e.y, o.z - e.z), (o.x + e.x, o.y + e.y, o.z + e.z),
                      flip=os.path.exists(os.path.join(RA.raw_dir(), "drops", "limo", "flip.txt")))
    return mesh, k, yaw, loc


def import_download():
    """Import the dropped model as one combined mesh with its own materials. True if one is ready."""
    import unreal
    from . import real_assets as RA
    from .util import log, warn
    src = drop_file(os.path.join(RA.raw_dir(), "drops", "limo"))
    if src is None:
        return False
    if not _meshes_in(DROP_DIR):
        pipeline = unreal.InterchangeGenericAssetsPipeline()
        pipeline.get_editor_property("mesh_pipeline").set_editor_property("combine_static_meshes", True)
        stack = unreal.InterchangePipelineStackOverride()
        stack.add_pipeline(pipeline)
        t = unreal.AssetImportTask()
        for k, v in (("filename", src.replace("\\", "/")), ("destination_path", DROP_DIR), ("automated", True),
                     ("replace_existing", True), ("save", True), ("options", stack)):
            t.set_editor_property(k, v)
        unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
        unreal.EditorAssetLibrary.save_directory(DROP_DIR, only_if_is_dirty=True, recursive=True)
    n = len(_meshes_in(DROP_DIR))
    if not n:
        warn("limo: %s did not import" % src)
    else:
        log("limo: using the downloaded model %s (%d mesh%s)" % (os.path.basename(src), n, "" if n == 1 else "es"))
    return bool(n)


def asset():
    """The imported limo mesh, or None."""
    import unreal
    if not unreal.EditorAssetLibrary.does_directory_exist(DIR):
        return None
    for p in unreal.EditorAssetLibrary.list_assets(DIR, recursive=False):
        a = unreal.EditorAssetLibrary.load_asset(str(p).split(".")[0])
        if a is not None and str(a.get_class().get_name()) == "StaticMesh":
            return a
    return None


def import_all():
    import unreal
    from . import ch1_materials as CM
    from . import real_assets as RA
    from .util import log, save_asset, warn

    if import_download():
        return 1
    os.makedirs(RA.raw_dir(), exist_ok=True)
    src = os.path.join(RA.raw_dir(), "SM_Limo.obj")
    to_obj(build_parts(), src)
    t = unreal.AssetImportTask()                           # always reimport: the geometry lives in this file
    for k, v in (("filename", src.replace("\\", "/")), ("destination_path", DIR), ("destination_name", "SM_Limo"),
                 ("automated", True), ("replace_existing", True), ("save", True)):
        t.set_editor_property(k, v)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
    mesh = asset()
    if mesh is None:
        warn("limo mesh did not import - keeping the primitives")
        return 0
    for i, s in enumerate(mesh.get_editor_property("static_materials")):
        name = str(s.get_editor_property("material_slot_name"))
        mi = CM.get(name)
        if mi is None:
            warn("limo: no material for slot %s" % name)
        else:
            mesh.set_material(i, mi)
    save_asset(mesh)
    e = mesh.get_bounds().get_editor_property("box_extent")
    log("limo mesh: %.0f x %.0f x %.0f cm" % (2 * e.x, 2 * e.y, 2 * e.z))
    return 1
