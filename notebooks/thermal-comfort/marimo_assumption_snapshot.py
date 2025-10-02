# --- Marimo cell: Assumption Snapshot & Config Export ---
# Paste this into a Marimo cell near the top of your notebook.

from datetime import datetime, timezone
from pathlib import Path
import json

# Import your config class from your module/package
try:
    from config import ThermalComfortConfig  # adjust import as needed
except Exception as e:
    raise ImportError("Make sure `config.py` with ThermalComfortConfig is importable") from e

# 1) Instantiate config (override defaults here if needed)
cfg = ThermalComfortConfig(
    clothing=None,             # uses default 0.5 if None
    metabolic_rate=None,       # uses default 1.0 if None
    air_speed=None,            # uses default 0.1 if None
    mrt_handling="assume_air_temp",
)

# 2) Attach compliance metadata (simple pattern without refactor)
cfg.standard_edition = "ASHRAE-55:2023"
cfg.units = "SI"
cfg.method = "pmv"
cfg.timezone = "UTC"
cfg.aggregation_window = "15min"
cfg.mrt_source = "assumed_equal_ta"
cfg.elevated_air_speed_applicable = False
cfg.occupant_control = False

# 3) Serialize and save alongside outputs
assumption_snapshot = cfg.to_dict()
# add the extra metadata to the snapshot
assumption_snapshot.update({
    "standard_edition": cfg.standard_edition,
    "units": cfg.units,
    "method": cfg.method,
    "timezone": cfg.timezone,
    "aggregation_window": cfg.aggregation_window,
    "mrt_source": cfg.mrt_source,
    "elevated_air_speed_applicable": cfg.elevated_air_speed_applicable,
    "occupant_control": cfg.occupant_control,
})

out_dir = Path("outputs")  # change to your desired artifact path
out_dir.mkdir(parents=True, exist_ok=True)

ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
json_path = out_dir / f"assumptions_{assumption_snapshot['run_id']}_{ts}.json"

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(assumption_snapshot, f, indent=2)

print("Assumption Snapshot:")
print(json.dumps(assumption_snapshot, indent=2))
print(f"\nSaved to: {json_path}")
# --- end cell ---
