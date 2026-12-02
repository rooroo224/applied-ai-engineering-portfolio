# Media provenance and usage

The curated visuals in `assets/research/` complement the independently prepared, AI-assisted public code examples. They do not release the original datasets, methods or research implementations. The synthetic figures in `assets/demos/` and the original demo plots use artificial inputs. No field accuracy claim follows from them.

| Asset | Provenance and context |
|---|---|
| `rgb-thermal.jpg` | Mirlach and colleagues, [R-LiViT dataset](https://doi.org/10.5281/zenodo.16356714), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cropped, reduced and identifying regions obscured. |
| `geospatial-context.jpg` | [Geobasis NRW](https://www.bezreg-koeln.nrw.de/geobasis-nrw/produkte-und-dienste/hoehenmodelle/3d-messdaten), [Datenlizenz Deutschland – Zero 2.0](https://www.govdata.de/dl-de/zero-2-0). Separately cropped static research views. |
| `road-reconstruction.webp` | Selected qualitative road point-cloud visualization from the ongoing smartphone reconstruction research. |
| `phone-and-reconstruction.gif` | Curated video/point-cloud preview from the smartphone research README, with identifying regions in the phone preview obscured. |
| `trolley-assembly.webp` | Workshop photograph of the research acquisition trolley. |
| `calibration-board.webp` | Cropped checkerboard observations and projected LiDAR returns. |
| `lidar-projection.webp` | Foreground camera crops with measured LiDAR projections. |
| `observed-rgb-lidar.gif` | Rendered rotation of measured camera-coloured LiDAR returns. |
| RUDI official project photograph (external link) | [BMV / mFUND project profile](https://www.bmv.de/SharedDocs/DE/Artikel/mFUND/Projekte/rudi.html), image credited to ISAC. The photo is referenced, not copied into this repository. |
| `rudi-inspection.svg`, `rudi-perception.svg`, `profile-coverage.svg` | Original AI-assisted vector illustrations and synthetic numerical visualization. The robot, scene, point samples and labels are schematic, not field imagery or survey results. The coverage example uses the same artificial values as `portfolio/run_demos.py`; depth increases downward. |
| Supplemental synthetic charts and animation | `assets/demos/`, generated from the public synthetic scenarios; optional generator at [tools/build_gallery.mjs](tools/build_gallery.mjs). |

The Apache 2.0 license covers the independently prepared public demonstration code, not third-party source imagery or separately attributed institutional research visuals. All original rights and license terms remain applicable. No blanket redistribution permission is granted for research material.

Noncommercial-licensed thermal sequence overlays, raw sensor recordings, unpublished comparative results, model weights, vehicle identity information and private source code are excluded.
