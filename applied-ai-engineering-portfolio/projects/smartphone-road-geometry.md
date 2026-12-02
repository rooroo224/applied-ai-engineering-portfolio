# Smartphone Road Geometry – Metric 3D reconstruction

## Research problem

Low-cost road mapping is attractive, but a visually plausible 3D reconstruction may have incorrect scale, surface geometry or orientation. This project investigates whether smartphone observations can support physically meaningful road measurements and whether data-driven geometric correction improves them.

## Technical work

My work includes smartphone data acquisition, terrestrial LiDAR reference mapping, sensor calibration and alignment, evaluation of 3D reconstruction methods, metric scale recovery and experiments with geometric correction and learned refinement. The research distinguishes phone-only inference from a separate configuration using public geospatial information. Terrestrial reference scans support development and evaluation, not the intended phone-only deployment.

## Engineering lessons

- Separate the accuracy of metric placement from the accuracy of the reconstructed surface.
- Preserve the distinction between development reference data and inputs available at deployment.
- Fit methods on development observations and evaluate on reserved observations; a visually attractive cloud is not a substitute for error analysis.

## Public example

[`portfolio/metric_alignment.py`](../portfolio/metric_alignment.py) demonstrates a conventional least-squares 3D similarity transform using singular value decomposition. It fits scale, proper rotation and translation to synthetic paired control points, then evaluates the estimated transformation on held-out points. It requires known correspondences and a nondegenerate spatial configuration; it is not a complete reconstruction, calibration, registration or learning pipeline.

The artificial experiment has known scale, rotation and translation and relatively small control-point noise. Its error statistics demonstrate the behaviour of the example only and must not be interpreted as smartphone mapping performance in the real world.

[Return to portfolio](../README.md)
