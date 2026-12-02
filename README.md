# Applied AI Engineering Portfolio (Demo)

**Rohan Krishna Balaji** · Research Engineer · Applied AI, Machine Learning & Scientific Software

I work at the intersection of machine learning, computer vision, sensor data processing and engineering. My research at RWTH Aachen University focuses on extracting reliable physical measurements and actionable information from real-world observations. My previous industry experience includes machine learning, predictive modelling and software development.

![Smartphone-derived road point cloud](assets/research/road-reconstruction.webp)

*Qualitative research visualization, not a field accuracy claim.*

## About this public repository

This is a **public, deliberately sanitized demonstration portfolio** for recruiters and technical collaborators. It summarizes three research projects whose complete source code, datasets, trained models, detailed methods and unpublished experimental results are maintained separately in private repositories. Those materials are not distributed here because of ongoing publications, institutional and project-related confidentiality requirements, and data protection considerations.

The diagrams are high-level summaries of the actual research directions. The runnable Python examples were independently prepared for this public portfolio with AI assistance and use only synthetic data. They illustrate selected engineering concepts; they are **not extracts from the private research code**, full research implementations, or evidence of real-world research performance. They should be evaluated as demonstrations, not as reproduction packages for the papers.

Selected research images and animations complement the synthetic demonstrations. See [media provenance](MEDIA_PROVENANCE.md) for attribution and usage terms.

## Selected projects

| Project | Problem addressed | Technical areas | Public demonstration |
|---|---|---|---|
| [RUDI – Robotic infrastructure inspection](projects/rudi.md) | Estimate infrastructure geometry from multiple sensors and identify unreliable measurements | Python, ROS 2, LiDAR, camera perception, GNSS/IMU, sensor fusion, quality assessment | [Time alignment, variance-weighted fusion and measurement gating](portfolio/sensor_quality.py) |
| [AutoDetect – Traffic perception and geometry](projects/autodetect.md) | Estimate vehicle geometry and motion to support traffic interaction analysis | RGB/thermal computer vision, object detection, tracking, camera geometry, synthetic data, quantitative validation | [Oriented vehicle footprints and geometric clearance](portfolio/vehicle_geometry.py) |
| [Smartphone Road Geometry – Metric reconstruction](projects/smartphone-road-geometry.md) | Recover engineering-scale 3D road geometry from smartphone observations | 3D vision, LiDAR reference mapping, camera calibration, metric alignment, learning-based geometric refinement | [3D similarity alignment and held-out error evaluation](portfolio/metric_alignment.py) |

## 01 · Reliable multisensor measurements

The RUDI project combines robotic sensing and computational geometry to support automated infrastructure inspection. A key design question is whether a measurement is sufficiently supported by the observations to be reported at all.

```mermaid
flowchart LR
    A[LiDAR] --> D[Acquisition and alignment]
    B[Camera] --> D
    C[GNSS / IMU] --> D
    D --> E[Perception and geometry]
    E --> F[Measurement quality checks]
    F --> G[Engineering measurements and reports]
```

![Synthetic sensor time alignment showing accepted and rejected observations](assets/sensor_alignment.png)

![Synthetic signal with variance-weighted sensor fusion](assets/sensor_fusion.png)

In the illustrative example, a missing sensor interval causes six of 41 reference timestamps to be rejected. A separate synthetic profile passes a simple coverage gate when fully observed and is withheld when truncated. The fusion example combines independent noisy measurements and falls back to the available sensor when a second observation is rejected.

[Project details and scope](projects/rudi.md) · [Python implementation](portfolio/sensor_quality.py)

## 02 · From image observations to physical geometry

AutoDetect investigates vehicle geometry and motion from traffic video, including thermal imagery. Image-level performance is not sufficient when the downstream task depends on physical distances and object orientation. The research therefore separates image observations from metric validation.

```mermaid
flowchart LR
    A[Video observations] --> B[Detection and association]
    C[Calibration and road reference] --> D[Metric geometry estimation]
    B --> D
    D --> E[Trajectory and footprint estimates]
    E --> F[Geometric evaluation]
```

### Research visual examples

![Privacy-masked RGB and aligned thermal observation](assets/research/rgb-thermal.jpg)

*R-LiViT paired observation (CC BY 4.0), cropped and privacy-masked.*

![Orthophoto, airborne LiDAR and terrain](assets/research/geospatial-context.jpg)

*Static geospatial reference imagery from Geobasis NRW; independent views and scales.*

### Synthetic geometry example

![Synthetic oriented rectangles demonstrating changing clearance at fixed centre distance](assets/vehicle_footprints.png)

The public example starts from known synthetic poses and dimensions. It illustrates how a fixed centre-to-centre distance of 4.78 m can correspond to different footprint gaps (0.50 m or 1.50 m) when orientation changes. It does not infer pose from thermal images or establish real traffic-safety accuracy.

[Project details and scope](projects/autodetect.md) · [Python implementation](portfolio/vehicle_geometry.py)

## 03 · Metric 3D alignment and validation

This project investigates how smartphone-derived reconstructions can support physical road measurements. Terrestrial LiDAR provides reference geometry during development and evaluation, while the intended phone-only deployment does not require the terrestrial scanner. A second research configuration investigates public geospatial assistance.

```mermaid
flowchart TD
    A[Phone images and motion data] --> B[Initial 3D reconstruction]
    B --> C[Metric placement]
    C --> D[Geometric refinement]
    D --> E[Road surface and profile estimates]
    F[Independent reference scans] --> G[Development and evaluation]
    E --> G
    P[Optional public geospatial data] -. separate configuration .-> C
```

### Research visual examples

| Acquisition platform | Calibration observations |
| --- | --- |
| <img src="assets/research/trolley-assembly.webp" width="240" alt="Workshop trolley"> | <img src="assets/research/calibration-board.webp" width="440" alt="Checkerboard calibration crops"> |

![Camera and LiDAR projection](assets/research/lidar-projection.webp)

*Measured LiDAR points projected into cropped phone images.*

![Rotating camera-coloured LiDAR scan](assets/research/observed-rgb-lidar.gif)

*Animated rendered view of measured terrestrial LiDAR returns, coloured using phone imagery. No raw scan or accuracy claim is supplied.*

### Synthetic alignment example

![Synthetic held-out metric alignment](assets/metric_alignment.png)

The public example fits a standard similarity transform to 24 noisy synthetic control points and evaluates it on 56 other points. It recovers a known scale of 1.75 as approximately 1.751. The held-out 3D RMSE is 7.8 mm for this artificial problem. **This number is not smartphone reconstruction accuracy, a field validation result or evidence of the private learned refinement model.**

[Project details and scope](projects/smartphone-road-geometry.md) · [Python implementation](portfolio/metric_alignment.py)

## Run the examples

Python 3.10+ and a standard terminal are sufficient. No GPU, external datasets, credentials or hardware are required.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m portfolio.run_demos --out demo_outputs
```

The last command produces four figures and a machine-readable JSON summary. [Precomputed synthetic results](assets/demo_results.json) are included for convenient review. The examples use fixed random seeds, and the repository includes 11 unit tests and a GitHub Actions workflow to run the tests and demonstrations on pushes and pull requests.

```text
portfolio/       Runnable, independent Python examples
projects/        Sanitized descriptions and technical notes
assets/          Synthetic demonstration outputs and curated research visuals
tests/           Unit tests for geometry, alignment, fusion and error handling
```

## Broader technical background

- **Applied AI:** Python, PyTorch, scikit-learn, computer vision, semantic segmentation, model evaluation and experimental design.
- **Data and engineering:** NumPy, Pandas, SciPy, SQL, MongoDB, numerical optimization, scientific computing and multimodal sensor processing.
- **Software development and deployment:** Docker, Kubernetes, Microsoft Azure, Azure DevOps, REST APIs and ROS 2.

The broader skills listed here describe my professional background, not dependencies or features implemented in every public example.

## Further discussion

I am happy to discuss the engineering decisions, implementation challenges, evaluation strategy and lessons learned from these projects in a technical interview. Additional research material can be shared only where appropriate permissions and publication constraints allow.

[GitHub profile](https://github.com/rooroo224)
