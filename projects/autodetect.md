# AutoDetect — Traffic perception and vehicle geometry

[← Portfolio](../README.md) · [RUDI](rudi.md) · [Smartphone Road Geometry](smartphone-road-geometry.md)

**Computer vision · Thermal and RGB perception · Tracking · 3D geometry · Model evaluation**

Vehicle interaction analysis needs more than centre trajectories or image bounding boxes. The ongoing research investigates physical vehicle dimensions, orientations and motion from traffic video and calibrated scene information.

> **Public research overview:** selected illustrations show input modalities and scene context. Private algorithms, recordings, trained weights and unpublished comparison results are not released. The public numerical demo uses synthetic poses and dimensions.

## Multimodal gallery — real observations and tracking

![RGB and aligned thermal views of the same vehicle observation](../assets/research/rgb-thermal.jpg)

*An illustrative paired observation from the R-LiViT public dataset. Cropped, reduced in resolution and identifying regions obscured. Source: Mirlach and colleagues, [R-LiViT](https://doi.org/10.5281/zenodo.16356714), CC BY 4.0.*

The research explores detection, cross-modal association, camera registration, vehicle tracking, synthetic training data and evaluating reconstructed geometry. Existing research baselines and upstream software are part of the collaborative workflow and are not represented as my sole authorship.

The real observation above and the runnable animated demonstration below illustrate different stages of the work. The first is a licensed real input pair; the second is an independent simulation, not a result on that image or on the private traffic recordings.

## Paired video tracking demonstration

![Synchronized simulated RGB and thermal views with bounding boxes, persistent IDs and trails](../assets/demos/paired-tracking.gif)

**Synthetic, independently prepared AI-assisted demo.** Both panels are rendered from the same simulated clock and scene. The thermal panel has connected-component detections calculated from its raster intensity values; a gated greedy constant-velocity tracker associates successive detections. The matched boxes and track history are overlaid on both panels because the simulated views are perfectly registered. This is not independent RGB detection, a learned detector, real video, a metric reconstruction, or the private research implementation.

The renderer reports 192/192 matched synthetic vehicle observations, 0 ID switches and 3 identities over 64 frames. These are easy authored scenarios, not a tracking benchmark. Occlusion, clutter, camera registration, thermal noise and track re-identification remain untested.

Rebuild the GIF and metrics (Node.js 18+); optionally convert to an H.264 MP4 with FFmpeg:

```bash
node tools/paired_tracking.mjs tracking-output
ffmpeg -y -i tracking-output/paired-tracking.gif -movflags +faststart -pix_fmt yuv420p tracking-output/paired-tracking.mp4
```

[Renderer and tracker](../tools/paired_tracking.mjs) · [Measured synthetic counters](../assets/demos/paired-tracking-metrics.json) · [CI workflow](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/workflows/research-evidence.yml) · [Play / download H.264 MP4](../assets/demos/paired-tracking.mp4) · [Verified render logs and artifact](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/runs/47089527796)

R-LiViT's publication and [public dataset record](https://doi.org/10.5281/zenodo.16356714) describe synchronized RGB/thermal observations under CC BY 4.0. A specific sequence archive and its frame pairing/anonymization could not be retrieved and inspected in this environment. No private, noncommercial, or unverified video has been copied. A real video version requires a verified redistributable, privacy-reviewed sequence with matching frame IDs/timestamps.

## Metric scene context

![Orthophoto, airborne LiDAR and digital terrain](../assets/research/geospatial-context.jpg)

*Static geospatial reference imagery from Geobasis NRW. The three panels have different viewpoints and scales; they do not establish moving-vehicle position accuracy.*

```mermaid
flowchart TD
    A[RGB or thermal observations] --> B[Detection and association]
    B --> C[Temporal vehicle tracks]
    D[Camera calibration and road reference] --> E[Metric geometry hypotheses]
    C --> E
    E --> F[Footprint and trajectory estimates]
    F --> G[Reference-based evaluation]
```

## Interactive geometry concept — animated synthetic example

![Animated synthetic vehicle footprints with one rotating object](../assets/demos/vehicle-orientation.gif)

The blue and green rectangles represent two synthetic objects with known dimensions and positions. The green rectangle changes orientation while the centres remain fixed. The line joining the centres stays unchanged, whereas the bottom bar represents the changing minimum boundary gap on a fixed scale. This is a planar geometry illustration, not thermal-video inference.

![Synthetic footprint comparison](../assets/vehicle_footprints.png)

![Synthetic minimum clearance versus orientation](../assets/demos/clearance-sweep.svg)

At a centre distance of 4.78 m, the two illustrated headings give minimum footprint gaps of 0.50 m and 1.50 m. The numerical example uses oriented rectangles, separating-axis overlap checks and point-to-segment distances.

**[Inspect the runnable Python code](../portfolio/vehicle_geometry.py)** · [Tests](../tests/test_demos.py) · [Synthetic metrics](../assets/demo_results.json)

## Engineering lessons

- Image-plane agreement does not guarantee physically correct size or orientation.
- Occlusion, viewpoint and weak geometric constraints can make metric pose ambiguous.
- A learned model must be compared against simpler baselines using the actual downstream quantity of interest.

Real thermal sequence animations from other datasets are not included where redistribution terms are uncertain or restricted. [Media provenance](../MEDIA_PROVENANCE.md).

[← Return to portfolio](../README.md)
