# Energy Anomaly Detection – DoR / DoD with Estimated Timeline

## ✅ Definition of Ready (DoR)
- **Inputs available**:
  - Energy consumption streams (kWh/kW per meter/space, from IoT pipeline / TimescaleDB).
  - Environmental context (outdoor temperature, occupancy proxies if available, calendar time-of-day/week).
- **Data quality gates**:
  - ≥ 30 days of continuous data per meter/space (≤ 10% gaps after resampling).
  - Units validated (all kWh/kW standardized).
- **Assumptions documented**:
  - Anomaly definition (z-score > threshold, or residual from baseline model).
  - Rolling window length (e.g., 7 days for expected baseline).
  - Treatment for missingness.
- **Schema skeleton drafted**:
  - `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly_flag, class}`

---

## ✅ Definition of Done (DoD)
- **Data preprocessing**:
  - Resampled hourly/daily usage.
  - Missing value handling documented and applied.
  - Outlier bounds checked (drop sensors with >25% anomalies flagged as invalid).
- **Anomaly detection**:
  - Implement baseline + residual method (expected = rolling mean or regression on OAT).
  - Compute z-scores and flags (`safe / near / risk`).
- **Outputs**:
  - Per-point anomaly flags.
  - Per-space/meter summary: % anomalous hours, # anomalies, average residual.
- **Exports**:
  - JSON + CSV exports aligned with schema.
- **Marimo dashboard**:
  - Tables + anomaly trend plots.
  - Export buttons for CSV/JSON.
- **Traceability**:
  - Run history logged (`run_id`, assumption_pack_version, data_path_version).
- **Promote-to-Revit ready**:
  - Schema frozen and sample payload produced for Jeremiah (even if integration not yet coded).

---

## 📅 Estimated Timeline (5 Weeks)

### Week 1 — Data Preconditions & Research (Owner: MJ)
- Confirm energy data coverage (≥30 days per space/meter).
- Audit missingness & units.
- Research anomaly detection baselines (ASHRAE EUI, Building Data Genome, rolling window).
- **Exit criteria:** Preconditions met, assumption pack drafted.

### Week 2 — Data Foundation & Prototype Skeleton (Owner: MJ)
- Implement data resampling & preprocessing.
- Build Marimo skeleton: load data for 2–3 meters, plot consumption vs. baseline.
- Draft schema: `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly}`.
- **Exit criteria:** Prototype anomaly plots visible; schema skeleton ready.

### Week 3 — End-to-End (E2E) Prototype (Owner: MJ)
- Scale to ≥5 meters/spaces.
- Add anomaly rule engine (z-score threshold + rolling residual).
- Add per-space summary (counts/% anomalies).
- Demo v0 to stakeholders.
- **Exit criteria:** E2E anomaly pipeline stable.

### Week 4 — Validation & Rollups (Owner: MJ)
- Validate anomalies vs. weather/occupancy context.
- Add rankings (most anomalous spaces).
- Freeze schema v1 with rollup fields.
- **Exit criteria:** Schema stable; backlog tickets for integration opened.

### Week 5 — Report Generation & Revit Prep (Owner: MJ + Jeremiah)
- Build Marimo dashboard: anomaly log + trend plots + summary tables.
- Export CSV/JSON; confirm schema matches DB spec.
- Prepare Promote-to-Revit handoff (parameter mapping, color rules, minimal test fetch).
- **Exit criteria:** Demo v1 anomaly dashboard; outputs integration-ready.
