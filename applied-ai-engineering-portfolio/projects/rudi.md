# RUDI – Robotic infrastructure inspection

## Research problem

Manual infrastructure inspections can be labor-intensive and provide only sparse measurements. The RUDI research investigates whether a mobile sensing system can estimate roadside drainage geometry and support engineering assessments while flagging insufficient observations.

## Technical work

My work includes integrating real sensor streams, developing data-processing and geometric-analysis pipelines, working with semantic segmentation and evaluating measurements against reference observations. The research combines ROS 2, LiDAR, cameras, GNSS and inertial sensing. Relevant engineering outputs include cross-sectional geometry, obstruction-related measurements and slope assessment. The full workflow includes separate acquisition, processing and evaluation stages.

## Engineering lessons

- Multiple sensors do not automatically improve accuracy: timing, calibration and measurement quality must be considered.
- A valid numerical result can still be physically misleading when important surfaces have not been observed.
- Report failure cases and limitations alongside performance measurements rather than silently accepting every result.

## Public example

[`portfolio/sensor_quality.py`](../portfolio/sensor_quality.py) implements nearest-timestamp matching with a tolerance, inverse-variance fusion of independent scalar observations and simple profile integration with a span-based acceptance gate. The examples use invented data and standard mathematical operations. They do not implement the private research system's complete sensor fusion, segmentation or measurement-quality methods.

**Illustrative results:** 35 of 41 synthetic timestamps match within tolerance, the complete triangular profile integrates to 0.60 m², and a truncated profile with 67% span is withheld. A variance-weighted scalar estimate has RMSE 0.113 versus 0.178 for the always-available noisy sensor on the same synthetic reference times. These values are not field results. The scalar example assumes independent unbiased noise and known variances; the simple span gate does not detect every internal coverage gap.

[Return to portfolio](../README.md)
