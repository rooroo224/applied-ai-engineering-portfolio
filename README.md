# Applied AI Engineering Portfolio

**Rohan Krishna Balaji** · Applied AI, machine learning and scientific software · RWTH Aachen University

I build systems that turn images, sensor data and documents into useful engineering outputs. My work spans computer vision, spatial AI, scientific computing, industrial machine learning and software deployment.

[![Core demo tests](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/tests.yml) [![Applied AI demos](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/applied-ai-demos.yml/badge.svg)](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/applied-ai-demos.yml) [![Research evidence and tracking](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/research-evidence.yml/badge.svg)](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/research-evidence.yml)

## Research & engineering

| [01 · RUDI — multisensor inspection](projects/rudi.md) | [02 · AutoDetect — vehicle perception](projects/autodetect.md) |
| :---: | :---: |
| [![Robotic drainage inspection concept](assets/demos/rudi-inspection.svg)](projects/rudi.md) | [![Real RGB and thermal observations](assets/research/rgb-thermal.jpg)](projects/autodetect.md) |
| ROS 2 · LiDAR · segmentation · measurement quality | RGB/thermal · detection · tracking · geometry |
| [Project details](projects/rudi.md) · [Public example](portfolio/sensor_quality.py) | [Project details and video gallery](projects/autodetect.md) · [Public example](portfolio/vehicle_geometry.py) |

### 03 · Smartphone road geometry

**From phone video to metric 3D geometry.** An independent Ouster reference supports development and evaluation, while the intended deployment uses phone observations.

| Phone video and reconstructed 3D scene | Registered LiDAR scan accumulation |
| :---: | :---: |
| [![Video and reconstruction playback](assets/research/phone-and-reconstruction.gif)](projects/smartphone-road-geometry.md) | [![Accumulating measured LiDAR scans](assets/research/scan-accumulation-preview.gif)](projects/smartphone-road-geometry.md#measured-lidar-mapping-gallery) |
| Qualitative phone reconstruction; identifying image regions obscured | Measured returns and saved poses; condensed animation |

[**Explore the reconstruction, hardware and calibration gallery →**](projects/smartphone-road-geometry.md) · [Metric alignment example](portfolio/metric_alignment.py)

### AutoDetect — multimodal tracking demonstration

[![Independent paired RGB-style and thermal-style tracking animation](assets/demos/paired-tracking.gif)](projects/autodetect.md#paired-video-tracking-demonstration)

*Independent synthetic tracking example. For a real RGB/thermal observation and research context, see the project page. The animated sequence is not original footage or a field benchmark.*

[Watch MP4](assets/demos/paired-tracking.mp4) · [Tracking implementation](tools/paired_tracking.mjs)

## Applied AI software projects

Standalone, independently prepared, AI-assisted applications. Each is runnable with its own dependencies, documentation, tests and reproducible evaluation.

### 06 · Paper Evidence — research-paper assistant

[![Paper Evidence example workflow with source excerpts and paper comparison](assets/demos/paper-evidence-preview.svg)](projects/research-evidence/README.md)

A local-first research workspace for reading across PDFs, hybrid retrieval, source-grounded questions, paper comparison, citation checking and export. Installable Python package, browser interface, CLI, optional LLM synthesis and Docker. No API key is required for offline mode.

[**Open Paper Evidence →**](projects/research-evidence/README.md) · [Evaluation](projects/research-evidence/evaluate.py)

### 04 · Industrial ML — equipment risk monitoring

Model training and held-out evaluation on synthetic industrial telemetry, cost-sensitive decisions, drift screening, FastAPI inference, Docker and a browser dashboard.

[**Explore the project →**](projects/industrial-ml/README.md)

### 05 · Document workflow — maintenance request triage

Structured extraction, evidence validation, allowlisted tool calls, deterministic routing, offline evaluation and optional live LLM integration.

[**Explore the project →**](projects/document-workflow/README.md)

## Runnable numerical examples

| Example | Engineering concept | Artificial scenario result |
|---|---|---|
| [Sensor alignment and fusion](portfolio/sensor_quality.py) | Timestamp matching, variance-weighted estimation, completeness screening | 35/41 accepted time matches |
| [Vehicle geometry](portfolio/vehicle_geometry.py) | Oriented rectangles, overlap and boundary clearance | 0.50 m vs 1.50 m gap at unchanged centre separation |
| [Metric alignment](portfolio/metric_alignment.py) | SVD similarity transform and held-out validation | 7.8 mm RMSE on 56 artificial points |

These are synthetic demonstration metrics, not research or field performance.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m portfolio.run_demos --out demo_outputs
```

[Demo metrics](assets/demo_results.json) · [Tests](tests/test_demos.py) · [CI runs](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions)

## Technical background

**AI/ML:** Python, PyTorch, scikit-learn, computer vision, predictive modelling, model evaluation.  
**Scientific computing:** NumPy, pandas, SciPy, sensor data processing, numerical optimization, SQL, MongoDB.  
**Software & deployment:** Git, Docker, Kubernetes, Azure, REST APIs and ROS 2.

These are areas of professional experience, not a claim that every tool is implemented in every demonstration.

---

**Research and demonstration boundary:** Selected qualitative research illustrations are shown for technical presentation. Full research source code, raw recordings, model weights, private settings and unpublished quantitative comparisons remain private. Public runnable examples and standalone applications are independently prepared AI-assisted demonstrations, not original private research implementations or past professional achievements. See [media provenance and licensing](MEDIA_PROVENANCE.md).

[LinkedIn](https://www.linkedin.com/in/rohankb) · [GitHub profile](https://github.com/rooroo224)
