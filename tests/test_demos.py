import unittest
import numpy as np
from portfolio.sensor_quality import align_nearest, cross_section_area, report_profile, fuse_scalar
from portfolio.vehicle_geometry import rectangle, footprint_gap
from portfolio.metric_alignment import fit_similarity, rmse_m


class SensorTests(unittest.TestCase):
    def test_alignment_and_rejection(self):
        a = align_nearest([0, .09, .5], [.01,.1], .03)
        np.testing.assert_array_equal(a.index,[0,1,1])
        np.testing.assert_array_equal(a.accepted,[True,True,False])

    def test_invalid_times(self):
        with self.assertRaises(ValueError):
            align_nearest([1], [1,0], .1)

    def test_trapezoid_area(self):
        self.assertAlmostEqual(cross_section_area([0,1,2],[0,1,0]),1.)

    def test_incomplete_profile(self):
        self.assertIsNone(report_profile([0,.5],[1,1],required_span_m=2.)["area_m2"])

    def test_inverse_variance_fusion(self):
        mean, var = fuse_scalar([0., 10.], [4., 1.])
        self.assertAlmostEqual(mean, 8.)
        self.assertAlmostEqual(var, .8)
        self.assertEqual(fuse_scalar([3., np.nan], [1., np.nan], accepted=[True,False]), (3.,1.))
        self.assertEqual(fuse_scalar([3.], [1.], accepted=[False]), (None,None))

    def test_invalid_fusion_variance(self):
        with self.assertRaises(ValueError):
            fuse_scalar([1.], [0.])


class GeometryTests(unittest.TestCase):
    def test_separated(self):
        self.assertAlmostEqual(footprint_gap(rectangle([0,0],4,2,0),rectangle([5,0],4,2,0)),1.)

    def test_overlap_and_touch(self):
        a = rectangle([0,0],4,2,0)
        for x in (2,4):
            self.assertAlmostEqual(footprint_gap(a,rectangle([x,0],4,2,0)),0.)

    def test_symmetric(self):
        a,b = rectangle([0,0],4,2,.4),rectangle([5,3],3,1,.7)
        self.assertAlmostEqual(footprint_gap(a,b),footprint_gap(b,a))


class MetricTests(unittest.TestCase):
    def test_recover_similarity(self):
        x = np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,1]],float)
        r = np.array([[0,-1,0],[1,0,0],[0,0,1]])
        y = 2.5 * (x @ r.T) + [1,2,3]
        sim = fit_similarity(x,y)
        self.assertAlmostEqual(sim.scale,2.5)
        self.assertLess(rmse_m(sim.apply(x),y),1e-12)
        self.assertAlmostEqual(np.linalg.det(sim.rotation),1.)

    def test_degenerate_configuration(self):
        x = np.zeros((4,3))
        with self.assertRaises(ValueError):
            fit_similarity(x,x)


if __name__ == "__main__":
    unittest.main()
