import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Content", "Python"))
import importlib.util

spec = importlib.util.spec_from_file_location("vehicles", os.path.join(sys.path[0], "echo_kit", "vehicles.py"))
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)


class DroppedModel(unittest.TestCase):
    def test_fit_lays_it_along_x_on_the_ground(self):
        # a model 200 wide in x, 500 long in y, floating at z 50, off centre
        k, yaw, loc = V.fit((100.0, 0.0, 50.0), (300.0, 500.0, 200.0), length=1000.0)
        self.assertEqual((k, yaw), (2.0, 90.0))
        for got, want in zip(loc, (500.0, -400.0, -100.0)):
            self.assertAlmostEqual(got, want)

    def test_no_folder_no_model(self):
        self.assertIsNone(V.drop_file(os.path.join(os.path.dirname(__file__), "nowhere")))


if __name__ == "__main__":
    unittest.main()
