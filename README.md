# Applied AI Engineering Portfolio

**Rohan Krishna Balaji** · Research Engineer · Applied AI, Machine Learning & Scientific Software

I develop machine learning and engineering software that turns complex observations into useful, measurable outputs. My work at RWTH Aachen University combines multimodal perception, sensor data processing, scientific computing and experimental validation. My previous industry experience includes predictive analytics, automated ML software and model deployment.

[![Synthetic demo tests](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/tests.yml)

![Selected smartphone-derived road point cloud](assets/research/road-reconstruction.webp)

*Qualitative visualization from ongoing road reconstruction research.*

> **Public demonstration portfolio.** The three full research repositories, original source code, raw datasets, model weights, detailed methods and unpublished results remain private because of ongoing publications, institutional obligations and data protection. Selected research illustrations are shared for technical presentation only. The runnable code in this repository consists of independently prepared, AI-assisted examples using synthetic data or user-supplied documents, not the original research implementations. [Media provenance and licensing](MEDIA_PROVENANCE.md).

## Selected projects

| [01 · RUDI](projects/rudi.md) | [02 · AutoDetect](projects/autodetect.md) | [03 · Smartphone Road Geometry](projects/smartphone-road-geometry.md) |
| :---: | :---: | :---: |
| [![Conceptual robotic ditch inspection](assets/demos/rudi-inspection.svg)](projects/rudi.md) | [![RGB and thermal imagery](assets/research/rgb-thermal.jpg)](projects/autodetect.md) | [![Rotating measured LiDAR point cloud](assets/research/observed-rgb-lidar.gif)](projects/smartphone-road-geometry.md) |
| Multisensor infrastructure inspection | Thermal/RGB perception and vehicle geometry | Metric 3D reconstruction and reference mapping |
| Sensor fusion · ROS 2 · measurement quality | Computer vision · tracking · geometry | Calibration · point clouds · SLAM · refinement |
| [Project gallery & technical work](projects/rudi.md) | [Project gallery & technical work](projects/autodetect.md) | [Project gallery & technical work](projects/smartphone-road-geometry.md) |

## 01 · RUDI — reliable multisensor inspection

The research combines a mobile robot, LiDAR, camera and positioning sensors to extract engineering measurements and identify insufficient observations. A key design question is whether a numerical estimate has adequate physical evidence to be reported.

[Official RUDI project profile and robot photograph (Federal Ministry of Transport, mFUND)](https://www.bmv.de/SharedDocs/DE/Artikel/mFUND/Projekte/rudi.html) · [Published dataset catalogue entry (GovData)](https://data.gov.de/suche/daten/automated-roadside-drainage-ditch-inspection-indicators-rwth-aachen)

![Synthetic point-cloud perception and cross-section measurement illustration](assets/demos/rudi-perception.svg)

*Original conceptual illustration with simulated point samples; not a measured research scan.*

[Full project page, architecture and validation examples](projects/rudi.md) · [Runnable Python example](portfolio/sensor_quality.py)

## 02 · AutoDetect — image observations to physical geometry

Thermal and RGB observations support research into vehicle detection, motion and metric boundaries. A plausible image box does not necessarily give an accurate physical footprint.

![Privacy-masked RGB and aligned thermal observation](assets/research/rgb-thermal.jpg)

*Illustrative input pair from the public R-LiViT dataset, cropped and privacy-masked (CC BY 4.0).*

[Full project page, imagery, animation and geometry experiment](projects/autodetect.md) · [Runnable Python example](portfolio/vehicle_geometry.py)

[![Synthetic synchronized RGB and thermal tracking](assets/demos/paired-tracking.gif)](projects/autodetect.md#paired-video-tracking-demonstration)

*Independent synthetic tracking example; simulated modalities, not research footage.*

## 03 · Smartphone Road Geometry — metric 3D reconstruction

The ongoing research investigates whether low-cost phone observations can yield useful engineering-scale 3D road measurements. Independent terrestrial LiDAR supports development and evaluation, not the intended phone-only deployment.

![Phone video preview and saved reconstructed scene](assets/research/phone-and-reconstruction.gif)

*Curated research visualization. The phone preview has identifying regions obscured. It illustrates the reconstruction workflow, not field measurement accuracy.*

[Full project page, sensor setup, calibration and point-cloud gallery](projects/smartphone-road-geometry.md) · [Runnable Python example](portfolio/metric_alignment.py)

## Reproducible public examples

The public demos are deliberately small, self-contained numerical implementations. They illustrate engineering concepts shared across the research projects without distributing private research code.

| Example | What it demonstrates | Synthetic result |
|---|---|---|
| [Sensor time alignment and fusion](portfolio/sensor_quality.py) | Nearest-timestamp matching, variance-weighted estimation, incomplete-profile screening | 35/41 accepted time matches; 6 rejected |
| [Vehicle geometry](portfolio/vehicle_geometry.py) | Oriented rectangles, overlap detection and boundary distance | 0.50 m vs 1.50 m gap at unchanged centre separation |
| [Metric alignment](portfolio/metric_alignment.py) | SVD-based similarity fitting and held-out evaluation | 7.8 mm RMSE on 56 artificial points, after alignment |

All numbers refer exclusively to the synthetic examples. They are not measured research or field performance.

Run locally with Python 3.10+; no GPU, credentials, external data or hardware are needed.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m portfolio.run_demos --out demo_outputs
```

The demonstrations produce four figures and a [JSON metrics summary](assets/demo_results.json). Eleven unit tests cover numerical behaviour and invalid inputs. GitHub Actions runs the tests and demos. Additional synthetic gallery graphics can optionally be rebuilt with Node.js 18+: `node tools/build_gallery.mjs`.

## Standalone applied AI engineering demonstrations

These three AI-assisted, independently prepared projects use entirely fictional data and documents. They demonstrate software and deployment patterns rather than claiming prior professional achievements or reproducing private research.

| Project | Engineering focus | Run locally |
|---|---|---|
| [04 · Industrial ML — equipment risk monitoring](projects/industrial-ml/README.md) | Synthetic telemetry, chronological evaluation, cost-aware decision threshold, drift screening, FastAPI, Docker and dashboard | Python / Docker |
| [05 · Document workflow — maintenance request triage](projects/document-workflow/README.md) | Evidence-grounded structured extraction, allowlisted tool calls, deterministic routing, offline evaluation and optional live LLM | Python, no key needed for mock mode |
| [06 · Paper Evidence — research assistant](projects/research-evidence/README.md) | PDF ingestion, local index, hybrid retrieval, exact passage citations, comparison and optional synthesis | Installable Python package, local UI / CLI / Docker |

Each project has its own dependencies, tests, reproducible evaluation and limitations. The original research methods and numerical demonstrations are preserved; AutoDetect also includes an independently generated paired-video tracking illustration.

## Technical background

- **AI & ML:** Python, PyTorch, scikit-learn, computer vision, semantic segmentation, predictive modelling, model evaluation and experimental design.
- **Data & scientific computing:** NumPy, pandas, SciPy, SQL, MongoDB, numerical optimization, sensor data processing and statistical analysis.
- **Software & deployment:** Git, Docker, Kubernetes, Microsoft Azure, Azure DevOps, REST APIs and ROS 2.

These are areas of professional experience, not a claim that every tool is implemented in this public demo.

## Further discussion

I welcome technical discussions about engineering decisions, implementation challenges, experimental results and lessons learned. Additional research material can be shared only where the relevant permissions and publication constraints allow.

[GitHub profile](https://github.com/rooroo224) · [LinkedIn](https://www.linkedin.com/in/rohankb) · [Media provenance](MEDIA_PROVENANCE.md)
