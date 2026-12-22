"""Offline tests for echo_kit.real_assets against the kit's fake `unreal` module (Kit/tools/mock_run.py).
They prove the Python logic (fitting maths, which slots and props get swapped, the stage wiring);
only the editor log can prove the Unreal API calls themselves."""
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import mock_run  # noqa: E402  (also puts Content/Python on sys.path)

sys.modules["unreal"] = mock_run.make_unreal()
import unreal  # noqa: E402
import echo_kit.settings as S  # noqa: E402
import echo_kit.util as U  # noqa: E402
import echo_kit.real_assets as RA  # noqa: E402


class _Named:
    def __init__(self, name, cls="Thing"):
        self._name, self._cls = name, cls

    def get_name(self):
        return self._name

    def get_path_name(self):
        return self._name

    def get_class(self):
        cls = self._cls

        class _C:
            def get_name(self_inner):
                return cls
        return _C()


class FakeMesh(_Named):
    def __init__(self, name, origin, size):
        super().__init__(name, "StaticMesh")
        self.origin, self.size = origin, size

    def get_bounds(self):
        o, s = self.origin, self.size
        return mock_run.Struct(origin=mock_run.Vector(*o),
                               box_extent=mock_run.Vector(s[0] / 2, s[1] / 2, s[2] / 2))


class _B:
    def __init__(self, o, e):
        self.o, self.e = o, e

    def get_editor_property(self, n):
        return {"origin": self.o, "box_extent": self.e}[n]


class FakeMesh2(FakeMesh):
    def get_bounds(self):
        o, s = self.origin, self.size
        return _B(mock_run.Vector(*o), mock_run.Vector(s[0] / 2, s[1] / 2, s[2] / 2))


class FakeComp(_Named):
    def __init__(self, mesh_path, mats, cls="StaticMeshComponent", instances=None):
        super().__init__("comp", cls)
        self.mesh = _Named(mesh_path, "StaticMesh")
        self.mats = [_Named(m, "MaterialInstanceConstant") for m in mats]
        self.inst = list(instances or [])

    def get_num_materials(self):
        return len(self.mats)

    def get_material(self, i):
        return self.mats[i]

    def set_material(self, i, m):
        self.mats[i] = m

    def get_editor_property(self, n):
        if n == "static_mesh":
            return self.mesh
        raise KeyError(n)

    def set_static_mesh(self, m):
        self.mesh = m

    def get_instance_count(self):
        return len(self.inst)

    def get_instance_transform(self, i, world):
        return self.inst[i]

    def update_instance_transform(self, i, t, world, dirty, teleport):
        self.inst[i] = t


class FakeQuat:
    def __init__(self, yaw):
        self.yaw = yaw

    def rotator(self):
        return mock_run.Rotator(0, 0, self.yaw)


class FakeXform:
    def __init__(self, loc=None, rot=None, scale=None, location=None, rotation=None):
        self.t = location or loc
        r = rotation or rot
        self.r = FakeQuat(r.yaw) if isinstance(r, mock_run.Rotator) else r
        self.s = scale

    def get_editor_property(self, n):
        return {"translation": self.t, "rotation": self.r, "scale3d": self.s}[n]


class FakeActor(mock_run.FakeActor):
    def __init__(self, label, comps, loc=(0, 0, 0), yaw=0.0, scale=(1, 1, 1), cls="StaticMeshActor"):
        super().__init__(cls, mock_run.Vector(*loc), mock_run.Rotator(0, 0, yaw))
        self.scl = mock_run.Vector(*scale)
        self.comps, self.label, self._cls = comps, label, cls

    def get_components_by_class(self, c):
        return self.comps

    def get_actor_label(self):
        return self.label

    def get_class(self):
        cls = self._cls

        class _C:
            def get_name(self_inner):
                return cls
        return _C()


class MathTests(unittest.TestCase):
    def test_fit_matches_volume_and_turns_long_axis(self):
        k, swap = RA.fit_uniform_scale((60, 40, 40), (0.6, 0.4, 0.4))   # metres-scaled scan -> cm prim
        self.assertAlmostEqual(k, 100.0, places=3)
        self.assertFalse(swap)
        k, swap = RA.fit_uniform_scale((60, 40, 40), (40, 60, 40))
        self.assertAlmostEqual(k, 1.0, places=3)
        self.assertTrue(swap)
        k, swap = RA.fit_uniform_scale((50, 50, 50), (49, 51, 50))       # near-square: don't spin it
        self.assertFalse(swap)

    def test_placement_centres_bounds(self):
        (x, y, z), yaw = RA.placement((100, 200, 50), 0.0, 2.0, (0, 0, 10), False)
        self.assertEqual((x, y, z), (100, 200, 30))            # mesh pivot at its base
        (x, y, z), yaw = RA.placement((0, 0, 0), 90.0, 1.0, (10, 0, 0), False)
        self.assertAlmostEqual(x, 0.0, places=6)
        self.assertAlmostEqual(y, -10.0, places=6)
        self.assertEqual(RA.placement((0, 0, 0), 30.0, 1.0, (0, 0, 0), True)[1], 120.0)

    def test_source_tint(self):
        tint, lum = RA.source_tint((0.16, 0.005, 0.01))
        self.assertGreater(tint[0], 1.0)
        self.assertLess(tint[1], 0.2)
        tint, lum = RA.source_tint((0.0, 0.0, 0.0))
        self.assertEqual(tint, (0.0, 0.0, 0.0))


class ApplyTests(unittest.TestCase):
    def setUp(self):
        RA.SWAP.clear()
        RA.PROPS.clear()
        RA.MESHES.clear()
        RA.CUBES.clear()
        RA.SOUNDS.clear()
        for k in ("slots_swapped", "props_swapped", "ism_props", "skylights"):
            RA.INFO[k] = 0
        RA.STATE["lock"] = {"surfaces": {"x": {}}, "hdris": {}, "models": {}}

    def _run(self, actors):
        sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
        sub.get_all_level_actors = lambda: actors
        try:
            return RA.apply_current("test")
        finally:
            del sub.get_all_level_actors

    def test_swaps_materials_props_and_isms(self):
        mx_brick, mx_pp = _Named("MX_Brick_Red"), _Named("MXP_crate")
        RA.SWAP["MI_Brick_Red"] = mx_brick
        RA.SWAP["MIT1_Crate"] = _Named("MX_T1_Crate")          # surface fallback if the prop swap fails
        RA.MESHES["crate"] = FakeMesh2("SM_crate", (0, 0, 25), (50, 50, 50))
        RA.PROPS["MIT1_Crate"] = ("crate", [mx_pp])
        wall = FakeComp("/Engine/BasicShapes/Cube.Cube", ["MI_Brick_Red", "MI_Other"])
        crate = FakeComp("/Engine/BasicShapes/Cube.Cube", ["MIT1_Crate"])
        ism = FakeComp("/Engine/BasicShapes/Cube.Cube", ["MIT1_Crate"], cls="InstancedStaticMeshComponent",
                       instances=[FakeXform(location=mock_run.Vector(0, 0, 50), rotation=FakeQuat(0),
                                            scale=mock_run.Vector(1, 1, 1)),
                                  FakeXform(location=mock_run.Vector(300, 0, 25), rotation=FakeQuat(45),
                                            scale=mock_run.Vector(0.5, 0.5, 0.5))])
        unreal.Transform = FakeXform
        actors = [FakeActor("Wall", [wall]), FakeActor("Crate", [crate], loc=(500, 0, 30), scale=(0.6, 0.6, 0.6)),
                  FakeActor("Crates_ISM", [ism])]
        n = self._run(actors)
        self.assertIs(wall.mats[0], mx_brick)
        self.assertEqual(wall.mats[1].get_name(), "MI_Other")
        # the crate actor: scanned mesh, volume-matched (60 cm cube / 50 cm scan = 1.2), bounds centred
        self.assertEqual(crate.mesh.get_name(), "SM_crate")
        self.assertIs(crate.mats[0], mx_pp)
        a = actors[1]
        self.assertAlmostEqual(a.scl.x, 1.2, places=4)
        self.assertAlmostEqual(a.loc.z, 30 - 1.2 * 25, places=4)
        # ISM: every instance refit, material replaced
        self.assertEqual(ism.mesh.get_name(), "SM_crate")
        self.assertAlmostEqual(ism.inst[0].s.x, 2.0, places=4)
        self.assertAlmostEqual(ism.inst[1].s.x, 1.0, places=4)
        self.assertAlmostEqual(ism.inst[0].t.z, 0.0, places=4)
        self.assertEqual(RA.INFO["ism_props"], 2)
        self.assertEqual(n, 1 + 1 + 2)

    def test_leaves_real_meshes_alone(self):
        RA.SWAP["MIT1_Crate"] = _Named("MX_T1_Crate")
        RA.MESHES["crate"] = FakeMesh2("SM_crate", (0, 0, 25), (50, 50, 50))
        RA.PROPS["MIT1_Crate"] = ("crate", [_Named("MXP")])
        already = FakeComp("/Game/Fab/SM_SomeCrate.SM_SomeCrate", ["MIT1_Crate"])
        self._run([FakeActor("Fab crate", [already])])
        self.assertEqual(already.mesh.get_name(), "/Game/Fab/SM_SomeCrate.SM_SomeCrate")
        self.assertEqual(already.mats[0].get_name(), "MX_T1_Crate")     # still gets the scanned surface


class StageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="echo_real_")
        lock = {"surfaces": {"brick_red": {"source": "polyhaven", "id": "red_brick_03", "name": "Red Brick",
                                           "files": {"diffuse": "surfaces/brick_red/a_diff_2k.jpg",
                                                     "normal_dx": "surfaces/brick_red/a_nor_dx_2k.jpg",
                                                     "rough": "surfaces/brick_red/a_rough_2k.jpg"}}},
                "hdris": {"trial1_night": {"name": "City", "files": {"hdr": "hdris/trial1_night/c_2k.hdr"}}},
                "sounds": {"trial1_fluorescent": {"name": "Buzz", "files": {"audio": "sounds/t/fs_1.ogg"}}},
                "models": {"crate": {"name": "Crate", "files": {"mesh": "models/crate/crate_2k.fbx"},
                                     "material_groups": {"crate": {"diffuse": "models/crate/textures/crate_diff_2k.jpg"}}}}}
        for kind in lock.values():
            for e in kind.values():
                rels = list(e["files"].values())
                for g in (e.get("material_groups") or {}).values():
                    rels += list(g.values())
                for rel in rels:
                    p = os.path.join(self.tmp, rel)
                    os.makedirs(os.path.dirname(p), exist_ok=True)
                    open(p, "wb").close()
        with open(os.path.join(self.tmp, "assets.lock.json"), "w") as fh:
            json.dump(lock, fh)
        self.old = (S.REAL_RAW_DIR, S.REAL_TRUST_IMPORTS)
        S.REAL_RAW_DIR, S.REAL_TRUST_IMPORTS = self.tmp, True
        RA.STATE.update({"lock": None, "masters": {}, "defaults": {}})
        for d in (RA.TEX, RA.CUBES, RA.MESHES, RA.SWAP, RA.PROPS, RA.SOUNDS):
            d.clear()

    def tearDown(self):
        S.REAL_RAW_DIR, S.REAL_TRUST_IMPORTS = self.old
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_real_stage_runs_clean(self):
        import echo_kit.main as main_mod
        mock_run.Assets.EXIST = True
        U.FAILURES.clear()
        main_mod.run("real", quit_editor=False)
        self.assertEqual(U.FAILURES, [], U.FAILURES)
        self.assertEqual(RA.INFO["textures"], 4)
        self.assertEqual(RA.INFO["hdris"], 1)
        self.assertEqual(RA.INFO["meshes"], 1)
        self.assertEqual(RA.INFO["sounds"], 1)
        self.assertIsNotNone(RA.STATE["masters"].get("scan"))
        self.assertIsNotNone(RA.STATE["masters"].get("ripple"))
        self.assertIn("MI_Brick_Red", RA.SWAP)
        self.assertIn("MIT1_Crate", RA.PROPS)

    def test_rebuild_without_import_reloads_everything(self):
        """A level rebuild (no real_import this run) must still find swaps, props and sounds."""
        mock_run.Assets.EXIST = True
        self.assertTrue(RA.load_existing())
        self.assertIn("MI_Brick_Red", RA.SWAP)
        self.assertIn("crate", RA.MESHES)
        self.assertIn("MIT1_Crate", RA.PROPS)
        self.assertIn("trial1_fluorescent", RA.SOUNDS)

    def test_no_lock_is_a_quiet_no_op(self):
        os.remove(os.path.join(self.tmp, "assets.lock.json"))
        RA.STATE["lock"] = None
        self.assertFalse(RA.have_lock())
        self.assertEqual(RA.apply_current("x"), 0)


if __name__ == "__main__":
    unittest.main()
