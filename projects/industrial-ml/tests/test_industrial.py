import tempfile
import unittest
from pathlib import Path

import numpy as np
from fastapi.testclient import TestClient

from app import create_app
from train import choose_threshold, generate, train


class IndustrialTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.report = train(Path(cls.tmp.name))
        cls.app = create_app(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_seed(self):
        x, y = generate()
        xx, yy = generate()
        np.testing.assert_array_equal(x, xx)
        np.testing.assert_array_equal(y, yy)

    def test_cost_threshold(self):
        y = np.array([0, 0, 1, 1])
        p = np.array([.1, .3, .4, .8])
        c = choose_threshold(y, p)
        self.assertGreater(c, .3)
        self.assertLessEqual(c, .4)

    def test_split_and_metrics(self):
        r = self.report
        self.assertEqual(r["split"], {"train": 3600, "validation": 1200, "test": 1200})
        self.assertEqual(sum(r["test"]["confusion"].values()), 1200)
        self.assertGreater(r["test"]["roc_auc"], .65)
        self.assertEqual(r["test"]["threshold"], r["validation"][r["selected"]]["threshold"])

    def test_service(self):
        with TestClient(self.app) as c:
            self.assertEqual(c.get("/health").json()["status"], "ready")
            self.assertEqual(c.get("/").status_code, 200)
            self.assertEqual(c.get("/metrics").json()["selected"], self.report["selected"])
            r = c.post("/predict", json=dict(temperature_c=65, vibration_mm_s=2,
                                            current_a=10, load_pct=60))
            self.assertEqual(r.status_code, 200)
            self.assertTrue(0 <= r.json()["probability"] <= 1)

    def test_invalid_and_drift(self):
        with TestClient(self.app) as c:
            sample = dict(temperature_c=65, vibration_mm_s=2, current_a=10, load_pct=60)
            self.assertEqual(c.post("/predict", json={**sample, "load_pct": 101}).status_code, 422)
            self.assertEqual(c.post("/predict", json={**sample, "secret": "x"}).status_code, 422)
            self.assertEqual(c.post("/predict", json={**sample, "temperature_c": "NaN"}).status_code, 422)
            r = c.post("/predict", json={**sample, "vibration_mm_s": 25}).json()
            self.assertEqual(r["decision"], "review_out_of_reference")
            self.assertIn("vibration_mm_s", r["outside_reference"])


if __name__ == "__main__":
    unittest.main()
