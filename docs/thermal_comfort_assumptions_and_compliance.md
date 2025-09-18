# Thermal Comfort – Assumptions & Compliance Spec (ASHRAE‑55)

## Overview & Objectives

**Overview:** Define the stable rules, inputs, and reporting requirements for thermal comfort evaluation in the Hauska BIM MVP.  
**Objectives:**

    (1) Make assumptions explicit and reviewable;

    (2) Enable screening-grade PMV/PPD now;

    (3) Lay the path to full ASHRAE‑55:2023 compliance with minimal rework.

## Scope

- **Current scope:** PMV/PPD **screening** in mechanically conditioned spaces, using assumptions where sensors are not yet available.
- **Out-of-scope (for now):** Full local discomfort checks (draft risk, vertical temperature gradient, radiant asymmetry, floor temperature) and Adaptive method unless outdoor running-mean temperature and ventilation criteria are satisfied.
- **Standard edition:** **ASHRAE‑55:2023** (SI units).

## Inputs & Units

| Field                                | Unit | Source                  | Required for    | Notes                                            |
| ------------------------------------ | ---- | ----------------------- | --------------- | ------------------------------------------------ |
| `t_air_c`                            | °C   | Sensor                  | PMV/PPD         | Air temperature at occupant level                |
| `rh_pct`                             | %    | Sensor                  | PMV/PPD         | Relative humidity                                |
| `pressure`                           | Pa   | Sensor or site altitude | Psychrometrics  | Use barometric pressure or derive from altitude  |
| `mrt_c`                              | °C   | Sensor/derived/assumed  | PMV/PPD         | Currently **assumed = t_air_c** (screening only) |
| `air_speed_ms`                       | m/s  | Sensor/assumed          | PMV/PPD & draft | Default **0.1 m/s** unless measured              |
| `clo`                                | clo  | Assumption              | PMV/PPD         | Default **0.5** (typical office)                 |
| `met`                                | met  | Assumption              | PMV/PPD         | Default **1.0** (seated, quiet)                  |
| `outdoor_rm_temp_c`                  | °C   | Weather                 | Adaptive        | Needed only for Adaptive method                  |
| `sensor_id`, `space_id`, `timestamp` | —    | Sensor                  | Lineage         | Traceability & grouping                          |

## Methods & Flags

- `method`: `"pmv"` (default) or `"adaptive"`
- `mechanically_conditioned` / `naturally_ventilated`: boolean flags
- `standard_edition`: `"ASHRAE‑55:2023"`
- `units`: `"SI"`
- `timezone`: e.g., `"UTC"`
- `aggregation_window`: e.g., `"15min"`
- `mrt_source`: `"measured" | "derived" | "assumed_equal_ta"`
- `elevated_air_speed_applicable`: bool, `occupant_control`: bool

## Defaults & Ranges

- Clothing: **0.5 clo** (valid 0–2)
- Metabolic rate: **1.0 met** (typical range 0.8–2.0)
- Air speed: **0.1 m/s** baseline (0–1.0 m/s for modeling)
- MRT handling: **assumed_equal_ta** until MRT or surface temperatures are available

## Data Quality Rules

- `min_coverage_days`: **7**
- `max_missing_percentage`: **10.0**
- `data_quality_flag` allowed values: `ok | low_coverage | too_missing | imputed_mrt | screening_only`

## Compliance Logic

- **80% acceptability:** `PPD < 20` (approximately PMV in −0.5…+0.5) **and** all applicable local discomfort checks pass.
- **90% acceptability:** `PPD < 10` (approximately PMV in −0.2…+0.2) **and** local discomfort checks pass.
- If `mrt_source != "measured"` **or** any local discomfort check is missing → set `compliance_scope = "pmv_screening"`.

## Output Schema (Columns)

```
project_id, space_id, space_name, timestamp, aggregation_window, t_air_c, rh_pct,
air_speed_ms, mrt_c, clo, met, pmv, ppd_pct, comfort_band, sample_count,
data_quality_flag, timezone, standard_edition, units, method,
elevated_air_speed_applicable, occupant_control,
vertical_temp_gradient_ok, radiant_asymmetry_ok, floor_temp_ok, draft_risk_ok,
data_path_version, run_id, source, sensor_id
```

## Lineage & Versioning

- Persist `config.to_dict()` as JSON next to each CSV export.
- Include: `assumption_pack_version`, `data_path_version`, `run_id`, `created_at`.
- Keep a CHANGELOG below for assumption changes.

## Changelog

- 20250917T091459Z: Initial draft (screening scope; PMV only; MRT assumed; air speed assumed).
