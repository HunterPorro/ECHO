"""Offline tests for the doctor (first-run checks): it runs against the fake `unreal`, flags a missing engine
call with what it costs, and orders the report failures first."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import mock_run  # noqa: E402

if "unreal" not in sys.modules:
    sys.modules["unreal"] = mock_run.make_unreal()
import echo_kit.doctor as DR  # noqa: E402


class Doctor(unittest.TestCase):
    def test_runs_and_reports(self):
        res = DR.run(write=False)
        self.assertEqual(len(res), len(DR.checks()))
        lines = DR.report_lines(res)
        self.assertTrue(lines[-1].endswith("failures"))

    def test_missing_call_is_named_with_its_cost(self):
        saved = DR._has
        DR._has = lambda path: path != "PlayerController.is_input_key_down"
        try:
            res = DR.run(write=False)
        finally:
            DR._has = saved
        bad = [r for r in res if r[3].startswith("unreal.PlayerController.is_input_key_down missing")]
        self.assertEqual(len(bad), 1)
        self.assertEqual(bad[0][0], DR.WARN)
        self.assertIn("defaults", bad[0][3])

    def test_missing_plugin_is_a_failure_listed_first(self):
        results = [(DR.PASS, "a", "x", "ok", ""), (DR.WARN, "b", "y", "meh", "fix y"),
                   (DR.FAIL, "c", "z", "broken", "fix z")]
        lines = DR.report_lines(results)
        self.assertTrue(lines[0].startswith("FAIL"))
        self.assertTrue(lines[1].startswith("WARN"))
        self.assertEqual(lines[-1], "1 passed, 1 warnings, 1 failures")
        saved = DR._has
        DR._has = lambda path: path != "MoviePipelinePrimaryConfig"
        try:
            res = DR.run(write=False)
        finally:
            DR._has = saved
        self.assertTrue(any(r[0] == DR.FAIL and "MoviePipelinePrimaryConfig" in r[3] for r in res))

    def test_every_api_name_is_dotted_from_unreal(self):
        for area, path, _c in DR.API:
            self.assertFalse(path.startswith("unreal."), path)
            self.assertIn(area, ("directors", "build", "render"))


if __name__ == "__main__":
    unittest.main()
