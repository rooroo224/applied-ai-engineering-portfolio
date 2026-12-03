# Smartphone Road Geometry — Metric 3D reconstruction

[← Portfolio](../README.md) · [RUDI](rudi.md) · [AutoDetect](autodetect.md)

**3D computer vision · LiDAR reference mapping · Calibration · Sensor fusion · Geometric learning**

A visually convincing 3D reconstruction may still have the wrong physical scale, surface geometry or orientation. This ongoing project investigates engineering-scale road measurements from low-cost smartphone observations and learning-based refinement.

![Smartphone-derived reconstructed road scene](../assets/research/road-reconstruction.webp)

> **Public research overview:** the photographs, point-cloud views and animations are selected qualitative illustrations. They do not contain raw scans, trained weights or unpublished quantitative evaluation. The separate runnable demo uses artificial paired points and does not implement the private reconstruction or refinement system.

## From video to 3D geometry

![Phone video preview and corresponding saved reconstructed scene](../assets/research/phone-and-reconstruction.gif)

*Curated phone video and reconstructed point-cloud preview from the research README. Identifying regions in the phone preview are obscured. Dark gaps indicate missing or filtered observations. This visual does not establish metric accuracy.*

## Data acquisition and calibration

| Acquisition platform | Calibration |
| :---: | :---: |
| <img src="../assets/research/trolley-assembly.webp" width="270" alt="Workshop photograph of sensor trolley"> | <img src="../assets/research/calibration-board.webp" width="460" alt="Cropped checkerboard observations with LiDAR projections"> |
| Trolley platform used for sensor integration | Checkerboard observations used to constrain the camera–LiDAR relationship |

![Measured LiDAR points projected into phone images](../assets/research/lidar-projection.webp)

*Selected foreground crops illustrating the projection of measured LiDAR returns into original phone images.*

The field setup combines smartphone images, phone GNSS/IMU and independent terrestrial LiDAR reference acquisition. My work includes data acquisition, synchronization and calibration, 3D reconstruction, metric placement, reference comparison and geometric refinement experiments.

## Measured LiDAR mapping gallery

| Accumulating measured LiDAR scans | Camera-coloured terrestrial LiDAR |
| :---: | :---: |
| ![Chronological accumulation of measured Ouster returns](../assets/research/scan-accumulation-preview.gif) | ![Rotating measured camera-coloured LiDAR returns](../assets/research/observed-rgb-lidar.gif) |
| Condensed animation of measured scans using saved poses; plan view and sensor-local range view. | Geometry from the terrestrial scanner; colour from the phone images. |

The scan-accumulation preview is a reduced, frame-subsampled rendition of a qualitative research animation, with the recording label and date obscured. It illustrates the reference-map acquisition workflow, not an independent accuracy result. Neither animation distributes a raw point-cloud dataset.

## Public geospatial context

![Classified airborne ground observations](../assets/research/airborne-ground.webp)

*Public Geobasis NRW classified airborne ground returns, coloured by elevation. These contextual observations support a separate geospatial-assisted research configuration, not the phone-only inference requirement.*

## Architecture — development versus deployment

```mermaid
flowchart TD
    A[Phone images and motion data] --> B[Initial 3D reconstruction]
    B --> C[Metric placement]
    C --> D[Geometric refinement]
    D --> E[Road surface and profile estimates]
    P[Optional public geospatial layers] -. separate configuration .-> C
    F[Independent terrestrial LiDAR scans] --> G[Development and reference evaluation]
    E --> G
```

Independent reference scans support development and evaluation. They are not required at inference in the intended phone-only configuration. A separate research configuration investigates public geospatial assistance.

## Public demonstration — metric alignment and held-out evaluation

![Synthetic held-out metric alignment](../assets/metric_alignment.png)

![Synthetic held-out error comparison on a logarithmic scale](../assets/demos/metric-error.svg)

The example estimates scale, rotation and translation from 24 noisy synthetic correspondences using a conventional SVD-based similarity transform. It evaluates the estimated transformation on 56 other points. The held-out 3D RMSE is 7.8 mm in this artificial problem, versus 4.687 m under the intentionally misaligned identity assumption. These numbers **are not smartphone mapping accuracy**.

**[Inspect the runnable Python code](../portfolio/metric_alignment.py)** · [Tests](../tests/test_demos.py) · [Synthetic metrics](../assets/demo_results.json)

## Engineering lessons

- Global metric placement and local surface accuracy must be evaluated separately.
- A visually plausible point cloud does not prove that physical distances are correct.
- Reference information used for development must be kept separate from deployment inputs and reserved evaluation observations.

[← Return to portfolio](../README.md)
