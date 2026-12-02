# AutoDetect — Traffic perception and vehicle geometry

[← Portfolio](../README.md) · [RUDI](rudi.md) · [Smartphone Road Geometry](smartphone-road-geometry.md)

**Computer vision · Thermal and RGB perception · Tracking · 3D geometry · Model evaluation**

Vehicle interaction analysis needs more than centre trajectories or image bounding boxes. The ongoing research investigates physical vehicle dimensions, orientations and motion from traffic video and calibrated scene information.

> **Public research overview:** selected illustrations show input modalities and scene context. Private algorithms, recordings, trained weights and unpublished comparison results are not released. The public numerical demo uses synthetic poses and dimensions.

## Real multimodal imagery

![RGB and aligned thermal views of the same vehicle observation](../assets/research/rgb-thermal.jpg)

*An illustrative paired observation from the R-LiViT public dataset. Cropped, reduced in resolution and identifying regions obscured. Source: Mirlach and colleagues, [R-LiViT](https://doi.org/10.5281/zenodo.16356714), CC BY 4.0.*

The research explores detection, cross-modal association, camera registration, vehicle tracking, synthetic training data and evaluating reconstructed geometry. Existing research baselines and upstream software are part of the collaborative workflow and are not represented as my sole authorship.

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
