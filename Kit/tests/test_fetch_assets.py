"""Offline tests for Kit/tools/fetch_assets.py (no network): python -m unittest discover Kit/tests"""
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import fetch_assets as F  # noqa: E402

PH = F.PH_API


def _tex_files(ident, keys=("Diffuse", "nor_gl", "nor_dx", "Rough", "AO")):
    out = {}
    for k in keys:
        out[k] = {r: {"jpg": {"url": "https://dl.polyhaven.org/file/%s_%s_%s.jpg" % (ident, k.lower(), r),
                              "md5": None}} for r in ("1k", "2k", "4k")}
    return out


def _zip_bytes(names):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for n in names:
            z.writestr(n, b"img")
    return buf.getvalue()


class FakeHttp(F.Http):
    """Serves a tiny fake Poly Haven + ambientCG."""

    def __init__(self):
        super().__init__(retries=1)
        self.calls = []
        self.listing = {
            "textures": {
                "red_brick_03": {"name": "Red Brick 03", "tags": ["brick", "wall", "red", "old"],
                                 "categories": ["brick", "wall"], "download_count": 90000,
                                 "authors": {"Rob Tuytel": "All"}},
                "white_brick": {"name": "White Brick", "tags": ["brick", "painted", "white"],
                                "categories": ["brick"], "download_count": 50000, "authors": {"A": "All"}},
                "black_marble_floor": {"name": "Black Marble Floor", "tags": ["marble", "polished", "dark"],
                                       "categories": ["marble", "floor"], "download_count": 30000,
                                       "authors": {"B": "All"}},
            },
            "hdris": {
                "city_night_street": {"name": "City Night Street", "tags": ["urban", "night", "street"],
                                      "categories": ["urban", "night"], "download_count": 1000,
                                      "authors": {"C": "All"}},
                "studio_small": {"name": "Studio Small", "tags": ["indoor", "studio"], "categories": ["indoor"],
                                 "download_count": 99999, "authors": {"D": "All"}},
            },
            "models": {
                "wooden_crate_02": {"name": "Wooden Crate 02", "tags": ["crate", "box", "wooden"],
                                    "categories": ["props"], "download_count": 5000, "authors": {"E": "All"}},
            },
        }

    def get(self, url):
        self.calls.append(url)
        if url.startswith(PH + "/assets?t="):
            return json.dumps(self.listing[url.split("=", 1)[1]]).encode()
        if url.startswith(PH + "/files/"):
            ident = url.rsplit("/", 1)[1]
            if ident in self.listing["textures"]:
                return json.dumps(_tex_files(ident)).encode()
            if ident in self.listing["hdris"]:
                return json.dumps({"hdri": {r: {"hdr": {"url": "https://dl.polyhaven.org/%s_%s.hdr" % (ident, r)}}
                                            for r in ("1k", "2k", "4k")}}).encode()
            if ident in self.listing["models"]:
                inc = dict(("textures/%s_%s_2k.jpg" % (ident, t),
                            {"url": "https://dl.polyhaven.org/m/%s_%s_2k.jpg" % (ident, t)})
                           for t in ("diff", "nor_gl", "rough", "ao"))
                return json.dumps({"fbx": {"2k": {"fbx": {"url": "https://dl.polyhaven.org/m/%s_2k.fbx" % ident,
                                                          "include": inc}}}}).encode()
        if url.startswith(F.ACG_API):
            return json.dumps({"foundAssets": [{
                "assetId": "Fabric042", "displayName": "Fabric 042", "tags": ["fabric", "cloth", "linen"],
                "downloadFolders": {"default": {"downloadFiletypeCategories": {"zip": {"downloads": [
                    {"attribute": "1K-JPG", "downloadLink": "https://ambientcg.com/get?file=Fabric042_1K-JPG.zip",
                     "fileName": "Fabric042_1K-JPG.zip"},
                    {"attribute": "2K-JPG", "downloadLink": "https://ambientcg.com/get?file=Fabric042_2K-JPG.zip",
                     "fileName": "Fabric042_2K-JPG.zip"}]}}}}}]}).encode()
        if url.startswith(F.FS_API):
            assert "token=KEY" in url and "Creative+Commons+0" in url
            return json.dumps({"results": [
                {"id": 11, "name": "Rain on city street at night", "username": "rec1", "tags": ["rain", "city"],
                 "license": "http://creativecommons.org/publicdomain/zero/1.0/", "avg_rating": 4.5,
                 "num_downloads": 900, "url": "https://freesound.org/people/rec1/sounds/11/",
                 "previews": {"preview-hq-ogg": "https://cdn.freesound.org/previews/0/11-hq.ogg"}},
                {"id": 12, "name": "Rain city (BY licence)", "username": "rec2", "tags": ["rain", "city"],
                 "license": "https://creativecommons.org/licenses/by/4.0/", "avg_rating": 5,
                 "previews": {"preview-hq-ogg": "https://cdn.freesound.org/previews/0/12-hq.ogg"}}]}).encode()
        if url.endswith(".zip"):
            return _zip_bytes(["Fabric042_2K-JPG_Color.jpg", "Fabric042_2K-JPG_NormalDX.jpg",
                               "Fabric042_2K-JPG_NormalGL.jpg", "Fabric042_2K-JPG_Roughness.jpg",
                               "Fabric042_2K-JPG_Displacement.jpg", "../evil_Color.jpg", "Fabric042.usdc"])
        return b"binary"


CATALOG = {
    "resolution": "2k", "hero_resolution": "4k",
    "surfaces": {
        "brick_red": {"hero": True, "keywords": ["brick", "red"], "avoid": ["white", "painted"],
                      "categories": ["brick"], "apply_to": ["MI_Brick_Red"]},
        "brick_painted": {"keywords": ["brick", "painted"], "categories": ["brick"], "apply_to": []},
        "linen": {"keywords": ["linen", "fabric"], "ambientcg_q": "fabric", "apply_to": []},
        "unicorn": {"keywords": ["unicorn"], "apply_to": []},
    },
    "hdris": {"night": {"keywords": ["urban", "night"], "avoid": ["studio"], "levels": ["trial1"]}},
    "models": {"crate": {"keywords": ["crate"], "props": ["MIT1_Crate"]}},
    "sounds": {"rain": {"query": "rain city", "keywords": ["rain", "city"], "levels": {"gala": {"volume": 0.5}}}},
}


class FetchTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="echo_fetch_")
        self.cat = os.path.join(self.tmp, "catalog.json")
        with open(self.cat, "w") as fh:
            json.dump(CATALOG, fh)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_classify_uses_trailing_token(self):
        self.assertEqual(F.classify("metal_plate_diff_2k.jpg"), "diffuse")
        self.assertEqual(F.classify("rough_plaster_nor_gl_4k.png"), "normal_gl")
        self.assertEqual(F.classify("Bricks076_2K-JPG_NormalDX.jpg"), "normal_dx")
        self.assertEqual(F.classify("Bricks076_2K-JPG_AmbientOcclusion.jpg"), "ao")
        self.assertIsNone(F.classify("thing.fbx"))
        self.assertEqual(F.material_group("textures/food_apple_01_arm_2k.jpg"), "food_apple_01")

    def test_scoring_prefers_keywords_and_respects_avoid(self):
        slot = CATALOG["surfaces"]["brick_red"]
        good = F.score_candidate(slot, "red_brick_03", "Red Brick 03", ["brick", "red"], ["brick"], 100)
        bad = F.score_candidate(slot, "white_brick", "White Brick", ["brick", "painted", "white"], ["brick"], 100)
        self.assertGreater(good, bad)
        self.assertEqual(F.score_candidate(slot, "studio", "Studio", ["indoor"], ["indoor"], 1e6), 0.0)

    def test_pick_res(self):
        self.assertEqual(F.pick_res(["1k", "2k", "4k"], "2k"), "2k")
        self.assertEqual(F.pick_res(["1k", "4k"], "2k"), "1k")
        self.assertEqual(F.pick_res(["4k", "8k"], "2k"), "4k")

    def test_end_to_end(self):
        http = FakeHttp()
        rc = F.main(["--project", self.tmp, "--catalog", self.cat], http=http)
        self.assertEqual(rc, 0)
        lock = json.load(open(os.path.join(self.tmp, "RawAssets", F.LOCK_NAME)))
        s = lock["surfaces"]
        # distinct assets per slot, hero bumped to 4k, DX normal preferred over GL
        self.assertEqual(s["brick_red"]["id"], "red_brick_03")
        self.assertEqual(s["brick_red"]["resolution"], "4k")
        self.assertEqual(s["brick_painted"]["id"], "white_brick")
        self.assertIn("normal_dx", s["brick_red"]["files"])
        self.assertNotIn("normal_gl", s["brick_red"]["files"])
        self.assertTrue(s["brick_red"]["files"]["diffuse"].endswith("_4k.jpg"))
        # ambientCG fallback: zip unpacked safely, displacement dropped, traversal entry contained
        self.assertEqual(s["linen"]["source"], "ambientcg")
        self.assertIn("rough", s["linen"]["files"])
        self.assertNotIn("disp", s["linen"]["files"])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "RawAssets", "surfaces", "evil_Color.jpg")))
        self.assertNotIn("unicorn", s)
        # HDRI avoids the studio even though it is more popular
        self.assertEqual(lock["hdris"]["night"]["id"], "city_night_street")
        # model: fbx + per-material texture groups
        m = lock["models"]["crate"]
        self.assertTrue(m["files"]["mesh"].endswith(".fbx"))
        self.assertEqual(set(m["material_groups"]["wooden_crate_02"]), {"diffuse", "normal_gl", "rough", "ao"})
        for kind in ("surfaces", "hdris", "models"):
            for e in lock[kind].values():
                for rel in list(e["files"].values()):
                    self.assertTrue(os.path.exists(os.path.join(self.tmp, "RawAssets", rel)), rel)
        credits = open(os.path.join(self.tmp, "RawAssets", "CREDITS.md")).read()
        self.assertIn("Red Brick 03", credits)
        self.assertIn("CC0", credits)
        # second run downloads nothing new (files already there)
        n_before = len([c for c in http.calls if "dl.polyhaven.org" in c])
        F.main(["--project", self.tmp, "--catalog", self.cat], http=http)
        n_after = len([c for c in http.calls if "dl.polyhaven.org" in c])
        self.assertEqual(n_before, n_after)

    def test_only_keeps_other_kinds_in_lock(self):
        http = FakeHttp()
        F.main(["--project", self.tmp, "--catalog", self.cat], http=http)
        F.main(["--project", self.tmp, "--catalog", self.cat, "--only", "hdris"], http=http)
        lock = json.load(open(os.path.join(self.tmp, "RawAssets", F.LOCK_NAME)))
        self.assertIn("brick_red", lock["surfaces"])
        self.assertIn("crate", lock["models"])

    def test_sounds_need_a_key_and_stay_cc0(self):
        http = FakeHttp()
        F.main(["--project", self.tmp, "--catalog", self.cat, "--freesound-key", ""], http=http)
        lock = json.load(open(os.path.join(self.tmp, "RawAssets", F.LOCK_NAME)))
        self.assertEqual(lock["sounds"], {})
        self.assertFalse(any(F.FS_API in c for c in http.calls))
        F.main(["--project", self.tmp, "--catalog", self.cat, "--freesound-key", "KEY", "--only", "sounds"], http=http)
        lock = json.load(open(os.path.join(self.tmp, "RawAssets", F.LOCK_NAME)))
        self.assertEqual(lock["sounds"]["rain"]["id"], "11")            # the CC-BY result is never picked
        self.assertTrue(lock["sounds"]["rain"]["files"]["audio"].endswith(".ogg"))
        self.assertIn("brick_red", lock["surfaces"])                      # other kinds kept
        self.assertIn("Freesound", open(os.path.join(self.tmp, "RawAssets", "CREDITS.md")).read())

    def test_dry_run_downloads_nothing(self):
        http = FakeHttp()
        self.assertEqual(F.main(["--project", self.tmp, "--catalog", self.cat, "--dry-run"], http=http), 0)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "RawAssets")))

    def test_real_catalog_is_valid(self):
        cat = json.load(open(F.DEFAULT_CATALOG))
        seen = {}
        for slot, e in cat["surfaces"].items():
            self.assertTrue(e["keywords"], slot)
            for mi in e["apply_to"]:
                self.assertNotIn(mi, seen, "%s is in both %s and %s" % (mi, seen.get(mi), slot))
                seen[mi] = slot
        for slot, e in cat["models"].items():
            self.assertTrue(e["props"], slot)


if __name__ == "__main__":
    unittest.main()
