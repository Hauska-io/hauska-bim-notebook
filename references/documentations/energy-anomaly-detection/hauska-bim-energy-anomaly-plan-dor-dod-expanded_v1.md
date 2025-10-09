# Hauska BIM - Energy Anomaly Detection – DoR / DoD with Estimated Timeline

## 📖 Overview
The Energy Anomaly Detection report is part of the "Ready Now" simulations outlined in the client feasibility list.
It leverages the IoT→ETL→TimescaleDB data pipeline to identify abnormal energy usage at space, meter, or building level.
This prototype focuses on rule/statistical-based anomaly detection (rolling baseline + z-score threshold), with validation against outdoor temperature and occupancy signals. Outputs will first be delivered via a Marimo dashboard with PDF exports, and later integrated into Revit views for color-coded element visualization.
In this phase, the functionality will be delivered as an **on-demand simulation within Marimo and Revit**, intended for **architects and BIM managers** to visualize analytical results and anomalies on-demand as part of model-based data review.
This is **not a live monitoring feature for facilities engineers**. Facilities/operations integration may follow in a future phase, once continuous IoT feeds are incorporated into the product roadmap.

**Objectives:**

* Detect unusual energy consumption patterns using historical baselines and contextual features.
* Provide point-level anomaly logs and aggregated space/meter-level summaries.
* Deliver insights for post-occupancy performance review and energy optimization.
* Establish a reproducible and explainable baseline for future ML development. 
---

## **Feature Intent — What Users Should Understand**

**Plain Definition:**
Energy Anomaly Detection automatically analyzes building energy data (kWh or kW readings) to identify **unusual consumption behavior** across spaces, meters, or entire buildings.
It compares real consumption against a statistically generated baseline to detect when performance deviates from expected conditions.

Examples include:
• A zone using more energy than expected given the outdoor temperature.
• A meter showing a spike during low occupancy periods.
• A gradual drift suggesting sensor drift or equipment inefficiency.

**User Value:**

* **Architects / BIM Managers:** Validate design intent and envelope performance by detecting zones with abnormal energy behavior.
* **Facility Managers:** Detect operational inefficiencies early before they impact energy cost or comfort.
* **Data Science Team:** Establish reproducible, explainable baselines to prepare for future machine-learning development.

**In Revit / Marimo Context:**

* Users trigger the analysis **on demand** (not real-time).
* Results appear as **color-coded Revit spaces** and **Marimo PDF/CSV summaries** indicating *Normal*, *Deviation*, or *Anomaly*.
* Every run is version-controlled using `run_id` and `assumption_pack_version` to ensure reproducibility and audit traceability.

---

## **Problem 1 – Defining the “Normal Energy Behavior Baseline”**

### **Problem Statement**

The immediate challenge is to define what constitutes *“normal”* energy behavior in a building given the variability of temperature, occupancy, and schedule.
Without a validated baseline, the detection logic may:
• Misclassify natural variations as anomalies (false positives).
• Miss early-stage inefficiencies or drift (false negatives).

This first phase focuses on **statistical and rule-based methods** (rolling mean, z-score, and temperature-adjusted regression) to establish a reliable baseline for anomaly detection.
**Machine learning models are deferred to a later phase** once sufficient time-series data and validated anomaly events are available.

---

### **Rationale**

Energy consumption in buildings is highly context-dependent — influenced by weather, seasonality, and operational schedules.
Static thresholds fail to capture this variability.
By implementing a **context-aware baseline**, we can detect meaningful deviations instead of natural fluctuations.
This baseline will also serve as the **training foundation** for future ML models once labeled data accumulate across multiple projects.

---

### **Research Questions** *(for exploration in the Marimo notebook)*

1. Which statistical methods (rolling mean, temperature regression, seasonal decomposition) provide the most stable, interpretable results?
2. What contextual adjustments (OAT, occupancy proxy, weekday/weekend) minimize false positives below 10 %?
3. How consistent are threshold parameters (`z_threshold`, `validation_period_days`) across different project types, climates, and occupancy profiles?
4. What volume and diversity of time-series data are required before transitioning to ML-based predictive anomaly detection?

*(Detailed exploration and results are documented in **Marimo Notebook — Energy Anomaly Baseline Validation (v1)**.)*

---

### **Expected Outcome**

A reproducible, statistically validated **baseline and anomaly detection workflow** that:
• Achieves ≤ 10 % false positives and ≤ 5 % false negatives on representative datasets.
• Outputs standardized anomaly fields (`expected`, `residual`, `zscore`, `anomaly_flag`, `class`).
• Generates a **Marimo dashboard report** that visualizes:
  – Time-series plots comparing *actual vs baseline* consumption.
  – Per-space or per-meter summaries with anomaly counts and severity.
  – Aggregated monthly or daily energy deviation trends.
• Supports **PDF and CSV exports** for design and facility review meetings.
• Is fully traceable through `assumption_pack_version` and `run_id`.
• Provides a validated foundation for the **future ML phase** once adequate multi-project data is collected.

---

## **Research Approach — Building and Validating the Baseline**

### **Step 1 – Data Profiling and Context Alignment**

Profile all IoT energy streams (kWh/kW) and contextual variables from the ETL → TimescaleDB pipeline.
• Verify timestamps, gaps, and unit consistency.
• Join with outdoor temperature (OAT), calendar attributes (weekday/weekend, season), and occupancy proxies.
• Identify periodic patterns (daily, weekly, seasonal) to guide rolling-window configuration.

---

### **Step 2 – Baseline Construction (Statistical Phase)**

Develop and test multiple baseline models:

1. **Rolling Mean / Median + Z-Score** — baseline benchmark.
2. **Temperature-Adjusted Regression** — simple linear or polynomial fit of energy vs OAT.
3. **Hybrid Seasonal Decomposition** — trend + seasonality + residual separation.
   Each model computes `expected`, `residual = (value – expected)`, and `zscore`.
   All configurations are versioned through `assumption_pack_version`.

---

### **Step 3 – Validation and Threshold Calibration**

Evaluate baseline accuracy using historical data.
• Compute precision, recall, and false-positive rate using manually reviewed or synthetic anomalies.
• Tune z-score thresholds and window lengths to reach target accuracy.
• Validate robustness across projects with varying climate and occupancy patterns.

---

### **Step 4 – Schema and Traceability Integration**

Ensure reproducibility via schema fields:
`{run_id, entity_id, ts, value, expected, residual, zscore, anomaly_flag, class, assumption_pack_version}`
Log every run in Marimo exports and backend history tables for auditability and comparison across versions.

---

### **Step 5 – Visualization and User Feedback Loop**

Visualize baseline vs actual consumption in Marimo dashboards.
Display anomalies as red or amber markers on time-series charts and per-space summaries.
Gather feedback from BIM managers and facility teams to refine parameters and confirm anomaly accuracy.

---

✅ **Expected Deliverables**
• Validated, version-controlled statistical baseline model.
• Calibration report (precision / recall vs threshold).
• Finalized schema v1 for backend and Revit integration.
• **Marimo Dashboard Report**: time-series plots + per-space summary export.

---

## **Future Transition — From Statistical to ML-Based Anomaly Detection**

Once sufficient historical data and validated anomaly labels are accumulated in TimescaleDB, this statistical framework will evolve into **predictive anomaly detection** using machine learning.
Potential future methods include:
• **Unsupervised:** Isolation Forest, DBSCAN, LSTM Autoencoders for time-series.
• **Supervised:** Gradient Boosting / XGBoost trained on labeled anomalies.
• **Hybrid:** Statistical baseline + ML residual correction for adaptive thresholds.

Future work will focus on:
• Multi-project data aggregation and normalization.
• Feature engineering (seasonality, occupancy, thermal envelope metadata).
• Model evaluation using precision@k and false-positive control.

📈 **Goal:** Transition from reactive anomaly detection to predictive energy performance insights, maintaining full traceability with `assumption_pack_version` and run-history lineage.

---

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
- [ ]     Research anomaly detection baselines and related studies (ASHRAE EUI, Building Data Genome, rolling window).
- [ ]     Examine existing products (commercial or SaaS solutions), identify gaps, what features are already available, benchmark performance & UX expectations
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