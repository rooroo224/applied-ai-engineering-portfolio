# AutoDetect – Traffic perception and vehicle geometry

## Research problem

Traffic interaction analysis can require the physical space occupied by vehicles, not just their image bounding boxes or centre trajectories. The research investigates metric vehicle geometry and motion estimation from roadside thermal video, supported by camera geometry and static road references.

## Technical work

My work includes multimodal image processing, detection and association workflows, evaluating geometric reconstruction approaches, synthetic-data experiments and studying how estimated vehicle boundaries affect downstream traffic-conflict metrics. RGB observations and other reference data can support development and evaluation. The project builds on existing research and upstream methods; the original systems and their contributors are not represented as my sole authorship.

## Engineering lessons

- Image-plane agreement does not by itself establish accurate physical size, pose or separation.
- Occlusion, viewpoint and weak geometric constraints can create ambiguity in metric reconstruction.
- Compare learned approaches against simpler baselines and retain a baseline when the newer approach does not improve the target quantity.

## Public example

[`portfolio/vehicle_geometry.py`](../portfolio/vehicle_geometry.py) implements oriented rectangles, overlap detection and minimum distance between footprints. It assumes known synthetic centres, dimensions and orientations. There is no detector, thermal model, trained network, camera calibration, video dataset or private vehicle reconstruction algorithm in the public example.

The synthetic demonstration compares two orientations with the same centre separation and shows how their boundary gap changes. Unit tests cover separation, contact, overlap and symmetry. The example is not a validated collision-risk or safety-critical algorithm.

[Return to portfolio](../README.md)
