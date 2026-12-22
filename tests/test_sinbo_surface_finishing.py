"""Tests for scripts/sinbo_surface_finishing.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_surface_finishing as ssf  # noqa: E402


class TestSuggest(unittest.TestCase):
    def test_al_corrosion_wear(self):
        ids = [r["id"] for r in ssf.suggest("al6061", "corrosion,wear")]
        self.assertIn("anodize3", ids)
        self.assertNotIn("zinc-plate", ids)

    def test_steel_corrosion(self):
        ids = [r["id"] for r in ssf.suggest("steel", "corrosion")]
        self.assertIn("zinc-plate", ids)
        self.assertIn("black-oxide", ids)
        self.assertNotIn("anodize2", ids)

    def test_material_only(self):
        ids = [r["id"] for r in ssf.suggest("ss", "")]
        self.assertIn("passivation", ids)
        self.assertNotIn("anodize2", ids)

    def test_no_match(self):
        self.assertEqual(ssf.suggest("plastic", "wear"), [])


class TestBuild(unittest.TestCase):
    def test_hole_build(self):
        r = ssf.build("anodize2", 20, "hole", 0.01)
        self.assertAlmostEqual(r["change_mm"], -0.02)
        self.assertAlmostEqual(r["new_dimension_mm"], 19.98)

    def test_shaft_build(self):
        r = ssf.build("anodize2", 20, "shaft", 0.01)
        self.assertAlmostEqual(r["new_dimension_mm"], 20.02)

    def test_default_midpoint(self):
        r = ssf.build("anodize2", 20, "hole")
        self.assertAlmostEqual(r["build_mm"], 0.015)

    def test_no_build_finish(self):
        r = ssf.build("bead-blast", 20, "hole")
        self.assertEqual(r["new_dimension_mm"], 20.0)
        self.assertEqual(r["change_mm"], 0.0)

    def test_invalid_fit(self):
        with self.assertRaises(SystemExit):
            ssf.build("anodize2", 20, "nonsense", 0.01)


class TestInfo(unittest.TestCase):
    def test_info(self):
        f = ssf.info("zinc-plate")
        self.assertIn("steel", f["mats"])
        self.assertEqual(f["thick"], (0.005, 0.012))

    def test_unknown_finish(self):
        with self.assertRaises(SystemExit):
            ssf.info("magic-coat")


class TestCLI(unittest.TestCase):
    def test_build_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = ssf.main(["build", "--finish", "anodize2", "--dim", "20",
                           "--fit", "hole", "--thick", "0.01", "--json"])
        self.assertEqual(rc, 0)
        self.assertAlmostEqual(json.loads(buf.getvalue())["new_dimension_mm"], 19.98)

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = ssf.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("SF-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()