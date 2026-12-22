import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import fetch_dressing as FF   # noqa: E402


class TextureGroups(unittest.TestCase):
    def test_prefixed_and_plain_maps(self):
        keys = ["leaves_diff", "leaves_alpha", "leaves_nor_gl", "leaves_nor_dx", "Diffuse", "Rough", "nor_dx",
                "pot_diff", "blend", "fbx", "arm"]
        g = FF.texture_groups(dict((k, {}) for k in keys))
        self.assertEqual(sorted(g), ["base", "leaves", "pot"])
        self.assertEqual(g["leaves"], {"color": "leaves_diff", "alpha": "leaves_alpha", "normal": "leaves_nor_dx"})
        self.assertEqual(g["base"], {"color": "Diffuse", "rough": "Rough", "normal": "nor_dx"})

    def test_group_without_colour_is_dropped(self):
        self.assertEqual(FF.texture_groups({"trunk_rough": {}}), {})


if __name__ == "__main__":
    unittest.main()
