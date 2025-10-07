# Hauska BIM - Energy Anomaly Detection – DoR / DoD with Estimated Timeline

## 📖 Overview
The Energy Anomaly Detection report is part of the "Ready Now" simulations outlined in the client feasibility list.
It leverages the IoT→ETL→TimescaleDB data pipeline to identify abnormal energy usage at space, meter, or building level.
This prototype focuses on rule/statistical-based anomaly detection (rolling baseline + z-score threshold), with validation against outdoor temperature and occupancy signals. Outputs will first be delivered via a Marimo dashboard with PDF exports, and later integrated into Revit views for color-coded element visualization.
In this phase, the functionality will be delivered as an **on-demand simulation within Marimo and Revit**, intended for **architects and BIM managers** to visualize analytical results and anomalies on-demand as part of model-based data review.
This is **not a live monitoring feature for facilities engineers**. Facilities/operations integration may follow in a future phase, once continuous IoT feeds are incorporated into the product roadmap.
* * *

## 🎯 Objective
*   Detect unusual energy consumption patterns using historical baselines and contextual features.
*   Provide both **point-level anomaly logs** and **space/meter-level summaries**.
*   Enable facilities teams to identify operational inefficiencies, wasted energy, or faults.
*   Deliver outputs in a structured schema for **integration into the BIM/Revit add-in**.
*   Enable **Revit users (architects, BIM managers)** to generate anomaly insights **on-demand** for model validation and post-occupancy performance insight.
*   Reserve **live monitoring for facilities engineers** as a **future scope** once sufficient real-time data and operational integrations are available.
* * *

## 📝 Implementation & Change Note
*   This DoR/DoD is aligned with the Hauska BIM Data Science MVP Work Plan.
*   Methodology: Start with simple baseline + residual methods (rolling mean, regression on OAT) before considering ML models.
*   Assumptions (thresholds, residual cutoffs) are version-controlled and logged with `assumption_pack_version`.
*   Integration: Only schema prep in Phase 1. Revit coding will be handled in Phase 2 by the add-in developer.
*   This DoR/DoD is subject to change as implementation begins and progresses, to reflect updated data findings, methods, or integration requirements.
* * *

## 📊 DoR / DoD Summary Table

| **Category** | **Definition of Ready (DoR)** | **Definition of Done (DoD)** |
| ---| ---| ---|
| **Inputs** | Energy data streams (kWh/kW) + context (Temp, occupancy proxy, calendar) | Used consistently in pipeline |
| **Data Quality Gates** | ≥30 days, ≤10% gaps, validated units | Preprocessing applied, gaps handled |
| **Assumptions** | Thresholds, rolling window length, missingness strategy documented | Assumptions logged (`assumption_pack_version`) |
| **Schema** | Draft schema: `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly_flag, class}` | Frozen schema v1, JSON + CSV export |
| **Processing** | Resampling & preprocessing implemented | Anomaly detection pipeline stable (rolling baseline + z-score) |
| **Outputs** | Draft per-point anomaly log | Per-point + per-space summary available |
| **Traceability** | Run ID, data path versioning set | Run history fully logged |
| **Integration** | Schema skeleton aligned with backend expectations | Sample payloads validated; Promote-to-Revit gates GREEN |

* * *

## 📋 Data Preconditions (DoR Gate)
*   Energy consumption streams must cover ≥30 days per meter/space.
*   Missing data rate ≤10% after resampling.
*   Units confirmed (all in kWh or kW).
*   Timestamps standardized to ISO-8601.
*   Sensor IDs mapped to project element IDs (if available).
*   Assumption pack v0 locked (baseline method, z-score threshold).
* * *

## 📦 Assumption Pack Log (Traceability Record)

The assumption pack defines all configuration parameters and thresholds used during a simulation run.
Each change to baseline methods, thresholds, or preprocessing logic must increment the `assumption_pack_version`.
This ensures traceability and reproducibility across all Marimo and Revit-integrated runs.

| **Field**                   | **Description**                                                                            | **Example (Energy Anomaly Detection)**                              |
| --------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------- |
| **assumption_pack_version** | Unique version tag for this set of assumptions. Increment when thresholds or logic change. | `v0.3`                                                              |
| **run_id**                  | Unique ID for the simulation run (auto-generated or UUID).                                 | `e7c9-91ab`                                                         |
| **baseline_method**         | Method for estimating expected energy use.                                                 | `7-day rolling mean`                                                |
| **z_threshold**             | Z-score threshold defining anomaly sensitivity.                                            | `3.0`                                                               |
| **aggregation_interval**    | Temporal resolution used in resampling.                                                    | `hourly`                                                            |
| **missing_value_strategy**  | Method for filling gaps in time series.                                                    | `linear interpolation`                                              |
| **units_energy**            | Unit of measurement for the energy stream.                                                 | `kWh`                                                               |
| **outlier_bounds**          | Value range considered valid before sensor rejection.                                      | `[0, 1000]`                                                         |
| **validation_period_days**  | Number of days of history used to establish baseline.                                      | `30`                                                                |
| **sensor_source**           | Data origin (dataset, IoT stream, or DB table name).                                       | `TimescaleDB - KZNA_meter_stream`                                   |
| **data_path_version**       | Version of dataset used for this run.                                                      | `dataset_v1.2`                                                      |
| **notes**                   | Optional remarks about this run configuration.                                             | “Initial validation using linear interpolation and 7-day baseline.” |

**Usage Notes**

* Save each versioned assumption pack alongside its results in your `/runs` or `Marimo exports` directory.
* Include `assumption_pack_version` in every JSON/CSV output header.
* For reproducibility, link `run_id` ↔ `assumption_pack_version` in your run-history table or API.

---


## 🚦 Promote-to-Revit Checklist
Before handoff to Jeremiah (Revit developer), the following must be true:
- [ ]     Schema v1 frozen and documented.
- [ ]     Sample JSON and CSV payloads generated.
- [ ]     Results validated for at least 3 spaces/meters.
- [ ]     Classification mapping defined (`[TBD]`, `[TBD]`, `[TBD]`).
- [ ]     Run history logging enabled (`run_id`, versions).
- [ ]     Backlog tickets created: Revit importer, parameter bindings, color rules, UI panel.
* * *

## 📅 Estimated Timeline (5 Weeks)

### Week 1 — Data Preconditions & Research (Owner: MJ)
- [ ]     Confirm energy data coverage (≥30 days per space/meter).
- [ ]     Audit missingness & units.
- [ ]     Research anomaly detection baselines (ASHRAE EUI, Building Data Genome, rolling window).
- [ ]     **ML Preparation:** Design feature engineering framework for future ML phases.
- [ ]     **Exit criteria:** Preconditions met, assumption pack drafted, ML-ready data pipeline designed.

### Week 2 — Data Foundation & Prototype Skeleton (Owner: MJ)
- [ ]     Implement data resampling & preprocessing.
- [ ]     Build Marimo skeleton: load data for 2–3 meters, plot consumption vs. baseline.
- [ ]     Draft schema: `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly}`.
- [ ]     **ML Preparation:** Implement reusable feature engineering functions (for future ML phases).
- [ ]     **Exit criteria:** Prototype anomaly plots visible; schema skeleton ready; ML-ready features implemented.

### Week 3 — End-to-End (E2E) Prototype (Owner: MJ)
- [ ]     Scale to ≥5 meters/spaces.
- [ ]     Add anomaly rule engine (z-score threshold + rolling residual).
- [ ]     Add per-space summary (counts/% anomalies).
- [ ]     Demo v0 to stakeholders (live walkthrough of Marimo prototype).
- [ ]     **ML Preparation:** Document feature engineering patterns for ML handoff (for future ML phases).
- [ ]     **Exit criteria:** E2E anomaly pipeline stable; ML handoff documentation complete (for future ML phases).

### Week 4 — Validation & Rollups (Owner: MJ)
- [ ]     Validate anomalies vs. weather/occupancy context.
- [ ]     Add rankings (most anomalous spaces).
- [ ]     Freeze schema v1 with rollup fields.
- [ ]     **ML Preparation:** Create ML-ready data export formats and validation framework (for future ML phases).
- [ ]     **Exit criteria:** Schema stable; backlog tickets for integration opened; ML preparation complete.

### Week 5 — Report Generation & Revit Prep (Owner: MJ + Jeremiah)
- [ ]     Build Marimo dashboard: anomaly log + trend plots + summary tables.
- [ ]     **Live demo again** (optional, if you want to show final E2E run).
- [ ]     Produce demo video (2–3 min screencast) + user flow storyboard for stakeholder communication and adoption.
- [ ]     Export CSV/JSON; confirm schema matches DB spec.
- [ ]     Prepare Promote-to-Revit handoff (parameter mapping, color rules, minimal test fetch).
- [ ]     **ML Preparation:** Create comprehensive ML handoff documentation and future phase roadmap.
- [ ]     **Exit criteria:** Demo v1 anomaly dashboard; outputs integration-ready; ML evolution roadmap complete.

## 🚀 Future Phases Roadmap

### **Phase 2: Revit-Integration**

### **Future Phase: Classical ML**
- **Focus:** Machine learning models for enhanced anomaly detection accuracy
- **Value:** Improved pattern recognition and reduced false positives
- **Prerequisites:** Phase 1 foundation established, stakeholder validation complete, **real-world energy dataset available**

### **Evolution Strategy:**
- **Incremental Development:** Each phase builds on the previous
- **Value-Driven:** Each phase must demonstrate clear improvement over previous
- **Risk Mitigation:** Always maintain fallback to previous phase
- **Data Dependency:** Real-world dataset is critical prerequisite for ML phases

## 💬 Stakeholder Communication Strategy

### **Current Focus (Phase 1):**
- **Value Proposition:** Immediate value with proven statistical approach
- **Timeline:** Quick implementation with immediate business value
- **Risk:** Low risk, proven methodology
- **Data:** Using Kaggle House Temperature Dataset for development

### **Future Evolution:**
- **Phase 2:** Revit-Integration
- **Future Phase:** Enhanced accuracy with ML sophistication (**requires real-world energy data**)
- **Strategy:** Incremental investment with clear value at each phase
- **Data Requirements:** Clear communication about real-world data needs for ML phases

### **Key Messages:**
1. **Foundation First:** Phase 1 establishes solid foundation for future phases
2. **Incremental Value:** Each phase delivers immediate value while building for future
3. **Risk Mitigation:** Always maintain fallback to previous phase
4. **Data Dependency:** Real-world energy dataset is essential for ML evolution