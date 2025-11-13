# 02 - Hauska BIM - Energy Anomaly Detection – DoR / DoD with Estimated Timeline

## 📖Overview
The **Energy Anomaly Detection module** is part of the “Ready Now” simulations in Hauska BIM’s Cognitive Tool ecosystem.
It identifies **abnormal building energy behavior** at the space, meter, or building level through **data-driven baselines** derived from real-world building datasets.
This updated version (v3) integrates **two public, real-world datasets** to accelerate model maturity before Hauska’s own IoT streams are fully live:
*   **LEAD 1.0 Dataset** – labeled energy anomalies from 1,400+ real building meters; used for _supervised pre-training and model validation_.
**Link**: [https://arxiv.org/abs/2203.17256](https://arxiv.org/abs/2203.17256)
**Dataset**: [https://www.kaggle.com/competitions/ashrae-energy-prediction/data](https://www.kaggle.com/competitions/ashrae-energy-prediction/data)
*   **Building Data Genome Project 2 (BDG2)** – 3,000+ meters across 1,600 buildings; used for _unsupervised pre-training and transfer learning_.
**Link**: [https://arxiv.org/abs/2006.02273](https://arxiv.org/abs/2006.02273)
**Dataset**: [https://github.com/buds-lab/building-data-genome-project-2](https://github.com/buds-lab/building-data-genome-project-2)
Together, these datasets provide realistic temporal energy patterns and anomaly signatures, allowing the team to train and test early ML pipelines while the Hauska ETL→TimescaleDB pipeline matures.
This prototype continues to function as an **on-demand simulation** within Marimo and Revit—targeting **architects and BIM managers and facility managers**.

* * *
## **Feature Intent — What Users Should Understand**
**Plain Definition:**
Energy Anomaly Detection automatically scans building energy data (kWh or kW readings) and highlights **when a space, floor, or system behaves abnormally** compared to its expected baseline.
This could mean:
• A zone consuming more energy than usual given the outdoor temperature
• A meter showing a sudden spike when occupancy is low
• A gradual drift that indicates poor calibration or equipment fault

**User Value:**
*   For **Architects/BIM Managers:** Identify spaces with unexpected consumption to validate design or envelope performance.
*   For **Facility Managers:** See where operations deviate from standard patterns and prioritize inspection.
*   For **Data Teams:** Use detected anomalies as labeled events for future ML models.

**In Revit/Marimo Context:**
*   Users trigger the analysis **on demand** (not continuous).
*   Results appear as **color-coded spaces** or **PDF/CSV summaries**, classifying each zone as _Normal_, _Mild Deviation_, or _Anomaly_.
*   Each run is versioned (`run_id`, `assumption_pack_version`) for traceability.
* * *

## 🎯 Objective
*   Detect unusual consumption patterns using **hybrid approaches** (statistical + ML-based).
*   Generate **point-level anomaly logs** and **space/meter summaries** with confidence scores.
*   Enable **architects and BIM managers** to validate energy behavior against design intent.
*   Use **LEAD 1.0 and BDG2** to pre-train a generalized anomaly model before site data integration.
*   Deliver outputs in structured schema for **integration into Revit and Marimo** dashboards.
*   Maintain traceability of datasets and model assumptions (`assumption_pack_version`, `dataset_version`, `model_version`)
* * *

## 📝 Implementation & Change Note
*   This v3 DoR/DoD extends v2 by incorporating **ML pre-training datasets** and **dataset provenance tracking**.
*   Baseline methods (rolling mean, z-score) remain the initial statistical foundation.
*   ML models (autoencoder, isolation forest, or gradient-based models) will be explored once Hauska IoT data reaches minimum scale.
*   Pre-training pipeline:
    *   Phase 1: unsupervised pre-training on **BDG2**.
    *   Phase 2: supervised fine-tuning on **LEAD 1.0**.
    *   Phase 3: domain adaptation on Hauska IoT (transfer learning).
*   Each dataset and model checkpoint is logged via `data_path_version` and `model_version` in the run history.
*   Integration schema remains aligned with Revit API expectations; Revit UI work follows in Phase 2.
* * *

## 📊 DoR / DoD Summary Table

| **Category** | **Definition of Ready (DoR)** | **Definition of Done (DoD)** |
| ---| ---| --- |
| **Inputs** | Energy streams (kWh/kW) from LEAD 1.0, BDG2, or Hauska IoT; contextual temp/occupancy features | Used consistently in unified pipeline |
| **Data Quality Gates** | ≥30 days coverage; ≤10% gaps; standardized units; validated timestamps | Preprocessing applied, gaps handled, units unified |
| **Assumptions** | Thresholds, window length, ML model type, dataset version logged | Logged via `assumption_pack_version` + `model_version` |
| **Schema** | Draft schema `{run_id, entity_id, ts, value, expected, residual, zscore, anomaly_flag, model_score, class}` | Frozen schema v3; JSON+CSV export validated |
| **Processing** | Rolling baseline + z-score or ML model (autoencoder/LSTM) | Pipeline stable and reproducible |
| **Outputs** | Draft per-point anomaly log | Per-point + aggregated summaries with confidence & class |
| **Traceability** | Dataset versioning (`data_path_version`), model versioning (`model_version`) | Run history fully logged in TimescaleDB |
| **Integration** | Schema skeleton validated against backend | JSON sample validated; Revit mapping gates GREEN |

* * *

## 📋 Data Preconditions (DoR Gate)
*   Dataset selected (LEAD, BDG2, or Hauska IoT).
*   ≥30 days of continuous data per meter or space.
*   Missing data ≤10% after resampling.
*   Units confirmed in kWh/kW and timestamps normalized to ISO-8601.
*   Dataset metadata (`source`, `version`, `license`) stored in `assumption_pack_version`.
*   If using Hauska IoT data, confirm ETL ingestion and mapping to element IDs.
*   Model training config (`baseline_method`, `model_type`, `training_dataset`, `epoch`, `optimizer`) documented.
* * *
(Continue)
## 📦 Assumption Pack Log (Traceability Record)

The assumption pack defines all configuration parameters and thresholds used during a simulation run.
Each change to baseline methods, thresholds, or preprocessing logic must increment the `assumption_pack_version`.
This ensures traceability and reproducibility across all Marimo and Revit-integrated runs.

| **Field** | **Description** | **Example (Energy Anomaly Detection)** |
| ---| ---| --- |
| `assumption_pack_version` | Version tag for assumptions | `v1.0` |
| `run_id` | Simulation run UUID | `b1e3-f2c9` |
| `baseline_method` | Statistical or ML baseline | `rolling mean + z-score` / `autoencoder` |
| `z_threshold` | Statistical cutoff | `3.0` |
| `model_version` | ML model checkpoint ID | `autoencoder_v0.2` |
| `training_dataset` | Dataset used for model training | `LEAD_1.0` / `BDG2` |
| `aggregation_interval` | Temporal resolution | `hourly` |
| `missing_value_strategy` | Imputation method | `linear interpolation` |
| `outlier_bounds` | Sensor validity range | `[0, 1000]` |
| `validation_period_days` | Days used to build baseline | `30` |
| `data_path_version` | Dataset source/version tag | `lead_v1.0` / `bdg2_v1.0` / `hauska_v0.1` |
| `notes` | Remarks about this run | “BDG2 unsupervised pretrain, transferred to LEAD labels.” |

**Usage Notes**

*   Save each versioned assumption pack alongside its results in your `/runs` or `Marimo exports` directory.
*   Include `assumption_pack_version` in every JSON/CSV output header.
*   For reproducibility, link `run_id` ↔ `assumption_pack_version` in your run-history table or API.
* * *

## 🚦 Promote-to-Revit Checklist
Before handoff to Jeremiah (Revit developer), the following must be true:
- [ ]  Schema v3 finalized (with `model_score`, `dataset_version` fields).
- [ ]  Sample outputs validated on LEAD 1.0 and BDG2 subsets.
- [ ]  Anomaly classifications mapped (`Normal`, `Mild Deviation`, `Anomaly`).
- [ ]  ML pipeline documented (train/validate/test splits).
- [ ]  Run-history logging active for `run_id`, `dataset_version`, `model_version`.
- [ ]  Revit importer tickets created with updated parameter bindings and color rules.
* * *

## 📅 Estimated Timeline (5 Weeks)

| **Week** | **Focus Area** | **Detailed Deliverables** | **Owner** |
| ---| ---| ---| --- |
| **Week 1 — Dataset Profiling & Metadata Foundation** | _Objective: Establish clean ingestion and documentation baseline._ | <br>LEAD 1.0<br><br>BDG2<br><br><br><br>Data Dictionary v0.1<br><br><br>Data Catalog template<br><br> | Data Engineer + Data Architect |
| **Week 2 — Data Cleaning & Standardization** | _Objective: Build a unified, high-quality training dataset._ | <br><br><br>Data Dictionary v1.0<br><br><br>Data Catalog v0.1<br><br> | ETL Engineer + DS Lead |
| **Week 3 — Baseline Statistical Pipeline** | _Objective: Validate classical approach before ML._ | <br><br><br><br>assumption\_pack\_version=v1.0<br><br>dictionary\_version=1.0<br><br> | DS Engineer |
| **Week 4 — ML Pre-Training & Model Versioning** | _Objective: Train generalized anomaly model for transfer learning._ | <br>BDG2<br><br><br>LEAD 1.0<br><br><br>model\_version<br><br>training\_dataset<br><br>data\_path\_version<br><br><br><br>catalog\_version=0.1<br><br> | ML Engineer + DS Lead |
| **Week 5 — Integration & Promotion to Revit/Marimo** | _Objective: Deliver validated outputs and finalize metadata._ | • Run inference on test subset; export JSON + CSV outputs.<br>• Confirm schema alignment with Revit parameters (`run_id`, `anomaly_flag`, `model_score`).<br>• Complete **Data Catalog v1.0** (dataset lineage + model lineage).<br>• Close Promote-to-Revit checklist: schema v3 frozen, sample payloads validated, tickets created. | DS Lead + Revit Developer |

### Week 1 — Data Preconditions & Research (Owner: MJ)
- [ ] Research energy anomaly detection studies and baselines (ASHRAE EUI, Building Data Genome, rolling window).
- [ ] Examine existing products (commercial or SaaS solutions), identify gaps, what features are already available, benchmark performance & UX expectations
- [ ] Confirm energy data coverage (≥30 days per space/meter).
- [ ] Audit missingness & units.
- [ ] **ML Preparation:** Design feature engineering framework for future ML phases.
- [ ] **Exit criteria:** Preconditions met, assumption pack drafted, ML-ready data pipeline designed.

### Week 2 — Dataset Profiling & Metadata Foundation (Owner: MJ)
_Objective: Establish clean ingestion and documentation baseline._
- [ ]     Read the following research papers:
    - [ ] LEAD1.0: A LARGE-SCALE ANNOTATED DATASET FOR ENERGY ANOMALY DETECTION IN COMMERCIAL BUILDINGS [https://arxiv.org/pdf/2203.17256](https://arxiv.org/pdf/2203.17256)
    - [ ] Python Outlier Detection (PyOD) V2 [https://github.com/yzhao062/pyod](https://github.com/yzhao062/pyod)
    - [ ] PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection [https://www.arxiv.org/abs/2412.12154](https://www.arxiv.org/abs/2412.12154)
- [ ] Import and profile **LEAD 1.0** & **BDG2** (shape, coverage, labels).
- [ ] Assess unit consistency and timestamp integrity.
- [ ] Draft **Data Dictionary v0.1** (field-level definitions).
- [ ] Prepare **Data Catalog template** with dataset-level metadata (source, license, frequency).
- [ ] **Exit criteria**:

### Week 3 — Data Cleaning & Standardization (Owner: MJ)
_Objective: Build a unified, high-quality training dataset._
- [ ] Apply outlier removal, gap-filling, de-duplication (≤ 10 % missingness).
- [ ] Standardize energy to kWh / kW; align contextual variables (OAT, occupancy).
- [ ] Finalize **Data Dictionary v1.0** and link to ETL validation.
- [ ] Publish **Data Catalog v0.1** in shared repository (Google Drive / GitHub docs).
- [ ] **Exit criteria:**

### Week 4 — **Baseline Statistical Pipeline** (Owner: MJ)
_Objective: Validate classical approach before ML._
- [ ] Implement rolling baseline + z-score anomaly detection.
- [ ] Generate baseline anomaly logs for 3+ meters/buildings.
- [ ] Benchmark RMSE ≤ 15 % of mean load.
- [ ] Tag results with `assumption_pack_version=v1.0` and `dictionary_version=1.0`.
- [ ] **Exit criteria:**

### Week 5 — **ML Pre-Training & Model Versioning** (Owner: MJ)
- [ ] Unsupervised pre-training on **BDG2** (autoencoder / isolation forest).
- [ ] Supervised fine-tuning on **LEAD 1.0** (labeled anomalies).
- [ ] Log `model_version`, `training_dataset`, and `data_path_version` in run-history.
- [ ] Validate reconstruction loss < 5 % change over 5 epochs.
- [ ] Document model card in Data Catalog (`catalog_version=0.1`).
- [ ] **Exit criteria:**

### Week 6 — **Integration & Promotion to Revit or Marimo Prototype** (Owner: MJ)
- [ ] Run inference on test subset; export JSON + CSV outputs.
- [ ] Confirm schema alignment with Revit parameters (`run_id`, `anomaly_flag`, `model_score`).
- [ ] Finalize **Data Catalog v1.0** (dataset + model lineage).
- [ ]     Prepare **Demo Package** for internal/external review:
    - [ ] Marimo dashboard walkthrough (interactive anomalies).
    - [ ] Export PDF summary report
- [ ] Conduct internal dry-run; collect feedback for polish.
- [ ] Complete Promote-to-Revit checklist: schema v1 frozen, sample payloads validated, tickets created.