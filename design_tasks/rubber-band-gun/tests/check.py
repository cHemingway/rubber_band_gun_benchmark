"""Slice every plate the same way for both agents.

Reward 1 only means: there are plates, each fits the MINI+ and slices. Whether the gun works
is for a person to judge by printing it.
"""

import json
import re
import subprocess
from pathlib import Path

import trimesh

LOGS = Path("/logs/verifier")
OUTPUT = Path("/app/output")
BED = 180.0

plates, total_s, total_g = [], 0, 0.0
for stl in sorted(OUTPUT.glob("plates/*.stl")):
    plate = {"file": stl.name, "ok": False}
    plates.append(plate)
    try:
        size = trimesh.load(stl, force="mesh").extents
        plate["size_mm"] = [round(float(v), 2) for v in size]
        gcode = LOGS / f"{stl.stem}.gcode"
        command = ["prusa-slicer", "--export-gcode", "--load", "/opt/slicer/mini.ini"]
        if (OUTPUT / "print.ini").is_file():
            command += ["--load", str(OUTPUT / "print.ini")]
        subprocess.run([*command, "-o", str(gcode), str(stl)], check=True, timeout=600)
        text = gcode.read_text(errors="replace")
        duration = re.search(r"estimated printing time \(normal mode\) = (.+)", text)[1]
        units = {"d": 86400, "h": 3600, "m": 60, "s": 1}
        plate["time_s"] = sum(int(n) * units[u] for n, u in re.findall(r"(\d+)([dhms])", duration))
        plate["filament_g"] = float(re.search(r"filament used \[g\] = ([\d.]+)", text)[1])
        plate["ok"] = bool((size <= BED + 0.01).all())
        total_s += plate["time_s"]
        total_g += plate["filament_g"]
    except Exception as error:
        plate["error"] = str(error)

passed = bool(plates) and all(p["ok"] for p in plates)
(LOGS / "slicing.json").write_text(json.dumps(plates, indent=2))
(LOGS / "reward.json").write_text(json.dumps(
    {"reward": int(passed), "print_time_s": total_s, "filament_g": round(total_g, 2)}
))
