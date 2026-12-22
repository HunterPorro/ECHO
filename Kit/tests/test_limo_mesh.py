import os
import unittest
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Content", "Python"))
import importlib.util

spec = importlib.util.spec_from_file_location("limo_mesh", os.path.join(sys.path[0], "echo_kit", "limo_mesh.py"))
LM = importlib.util.module_from_spec(spec)
spec.loader.exec_module(LM)


class LimoGeometry(unittest.TestCase):
    def setUp(self):
        self.parts = LM.build_parts()

    def test_size_and_materials(self):
        pts = [p for polys in self.parts.values() for poly in polys for p, _ in poly]
        for axis, want in ((0, 663.0), (1, 214.0), (2, 159.0)):
            span = max(p[axis] for p in pts) - min(p[axis] for p in pts)
            self.assertAlmostEqual(span, want, delta=12.0)
        self.assertGreaterEqual(min(p[2] for p in pts), -0.01)
        for m in ("MIC1_Limo_Paint", "MIC1_Glass_Car", "MIC1_Tire", "MIC1_Chrome", "MIC1_E_Headlight",
                  "MIC1_E_Taillight", "MIC1_Steel_Black"):
            self.assertTrue(self.parts.get(m), m)

    def test_sides_face_outward(self):
        for m in ("MIC1_Limo_Paint", "MIC1_Glass_Car"):
            for poly in self.parts[m]:
                pts = [p for p, _ in poly]
                n = LM._newell(pts)
                mid = [sum(p[i] for p in pts) / len(pts) for i in range(3)]
                if 137.0 < mid[0] < 157.0 and mid[2] > 98.0:
                    continue                        # the mirrors have inner faces
                if abs(mid[1]) > 80.0 and abs(n[1]) > 2 * (abs(n[0]) + abs(n[2])):
                    self.assertGreater(n[1] * mid[1], 0.0, (m, mid))


if __name__ == "__main__":
    unittest.main()
