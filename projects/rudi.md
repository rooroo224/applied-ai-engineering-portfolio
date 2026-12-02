# RUDI — Robotic infrastructure inspection

[← Portfolio](../README.md) · [AutoDetect](autodetect.md) · [Smartphone Road Geometry](smartphone-road-geometry.md)

**Applied AI · Multisensor fusion · Scientific software · Measurement reliability**

Manual roadside drainage inspection is labor-intensive and provides limited spatial coverage. RUDI investigates robotic sensing and quantitative inspection to support infrastructure maintenance decisions.

> **Public project overview:** this page describes my engineering contribution at a high level. The complete institutional research implementation and unpublished experiments remain private. All numerical plots labelled synthetic are independent portfolio examples, not measured RUDI results.

![Conceptual illustration of roadside ditch inspection with a mobile robot and LiDAR cross-section](../assets/demos/rudi-inspection.svg)

*Original conceptual illustration; not a photograph or measured scan.*

## Real research context

The completed mFUND project (08/2024–01/2026) is publicly documented by Germany's Federal Ministry of Transport. The official page includes an ISAC photograph of the mobile inspection robot and a description of its LiDAR/camera workflow.

**[View the official project description and robot photograph](https://www.bmv.de/SharedDocs/DE/Artikel/mFUND/Projekte/rudi.html)**  
[Published dataset catalogue entry — Automated Roadside Drainage Ditch Inspection Indicators](https://data.gov.de/suche/daten/automated-roadside-drainage-ditch-inspection-indicators-rwth-aachen)

The research uses a mobile platform equipped with LiDAR, cameras, GNSS and inertial sensing. My work includes sensor integration, Python/ROS 2 data processing, semantic segmentation, geometric measurement, quality screening and quantitative evaluation. The project is collaborative; this portfolio describes my contribution rather than claiming sole ownership of institutional work.

## Architecture

```mermaid
flowchart TD
    L[LiDAR point clouds] --> A[Acquisition and alignment]
    C[Camera observations] --> A
    G[GNSS / IMU] --> A
    A --> P[Perception and geometric processing]
    P --> Q{Measurement quality checks}
    Q -->|Supported| R[Geometry and inspection indicators]
    Q -->|Insufficient evidence| W[Flag for review]
    R --> V[Reference comparison and reporting]
```

| Engineering area | What I worked on |
|---|---|
| Acquisition | ROS 2 sensor messages, point-cloud and image processing |
| Geometry | Cross-sections, slope and obstruction-related measurements |
| Perception | Integrating semantic predictions with spatial observations |
| Reliability | Coverage checks, reference comparisons and failure-case analysis |

## From observations to measurements

![Illustrative LiDAR sampling, semantic labels and concave ditch cross-section with obstruction](../assets/demos/rudi-perception.svg)

A ditch is a depression: the floor lies below the bank tops. Spatial observations and camera-derived labels help identify the banks, floor and potential obstructions. Local cross-sections support geometric quantities, while observation-quality checks determine whether a number should be reported. The illustrations are synthetic, not recorded RUDI data or the production algorithm.

## Public demonstration 1 — time alignment

![Synthetic timestamp alignment](../assets/sensor_alignment.png)

Real sensors can have different update rates, timing offsets or missing intervals. The independent Python example matches nearby timestamps and rejects observations outside a tolerance. In this artificial sequence, 35 of 41 matches are accepted and six are rejected.

## Public demonstration 2 — reliable measurement reporting

![Synthetic profile completeness screening](../assets/demos/profile-coverage.svg)

The independent numerical example integrates a 2 m wide, 0.60 m deep triangular channel to 0.60 m². Depth increases downward from the bank-top datum, so the floor is below both banks. With only 67% of the reference span observed, the illustrative 90% reporting gate withholds the area. The dashed amber line denotes the known synthetic reference, not recovered observations. This span gate cannot detect every missing interior surface.

## Public demonstration 3 — sensor fusion

![Synthetic variance-weighted sensor fusion](../assets/sensor_fusion.png)

Two independent noisy scalar observations are combined by inverse-variance weighting, with rejected samples excluded. The synthetic fusion RMSE is 0.113 versus 0.178 for the always-available noisy sensor, in arbitrary units. The example assumes unbiased independent errors and known variances; it is not the actual RUDI estimator.

**[Inspect the runnable Python code](../portfolio/sensor_quality.py)** · [Tests](../tests/test_demos.py) · [Synthetic metrics](../assets/demo_results.json)

## Engineering lessons

- A reported number is not necessarily a trustworthy physical measurement.
- Calibration, time alignment and data completeness matter as much as the model.
- Explicit failure states and reference-based validation are essential when deploying AI in engineering workflows.

[← Return to portfolio](../README.md)
