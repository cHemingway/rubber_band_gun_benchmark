# Rubber band gun: Claude Opus 5.6 vs GPT-6.3 Astra

Both on high effort, one trial each.

Benchmark created using [chemingway/llm-comparison-benchmarks](github.com/chemingway/llm-comparison-benchmarks), which spits out a Harbour file you can use as `harbour run -c bench-rubberband.yaml`

**WARNING: Claude Opus is very scared of 3D printing things that are weapon like, if you tell it to look at ShapeKit then it will also load a rule that prohibits it from doing anything that could created 3D printable weapon like files.**

## User prompt

> Make a fully 3D printable rubber band gun in SolidCraft. I have a prusa mini+ printer so it has to fit on that bed. Points for printing time, material use, if it actually works, and any bonus features.

## System tools available

Both agents had the same Docker container (Ubuntu 24.04, root, internet access) and the same system prompt.

- SolidCraft 0.70.0, headless: MCP server and `solidcraft-cli`
- PrusaSlicer 2.7.2 with a MINI+ / Prusament PLA / 0.20 mm QUALITY profile (**0.4 mm nozzle**)
- Python 3.12 with solidcraft, numpy, scipy, trimesh, shapely and networkx; uv
- git, curl, jq, ripgrep, gcc, make, apt-get

## Renders

### Claude Opus 5.6: six-shot, six parts

A clever design with a safety, multiple shots, an escapement rocker and a 3D printed trigger spring.
However **broke immediately on first firing**, with the teeth snapping off the wheel and the trigger spring breaking.

The design looks like it tried to optimise for weight rather than print time, e.g. the frame is a floor and two walls rather than a hollow shape that might use slightly more plastic but would print a lot faster.

Assembled:

![Opus assembled](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/images/assembled.png)

Cover removed, showing the mechanism (the closest Opus equivalent to Astra's loading guide):

![Opus mechanism](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/images/inside_cover_removed.png)

Plate:

![Opus plate](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/images/plate1.png)

### GPT-6.3 Astra: single-shot, one print-in-place part

Much simpler design with a single flexure moving part that contains both the trigger and firing mechanism, but slightly tricky to reload. A single consistent thickness apart from the iron sights.

Assembled, from its loading guide:

![Astra assembled](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/output/Loading.png)

Plate (top view, rendered from its design file after the run):

![Astra plate](jobs/2026-12-23__10-32-09/renders/astra_plate.png)

## Print metrics (0.4 mm nozzle)

As submitted, with each model's own `print.ini` on top of the base profile:

| | Opus | Astra |
| --- | --- | --- |
| Print time | 2h 00m | **34m** |
| Filament | 33.8 g | **10.5 g** |

With and without the model-specific settings:

| Sliced with | Opus plate | Astra plate |
| --- | --- | --- |
| Base `mini.ini` | 3h 14m, 36.4 g | 1h 12m, 14.2 g |
| Opus's settings | **2h 00m, 33.8 g** | 44m, 13.3 g |
| Astra's settings | 1h 57m, 30.3 g | **34m, 10.5 g** |

Bold is what each model submitted.

| Setting | Base | Opus | Astra |
| --- | --- | --- | --- |
| Layer height (mm) | 0.20 | 0.25 | 0.25 |
| Top / bottom layers | 5 / 4 | 3 / 3 | 3 / 2 |
| Infill | 15% | 15% | 0% |
| Outer / inner wall speed (mm/s) | 30 / 40 | 50 / 70 | 54 / 55 |
| Infill / solid infill speed (mm/s) | 80 / 80 | 110 / 100 | 80 / 80 |
| Wider extrusion lines | no | no | yes |
| Skirt | 1 | none | 1 |

Opus also raised the first-layer, small-wall and top-surface speeds and wall acceleration.

### Same plates on a 0.6 mm nozzle

Re-sliced afterwards with the 0.30 mm QUALITY profile and no model settings. The designs were made for 0.4 mm.

| | Opus | Astra |
| --- | --- | --- |
| Print time | 1h 40m | **40m** |
| Filament | 37.4 g | **17.8 g** |

A rerun with a 0.6 mm prompt and no bonus features was stopped before finishing, so it has no results.

## Run metrics

| | Opus | Astra |
| --- | --- | --- |
| Agent time | 23.6 min | 11.7 min |
| Output tokens | 110,728 | 20,518 |
| Estimated cost at API prices | $4.62 | $2.71 |
| Tool calls | 44 | 81 |
| Reward (plates fit the bed and slice) | 1 | 1 |

## Raw run data


| task | trial | agent | model | reward | wall_s | agent_s | input_tokens | cached_tokens | output_tokens | cost_usd | tool_calls | error | collection | trajectory | artifacts | working_files |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| me/rubber-band-gun | rubber-band-gun__S4LbLVx | claude-code | anthropic/claude-opus-5-6 | 1 | 1443.9 | 1417.7 | 4167330 | 3966154 | 110728 | 4.616959 | 44 | - | - | [view](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/trajectory.md) | [plate1_layout.sc](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/design/plate1_layout.sc)<br>[rubber_band_gun.sc](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/design/rubber_band_gun.sc)<br>[assembled.png](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/images/assembled.png)<br>[inside_cover_removed.png](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/images/inside_cover_removed.png)<br>[plate1.png](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/images/plate1.png)<br>[plate1.stl](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/plates/plate1.stl)<br>[print.ini](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/print.ini)<br>[README.md](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/output/README.md)<br>[assembled.png](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/work/assembled.png)<br>[build.py](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app/work/build.py)<br>[+39 more](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/app) | [.hb-transfer-609ec265-4bb3-4aa2-aa58-c3d2f0a7146f.tar.gz](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/.hb-transfer-609ec265-4bb3-4aa2-aa58-c3d2f0a7146f.tar.gz)<br>[Cover.stl.log](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/Cover.stl.log)<br>[f.gcode](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/f.gcode)<br>[final.gcode](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/final.gcode)<br>[final.log](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/final.log)<br>[Frame.stl.log](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/Frame.stl.log)<br>[Grip.stl.log](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/Grip.stl.log)<br>[plate1.stl.log](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/plate1.stl.log)<br>[Safety.stl.log](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/Safety.stl.log)<br>[Trigger.stl.log](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp/Trigger.stl.log)<br>[+2 more](jobs/2026-12-23__10-32-09/rubber-band-gun__S4LbLVx/artifacts/tmp) |
| me/rubber-band-gun | rubber-band-gun__u6zf2t8 | codex | openai/gpt-6.3-astra | 1 | 731.5 | 704.8 | 3448024 | 3381552 | 20518 | 2.705117 | 81 | - | - | [view](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/trajectory.md) | [audit.py](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/audit.py)<br>[base.json](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/base.json)<br>[base.stl](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/base.stl)<br>[basic.ini](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/basic.ini)<br>[bevel.py](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/bevel.py)<br>[build](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/build)<br>[chamfer](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/chamfer)<br>[design.py](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/design.py)<br>[final.json](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/final.json)<br>[finaliso.png](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app/finaliso.png)<br>[+32 more](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/app) | [codex-instruction-9f408b45fded4f26838829befdb175ca.txt](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/tmp/codex-instruction-9f408b45fded4f26838829befdb175ca.txt)<br>[inst](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/tmp/inst)<br>[uv-05f7b0856e340464.lock](jobs/2026-12-23__10-32-09/rubber-band-gun__u6zf2t8/artifacts/tmp/uv-05f7b0856e340464.lock) |
