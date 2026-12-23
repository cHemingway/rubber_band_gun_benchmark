## Design task: rubber band gun

Claude Opus 5.6 against GPT-6.3 Astra, both on high effort, with SolidCraft 0.70.0 and PrusaSlicer, for a 0.6 mm
nozzle. Job `2026-12-23__10-32-09` used an earlier 0.4 mm prompt that also scored bonus features.
The task is in `design_tasks/`, so `bench.yaml` does not pick it up. The system prompt is in
`bench-rubberband.yaml`.

```powershell
docker build -t bench-solidcraft:local solidcraft-image
```

```powershell
harbor run -c bench-rubberband.yaml
```

The reward only says that the plates fit the MINI+ and slice. `verifier/reward.json` also has total print
time and filament. Whether the gun works is judged by printing it.
